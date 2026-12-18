"""Tabla resumen de cada evento documentado con los datos OMNI por evento.

Para cada archivo de datos/omni_eventos/ calcula, sobre toda su ventana:
Dst mínimo y su hora, AE máximo y su hora, Kp máximo, BZ (GSM) mínimo, velocidad y
presión máximas del viento solar, flujo máximo de protones > 10 MeV y qué fracción
de las horas tiene ese flujo medido. Los códigos de relleno se vuelven faltantes
antes de calcular.

No asigna niveles de las escalas de NOAA: el nivel S se toma de la lista oficial de
eventos de protones de NOAA, porque en OMNI faltan horas justo en los picos.

Guarda resultados/tabla_07_resumen_omni_eventos.csv. Uso, desde la raíz del
repositorio:

    python codigo/resumen_eventos.py
"""

from pathlib import Path

import pandas as pd

from omni import RELLENOS_EVENTO, leer_evento, marcar_rellenos

RAIZ = Path(__file__).resolve().parents[1]
CARPETA_EVENTOS = RAIZ / "datos" / "omni_eventos"
SALIDA = RAIZ / "resultados" / "tabla_07_resumen_omni_eventos.csv"

SUFIJO_KP = {0: "o", 3: "+", 7: "-"}


def kp_como_texto(kp10: float) -> str:
    """Convierte Kp x 10 de OMNI (p. ej. 87) a la notación usual (9-)."""
    kp10 = int(kp10)
    base, resto = divmod(kp10, 10)
    return f"{base + 1 if resto == 7 else base}{SUFIJO_KP[resto]}"


def resumir(archivo: Path) -> dict:
    datos = marcar_rellenos(leer_evento(archivo), RELLENOS_EVENTO)
    protones = datos["protones_10MeV"]
    return {
        "id_evento": archivo.name.rsplit("_", 2)[0],
        "inicio_ut": datos.index[0],
        "fin_ut": datos.index[-1],
        "horas": len(datos),
        "dst_min_nT": datos["Dst"].min(),
        "dst_min_ut": datos["Dst"].idxmin(),
        "ae_max_nT": datos["AE"].max(),
        "ae_max_ut": datos["AE"].idxmax(),
        "kp_max": kp_como_texto(datos["Kp10"].max()),
        "bz_gsm_min_nT": datos["BZ_GSM"].min(),
        "velocidad_max_km_s": datos["velocidad"].max(),
        "presion_max_nPa": datos["presion"].max(),
        "protones_10MeV_max": protones.max(),
        "protones_10MeV_cobertura": round(protones.notna().mean(), 2),
    }


def main() -> None:
    tabla = pd.DataFrame(resumir(a) for a in sorted(CARPETA_EVENTOS.glob("*.lst")))
    tabla.to_csv(SALIDA, index=False)
    print(tabla.to_string(index=False))
    print(f"\nGuardado en {SALIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
