"""Lectura de los datos horarios de OMNIWeb (NASA) que usa el proyecto.

Dos formatos, ambos descargados de OMNIWeb:
- serie continua: datos/omni_tormentas_continuo/*.lst (9 columnas, ver
  datos/omni_tormentas_continuo/datos_continuo.txt);
- una tormenta por archivo: datos/omni_tormentas/*.lst (12 columnas, agrega
  BX, BY y BZ en GSE; ver datos/omni_tormentas/formato_omni.txt).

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

# Versiones del Dst en OMNI según ow_data.html (consultado el 13 dic 2026).
FIN_DST_FINAL = pd.Timestamp("2020-12-31 23:00")
FIN_DST_PROVISIONAL = pd.Timestamp("2025-06-30 23:00")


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
