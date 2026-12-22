"""Versiones editoriales: sólo dibuja desde datos/productos existentes, sin estimar.

Uso: PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg python3 codigo/figuras_reporte_final.py
Los generadores y PNG históricos permanecen intactos. El manifiesto es nuevo.
"""
import hashlib
import json
import platform
from pathlib import Path
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
import pandas as pd

import figuras_marco_conceptual as mc
import omni

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "resultados/reporte_final/figuras"
AZUL, NARANJA, VIOLETA = "#2a78d6", "#eb6834", "#4a3aa7"
TINTA2, GRIS = "#4a4a4a", "#9a9a9a"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dispersion():
    # Mismos puntos, cortes, estilos y escala que la celda de la figura 05.
    fuente = RAIZ / "resultados/fisica_b3/definitivo/b3d_intervalos_unicos_con_dst_ae.csv"
    t = pd.read_csv(fuente, float_precision="round_trip")
    assert not t[["x_dst_nt", "x_ae_nt"]].isna().any().any()
    d, a = t.x_dst_nt.gt(100), t.x_ae_nt.gt(1000)
    grupos = {"ninguno": ~d & ~a, "solo_dst": d & ~a,
              "solo_ae": ~d & a, "ambos": d & a}
    referencia = pd.read_csv(RAIZ / "resultados/fisica_b3/definitivo/tabla_b3d_04_regimenes_nueve_combinaciones.csv")
    referencia = referencia[(referencia.c_dst_nt == 100) & (referencia.c_ae_nt == 1000)
                            & (referencia.ambito == "calendario_comun")].iloc[0]
    assert all(int(g.sum()) == referencia[r] for r, g in grupos.items())
    estilos = {"ninguno": (GRIS, ".", 4), "solo_dst": (AZUL, "o", 14),
               "solo_ae": (NARANJA, "s", 14), "ambos": (VIOLETA, "^", 18)}
    with plt.rc_context({"font.family": "serif", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False}):
        fig, eje = plt.subplots(figsize=(6.5, 5))
        for r, (color, marca, tam) in estilos.items():
            sub = t[grupos[r]]
            eje.scatter(sub.x_ae_nt, sub.x_dst_nt, s=tam, marker=marca, color=color,
                        alpha=0.7, label=f"{r.replace('_', ' ')} ({len(sub)})", linewidths=0)
        eje.axhline(100, color=TINTA2, lw=0.9)
        eje.axvline(1000, color=TINTA2, lw=0.9)
        eje.set_yscale("symlog", linthresh=50)
        eje.set_ylim(-20, 500)
        eje.set_xlabel("X_A = máx AE en el intervalo (nT)")
        eje.set_ylabel("X_D = −mín Dst en el intervalo (nT)")
        eje.set_title("Regímenes con los umbrales de la especificación principal B3\n"
                      "D100 / A1000 (DEFINITIVO)", loc="left", fontsize=10)
        eje.legend(frameon=False, fontsize=8, loc="upper left")
        fig.text(0.01, 0.01, "Fuente: agregado físico B3 definitivo; OMNI 2 / WDC Kyoto.", fontsize=7)
        fig.tight_layout(rect=(0, 0.035, 1, 1))
        fig.savefig(SALIDA / "fig_b3d_05_dispersion_regimenes_principal.png", dpi=150,
                    bbox_inches="tight")
        plt.close(fig)
    return {"intervalos_unicos": len(t), "regimenes": {r: int(g.sum()) for r, g in grupos.items()},
            "c_dst_nt": 100, "c_ae_nt": 1000, "igualdad_en_umbral": "inactiva"}


def evento():
    fuente = RAIZ / "datos/omni_eventos/EV-2022-02_20220131_20220211.lst"
    d = omni.marcar_rellenos(omni.leer_evento(fuente), omni.RELLENOS_EVENTO)
    fila = pd.read_csv(RAIZ / "resultados/tabla_08_eventos_maestro.csv").set_index("id_evento").loc["EV-2022-02"]
    minimo = d.Dst.idxmin()
    lanzamiento = pd.Timestamp(fila.afectacion_inicio_utc)
    assert minimo == pd.Timestamp(fila.dst_min_ut)
    assert d.Dst.min() == fila.dst_min_nT and d.AE.max() == fila.ae_max_nT
    with plt.rc_context({"font.family": "serif", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False}):
        fig, ejes = plt.subplots(2, 1, figsize=(11, 5.8), sharex=True)
        for eje, variable in zip(ejes, ["Dst", "AE"]):
            eje.plot(d.index, d[variable], color=AZUL, linewidth=1)
            eje.set_ylabel(f"{variable} (nT)")
            eje.axvline(minimo, color=GRIS, linestyle=":",
                        label=f"Mínimo Dst: {minimo:%d feb %H:%M} UT")
            eje.axvline(lanzamiento, color=NARANJA, linewidth=1.2,
                        label=f"Lanzamiento Starlink: {lanzamiento:%d feb %H:%M} UT")
        ejes[0].axhline(-200, color=TINTA2, linestyle="--", linewidth=0.8)
        ejes[0].text(d.index[0], -194, "−200 nT: umbral de la exploración física inicial", fontsize=8)
        ejes[1].axhline(1000, color=TINTA2, linestyle="--", linewidth=0.8)
        ejes[0].legend(frameon=False, fontsize=8, loc="lower right")
        ejes[1].xaxis.set_major_locator(mdates.DayLocator(interval=2))
        ejes[1].xaxis.set_major_formatter(mdates.DateFormatter("%d-%m"))
        ejes[1].set_xlabel("Tiempo (UT), 2022 (día-mes)")
        fig.suptitle("EV-2022-02 · Dst y AE · SpaceX (privada)", fontsize=12)
        fig.text(0.01, 0.03, "Elaboración propia. Datos: NASA/GSFC OMNIWeb, OMNI 2 horario; índices: WDC Kyoto.\n"
                 "Dst provisional; AE quick look. Línea AE: referencia histórica de 1000 nT. "
                 "Lanzamiento: maestra documental; DOI 10.1029/2022SW003152 y 10.1051/swsc/2022034.", fontsize=7)
        fig.tight_layout(rect=(0, 0.085, 1, 0.96))
        fig.savefig(SALIDA / "EV-2022-02.png", dpi=150)
        plt.close(fig)
    return {"paneles": ["Dst", "AE"], "horas": len(d), "dst_min_nt": float(d.Dst.min()),
            "ae_max_nt": float(d.AE.max()), "dst_min_ut": str(minimo),
            "lanzamiento_ut": str(lanzamiento), "fuentes_documentales": fila.fuentes,
            "nota": "La marca histórica afectacion_inicio_utc corresponde al lanzamiento, no a un instante comprobado de pérdida."}


def dag():
    # Activo vectorial existente: conservar todos los nodos y aristas.
    fuente = RAIZ / "docs/assets/figures/DAG_mecanismo_causal.svg"
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    arbol = ET.parse(fuente)
    raiz = arbol.getroot()
    raiz.set("style", "color:rgb(26,26,26)")
    raiz.set("width", "700")
    raiz.set("height", "584")
    fondo = ET.Element("{http://www.w3.org/2000/svg}rect",
                       {"x": "0", "y": "0", "width": "350", "height": "292", "fill": "white"})
    raiz.insert(0, fondo)
    arbol.write(SALIDA / "DAG_mecanismo_causal.svg", encoding="unicode")


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    fuentes = ["codigo/figuras_marco_conceptual.py", "codigo/omni.py",
               "codigo/04_diagnostico_fisico_b3.ipynb", "codigo/03_exploracion_eventos.ipynb",
               "docs/assets/figures/fig_mc_01_tormenta_mayo_2024.png",
               "resultados/fisica_b3/definitivo/fig_b3d_05_dispersion_regimenes_principal.png",
               "resultados/eventos/EV-2022-02.png", "docs/assets/figures/DAG_mecanismo_causal.svg",
               "docs/assets/figures/fases_tormenta_dst_pennati2026.jpg",
               "datos/omni_tormentas/2024-05-10-11-351nT-412nT.lst",
               "datos/omni_eventos/EV-2022-02_20220131_20220211.lst",
               "resultados/tabla_08_eventos_maestro.csv",
               "resultados/fisica_b3/definitivo/b3d_intervalos_unicos_con_dst_ae.csv"]
    fuentes.append("resultados/fisica_b3/definitivo/tabla_b3d_04_regimenes_nueve_combinaciones.csv")
    antes = {p: sha(RAIZ / p) for p in fuentes}
    salida_previa, umbrales_previos = mc.SALIDA, mc.UMBRALES
    try:
        mc.SALIDA = SALIDA
        mc.UMBRALES = [(v, t.replace("umbral del proyecto", "umbral de la exploración física inicial"))
                       for v, t in umbrales_previos]
        mc.figura_tormenta()
    finally:
        mc.SALIDA, mc.UMBRALES = salida_previa, umbrales_previos
    verificacion = {"dispersion": dispersion(), "evento": evento()}
    dag()
    assert antes == {p: sha(RAIZ / p) for p in fuentes}, "Se alteró una fuente"
    manifiesto = {"generador": "codigo/figuras_reporte_final.py", "generador_sha256": sha(Path(__file__)),
                  "entorno": {"python": platform.python_version(), "matplotlib": matplotlib.__version__,
                              "pandas": pd.__version__, "numpy": np.__version__},
                  "fuentes_originales_sha256": antes, "verificacion": verificacion,
                  "productos_sha256": {p.name: sha(p) for p in sorted(SALIDA.iterdir()) if p.suffix in [".png", ".svg"]},
                  "b3_reestimado": False}
    (SALIDA / "manifiesto_figuras_reporte.json").write_text(json.dumps(manifiesto, ensure_ascii=False, indent=2) + "\n")
    print("Figuras editoriales y manifiesto:", SALIDA.relative_to(RAIZ))


if __name__ == "__main__":
    main()
