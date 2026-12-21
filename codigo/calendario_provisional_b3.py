"""Intervalos bursátiles PROVISIONALES (XNYS) para el diagnóstico físico B3.

ESTO NO ES LA MUESTRA DEFINITIVA. Los intervalos definitivos los construye la
línea financiera (Luis) con precios validados. Este script sólo produce una
aproximación para diagnosticar los umbrales mientras tanto:

- Sesiones y cierres del calendario XNYS de exchange_calendars 4.13.1 (la misma
  versión que usa datos/bursatiles/auditoria_calidad.md). Su ``schedule`` da los
  cierres en UTC e incluye horario de verano y cierres anticipados. Las nueve
  empresas cotizan en NYSE o Nasdaq; la biblioteca trata Nasdaq como alias de XNYS.
- El cierre es el cierre REGULAR de la sesión según el calendario, no la hora
  del último precio del proveedor.
- Tramos por empresa: columnas inicio_tramo_utilizable_b3 y fin_tramo_utilizable_b3
  de docs/investigacion_empresas_candidatas/empresas_candidatas.csv (sólo lectura).
  Un intervalo entra si sus DOS cierres caen dentro del tramo.
- No se usan precios: no se detectan suspensiones individuales ni huecos de datos
  financieros. Por eso no sustituye la validación financiera posterior.

Ejecutar desde la raíz del repositorio:

    python codigo/calendario_provisional_b3.py

Escribe resultados/fisica_b3/provisional/intervalos_provisionales_xnys.csv.
"""

import sys
from pathlib import Path

import exchange_calendars as xcals
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
INVENTARIO = RAIZ / "docs" / "investigacion_empresas_candidatas" / "empresas_candidatas.csv"
SALIDA = RAIZ / "resultados" / "fisica_b3" / "provisional" / "intervalos_provisionales_xnys.csv"

VERSION_ESPERADA = "4.13.1"
CALENDARIO = "XNYS"
INICIO_CALENDARIO = "1997-01-02"
FIN_CALENDARIO = "2026-08-01"
ETIQUETA = f"PROVISIONAL: {CALENDARIO}, exchange_calendars {VERSION_ESPERADA}"


def empresas_seleccionadas(inventario: Path) -> pd.DataFrame:
    """Las nueve empresas B3 con su tramo, leídas del inventario (sin modificarlo)."""
    tabla = pd.read_csv(inventario)
    seleccion = tabla[tabla["decision_b3"].str.startswith("Seleccionado")]
    columnas = ["id_candidato", "inicio_tramo_utilizable_b3", "fin_tramo_utilizable_b3",
                "pares_consecutivos_potenciales_b3"]
    seleccion = seleccion[columnas].reset_index(drop=True)
    esperado = {"PEG", "IRDM", "GSAT", "DE", "HAL", "SLB", "RTX", "EXC", "TRMB"}
    if set(seleccion["id_candidato"]) != esperado or len(seleccion) != 9:
        raise ValueError(f"El inventario no da las 9 empresas B3: {sorted(seleccion['id_candidato'])}")
    return seleccion


def intervalos_calendario() -> pd.DataFrame:
    """Un renglón por sesión XNYS: cierre anterior, cierre y si es cierre anticipado."""
    if xcals.__version__ != VERSION_ESPERADA:
        raise RuntimeError(f"Se esperaba exchange_calendars {VERSION_ESPERADA}, hay {xcals.__version__}.")
    calendario = xcals.get_calendar(CALENDARIO, start=INICIO_CALENDARIO, end=FIN_CALENDARIO)
    horario = calendario.schedule
    if str(horario["close"].dt.tz) != "UTC":
        raise RuntimeError("Se esperaba que exchange_calendars diera los cierres en UTC.")
    tabla = pd.DataFrame(
        {
            "fecha_sesion": horario.index.strftime("%Y-%m-%d"),
            "cierre_utc": horario["close"].to_numpy(),
            "cierre_anticipado": horario.index.isin(calendario.early_closes),
        }
    )
    tabla["cierre_anterior_utc"] = tabla["cierre_utc"].shift(1)
    tabla["fecha_sesion_anterior"] = tabla["fecha_sesion"].shift(1)
    return tabla.dropna(subset=["cierre_anterior_utc"]).reset_index(drop=True)


def construir() -> pd.DataFrame:
    calendario = intervalos_calendario()
    partes = []
    for _, empresa in empresas_seleccionadas(INVENTARIO).iterrows():
        dentro = (calendario["fecha_sesion_anterior"] >= empresa["inicio_tramo_utilizable_b3"]) & (
            calendario["fecha_sesion"] <= empresa["fin_tramo_utilizable_b3"]
        )
        parte = calendario[dentro].copy()
        parte.insert(0, "id_candidato", empresa["id_candidato"])
        # Contraste con el inventario: mismo número de pares que contó la línea financiera.
        if len(parte) != int(empresa["pares_consecutivos_potenciales_b3"]):
            raise ValueError(f"{empresa['id_candidato']}: {len(parte)} intervalos XNYS frente a "
                             f"{empresa['pares_consecutivos_potenciales_b3']} pares del inventario.")
        partes.append(parte)
    salida = pd.concat(partes, ignore_index=True)
    for columna in ["cierre_anterior_utc", "cierre_utc"]:
        salida[columna] = pd.DatetimeIndex(salida[columna]).strftime("%Y-%m-%dT%H:%M:%SZ")
    # La etiqueta PROVISIONAL va en el nombre del archivo y en su carpeta; no se repite por fila.
    return salida[["id_candidato", "fecha_sesion", "cierre_anterior_utc", "cierre_utc",
                   "fecha_sesion_anterior", "cierre_anticipado"]]


if __name__ == "__main__":
    tabla = construir()
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    tabla.to_csv(SALIDA, index=False)
    print(f"{len(tabla)} intervalos ({ETIQUETA}) -> {SALIDA.relative_to(RAIZ)}", file=sys.stdout)
