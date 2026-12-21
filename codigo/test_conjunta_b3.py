"""Integración adversarial y comprobaciones independientes de la geometría de X."""
import json
import unittest

import numpy as np
import pandas as pd

import conjunta_b3 as cb


def contrato_sintetico():
    return pd.DataFrame({"id_candidato":["X","X"],"fecha_sesion":["2024-01-03","2024-01-04"],
        "cierre_anterior_utc":["2024-01-02T21:00:00Z","2024-01-03T21:00:00Z"],
        "cierre_utc":["2024-01-03T21:00:00Z","2024-01-04T21:00:00Z"]})


class UnionAdversarial(unittest.TestCase):
    def setUp(self):
        self.c = contrato_sintetico()
        self.f = self.c.assign(r_empresa_pct=[90.,-80.],r_spy_pct=[1.,2.])
        self.p = self.c.assign(x_dst_nt=[100.,201.],x_ae_nt=[999.,1501.])

    def test_orden_y_conservacion_extremos(self):
        salida = cb.integrar(self.c,self.f.iloc[::-1],self.p)
        self.assertEqual(salida.r_empresa_pct.tolist(),[90.,-80.])
        pd.testing.assert_frame_equal(salida[cb.CLAVES],self.c)

    def test_fecha_igual_no_basta(self):
        p = self.p.copy()
        p.loc[0,"cierre_utc"] = "2024-01-03T20:00:00Z"
        with self.assertRaisesRegex(ValueError,"sin correspondencia"):
            cb.integrar(self.c,self.f,p)

    def test_subsegundos_no_se_truncan_ni_crean_coincidencias(self):
        for columna in cb.TIEMPOS:
            for fraccion in (".5", ".000000001", ".000000000001"):
                for fuente in range(3):
                    with self.subTest(columna=columna, fraccion=fraccion, fuente=fuente):
                        tablas = [self.c.copy(), self.f.copy(), self.p.copy()]
                        t = tablas[fuente]
                        t.loc[0,columna] = t.loc[0,columna].replace("Z",fraccion+"Z")
                        with self.assertRaisesRegex(ValueError,"subsegundo"):
                            cb.integrar(*tablas)
            # También cubre entradas ya parseadas con resolución nanosegundo.
            t = self.p.copy()
            t[columna] = pd.to_datetime(t[columna],utc=True)
            t.loc[0,columna] += pd.Timedelta(1,unit="ns")
            with self.subTest(columna=columna, tipo="datetime64"):
                with self.assertRaisesRegex(ValueError,"subsegundo"):
                    cb.integrar(self.c,self.f,t)
        # Representaciones equivalentes de segundos enteros siguen coincidiendo.
        t = self.p.copy()
        for columna in cb.TIEMPOS:
            t[columna] = t[columna].str.replace("Z",".000+00:00",regex=False)
        pd.testing.assert_frame_equal(cb.integrar(self.c,self.f,t),
                                      cb.integrar(self.c,self.f,self.p))

    def test_fila_fisica_o_financiera_perdida(self):
        for f,p in [(self.f.iloc[:1],self.p),(self.f,self.p.iloc[:1])]:
            with self.assertRaises(ValueError): cb.integrar(self.c,f,p)

    def test_fila_adicional_no_se_descarta(self):
        extra=self.p.iloc[:1].assign(id_candidato="Y")
        with self.assertRaises(ValueError): cb.integrar(self.c,self.f,pd.concat([self.p,extra]))

    def test_duplicados_rechazados(self):
        with self.assertRaises(ValueError):
            cb.integrar(self.c,self.f,pd.concat([self.p,self.p.iloc[:1]]))

    def test_contrato_columna_extra_y_huso_no_utc(self):
        with self.assertRaises(ValueError): cb.integrar(self.c.assign(extra=1),self.f,self.p)
        p=self.p.copy(); p.loc[0,"cierre_utc"]="2024-01-03T15:00:00-06:00"
        with self.assertRaises(ValueError): cb.integrar(self.c,self.f,p)

    def test_bisagras_igualdad_y_nan(self):
        t=pd.DataFrame({"x_dst_nt":[100,101,np.nan],"x_ae_nt":[1000,1000,2000]})
        t=cb.con_bisagras(t,100,1000)
        self.assertEqual(t.regimen.iloc[0],"ninguno")
        self.assertEqual(t.regimen.iloc[1],"solo_dst")
        self.assertTrue(pd.isna(t.regimen.iloc[2]))
        self.assertTrue(pd.isna(t.z_dst.iloc[2]))


class GeometriaIndependiente(unittest.TestCase):
    def setUp(self):
        # Diseño determinista con activaciones y columnas independientes.
        i=np.arange(40,dtype=float)
        self.w=pd.DataFrame({"r_spy_pct":np.sin(i),"z_dst":np.maximum(0,i-23)/100,
                             "z_ae":np.maximum(0,12-i)/100})

    def test_rango_exactitud_y_leverage_por_pseudoinversa(self):
        r,v,c,h,aportes=cb.diagnosticar_diseno(self.w)
        x=np.column_stack([np.ones(len(self.w)),self.w])
        h2=np.einsum("ij,ji->i",x,np.linalg.pinv(x))
        np.testing.assert_allclose(h,h2,atol=1e-13)
        self.assertEqual(r["rango_algebraico_certificado"],4)
        self.assertEqual(r["rango_numerico"],4)
        self.assertAlmostEqual(sum(h),4)
        self.assertTrue((h >= 0).all() and (h <= 1).all())
        for j,nombre in enumerate(cb.REGRESORES):
            otros=np.delete(x,j+1,axis=1)
            proy=otros@np.linalg.pinv(otros)@self.w[nombre].to_numpy()
            resto=self.w[nombre].to_numpy()-proy
            np.testing.assert_allclose(aportes[nombre],resto**2,atol=1e-13)
            calculado=v.set_index("regresor").loc[nombre,"vif"]
            esperado=np.sum((self.w[nombre]-self.w[nombre].mean())**2)/(resto@resto)
            self.assertAlmostEqual(calculado,esperado,places=10)

    def test_invarianza_tras_escalar_regresor(self):
        a=cb.diagnosticar_diseno(self.w)
        b=cb.diagnosticar_diseno(self.w.assign(z_dst=self.w.z_dst*10000))
        self.assertAlmostEqual(a[0]["condicion_comparable"],b[0]["condicion_comparable"],places=10)
        np.testing.assert_allclose(a[3],b[3],atol=1e-13)

    def test_rango_deficiente_exacto(self):
        r,_,_,h,_=cb.diagnosticar_diseno(self.w.assign(z_ae=self.w.z_dst))
        self.assertEqual(r["rango_algebraico_certificado"],3)
        self.assertEqual(r["rango_numerico"],3)
        self.assertAlmostEqual(sum(h),3)

    def test_dependiente_y_faltantes_rechazados(self):
        with self.assertRaises(ValueError): cb.diagnosticar_diseno(self.w.assign(r_empresa_pct=0))
        w=self.w.copy(); w.loc[0,"r_spy_pct"]=np.nan
        with self.assertRaises(ValueError): cb.diagnosticar_diseno(w)


class ProcedenciaReproduccion(unittest.TestCase):
    def test_head_posterior_y_manifiesto_historico(self):
        from validar_entrega_b3 import referencias_commits
        posterior = "a"*40
        generacion = "b"*40
        base = cb.COMMIT_BASE_INTERVENCION
        nuevo = referencias_commits({"commit_base_intervencion":base,
                                    "commit_reproduccion":generacion},posterior)
        self.assertEqual(nuevo,{"commit_base_intervencion":base,
                               "commit_generacion_productos":generacion,
                               "commit_reproduccion":posterior})
        viejo = referencias_commits({"commit_base":generacion},posterior)
        self.assertEqual(viejo["commit_base_intervencion"],base)
        self.assertEqual(viejo["commit_generacion_productos"],generacion)
        self.assertEqual(viejo["commit_reproduccion"],posterior)


@unittest.skipUnless((cb.LOCAL/"base_econometrica_b3.csv").exists(),"Requiere ejecución local autorizada")
class IntegracionLocales(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base=pd.read_csv(cb.LOCAL/"base_econometrica_b3.csv",float_precision="round_trip")

    def test_contrato_y_validaciones_completas(self):
        c=pd.read_csv(cb.CONTRATO)
        cb.unir_exacto(c,self.base[cb.CLAVES],cb.CLAVES)
        cb.validar_base(self.base,pd.read_csv(cb.RAIZ/"docs/investigacion_empresas_candidatas/empresas_candidatas.csv"))
        self.assertEqual(len(self.base),47220)
        self.assertEqual(len(self.base.drop_duplicates(cb.TIEMPOS)),7185)

    def test_exclusiones_y_huecos_no_puenteados(self):
        self.assertFalse(self.base.fecha_sesion.isin(["2005-06-01","2005-06-02"]).any())
        sec=cb.fb.diagnosticar_secuencia(self.base)
        huecos=sec[sec.relacion_con_anterior.eq("hueco")]
        self.assertEqual(len(huecos),5)
        self.assertTrue(huecos.fecha_sesion.eq("2005-06-03").all())
        self.assertTrue(huecos.fecha_sesion_anterior.eq("2005-06-02").all())

    def test_cobertura_y_calidad_cortos(self):
        b=self.base
        self.assertTrue(b.problema_cobertura.eq("ninguno").all())
        self.assertTrue(b.horas_parciales_borde.eq(0).all())
        self.assertTrue(b.horas_validas_dst.eq(b.horas_completas_esperadas).all())
        self.assertTrue(b.horas_validas_ae.eq(b.horas_completas_esperadas).all())
        cortos=b[b.id_candidato.isin(["RTX","EXC"])]
        self.assertTrue(cortos.version_dst_en_extremo.eq("provisional").all())
        self.assertTrue(cortos.version_ae_en_extremo.eq("quick look").all())
        self.assertTrue(b.loc[b.id_candidato.eq("GSAT") & b.fecha_sesion.eq("2018-06-26"),"posible_arrastre_empresa_actual"].all())

    def test_81_disenos_y_certificados(self):
        diseno=pd.read_csv(cb.LOCAL/"diseno.csv")
        self.assertEqual(len(diseno),81)
        self.assertTrue(diseno.rango_algebraico_certificado.eq(4).all())
        self.assertTrue(diseno.rango_numerico.eq(4).all())
        for _,f in diseno.iterrows():
            b=self.base[self.base.id_candidato.eq(f.id_candidato)].reset_index(drop=True)
            t=cb.con_bisagras(b,f.c_dst_nt,f.c_ae_nt)
            x=np.column_stack([np.ones(len(t)),t[cb.REGRESORES]])
            filas=list(map(int,f.menor_filas_posicionales.split("|")))
            self.assertEqual(str(cb.determinante_exacto(x[filas])),f.menor_determinante_racional)
            self.assertAlmostEqual(f.leverage_suma,4,places=10)

    def test_productos_restringidos_ignorados(self):
        import subprocess
        for nombre in ["base_econometrica_b3.csv","diseno.csv","observaciones.csv",
                       "05_diagnostico_conjunto_b3_ejecutado.ipynb"]:
            proc=subprocess.run(["git","check-ignore","-q",str(cb.LOCAL/nombre)],cwd=cb.RAIZ)
            self.assertEqual(proc.returncode,0,nombre)

    def test_huellas_manifiesto(self):
        m=json.loads((cb.LOCAL/"manifiesto_validacion.json").read_text())
        for ruta,h in m["fuentes_sha256"].items(): self.assertEqual(cb.sha256(cb.RAIZ/ruta),h,ruta)
        for ruta,h in m["productos_sha256"].items(): self.assertEqual(cb.sha256(cb.LOCAL/ruta),h,ruta)
        self.assertEqual(m["modelos_estimados"],[])
        self.assertIsNone(m["umbral_definitivo"])
        self.assertIsNone(m["hac"])


if __name__=="__main__": unittest.main()
