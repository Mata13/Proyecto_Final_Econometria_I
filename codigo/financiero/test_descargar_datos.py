"""Pruebas con series sintéticas en directorios temporales; nunca precios reales."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd

import descargar_datos as dd


class DescargaTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.destino = Path(self.tmp.name) / "originales"
        self.registro = Path(self.tmp.name) / "registro.csv"
        self.datos = pd.DataFrame({"Open": [2.0, 3.0, 4.0], "Close": [2.1, None, 4.2],
                                   "Adj Close": [1.1, None, 3.2], "Volume": [10, 0, 11],
                                   "Dividends": [0.0, 0.1, 0], "Stock Splits": [0, 0, 2]},
                                  index=pd.to_datetime(["2020-01-02", "2020-06-03", "2020-06-03"]).tz_localize("America/New_York"))
        self.datos.index.name = "Date"
        self.meta = dict(symbol="DE", longName="Deere", currency="USD", exchangeName="NYQ", instrumentType="EQUITY")

    def ejecutar(self, **kwargs):
        return dd.descargar(tipo="empresas", candidatos=["DE"], registro=self.registro,
                            destino=self.destino, **kwargs)

    def test_universo_y_seleccion_sin_inferir_tickers(self):
        empresas = dd.instrumentos(tipo="empresas")
        self.assertEqual(len(empresas), 20)
        self.assertEqual(len(dd.instrumentos(tipo="empresas", bloque="principal")), 13)
        self.assertEqual(len(dd.instrumentos(tipo="empresas", bloque="adicional")), 7)
        self.assertEqual(next(i["ticker_proveedor"] for i in empresas if i["id_candidato"] == "CGN"), "1816.HK")
        refs = dd.instrumentos(tipo="benchmarks")
        self.assertEqual(len(refs), 8)
        self.assertEqual({r["tipo_instrumento"] for r in refs}, {"INDEX", "ETF"})
        with self.assertRaises(ValueError):
            dd.instrumentos(tipo="empresas", candidatos=["RTN"])

    def test_sin_permiso_registra_sin_consultar_ni_crear_series(self):
        with patch.object(dd, "consultar_yahoo", side_effect=AssertionError("Sin permiso")):
            r = self.ejecutar()[0]
        self.assertEqual(r["resultado_adquisicion"], "no_adquirida_condiciones_uso")
        self.assertEqual(r["ruta_archivo"], "")
        self.assertFalse(self.destino.exists())
        self.assertEqual(len(dd.vd.leer_csv(self.registro)), 1)
        permiso = Path(self.tmp.name) / "incompleto.json"
        permiso.write_text(json.dumps({"proveedor": "Yahoo Finance", "automatizacion": True}))
        self.assertTrue(dd.comprobar_autorizacion(permiso)[1])
        permiso.write_text(json.dumps(dict(proveedor="Yahoo Finance", fuente_permiso="Confirmación sintética de prueba",
                            automatizacion=True, uso_academico_interno=True, almacenamiento_local=True,
                            tipo_respaldo="declaracion_usuario", fecha_confirmacion="2026-12-17",
                            mensaje_usuario="Ya obtuve el permiso previo", documento_pendiente=True,
                            vigente_hasta=None)))
        self.assertEqual(dd.comprobar_autorizacion(permiso), (dd.huella(permiso), ""))

    def test_escritura_lectura_conserva_original_y_parametros(self):
        original = self.datos.copy(deep=True)
        with patch.object(dd, "comprobar_autorizacion", return_value=("permiso_sintetico", "")), patch.object(dd, "consultar_yahoo", return_value=(self.datos, self.meta)) as consulta:
            r = self.ejecutar()[0]
        pd.testing.assert_frame_equal(original, self.datos)
        pd.testing.assert_frame_equal(original, dd.leer_original(r), check_freq=False)
        self.assertEqual(r["numero_cierres"], 2)
        self.assertEqual(r["filas_sin_cierre"], 1)
        self.assertEqual(r["fechas_duplicadas"], 1)
        self.assertEqual(json.loads(r["acciones_corporativas"]), {"Dividends": 1, "Stock Splits": 1})
        p = consulta.call_args.args[1]
        self.assertEqual(p["end"], "2026-08-02")
        for k in ("auto_adjust", "back_adjust", "repair"):
            self.assertFalse(p[k])
        self.assertTrue(p["actions"])
        self.assertTrue(p["keepna"])
        leida = dd.vd.leer_csv(self.registro)[0]
        self.assertEqual(dd.huella(dd.resolver(leida["ruta_archivo"])), leida["sha256"])
        self.assertEqual(leida["id_instrumento"], "DE-YF-DE")
        audit = dd.verificar_registro(self.registro, self.destino)
        self.assertEqual(audit["problemas"], [])
        self.assertEqual(audit["adquisiciones_verificadas"], 1)
        inst = dd.instrumentos(tipo="empresas", candidatos=["DE"])[0]
        with patch.object(dd, "instrumentos", return_value=[dict(inst, nombres_esperados="Otro emisor")]):
            revision = dd.verificar_registro(self.registro, self.destino)
        self.assertEqual(revision["problemas"], [])
        self.assertEqual(revision["revisiones_identidad"][0]["mapa_actual"], "pendiente_o_discrepante")

    def test_reutiliza_sin_descargar_y_refrescar_conserva_ambos(self):
        with patch.object(dd, "comprobar_autorizacion", return_value=("prueba", "")), patch.object(dd, "consultar_yahoo", return_value=(self.datos, self.meta)) as consulta:
            a = self.ejecutar()[0]
            b = self.ejecutar()[0]
            self.assertEqual(consulta.call_count, 1)
            self.assertEqual(b["resultado_adquisicion"], "reutilizada")
            self.assertEqual(a["fecha_descarga_utc"], b["fecha_descarga_utc"])
            self.assertEqual(a["ruta_archivo"], b["ruta_archivo"])
            nuevos = self.datos.copy()
            nuevos.iloc[0, 0] = 999
            consulta.return_value = nuevos, self.meta
            c = self.ejecutar(refrescar=True)[0]
            d = self.ejecutar(inicio="2019-01-01")[0]
        self.assertNotEqual(a["ruta_archivo"], c["ruta_archivo"])
        self.assertNotEqual(c["clave_solicitud"], d["clave_solicitud"])
        pd.testing.assert_frame_equal(dd.leer_original(a), self.datos, check_freq=False)
        self.assertEqual(len(list(self.destino.rglob("*.csv"))), 3)
        self.assertEqual(len(dd.vd.leer_csv(self.registro)), 4)

    def test_falla_individual_no_detiene_lote(self):
        with patch.object(dd, "comprobar_autorizacion", return_value=("prueba", "")), patch.object(dd, "consultar_yahoo", side_effect=[RuntimeError("DNS connect"), (self.datos, self.meta)]):
            filas = dd.descargar(tipo="empresas", candidatos=["DE", "SLB"], registro=self.registro, destino=self.destino)
        self.assertEqual([r["resultado_adquisicion"] for r in filas], ["error_adquisicion", "descargada"])
        self.assertEqual(filas[0]["tipo_error"], "conexion")

    def test_integridad_y_correspondencia_no_se_reemplazan_silenciosamente(self):
        with patch.object(dd, "comprobar_autorizacion", return_value=("prueba", "")), patch.object(dd, "consultar_yahoo", return_value=(self.datos, self.meta)) as consulta:
            r = self.ejecutar()[0]
            with self.assertRaisesRegex(ValueError, "Correspondencia"):
                dd.leer_original(dict(r, id_instrumento="OTRO"))
            dd.resolver(r["ruta_archivo"]).write_text("dañado")
            f = self.ejecutar()[0]
            self.assertEqual(f["resultado_adquisicion"], "error_adquisicion")
            self.assertIn("Huella", f["errores"])
            self.assertEqual(consulta.call_count, 1)

    def test_tipos_indices_etf_y_tramo_no_recortan_original(self):
        inst = dd.instrumentos(tipo="benchmarks", referencias=["SPY"])[0]
        meta = dict(symbol="SPY", longName="SPDR S&P 500 ETF", currency="USD", exchangeName="PCX", instrumentType="ETF")
        self.assertEqual(dd.resumir(self.datos, inst, meta)["estado_identidad"], "verificada_preliminarmente")
        meta["instrumentType"] = "INDEX"
        self.assertEqual(dd.resumir(self.datos, inst, meta)["estado_identidad"], "pendiente_o_discrepante")
        inst = dd.instrumentos(tipo="empresas", candidatos=["IRDM"])[0]
        inst["inicio_identidad"] = "2020-03-01"
        r = dd.resumir(self.datos, inst, self.meta)
        self.assertEqual(r["numero_cierres"], 2)
        self.assertEqual(r["cierres_identidad"], 1)
        self.assertEqual(len(self.datos), 3)
        inst = dd.instrumentos(tipo="benchmarks", referencias=["HSI"])[0]
        meta = dict(symbol="^HSI", longName="HANG SENG INDEX", currency="HKD", exchangeName="HKG", instrumentType="INDEX")
        self.assertEqual(dd.resumir(self.datos, inst, meta)["estado_identidad"], "verificada_preliminarmente")


if __name__ == "__main__":
    unittest.main()
