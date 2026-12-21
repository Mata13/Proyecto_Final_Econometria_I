"""Reglas financieras sintéticas y regresiones de calendario; nunca usa red."""

import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
import pandas as pd

from codigo.financiero import calendarios as c, validar_datos as v
from codigo.financiero import procesar_finanzas as p
from codigo.financiero.diagnostico_financiero import autocorrelaciones


def precios(idx, valores=None):
    valores = [100.] * len(idx) if valores is None else [float(x) for x in valores]
    return pd.DataFrame({k: valores if k in ["Open", "High", "Low", "Close", "Adj Close"] else
                         [1. if k == "Volume" else 0.] * len(idx)
                         for k in ["Open", "High", "Low", "Close", "Adj Close", "Volume", "Dividends", "Stock Splits"]}, index=idx)


class ReglasIntervalos(unittest.TestCase):
    def setUp(self):
        self.cal = c.calendario("NYSE", "2024-05-06", "2024-05-10")
        self.x = precios(self.cal.index, [100, 101, 102, 103, 104])

    def construir(self, x, spy=None):
        return p.construir_intervalos("X", x, self.x if spy is None else spy, self.cal, self.cal)[0]

    def test_no_puentear_precio_invalido_o_ausente(self):
        for valor in [0, -1, np.nan, np.inf, -np.inf]:
            for col in ["Close", "Adj Close"]:
                with self.subTest(valor=valor, col=col):
                    x = self.x.copy()
                    x.loc[x.index[2], col] = valor
                    out = self.construir(x)
                    self.assertEqual(out.fecha_sesion.tolist(), ["2024-05-07", "2024-05-10"])
        out = self.construir(self.x.drop(self.x.index[2]))
        self.assertEqual(out.fecha_sesion.tolist(), ["2024-05-07", "2024-05-10"])

    def test_no_puentear_spy_ausente(self):
        out = self.construir(self.x, self.x.drop(self.x.index[2]))
        self.assertEqual(out.fecha_sesion.tolist(), ["2024-05-07", "2024-05-10"])

    def test_formula_extremos_sin_filtrar_magnitud(self):
        x = self.x.copy()
        x["Adj Close"] = [100., 1000., 10., 100., 200.]
        x.loc[x.index[1], "Stock Splits"] = 1/15
        out = self.construir(x)
        self.assertEqual(len(out), 4)
        np.testing.assert_allclose(out.r_empresa_pct, 100*np.log(np.array([10., .01, 10., 2.])))
        self.assertNotIn("2024-05-06", out.fecha_sesion.tolist())

    def test_no_cruzar_recorte_aunque_exista_original_previo(self):
        x = pd.concat([precios(pd.to_datetime(["2024-05-03"])), self.x])
        out = self.construir(x)
        self.assertEqual(out.fecha_sesion_anterior.iloc[0], "2024-05-06")

    def test_distinguir_festivo_ausencia_e_invalido(self):
        sesiones = c.calendario("NYSE", "2024-05-24", "2024-05-31")
        x = precios(sesiones.index).drop(pd.Timestamp("2024-05-29"))
        x.loc["2024-05-30", "Adj Close"] = 0
        d = v.clasificar_fechas(x, sesiones, "2024-05-24", "2024-05-31")
        self.assertEqual(d.loc["2024-05-25", "estado"], "fin_de_semana")
        self.assertEqual(d.loc["2024-05-27", "estado"], "festivo_o_cierre_extraordinario")
        self.assertEqual(d.loc["2024-05-29", "estado"], "sesion_sin_fila")
        self.assertEqual(d.loc["2024-05-30", "estado"], "sesion_precio_invalido")

    def test_incompatibilidad_de_horas_y_sesiones(self):
        otro = self.cal.copy()
        otro.loc[otro.index[-1], "cierre_utc"] += pd.Timedelta(hours=1)
        out, motivos = p.construir_intervalos("X", self.x, self.x, self.cal, otro)
        self.assertEqual(len(out), 3)
        self.assertIn("incompatible", motivos.motivo.iloc[-1])
        with self.assertRaises(ValueError):
            c.comprobar_compatibilidad(self.cal, self.cal.iloc[1:])

    def test_contrato_exacto_unico_utc(self):
        x = self.construir(self.x)[p.CONTRATO]
        p.verificar_contrato(x)
        with self.assertRaises(ValueError):
            p.verificar_contrato(pd.concat([x, x.iloc[:1]]))
        with self.assertRaises(ValueError):
            p.verificar_contrato(x.assign(precio=1))
        x.cierre_utc = x.cierre_utc.str.replace("Z", "", regex=False)
        with self.assertRaises(ValueError):
            p.verificar_contrato(x)


class CalendariosHistoricos(unittest.TestCase):
    def test_dst_antes_y_despues_de_reforma_2007(self):
        for antes, despues in [("2006-03-31", "2006-04-03"), ("2024-03-08", "2024-03-11")]:
            x = c.calendario("NYSE", antes, despues)
            self.assertEqual(c.iso_utc(x.cierre_utc.iloc[0])[-9:], "21:00:00Z")
            self.assertEqual(c.iso_utc(x.cierre_utc.iloc[-1])[-9:], "20:00:00Z")
            self.assertEqual((x.cierre_utc.iloc[-1]-x.cierre_utc.iloc[0]).total_seconds()/3600, 71)
        x = c.calendario("NYSE", "2024-11-01", "2024-11-04")
        self.assertEqual((x.cierre_utc.iloc[-1]-x.cierre_utc.iloc[0]).total_seconds()/3600, 73)

    def test_abreviadas_y_festivos(self):
        x = c.calendario("NYSE", "2024-07-03", "2024-07-05")
        self.assertEqual(c.iso_utc(x.cierre_utc.iloc[0]), "2024-07-03T17:00:00Z")
        self.assertTrue(x.sesion_abreviada.iloc[0])
        self.assertNotIn(pd.Timestamp("2024-07-04"), x.index)
        a = precios(x.index)
        out, _ = p.construir_intervalos("X", a, a, x, x)
        self.assertEqual(out.duracion_horas.iloc[0], 51)
        x = c.calendario("Nasdaq", "2024-11-27", "2024-11-29")
        self.assertEqual(c.iso_utc(x.cierre_utc.iloc[-1]), "2024-11-29T18:00:00Z")

    def test_cierres_extraordinarios(self):
        x = c.calendario("NYSE", "2001-09-10", "2001-09-17")
        self.assertEqual(x.index.strftime("%Y-%m-%d").tolist(), ["2001-09-10", "2001-09-17"])
        x = c.calendario("NYSE", "2012-10-26", "2012-10-31")
        self.assertEqual(len(x), 2)
        for fecha in ["2004-06-11", "2007-01-02", "2018-12-05", "2025-01-09"]:
            x = c.calendario("NYSE", str(pd.Timestamp(fecha)-pd.Timedelta(days=7))[:10],
                              str(pd.Timestamp(fecha)+pd.Timedelta(days=7))[:10])
            self.assertNotIn(pd.Timestamp(fecha), x.index)

    def test_mercado_desconocido_y_alias(self):
        with self.assertRaises(ValueError):
            c.calendario("XTSE", "2024-01-01", "2024-01-10")
        a = c.calendario("NYSE", "1998-01-01", "2026-07-31")
        for mercado in c.MERCADOS:
            otro = c.calendario(mercado, "1998-01-01", "2026-07-31")
            # Las reglas se comparten salvo la interrupción histórica específica.
            mascara = a.index != pd.Timestamp("2005-06-01")
            c.comprobar_compatibilidad(a.loc[mascara], otro.loc[mascara])
        self.assertEqual(len(a), 7188)

    def test_1999_y_interrupcion_2005_no_se_inventa_cierre_spy(self):
        x = c.calendario("NYSE", "1999-12-30", "1999-12-31")
        self.assertEqual(c.iso_utc(x.cierre_utc.iloc[-1]), "1999-12-31T18:00:00Z")
        ny = c.calendario("NYSE", "2005-05-31", "2005-06-03")
        na = c.calendario("Nasdaq", "2005-05-31", "2005-06-03")
        sp = c.calendario("NYSE Arca", "2005-05-31", "2005-06-03")
        self.assertEqual(c.iso_utc(ny.loc["2005-06-01", "cierre_utc"]), "2005-06-01T19:56:00Z")
        self.assertEqual(c.iso_utc(na.loc["2005-06-01", "cierre_utc"]), "2005-06-01T20:00:00Z")
        self.assertTrue(pd.isna(sp.loc["2005-06-01", "cierre_utc"]))
        for ca in [ny, na]:
            out, _ = p.construir_intervalos("X", precios(ca.index), precios(sp.index), ca, sp)
            self.assertEqual(out.fecha_sesion.tolist(), ["2005-06-03"])


class ValidacionesYDiagnostico(unittest.TestCase):
    def test_sellos_zona_duplicados_y_texto(self):
        idx = pd.date_range("2024-05-06", periods=3, tz="America/New_York")
        x = precios(idx)
        self.assertIsNone(v.fechas_locales(x).index.tz)
        for invalido in [precios(idx.tz_localize(None)), precios(idx+pd.Timedelta(hours=1)),
                         pd.concat([x, x.iloc[:1]]), x.iloc[::-1]]:
            with self.assertRaises(ValueError):
                v.fechas_locales(invalido)
        x = x.astype(object)
        x.loc[idx[0], "Adj Close"] = "error"
        with self.assertRaises(ValueError):
            v.fechas_locales(x)

    def test_factores_dividendo_y_split_sin_reajuste(self):
        cal = c.calendario("NYSE", "2024-05-06", "2024-05-08")
        x = precios(cal.index)
        x["Adj Close"] = [99., 100., 100.]
        x.loc[x.index[1], "Dividends"] = 1.
        x.loc[x.index[2], "Stock Splits"] = 1/15
        antes = x.copy(deep=True)
        ac = v.revisar_acciones(x, cal)
        self.assertEqual(len(ac), 2)
        self.assertFalse(ac.alerta_factor.any())
        pd.testing.assert_frame_equal(x, antes)
        x.loc[x.index[2], "Adj Close"] = 90.
        self.assertTrue(v.revisar_acciones(x, cal).alerta_factor.iloc[-1])

    def test_acf_no_comprime_huecos(self):
        y = pd.Series([1., 2., 4., 8.], index=[0, 1, 3, 4])
        ac = autocorrelaciones(y, 2)
        self.assertEqual(ac.n_pares.tolist(), [2, 1, 2, 1])


class IntegracionLocales(unittest.TestCase):
    @unittest.skipUnless((p.LOCAL / "base_financiera_b3.csv").exists(), "Requiere procesamiento local previo")
    def test_trazabilidad_y_formula_independiente_desde_originales(self):
        with patch.object(v.d, "consultar_yahoo", side_effect=AssertionError("Red no autorizada")):
            originales, registros = v.cargar_originales()
        self.assertEqual(len(registros), 28)
        b = pd.read_csv(p.LOCAL / "base_financiera_b3.csv")
        contrato = pd.read_csv(p.PUBLICO / "intervalos_elegibles_b3.csv")
        p.verificar_contrato(contrato)
        self.assertEqual(len(b), 47220)
        pd.testing.assert_frame_equal(b[p.CONTRATO], contrato)
        spy = v.fechas_locales(originales["SPY"])
        for cid, q in b.groupby("id_candidato"):
            x = v.fechas_locales(originales[cid])
            actual = pd.to_datetime(q.fecha_sesion)
            anterior = pd.to_datetime(q.fecha_sesion_anterior)
            for serie, columna in [(x, "r_empresa_pct"), (spy, "r_spy_pct")]:
                esperado = 100*np.log(serie.loc[actual, "Adj Close"].to_numpy()/serie.loc[anterior, "Adj Close"].to_numpy())
                np.testing.assert_allclose(q[columna], esperado, rtol=1e-10, atol=2e-12)
            self.assertGreaterEqual(q.fecha_sesion_anterior.min(), p.TRAMOS[cid])
            sesiones = c.calendario(q.mercado_empresa.iloc[0], p.TRAMOS[cid], "2026-07-31")
            posiciones = sesiones.index.get_indexer(actual)
            np.testing.assert_array_equal(sesiones.index.get_indexer(anterior), posiciones-1)
            for campo in ["sha256", "id_adquisicion"]:
                self.assertTrue(q[f"{campo}_empresa"].eq(registros[cid][campo]).all())
            if cid == "GSAT":
                r = q.loc[q.fecha_sesion.eq("2025-02-11"), "r_empresa_pct"].iloc[0]
                self.assertLess(abs(r), 10)  # regresión específica del split auditado, no filtro


if __name__ == "__main__":
    unittest.main()
