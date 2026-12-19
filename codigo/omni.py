"""Lectura de los datos horarios de OMNIWeb (NASA) que usa el proyecto.

Dos formatos, ambos descargados de OMNIWeb:
- serie continua: datos/omni_tormentas_continuo/*.lst (9 columnas, ver
  datos/omni_tormentas_continuo/datos_continuo.txt);
- una tormenta por archivo: datos/omni_tormentas/*.lst (12 columnas, agrega
  BX, BY y BZ en GSE; ver datos/omni_tormentas/formato_omni.txt);
- un evento documentado por archivo: datos/omni_eventos/*.lst (28 columnas,
  25 variables; ver datos/omni_eventos/formato_omni.txt).

Los valores de relleno (dato faltante) y los periodos de cada versión del Dst
vienen de la documentación oficial de OMNI 2:
https://omniweb.gsfc.nasa.gov/omniweb/html/ow_data.html
"""

from pathlib import Path

import numpy as np
import pandas as pd

COLUMNAS = [
    "anio", "dia_del_anio", "hora",
    "B", "temperatura", "densidad", "velocidad", "Dst", "AE",
]

# Código de relleno de cada columna según ow_data.html (formato F o I de OMNI 2).
RELLENOS = {
    "B": 999.9,                # F6.1, nT
    "temperatura": 9999999.0,  # F9.0, K
    "densidad": 999.9,         # F6.1, N/cm^3
    "velocidad": 9999.0,       # F6.0, km/s
    "Dst": 99999,              # I6, nT
    "AE": 9999,                # I5, nT
}

# Archivos por tormenta: las mismas columnas más las componentes del campo.
COLUMNAS_TORMENTA = [
    "anio", "dia_del_anio", "hora",
    "B", "BX", "BY", "BZ", "temperatura", "densidad", "velocidad", "Dst", "AE",
]
RELLENOS_TORMENTA = {**RELLENOS, "BX": 999.9, "BY": 999.9, "BZ": 999.9}  # F6.1, nT

# Archivos por evento documentado: 25 variables (orden de formato_omni.txt).
COLUMNAS_EVENTO = [
    "anio", "dia_del_anio", "hora",
    "B", "BX", "BY_GSE", "BZ_GSE", "BY_GSM", "BZ_GSM",
    "temperatura", "densidad", "velocidad", "alfa_protones", "presion", "Ey", "beta",
    "Kp10", "Dst", "ap", "F107", "AE", "AL", "AU", "PCN",
    "protones_1MeV", "protones_10MeV", "protones_60MeV", "bandera_flujo",
]
# OMNI marca un faltante llenando de nueves el ancho del campo (formato F o I).
RELLENOS_EVENTO = {
    "B": 999.9, "BX": 999.9, "BY_GSE": 999.9, "BZ_GSE": 999.9,  # F6.1, nT
    "BY_GSM": 999.9, "BZ_GSM": 999.9,                            # F6.1, nT
    "temperatura": 9999999.0,  # F9.0, K
    "densidad": 999.9,         # F6.1, N/cm^3
    "velocidad": 9999.0,       # F6.0, km/s
    "alfa_protones": 9.999,    # F6.3
    "presion": 99.99,          # F6.2, nPa
    "Ey": 999.99,              # F7.2, mV/m
    "beta": 999.99,            # F7.2
    "Kp10": 99,                # I3, Kp x 10
    "Dst": 99999,              # I6, nT
    "ap": 999,                 # I4, nT
    "F107": 999.9,             # F6.1, sfu
    "AE": 9999,                # I5, nT
    "AL": 99999, "AU": 99999,  # I6, nT
    "PCN": 999.9,              # F6.1
    "protones_1MeV": 999999.99,                         # F10.2, 1/(cm^2 s sr)
    "protones_10MeV": 99999.99, "protones_60MeV": 99999.99,  # F9.2, 1/(cm^2 s sr)
}

# Versiones del Dst en OMNI según ow_data.html (consultado el 17 dic 2026).
FIN_DST_FINAL = pd.Timestamp("2020-12-31 23:00")
FIN_DST_PROVISIONAL = pd.Timestamp("2026-09-30 23:00")

# Versiones del AE (y AL, AU) en OMNI según ow_data.html, sección 2 (consultado el 18 dic 2026):
# provisional de 1990-01-01 a 2020-12-31 y "quick look" desde 2021-01-01. Antes de 1990 la
# página no da versión (y de jul-1988 a dic-1989 no hay AE, salvo marzo de 1989).
INICIO_AE_PROVISIONAL = pd.Timestamp("1990-01-01 00:00")
FIN_AE_PROVISIONAL = pd.Timestamp("2020-12-31 23:00")


def _poner_tiempo_ut(datos: pd.DataFrame) -> pd.DataFrame:
    """Construye el índice de tiempo UT a partir de año, día del año y hora."""
    datos.index = (
        pd.to_datetime(datos["anio"].astype(str), format="%Y")
        + pd.to_timedelta(datos["dia_del_anio"] - 1, unit="D")
        + pd.to_timedelta(datos["hora"], unit="h")
    )
    datos.index.name = "tiempo_ut"
    return datos


def leer_omni(carpeta: Path) -> pd.DataFrame:
    """Lee todos los .lst de la serie continua y les pone un índice de tiempo UT."""
    archivos = sorted(carpeta.glob("*.lst"))
    partes = [pd.read_csv(a, sep=r"\s+", header=None, names=COLUMNAS) for a in archivos]
    return _poner_tiempo_ut(pd.concat(partes, ignore_index=True))


def leer_tormenta(archivo: Path) -> pd.DataFrame:
    """Lee un archivo de una sola tormenta (formato de 12 columnas)."""
    datos = pd.read_csv(archivo, sep=r"\s+", header=None, names=COLUMNAS_TORMENTA)
    return _poner_tiempo_ut(datos)


def leer_evento(archivo: Path) -> pd.DataFrame:
    """Lee un archivo de un evento documentado (formato de 28 columnas)."""
    datos = pd.read_csv(archivo, sep=r"\s+", header=None, names=COLUMNAS_EVENTO)
    return _poner_tiempo_ut(datos)


def marcar_rellenos(datos: pd.DataFrame, rellenos: dict = RELLENOS) -> pd.DataFrame:
    """Devuelve una copia donde cada código de relleno se vuelve NaN."""
    limpio = datos.copy()
    for columna, codigo in rellenos.items():
        limpio.loc[limpio[columna] == codigo, columna] = np.nan
    return limpio


def version_dst(tiempo: pd.DatetimeIndex) -> pd.Series:
    """Etiqueta cada hora con la versión del Dst que publica OMNI."""
    version = np.where(
        tiempo <= FIN_DST_FINAL, "final",
        np.where(tiempo <= FIN_DST_PROVISIONAL, "provisional", "quick look"),
    )
    return pd.Series(version, index=tiempo, name="version_dst")


def version_ae(tiempo: pd.DatetimeIndex) -> pd.Series:
    """Etiqueta cada hora con la versión del AE que publica OMNI ("sin versión" antes de 1990)."""
    version = np.where(
        tiempo < INICIO_AE_PROVISIONAL, "sin versión",
        np.where(tiempo <= FIN_AE_PROVISIONAL, "provisional", "quick look"),
    )
    return pd.Series(version, index=tiempo, name="version_ae")
