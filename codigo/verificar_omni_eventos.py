"""Verificación de los archivos OMNI por evento (datos/omni_eventos/).

Comprueba, para cada archivo:

1. que el nombre tenga la forma ID_AAAAMMDD_AAAAMMDD.lst y que los datos cubran
   exactamente esas fechas, hora por hora, sin huecos ni duplicados;
2. que las horas que también están en la serie continua
   (datos/omni_tormentas_continuo/) tengan los mismos valores de B, temperatura,
   densidad, velocidad, Dst y AE;
3. que las horas que también están en los 19 archivos de tormentas
   (datos/omni_tormentas/) tengan los mismos BX, BY, BZ (GSE) y Dst;
4. cuántas horas tienen código de relleno (dato faltante) por variable.

Guarda el conteo de rellenos en resultados/tabla_06_rellenos_omni_eventos.csv y
termina con error si alguna comprobación falla. Uso, desde la raíz del repositorio:

    python codigo/verificar_omni_eventos.py
"""

import re
from pathlib import Path

import pandas as pd

from omni import (
    RELLENOS_EVENTO,
    leer_evento,
    leer_omni,
    leer_tormenta,
)

RAIZ = Path(__file__).resolve().parents[1]
CARPETA_EVENTOS = RAIZ / "datos" / "omni_eventos"
CARPETA_CONTINUA = RAIZ / "datos" / "omni_tormentas_continuo"
CARPETA_TORMENTAS = RAIZ / "datos" / "omni_tormentas"
SALIDA = RAIZ / "resultados" / "tabla_06_rellenos_omni_eventos.csv"

NOMBRE = re.compile(r"(?P<id>.+)_(?P<inicio>\d{8})_(?P<fin>\d{8})\.lst")

# Columnas que deben coincidir con los archivos anteriores (nombre nuevo: nombre viejo).
IGUALES_CONTINUA = {"B": "B", "temperatura": "temperatura", "densidad": "densidad",
                    "velocidad": "velocidad", "Dst": "Dst", "AE": "AE"}
IGUALES_TORMENTAS = {"BX": "BX", "BY_GSE": "BY", "BZ_GSE": "BZ", "Dst": "Dst"}


def revisar_cobertura(archivo: Path, datos: pd.DataFrame) -> list:
    """Problemas de nombre, fechas, huecos o duplicados de un archivo."""
    partes = NOMBRE.fullmatch(archivo.name)
    if partes is None:
        return [f"{archivo.name}: el nombre no sigue ID_AAAAMMDD_AAAAMMDD.lst"]
    esperado = pd.date_range(partes["inicio"], pd.Timestamp(partes["fin"]) + pd.Timedelta(hours=23),
                             freq="h")
    problemas = []
    if not datos.index.equals(esperado):
        problemas.append(f"{archivo.name}: las horas no son {esperado[0]} a {esperado[-1]} seguidas")
    return problemas


def comparar(datos: pd.DataFrame, referencia: pd.DataFrame, columnas: dict, nombre: str) -> list:
    """Horas en común con valores distintos, por columna."""
    comunes = datos.index.intersection(referencia.index)
    problemas = []
    for nueva, vieja in columnas.items():
        distintas = int((datos.loc[comunes, nueva] != referencia.loc[comunes, vieja]).sum())
        if distintas:
            problemas.append(f"{nombre}: {distintas} horas distintas en {nueva}")
    return problemas


def contar_rellenos(datos: pd.DataFrame) -> dict:
    return {columna: int((datos[columna] == codigo).sum())
            for columna, codigo in RELLENOS_EVENTO.items()}


def main() -> None:
    continua = leer_omni(CARPETA_CONTINUA)
    tormentas = pd.concat(leer_tormenta(a) for a in sorted(CARPETA_TORMENTAS.glob("*.lst")))
    tormentas = tormentas[~tormentas.index.duplicated()]

    problemas, filas = [], []
    horas_continua = horas_tormentas = 0
    for archivo in sorted(CARPETA_EVENTOS.glob("*.lst")):
        datos = leer_evento(archivo)
        problemas += revisar_cobertura(archivo, datos)
        problemas += comparar(datos, continua, IGUALES_CONTINUA, f"{archivo.name} vs continua")
        problemas += comparar(datos, tormentas, IGUALES_TORMENTAS, f"{archivo.name} vs tormentas")
        horas_continua += len(datos.index.intersection(continua.index))
        horas_tormentas += len(datos.index.intersection(tormentas.index))
        filas.append({"archivo": archivo.name, "horas": len(datos), **contar_rellenos(datos)})

    tabla = pd.DataFrame(filas)
    tabla.to_csv(SALIDA, index=False)
    print(f"Archivos revisados: {len(tabla)}; horas: {tabla['horas'].sum()}")
    print(f"Horas comparadas con la serie continua: {horas_continua}")
    print(f"Horas comparadas con los 19 archivos de tormentas: {horas_tormentas}")
    print(f"Rellenos por archivo guardados en {SALIDA.relative_to(RAIZ)}")
    if problemas:
        raise SystemExit("Problemas encontrados:\n" + "\n".join(problemas))
    print("Todas las comprobaciones pasaron.")


if __name__ == "__main__":
    main()
