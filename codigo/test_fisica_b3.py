"""Pruebas con casos sintéticos de codigo/fisica_b3.py (etapa física B3).

Ejecutar desde la raíz del repositorio:

    python -m unittest discover -s codigo -p "test_fisica_b3.py" -v

Ningún caso usa los datos reales: todas las series son sintéticas y pequeñas.
La única aleatoriedad (contraste entre las dos implementaciones) usa la semilla
declarada SEMILLA_PRUEBAS = 20261220.
"""

import tempfile
import unittest
from pathlib import Path

import numpy as np
import pandas as pd

from fisica_b3 import (
    agregar_dst_ae,
    agregar_dst_ae_referencia,
    bisagra,
    cargar_serie_horaria,
    diagnosticar_secuencia,
    identificar_bloques,
    regimen,
    validar_intervalos,
)
from omni import version_ae, version_dst

SEMILLA_PRUEBAS = 20261220


def serie_sintetica(inicio: str, horas: int, dst: float = -10.0, ae: float = 100.0) -> pd.DataFrame:
    """Serie horaria constante con versiones reales de omni.py."""
    tiempo = pd.date_range(inicio, periods=horas, freq="h")
    serie = pd.DataFrame(
        {
            "dst_nt": np.full(horas, dst),
            "ae_nt": np.full(horas, ae),
            "version_dst": version_dst(tiempo).to_numpy(),
            "version_ae": version_ae(tiempo).to_numpy(),
        },
        index=tiempo.tz_localize("UTC"),
    )
    serie.index.name = "inicio_hora_utc"
    return serie


def intervalo(anterior: str, cierre: str, fecha: str = "2000-01-04", empresa: str = "AAA") -> pd.DataFrame:
    return pd.DataFrame(
        {"id_candidato": [empresa], "fecha_sesion": [fecha],
         "cierre_anterior_utc": [anterior], "cierre_utc": [cierre]}
    )


class FronterasTemporales(unittest.TestCase):
    def setUp(self):
        self.serie = serie_sintetica("2000-01-01 00:00", 24 * 14)

    def test_hora_que_termina_en_el_cierre_entra_y_la_siguiente_no(self):
        serie = self.serie.copy()
        serie.loc[pd.Timestamp("2000-01-04 20:00", tz="UTC"), "dst_nt"] = -150  # termina 21:00
        serie.loc[pd.Timestamp("2000-01-04 21:00", tz="UTC"), "dst_nt"] = -400  # empieza en el cierre
        serie.loc[pd.Timestamp("2000-01-03 20:00", tz="UTC"), "ae_nt"] = 1900   # antes del cierre previo
        r = agregar_dst_ae(intervalo("2000-01-03T21:00:00Z", "2000-01-04T21:00:00Z"), serie).iloc[0]
        self.assertEqual(r["horas_completas_esperadas"], 24)
        self.assertEqual(r["dst_min_nt"], -150)
        self.assertEqual(r["x_dst_nt"], 150)
        self.assertEqual(r["dst_min_inicio_hora_utc"], pd.Timestamp("2000-01-04 20:00", tz="UTC"))
        self.assertEqual(r["ae_max_nt"], 100)
        self.assertEqual(r["problema_cobertura"], "ninguno")

    def test_primera_hora_empieza_justo_en_el_cierre_anterior(self):
        serie = self.serie.copy()
        serie.loc[pd.Timestamp("2000-01-03 21:00", tz="UTC"), "ae_nt"] = 1234
        r = agregar_dst_ae(intervalo("2000-01-03T21:00:00Z", "2000-01-04T21:00:00Z"), serie).iloc[0]
        self.assertEqual(r["ae_max_nt"], 1234)
        self.assertEqual(r["ae_max_inicio_hora_utc"], pd.Timestamp("2000-01-03 21:00", tz="UTC"))

    def test_fin_de_semana_tiene_72_horas(self):
        # 2000-01-07 es viernes y 2000-01-10 lunes.
        r = agregar_dst_ae(intervalo("2000-01-07T21:00:00Z", "2000-01-10T21:00:00Z", "2000-01-10"),
                           self.serie).iloc[0]
        self.assertEqual(r["duracion_h"], 72)
        self.assertEqual(r["horas_completas_esperadas"], 72)
        self.assertEqual(r["horas_validas_dst"], 72)

    def test_cambio_de_horario_viernes_21_a_lunes_20(self):
        r = agregar_dst_ae(intervalo("2000-01-07T21:00:00Z", "2000-01-10T20:00:00Z", "2000-01-10"),
                           self.serie).iloc[0]
        self.assertEqual(r["horas_completas_esperadas"], 71)

    def test_sesion_abreviada(self):
        r = agregar_dst_ae(intervalo("2000-01-04T21:00:00Z", "2000-01-05T18:00:00Z", "2000-01-05"),
                           self.serie).iloc[0]
        self.assertEqual(r["horas_completas_esperadas"], 21)
        self.assertEqual(r["horas_parciales_borde"], 0)

    def test_hora_parcial_se_excluye_y_se_registra(self):
        serie = self.serie.copy()
        serie.loc[pd.Timestamp("2000-01-04 20:00", tz="UTC"), "dst_nt"] = -300  # 20:00–21:00 cruza 20:30
        serie.loc[pd.Timestamp("2000-01-03 20:00", tz="UTC"), "dst_nt"] = -250  # 20:00–21:00 cruza 20:30
        r = agregar_dst_ae(intervalo("2000-01-03T20:30:00Z", "2000-01-04T20:30:00Z"), serie).iloc[0]
        self.assertEqual(r["horas_completas_esperadas"], 23)
        self.assertEqual(r["horas_parciales_borde"], 2)
        self.assertEqual(r["dst_min_nt"], -10)
        self.assertIn("horas_parciales_en_borde", r["problema_cobertura"])

    def test_intervalo_menor_que_una_hora(self):
        r = agregar_dst_ae(intervalo("2000-01-04T20:10:00Z", "2000-01-04T20:50:00Z"), self.serie).iloc[0]
        self.assertEqual(r["horas_completas_esperadas"], 0)
        self.assertEqual(r["horas_parciales_borde"], 1)
        self.assertTrue(np.isnan(r["dst_min_nt"]))
        self.assertIn("sin_horas_completas", r["problema_cobertura"])

    def test_zona_no_utc_equivalente_se_rechaza(self):
        with self.assertRaises(ValueError):
            validar_intervalos(intervalo("2000-01-03T15:00:00-06:00", "2000-01-04T21:00:00Z"))


class FaltantesYEmpates(unittest.TestCase):
    def setUp(self):
        self.serie = serie_sintetica("2000-01-01 00:00", 24 * 10)

    def test_faltante_no_se_imputa_ni_se_vuelve_inactivo(self):
        serie = self.serie.copy()
        serie.loc[pd.Timestamp("2000-01-04 10:00", tz="UTC"), "dst_nt"] = np.nan
        r = agregar_dst_ae(intervalo("2000-01-03T21:00:00Z", "2000-01-04T21:00:00Z"), serie).iloc[0]
        self.assertTrue(np.isnan(r["dst_min_nt"]))
        self.assertTrue(np.isnan(r["x_dst_nt"]))
        self.assertEqual(r["dst_min_disponible_nt"], -10)
        self.assertEqual(r["horas_validas_dst"], 23)
        self.assertEqual(r["ae_max_nt"], 100)  # el otro índice no se afecta
        self.assertIn("dst_faltante", r["problema_cobertura"])
        z = bisagra(pd.Series([r["x_dst_nt"]]), 50)
        self.assertTrue(z.isna().all())

    def test_intervalo_fuera_de_la_serie(self):
        r = agregar_dst_ae(intervalo("2000-01-10T21:00:00Z", "2000-01-11T21:00:00Z"), self.serie).iloc[0]
        self.assertIn("horas_fuera_de_serie_omni", r["problema_cobertura"])
        self.assertTrue(np.isnan(r["ae_max_nt"]))

    def test_empate_toma_la_primera_hora(self):
        serie = self.serie.copy()
        for hora in ["2000-01-04 03:00", "2000-01-04 15:00"]:
            serie.loc[pd.Timestamp(hora, tz="UTC"), ["dst_nt", "ae_nt"]] = [-120, 1500]
        r = agregar_dst_ae(intervalo("2000-01-03T21:00:00Z", "2000-01-04T21:00:00Z"), serie).iloc[0]
        self.assertEqual(r["dst_min_inicio_hora_utc"], pd.Timestamp("2000-01-04 03:00", tz="UTC"))
        self.assertEqual(r["ae_max_inicio_hora_utc"], pd.Timestamp("2000-01-04 03:00", tz="UTC"))

    def test_codigos_de_relleno_de_omni_se_vuelven_nan(self):
        lineas = [f"2000   1 {h:2d}   5.0   100000.   5.0  400. {-20 if h != 5 else 99999:6d} "
                  f"{150 if h != 7 else 9999:5d}" for h in range(24)]
        with tempfile.TemporaryDirectory() as carpeta:
            Path(carpeta, "sintetico.lst").write_text("\n".join(lineas) + "\n")
            serie = cargar_serie_horaria(Path(carpeta))
        self.assertTrue(np.isnan(serie.loc[pd.Timestamp("2000-01-01 05:00", tz="UTC"), "dst_nt"]))
        self.assertTrue(np.isnan(serie.loc[pd.Timestamp("2000-01-01 07:00", tz="UTC"), "ae_nt"]))
        self.assertEqual(serie["dst_nt"].isna().sum(), 1)
        self.assertEqual(serie["version_dst"].iloc[0], "final")


class VersionesDeCalidad(unittest.TestCase):
    def test_intervalo_que_cruza_el_cambio_de_version(self):
        serie = serie_sintetica("2020-12-30 00:00", 24 * 7)
        serie.loc[pd.Timestamp("2021-01-01 02:00", tz="UTC"), "dst_nt"] = -80
        r = agregar_dst_ae(intervalo("2020-12-31T21:00:00Z", "2021-01-04T21:00:00Z", "2021-01-04"),
                           serie).iloc[0]
        self.assertEqual(r["versiones_dst_en_intervalo"], "final|provisional")
        self.assertEqual(r["version_dst_en_extremo"], "provisional")
        self.assertTrue(r["mezcla_versiones"])


class ContratoDeEntrada(unittest.TestCase):
    def test_marca_sin_zona_se_rechaza(self):
        with self.assertRaises(ValueError):
            validar_intervalos(intervalo("2000-01-03 21:00:00", "2000-01-04T21:00:00Z"))

    def test_orden_invertido_se_rechaza(self):
        with self.assertRaises(ValueError):
            validar_intervalos(intervalo("2000-01-04T21:00:00Z", "2000-01-03T21:00:00Z"))

    def test_columna_faltante_se_rechaza(self):
        with self.assertRaises(ValueError):
            validar_intervalos(intervalo("2000-01-03T21:00:00Z", "2000-01-04T21:00:00Z").drop(columns="fecha_sesion"))

    def test_intervalo_duplicado_se_rechaza(self):
        doble = pd.concat([intervalo("2000-01-03T21:00:00Z", "2000-01-04T21:00:00Z")] * 2)
        with self.assertRaises(ValueError):
            validar_intervalos(doble)

    def test_columnas_de_entrada_se_conservan(self):
        entrada = intervalo("2000-01-03T21:00:00Z", "2000-01-04T21:00:00Z")
        entrada["nota_extra"] = "se conserva"
        r = agregar_dst_ae(entrada, serie_sintetica("2000-01-01", 24 * 6))
        self.assertEqual(r["nota_extra"].iloc[0], "se conserva")
        for columna in ["dst_min_nt", "ae_max_nt", "x_dst_nt", "x_ae_nt"]:
            self.assertIn(columna, r.columns)

    def test_secuencia_contiguo_hueco_y_solapamiento(self):
        tabla = pd.concat([
            intervalo("2000-01-03T21:00:00Z", "2000-01-04T21:00:00Z", "2000-01-04"),
            intervalo("2000-01-04T21:00:00Z", "2000-01-05T21:00:00Z", "2000-01-05"),
            intervalo("2000-01-06T21:00:00Z", "2000-01-07T21:00:00Z", "2000-01-07"),
            intervalo("2000-01-07T20:00:00Z", "2000-01-10T21:00:00Z", "2000-01-10"),
        ], ignore_index=True)
        r = diagnosticar_secuencia(tabla)
        self.assertEqual(list(r["relacion_con_anterior"]), ["primero", "contiguo", "hueco", "solapamiento"])
        self.assertEqual(list(r["dias_cierre_utc_menos_fecha_sesion"]), [0, 0, 0, 0])


class RegresoresYRegimenes(unittest.TestCase):
    def test_bisagra(self):
        z = bisagra(pd.Series([50.0, 100.0, 150.0, np.nan]), 100)
        self.assertEqual(list(z[:3]), [0.0, 0.0, 0.5])  # igualdad exacta: inactiva
        self.assertTrue(np.isnan(z.iloc[3]))
        with self.assertRaises(ValueError):
            bisagra(pd.Series([1.0]), 0)

    def test_cuatro_regimenes(self):
        r = regimen(pd.Series([0, 1, 0, 1, np.nan]), pd.Series([0, 0, 2, 2, 1]))
        self.assertEqual(list(r[:4]), ["ninguno", "solo_dst", "solo_ae", "ambos"])
        self.assertTrue(pd.isna(r.iloc[4]))

    def test_bloques_tolerancia_y_huecos(self):
        activo = np.array([True, True, False, True, False, False, True, True])
        contiguo = np.array([True, True, True, True, True, True, False, True])
        self.assertEqual(list(identificar_bloques(activo, contiguo, 0)), [0, 0, -1, 1, -1, -1, 2, 2])
        self.assertEqual(list(identificar_bloques(activo, contiguo, 1)), [0, 0, -1, 0, -1, -1, 1, 1])
        # Con tolerancia 2 los dos inactivos ya no cortan, pero el hueco sí.
        self.assertEqual(list(identificar_bloques(activo, contiguo, 2)), [0, 0, -1, 0, -1, -1, 1, 1])


class DosImplementaciones(unittest.TestCase):
    def test_principal_y_referencia_coinciden(self):
        rng = np.random.default_rng(SEMILLA_PRUEBAS)
        horas = 24 * 30
        serie = serie_sintetica("2001-03-01", horas)
        serie["dst_nt"] = rng.integers(-300, 30, horas).astype(float)  # enteros: provoca empates
        serie["ae_nt"] = rng.integers(10, 2000, horas).astype(float)
        serie.iloc[rng.choice(horas, 15, replace=False), 0] = np.nan
        inicio = pd.Timestamp("2001-02-27", tz="UTC")
        filas = []
        for k in range(200):
            a = inicio + pd.Timedelta(minutes=int(rng.integers(0, 60 * 24 * 32)))
            b = a + pd.Timedelta(minutes=int(rng.integers(1, 60 * 80)))
            filas.append({"id_candidato": f"E{k}", "fecha_sesion": b.strftime("%Y-%m-%d"),
                          "cierre_anterior_utc": a.isoformat(), "cierre_utc": b.isoformat()})
        tabla = pd.DataFrame(filas)
        principal = agregar_dst_ae(tabla, serie)
        referencia = agregar_dst_ae_referencia(tabla, serie)
        for columna in referencia.columns:
            pd.testing.assert_series_equal(principal[columna], referencia[columna],
                                           check_names=False, check_dtype=False)


if __name__ == "__main__":
    unittest.main()
