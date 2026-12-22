"""Verificaciones independientes de estimación/inferencia y entrega local B3."""
import json
import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats import diagnostic
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.sandwich_covariance import cov_hac_simple, cov_hc1

import estimacion_b3 as eb
import diagnosticos_estimacion_b3 as db


class InventarioEjecucion(unittest.TestCase):
    def test_reproduccion_anterior_no_altera_inventario_principal(self):
        from ejecutar_estimacion_b3 import escribir_tablas, inventariar_productos
        with tempfile.TemporaryDirectory() as carpeta:
            out = Path(carpeta)
            tablas = {"coeficientes": pd.DataFrame({"estimacion": [.25], "se": [.1]})}
            figura = out/"figuras/principal.png"
            figura.parent.mkdir()
            figura.write_bytes(b"figura de esta ejecucion")
            reporte = out/"reporte.md"
            reporte.write_text("Reporte de esta ejecución")
            rutas = escribir_tablas(tablas, out)+[figura, reporte]
            antes = inventariar_productos(out, rutas)
            # Archivos con las mismas extensiones que antes aceptaba rglob,
            # tanto en reproducciones previas como en la propia carpeta raíz.
            for nombre in ["reproduccion/coeficientes.csv", "reproduccion/figuras/principal.png",
                           "reproduccion/reproduccion/reporte.md", "ajeno.csv", "figuras/obsoleta.png"]:
                path = out/nombre
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("artefacto ajeno")
            rutas_nueva = escribir_tablas(tablas, out)+[figura, reporte]
            despues = inventariar_productos(out, rutas_nueva)
            self.assertEqual(antes, despues)
            self.assertEqual(set(despues), {"coeficientes.csv", "figuras/principal.png", "reporte.md"})


class EstimacionSintetica(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(20261221)
        self.x = np.column_stack([np.ones(90), rng.normal(size=(90, 3))])
        error = rng.normal(size=90)*(1+abs(self.x[:, 1]))
        error[1:] += .4*error[:-1]
        self.y = self.x@np.array([.1, 1.2, -.5, .3])+error
        self.s = np.arange(90)
        self.a = eb.mco(self.x, self.y, self.s)

    def test_mco_vs_statsmodels_y_ortogonalidad(self):
        ref = sm.OLS(self.y, self.x).fit()
        np.testing.assert_allclose(self.a.coef, ref.params, atol=1e-12)
        np.testing.assert_allclose(self.x.T@self.a.residuos, 0, atol=1e-11)
        self.assertLess(self.a.validacion["max_diferencia_coef_svd"], 1e-11)

    def test_hac_contiguo_estandar_tres_anchos(self):
        ref = sm.OLS(self.y, self.x).fit()
        for l in [5, 10, 20]:
            v, _, _ = eb.covarianza(self.a, l)
            np.testing.assert_allclose(v, cov_hac_simple(ref, nlags=l, use_correction=True), atol=1e-12)

    def test_hc1_y_correccion_finita(self):
        v, _, _ = eb.covarianza(self.a, 0)
        np.testing.assert_allclose(v, cov_hc1(sm.OLS(self.y, self.x).fit()), atol=1e-12)
        g = self.x*self.a.residuos[:, None]
        sin = self.a.bread@(g.T@g)@self.a.bread
        np.testing.assert_allclose(v, sin*90/86, atol=1e-12)

    def test_hac_huecos_con_kernel_denso_independiente(self):
        # No comparte búsqueda de pares, QR, bread ni código del estimador HAC.
        s = np.cumsum(np.resize([1, 1, 3, 2, 1, 7], 90))
        a = eb.mco(self.x, self.y, s)
        for l in [0, 1, 5, 10, 20]:
            distancia = abs(s[:, None]-s[None, :])
            kernel = np.maximum(0, 1-distancia/(l+1))
            proyeccion = np.linalg.pinv(self.x)
            ref = 90/86*((proyeccion*self.a.residuos)@kernel@(proyeccion*self.a.residuos).T)
            v, _, _ = eb.covarianza(a, l)
            np.testing.assert_allclose(v, ref, rtol=1e-10, atol=1e-12)

    def test_hac_huecos_suma_doble_escalar_independiente(self):
        x = np.column_stack([np.ones(7), [0, 2, 1, -1, 4, 0, 3]])
        y = np.array([1, 3, 0, 1, 2, 5, -1.])
        s = np.array([4, 5, 8, 9, 15, 16, 18])
        b = np.linalg.lstsq(x, y, rcond=None)[0]
        e, inv = y-x@b, np.linalg.inv(x.T@x)
        for l in [1, 5, 10, 20]:
            meat = np.zeros((2, 2))
            for i in range(7):
                for j in range(7):
                    if abs(s[i]-s[j]) <= l:
                        meat += (1-abs(s[i]-s[j])/(l+1))*e[i]*e[j]*np.outer(x[i], x[j])
            ref = 7/5*inv@meat@inv
            v, _, _ = eb.covarianza(eb.mco(x, y, s), l)
            np.testing.assert_allclose(v, ref, atol=1e-12)

    def test_no_comprimir_huecos_y_traslacion_posiciones(self):
        s = np.arange(90)*3
        a = eb.mco(self.x, self.y, s)
        v, _, p = eb.covarianza(a, 5)
        v_comprimido, _, _ = eb.covarianza(self.a, 5)
        self.assertFalse(np.allclose(v, v_comprimido))
        self.assertEqual([r["pares"] for r in p], [0, 0, 89, 0, 0])
        v_trasladado, _, _ = eb.covarianza(eb.mco(self.x, self.y, s+4000), 5)
        np.testing.assert_array_equal(v, v_trasladado)

    def test_psd_simetria_en_patrones_irregulares(self):
        rng = np.random.default_rng(518)
        for _ in range(15):
            s = np.cumsum(rng.integers(1, 8, 90))
            a = eb.mco(self.x, self.y, s)
            for l in [0, 5, 10, 20]:
                v, c, _ = eb.covarianza(a, l)
                self.assertGreaterEqual(c["autovalor_min"], -c["tolerancia_covarianza"])
                np.testing.assert_allclose(v, v.T, atol=1e-14)

    def test_rechazar_covarianza_indefinida_y_asimetrica(self):
        for v in [np.diag([1., -1.]), np.array([[1, 2], [0, 1]]), np.array([[np.nan]])]:
            with self.assertRaises(ValueError):
                eb.verificar_covarianza(v)

    def test_rechazar_posiciones_invalidas(self):
        for s in [self.s[::-1], np.zeros(90), self.s+.1, np.r_[self.s[:-1], np.nan]]:
            with self.assertRaises(ValueError):
                eb.mco(self.x, self.y, s)

    def test_rechazar_faltantes_y_rango_insuficiente(self):
        for x, y in [(self.x, self.y*np.nan), (np.column_stack([self.x, self.x[:, 1]]), self.y)]:
            with self.assertRaises(ValueError):
                eb.mco(x, y, self.s)
        with self.assertRaises(ValueError):
            eb.covarianza(self.a, 2.5)

    def test_inferencia_normal_y_wald_vs_statsmodels(self):
        ref = sm.OLS(self.y, self.x).fit(cov_type="HAC", cov_kwds={"maxlags": 5, "use_correction": True},
                                               use_t=False)
        v, _, _ = eb.covarianza(self.a, 5)
        t = pd.DataFrame(eb.inferencia(self.a.coef, v, eb.MODELOS["MDA"]))
        np.testing.assert_allclose(t.p_original, ref.pvalues, atol=1e-12)
        np.testing.assert_allclose(t[["ic95_inferior_marginal", "ic95_superior_marginal"]], ref.conf_int(), atol=1e-12)
        r = np.eye(4)[2:]
        w = ref.wald_test(r, use_f=False, scalar=True)
        nuestra = eb.wald(self.a.coef, v)
        self.assertAlmostEqual(nuestra["wald"], w.statistic)
        self.assertAlmostEqual(nuestra["p_original"], w.pvalue)

    def test_holm_dependencia_empates_y_orden(self):
        p = np.array([.04, .001, .1, .04, 1., 0., .015])
        np.testing.assert_allclose(eb.holm(p), multipletests(p, method="holm")[1])
        np.testing.assert_allclose(eb.holm(p[::-1]), eb.holm(p)[::-1])
        for invalido in [[-.1], [1.1], [np.nan], []]:
            with self.assertRaises(ValueError):
                eb.holm(invalido)

    def test_bisagras_escala_igualdad_y_muestra(self):
        t = pd.DataFrame({"r_spy_pct": [0, 1, -1], "x_dst_nt": [99, 100, 200],
                          "x_ae_nt": [1000, 1100, 900]})
        x, nombres = eb.diseno(t)
        np.testing.assert_array_equal(x[:, 2:], [[0, 0], [0, 1], [1, 0]])
        for modelo, ps in eb.MODELOS.items():
            z, names = eb.diseno(t, modelo)
            self.assertEqual(z.shape, (3, len(ps)))
            self.assertEqual(names, ps)
        with self.assertRaises(ValueError):
            eb.diseno(t.assign(x_dst_nt=np.nan))

    def test_influencia_vs_eliminaciones_y_statsmodels(self):
        tabla = db.influencia(self.a, eb.MODELOS["MDA"])
        ref = sm.OLS(self.y, self.x).fit().get_influence()
        np.testing.assert_allclose(tabla.cook, ref.cooks_distance[0], atol=1e-12)
        np.testing.assert_allclose(tabla.student_externo, ref.resid_studentized_external, atol=1e-11)
        np.testing.assert_allclose(tabla[["dfbeta_"+n for n in eb.MODELOS["MDA"]]], ref.dfbetas, atol=1e-10)
        self.assertAlmostEqual(tabla.leverage.sum(), 4.)

    def test_rezagos_y_acf_respetan_huecos(self):
        s = np.array([0, 1, 2, 6, 7, 8, 9, 10, 11])
        y = np.arange(len(s), dtype=float)
        valido, lags = db.rezagos_completos(y, s, 5)
        np.testing.assert_array_equal(np.flatnonzero(valido), [8])
        np.testing.assert_array_equal(lags, [[7, 6, 5, 4, 3]])
        acf = db.acf_sesiones(y, s, 2)
        self.assertEqual(acf.pares.tolist(), [7, 5])

    def test_auxiliares_contiguos_vs_statsmodels(self):
        _, pruebas, _ = db.diagnosticar(self.a)
        ref = sm.OLS(self.y, self.x).fit()
        esperados = {"Koenker_BP": diagnostic.het_breuschpagan(ref.resid, self.x, robust=True)[0],
                     "BG5": diagnostic.acorr_breusch_godfrey(ref, nlags=5)[0],
                     "ARCH5": diagnostic.het_arch(ref.resid, nlags=5)[0]}
        # statsmodels BG conserva filas iniciales con rezagos cero; nuestro BG
        # elimina las cinco iniciales: cotejar directamente su muestra completa.
        mask, lags = db.rezagos_completos(ref.resid, self.s)
        bg = sm.OLS(ref.resid[mask], np.column_stack([self.x[mask], lags])).fit()
        esperados["BG5"] = mask.sum()*bg.rsquared
        for nombre, esperado in esperados.items():
            self.assertAlmostEqual(pruebas.set_index("prueba").loc[nombre, "estadistico"], esperado)

    def test_dependencia_por_fechas_comunes_sin_balanceo(self):
        t = pd.DataFrame({"id_candidato": ["A"]*4+["B"]*3,
                          "fecha_sesion": ["1", "2", "3", "4", "2", "3", "4"],
                          "residuo": [9., 1., 2., 3., 3., 2., 1.]})
        d, _ = db.dependencia_contemporanea(t)
        self.assertEqual(d.n_comun.iloc[0], 3)
        self.assertAlmostEqual(d.correlacion_residuos.iloc[0], -1.)


class EntregaLocal(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from ejecutar_estimacion_b3 import LOCAL, RAIZ
        cls.local, cls.raiz = LOCAL, RAIZ
        if not (LOCAL/"manifiesto_estimacion.json").exists():
            raise unittest.SkipTest("Primero ejecutar el notebook de estimación")

    def test_integridad_fuentes_productos_y_antecedentes(self):
        from ejecutar_estimacion_b3 import sha, verificar_previo
        _, _, resumen = verificar_previo()
        cierre = json.loads((self.local/"cierre_previo.json").read_text())
        self.assertEqual(resumen["archivos_previos_intactos"], len(cierre["protegidos_sha256"]))
        m = json.loads((self.local/"manifiesto_estimacion.json").read_text())
        for campo, raiz in [("fuentes_sha256", self.raiz), ("productos_sha256", self.local)]:
            for p, h in m[campo].items():
                self.assertEqual(sha(raiz/p), h, p)

    def test_misma_muestra_72_especificaciones(self):
        t = pd.read_csv(self.local/"muestra_modelos.csv")
        self.assertEqual(len(t), 72)
        self.assertTrue(t.groupby("id_candidato").sha256_claves.nunique().eq(1).all())
        self.assertEqual(t[t.modelo == "M0"].n.sum(), 47220)
        self.assertEqual(t.groupby("id_candidato").size().tolist(), [8]*9)

    def test_familias_y_ic_marginales(self):
        for archivo, n in [("contrastes_fisicos_holm.csv", 18), ("wald_conjunto_holm.csv", 9)]:
            t = pd.read_csv(self.local/archivo)
            self.assertEqual(len(t), n)
            np.testing.assert_allclose(t.p_holm, multipletests(t.p_original, method="holm")[1])
        t = pd.read_csv(self.local/"contrastes_fisicos_holm.csv")
        np.testing.assert_allclose(t.ic95_superior_marginal-t.estimacion, stats.norm.ppf(.975)*t.error_estandar)

    def test_residuos_exclusiones_y_tolerancias(self):
        r = pd.read_csv(self.local/"residuos_influencia.csv")
        self.assertEqual(len(r), 47220)
        self.assertFalse(r.duplicated(["id_candidato", "fecha_sesion"]).any())
        v = pd.read_csv(self.local/"verificacion_numerica.csv")
        self.assertTrue((v.autovalor_min >= -v.tolerancia_covarianza).all())
        self.assertTrue(v.ortogonalidad_relativa_max.lt(1e-10).all())
        t = pd.read_csv(self.local/"exclusiones_bloques.csv")
        self.assertTrue((t.filas_excluidas > 0).all())
        self.assertEqual(set(t.id_candidato), set(r.id_candidato))


if __name__ == "__main__":
    unittest.main()
