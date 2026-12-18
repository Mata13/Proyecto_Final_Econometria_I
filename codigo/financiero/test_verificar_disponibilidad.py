"""Pruebas sin red de errores que podrían alterar las conclusiones del diagnóstico."""

import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch

import pandas as pd

import verificar_disponibilidad as vd


class DiagnosticoTest(unittest.TestCase):
    def instrumento(self, **cambios):
        base = vd.leer_csv(vd.MAPA)[0].copy()
        base.update(cambios)
        return base

    def test_fin_de_semana_es_evidencia_cercana(self):
        fechas = [date(2001, 3, 30), date(2001, 4, 2)]
        r = vd.cobertura_eventos("E=2001-03-31", fechas, self.instrumento(),
                                date(1997, 1, 1), date(2026, 8, 1))[0]
        self.assertEqual((r["antes"], r["durante"], r["despues"]), (1, 0, 1))
        self.assertEqual(r["estado"], "observaciones_cercanas")

    def test_precision_mensual_y_eventos_separados(self):
        eventos = vd.extraer_eventos("inicial:E/03=2012-01,2012-03")
        self.assertEqual(len(eventos), 2)
        self.assertEqual(eventos[0][3], date(2012, 1, 31))
        self.assertEqual(eventos[1][2], date(2012, 3, 1))

    def test_accion_posterior_no_prueba_evento_antiguo(self):
        inst = self.instrumento(inicio_identidad="2021-11-19")
        r = vd.cobertura_eventos("E=1994-01-20", [date(2005, 7, 27)], inst,
                                date(1997, 1, 1), date(2026, 8, 1))[0]
        self.assertEqual(r["estado"], "no_elegible_identidad")
        inst["estado_identidad_base"] = "continuidad_pendiente"
        self.assertEqual(vd.cobertura_eventos("E=2000-09-17", [], inst,
                         date(1997, 1, 1), date(2026, 8, 1))[0]["estado"],
                         "fuera_tramo_consultado_continuidad_pendiente")

    def test_tipo_error_no_infiere_inexistencia(self):
        for mensaje, esperado in [("HTTP 429 Too Many Requests", "restriccion_proveedor"),
                                  ("Failed to resolve host", "conexion")]:
            self.assertEqual(vd.clasificar_error(RuntimeError(mensaje)), esperado)

    def test_nombre_coincidente_con_moneda_equivocada_no_verifica(self):
        inst = self.instrumento()
        meta = dict(longName="Public Service Enterprise Group", currency="CAD",
                    exchangeName="NYQ", symbol="PEG", instrumentType="EQUITY")
        self.assertEqual(vd.verificar_identidad(inst, meta), "pendiente_o_discrepante")

    def test_filas_de_acciones_sin_precio_no_cuentan_como_sesiones(self):
        d = pd.DataFrame({"Close": [1.0, None], "Dividends": [0, 0.2]},
                         index=pd.to_datetime(["2020-01-02", "2020-01-03"]).tz_localize("America/New_York"))
        r = vd.resumir_serie(d, {})
        self.assertEqual(r["numero_observaciones"], 1)
        self.assertEqual(r["filas_sin_cierre"], 1)
        self.assertNotIn("precios", r)

    def test_error_no_detiene_otros_y_subconjunto_conserva_registros(self):
        with tempfile.TemporaryDirectory() as tmp:
            salida = Path(tmp) / "inventario.csv"
            error = dict(estado="error_consulta", tipo_error="conexion", error="DNS",
                         parametros={}, version="prueba", fecha_consulta="2026-12-16T00:00:00+00:00")
            with patch.object(vd, "consultar_yahoo", return_value=error) as consulta, patch.object(vd.time, "sleep"):
                filas = vd.diagnosticar(["CMP98", "CTP00", "DE"], salida=salida)
                self.assertEqual(consulta.call_count, 2)  # CTP se consulta una vez.
                self.assertTrue(any(f["id_candidato"] == "DE" for f in filas))
                vd.diagnosticar(["HAL"], salida=salida)
            ids = {f["id_candidato"] for f in vd.leer_csv(salida)}
            self.assertEqual(ids, {"CMP98", "CTP00", "DE", "HAL"})

    def test_cache_evitar_red_y_fin_inclusivo(self):
        import yfinance as yf
        datos = pd.DataFrame({"Close": [1], "Adj Close": [1]},
                             index=pd.to_datetime(["2026-07-31"]).tz_localize("UTC"))
        with tempfile.TemporaryDirectory() as tmp, patch.object(yf, "Ticker") as ticker, patch.object(yf, "set_tz_cache_location"):
            ticker.return_value.history.return_value = datos
            ticker.return_value.get_history_metadata.return_value = {}
            primero = vd.consultar_yahoo("DE", date(1997, 1, 1), date(2026, 8, 1), tmp)
            segundo = vd.consultar_yahoo("DE", date(1997, 1, 1), date(2026, 8, 1), tmp)
            self.assertEqual(primero, segundo)
            self.assertEqual(ticker.call_count, 1)
            self.assertEqual(ticker.return_value.history.call_args.kwargs["end"], "2026-08-02")
            self.assertFalse(ticker.return_value.history.call_args.kwargs["auto_adjust"])
            self.assertTrue(ticker.return_value.history.call_args.kwargs["actions"])

    def test_solo_cache_ausente_conserva_evidencia_y_fecha(self):
        with tempfile.TemporaryDirectory() as tmp:
            salida = Path(tmp) / "inventario.csv"
            with patch.object(vd, "consultar_yahoo", return_value=self.respuesta()), patch.object(vd.time, "sleep"):
                previa = vd.diagnosticar(["DE"], salida=salida, cache=tmp)[0]
            with patch.object(vd, "consultar_yahoo", side_effect=AssertionError("No debe haber red")):
                actual = vd.diagnosticar(["DE"], salida=salida, cache=tmp, solo_cache=True)[0]
            for campo in vd.CAMPOS:
                if campo not in {"accion_ejecucion", "fecha_revision"}:
                    self.assertEqual(str(previa[campo]), actual[campo])
            self.assertEqual(actual["accion_ejecucion"], "sin_cache")

    @staticmethod
    def respuesta(estado="recuperada"):
        return dict(estado=estado, fechas=["2020-01-02"], numero_observaciones=1,
                    numero_filas_respuesta=1, filas_sin_cierre=0, fechas_duplicadas=0,
                    variables=["Close"], no_nulos={"Close": 1}, acciones={}, metadatos={},
                    parametros=dict(vd.PARAMETROS, start="1997-01-01", end="2026-08-02"),
                    version="prueba", fecha_consulta="2026-12-16T00:00:00+00:00")

    def test_alternativa_omitida_conserva_resultado_y_error_nuevo_se_registra(self):
        with tempfile.TemporaryDirectory() as tmp:
            salida = Path(tmp) / "inventario.csv"
            with patch.object(vd, "consultar_yahoo", return_value=self.respuesta()), patch.object(vd.time, "sleep"):
                previas = vd.diagnosticar(["FTS"], alternativas=True, salida=salida, cache=tmp)
                actuales = vd.diagnosticar(["FTS"], salida=salida, cache=tmp)
            p = next(f for f in previas if f["ticker_proveedor"] == "FTS")
            a = next(f for f in actuales if f["ticker_proveedor"] == "FTS")
            self.assertEqual(a["numero_observaciones"], str(p["numero_observaciones"]))
            self.assertEqual(a["fecha_consulta"], p["fecha_consulta"])
            self.assertEqual(a["accion_ejecucion"], "omitida")
            with patch.object(vd, "consultar_yahoo", return_value=self.respuesta("error_consulta")), patch.object(vd.time, "sleep"):
                filas = vd.diagnosticar(["FTS"], salida=salida, cache=tmp, refrescar=True)
            self.assertEqual(filas[0]["accion_ejecucion"], "error_consulta_nueva")
            self.assertEqual(filas[0]["estado_consulta"], "error_consulta")

    def test_parametros_distintos_exigen_inventario_independiente(self):
        with tempfile.TemporaryDirectory() as tmp:
            salida = Path(tmp) / "inventario.csv"
            vd.diagnosticar(["DE"], salida=salida, cache=tmp, solo_cache=True)
            original = salida.read_bytes()
            with self.assertRaisesRegex(ValueError, "independiente"):
                vd.diagnosticar(["DE"], inicio="2010-01-01", salida=salida, cache=tmp, solo_cache=True)
            self.assertEqual(salida.read_bytes(), original)
            vd.diagnosticar(["DE"], inicio="2010-01-01", salida=Path(tmp) / "otro.csv", cache=tmp, solo_cache=True)

    def test_cache_reutilizada_se_distingue_de_consulta_nueva(self):
        import json
        with tempfile.TemporaryDirectory() as tmp:
            respuesta = dict(self.respuesta(), ticker_cache="DE")
            Path(tmp, "resultado.json").write_text(json.dumps(respuesta))
            with patch.object(vd, "consultar_yahoo", side_effect=AssertionError("Sin red")):
                filas = vd.diagnosticar(["DE"], salida=Path(tmp) / "i.csv", cache=tmp, solo_cache=True)
            self.assertEqual(filas[0]["accion_ejecucion"], "reutilizada")


if __name__ == "__main__":
    unittest.main()
