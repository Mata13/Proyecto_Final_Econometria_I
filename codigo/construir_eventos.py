"""Tabla maestra de eventos: une la información física y la documental de cada evento.

Entradas:

- datos/omni_eventos/*.lst: datos OMNI de cada ventana (vía resumen_eventos.resumir);
- datos/eventos/protones_noaa.csv: nivel S y pico de protones > 10 MeV transcritos de
  la lista oficial de NOAA SWPC de eventos de protones;
- datos/eventos/afectaciones_ev.csv: afectaciones de los eventos EV-… y de los
  controles (investigación inicial de Luis e investigación del 17 dic);
- docs/investigacion_empresas_candidatas/investigacion_complementaria/
  afectaciones_geomagneticas.csv: registros de afectación de los eventos E01–E15.

Las fechas del fenómeno, de la afectación y de la divulgación se guardan por separado.
Una hora que no está verificada se deja vacía; nunca se inventa.

Salida: resultados/tabla_08_eventos_maestro.csv. Uso, desde la raíz del repositorio:

    python codigo/construir_eventos.py
"""

from pathlib import Path

import pandas as pd

from resumen_eventos import CARPETA_EVENTOS, resumir

RAIZ = Path(__file__).resolve().parents[1]
PROTONES = RAIZ / "datos" / "eventos" / "protones_noaa.csv"
AFECTACIONES_EV = RAIZ / "datos" / "eventos" / "afectaciones_ev.csv"
AFECTACIONES_E = (RAIZ / "docs" / "investigacion_empresas_candidatas"
                  / "investigacion_complementaria" / "afectaciones_geomagneticas.csv")
SALIDA = RAIZ / "resultados" / "tabla_08_eventos_maestro.csv"

# Escala G de NOAA a partir de Kp x 10 de OMNI: G4 incluye 9-; G5 solo 9o.
ESCALA_G = [(90, "G5"), (77, "G4"), (67, "G3"), (57, "G2"), (47, "G1")]


def nivel_g(kp10: int) -> str:
    for minimo, nivel in ESCALA_G:
        if kp10 >= minimo:
            return nivel
    return "G0"


def resumir_afectaciones_e() -> pd.DataFrame:
    """Una fila por evento E01–E15 a partir de los registros de Luis."""
    registros = pd.read_csv(AFECTACIONES_E)
    por_evento = registros.groupby("event_id").agg(
        descripcion=("documented_impact", lambda s: f"{len(s)} registros documentales"),
        entidades=("entity_id", lambda s: "; ".join(sorted(set(s)))),
        fenomeno=("physical_phenomenon", lambda s: "; ".join(sorted(set(s)))),
        afectacion_inicio_utc=("impact_start_utc", "min"),
        divulgacion=("disclosure_date", lambda s: "; ".join(sorted(set(s.astype(str))))),
        fuentes=("source_ids", lambda s: "; ".join(sorted(set(s)))),
        nota_afectacion=("evidence_class", lambda s: "clases de evidencia: " + "".join(sorted(set(s)))),
    )
    por_evento.index.name = "id_evento"
    por_evento.insert(0, "tipo", "evento")
    por_evento.insert(0, "origen", "Luis (investigacion complementaria)")
    return por_evento.reset_index()


def main() -> None:
    fisica = pd.DataFrame(resumir(a) for a in sorted(CARPETA_EVENTOS.glob("*.lst")))
    fisica["kp10_max"] = fisica["kp_max"].map(
        lambda kp: int(kp[:-1]) * 10 + {"o": 0, "+": 3, "-": -3}[kp[-1]])
    fisica["nivel_G"] = fisica["kp10_max"].map(nivel_g)
    fisica = fisica.drop(columns="kp10_max")

    documental = pd.concat([pd.read_csv(AFECTACIONES_EV), resumir_afectaciones_e()])
    protones = pd.read_csv(PROTONES)

    maestra = (fisica.merge(documental, on="id_evento", how="left", validate="one_to_one")
                     .merge(protones, on="id_evento", how="left", validate="one_to_one"))
    faltan = maestra.loc[maestra["origen"].isna() | maestra["nivel_S"].isna(), "id_evento"]
    if len(faltan):
        raise SystemExit(f"Eventos sin datos documentales o de protones: {list(faltan)}")

    maestra = maestra.sort_values("inicio_ut")
    maestra.to_csv(SALIDA, index=False)
    print(maestra[["id_evento", "tipo", "dst_min_nT", "kp_max", "nivel_G", "nivel_S",
                   "afectacion_inicio_utc", "divulgacion"]].to_string(index=False))
    print(f"\n{len(maestra)} eventos guardados en {SALIDA.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
