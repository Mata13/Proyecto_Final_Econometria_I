"""Figuras propias de docs/marco_conceptual.md.

Genera dos figuras en docs/assets/figures/:

1. fig_mc_01_tormenta_mayo_2024.png: la tormenta de mayo de 2024 vista en los
   datos OMNI del proyecto (BZ, velocidad del viento solar y Dst), con la llegada
   de la nube solar, las fases de la tormenta y los umbrales de intensidad del Dst.
2. fig_mc_02_componentes_campo.png: esquema de las componentes del campo
   magnético terrestre medidas en un observatorio (X, Y, Z, H, D, I, F).

Las dos se dibujan desde cero, así que no dependen de figuras con derechos de
terceros. Uso, desde la raíz del repositorio:

    python codigo/figuras_marco_conceptual.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from omni import RELLENOS_TORMENTA, leer_tormenta, marcar_rellenos

RAIZ = Path(__file__).resolve().parents[1]
ARCHIVO_TORMENTA = RAIZ / "datos" / "omni_tormentas" / "2024-05-10-11-351nT-412nT.lst"
SALIDA = RAIZ / "docs" / "assets" / "figures"

# Umbrales de intensidad del Dst (nT) y su fuente; ver docs/marco_conceptual.md.
UMBRALES = [
    (-50, "−50 nT: moderada (Gonzalez et al., 1994)"),
    (-100, "−100 nT: intensa (Gonzalez et al., 1994)"),
    (-200, "−200 nT: severa (Loewe y Prölss, 1997); umbral del proyecto"),
    (-250, "−250 nT: supertormenta (Echer et al., 2008)"),
]

# Salto mínimo de velocidad (km/s) entre dos horas seguidas para marcar la
# llegada de la nube solar (choque interplanetario) en los datos horarios.
SALTO_VELOCIDAD = 100.0


def fases_de_la_tormenta(datos: pd.DataFrame) -> dict:
    """Ubica en los datos la llegada, el fin de la fase inicial y el mínimo del Dst.

    - llegada: primera hora en que la velocidad sube al menos SALTO_VELOCIDAD
      respecto a la hora anterior (antes del mínimo del Dst);
    - fin de la fase inicial: final de la última hora con Dst >= 0 entre la llegada
      y el mínimo (cada fila de OMNI es el promedio de una hora que empieza en su
      marca de tiempo, por eso se suma una hora);
    - mínimo: hora del Dst más negativo.
    """
    minimo = datos["Dst"].idxmin()
    antes = datos.loc[:minimo]
    saltos = antes["velocidad"].diff()
    llegada = saltos[saltos >= SALTO_VELOCIDAD].index[0]
    tramo = datos.loc[llegada:minimo]
    positivos = tramo[tramo["Dst"] >= 0]
    fin_inicial = positivos.index[-1] + pd.Timedelta(hours=1) if len(positivos) else llegada
    return {"llegada": llegada, "fin_inicial": fin_inicial, "minimo": minimo}


def figura_tormenta() -> Path:
    datos = marcar_rellenos(leer_tormenta(ARCHIVO_TORMENTA), RELLENOS_TORMENTA)
    marcas = fases_de_la_tormenta(datos)

    fig, ejes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
    eje_bz, eje_v, eje_dst = ejes

    eje_bz.plot(datos.index, datos["BZ"], color="tab:purple", linewidth=1.2)
    eje_bz.axhline(0, color="gray", linewidth=0.8)
    eje_bz.set_ylabel("BZ (nT, GSE)")
    eje_bz.set_title("a) Campo magnético del viento solar: BZ negativo = apunta al sur",
                     loc="left", fontsize=10)

    eje_v.plot(datos.index, datos["velocidad"], color="tab:orange", linewidth=1.2)
    eje_v.set_ylabel("Velocidad (km/s)")
    eje_v.set_title("b) Velocidad del viento solar", loc="left", fontsize=10)

    eje_dst.plot(datos.index, datos["Dst"], color="tab:blue", linewidth=1.5)
    eje_dst.axhline(0, color="gray", linewidth=0.8)
    for valor, texto in UMBRALES:
        eje_dst.axhline(valor, color="tab:red", linestyle="--", linewidth=0.8)
        eje_dst.text(datos.index[0], valor + 6, texto, fontsize=7, color="tab:red")
    eje_dst.set_ylabel("Dst (nT)")
    eje_dst.set_xlabel("Tiempo (UT)")
    eje_dst.set_title("c) Índice Dst: más negativo = tormenta más fuerte",
                      loc="left", fontsize=10)

    for eje in ejes:
        eje.axvline(marcas["llegada"], color="black", linestyle=":", linewidth=1)
        eje.axvline(marcas["minimo"], color="black", linestyle=":", linewidth=1)
        eje.axvspan(marcas["llegada"], marcas["fin_inicial"], color="gold", alpha=0.25)
        eje.axvspan(marcas["fin_inicial"], marcas["minimo"], color="tomato", alpha=0.2)
        eje.axvspan(marcas["minimo"], datos.index[-1], color="tab:green", alpha=0.12)

    tope = eje_bz.get_ylim()[1]
    eje_bz.text(marcas["llegada"], tope, " llega la nube solar", fontsize=8, va="top",
                ha="right")
    centro = lambda a, b: a + (b - a) / 2  # noqa: E731
    eje_v.text(centro(marcas["fin_inicial"], marcas["minimo"]), eje_v.get_ylim()[1] - 20,
               "fase\nprincipal", fontsize=8, ha="center", va="top")
    eje_v.text(centro(marcas["minimo"], datos.index[-1]), eje_v.get_ylim()[1] - 20,
               "fase de recuperación", fontsize=8, ha="center", va="top")
    eje_dst.annotate(
        f"mínimo: {int(datos['Dst'].min())} nT\n"
        f"{marcas['minimo']:%Y-%m-%d %H} h UT",
        xy=(marcas["minimo"], datos["Dst"].min()),
        xytext=(120, 25), textcoords="offset points", fontsize=8,
        arrowprops={"arrowstyle": "->"},
    )

    fig.suptitle("Tormenta geomagnética del 10–11 de mayo de 2024 en los datos OMNI del proyecto",
                 fontsize=12)
    fig.text(0.01, 0.005,
             "Datos: NASA/GSFC OMNIWeb (OMNI 2, horario); Dst del WDC for Geomagnetism, Kyoto. "
             "Franja amarilla: fase inicial; roja: fase principal; verde: recuperación.",
             fontsize=7)
    fig.tight_layout(rect=(0, 0.02, 1, 0.97))
    destino = SALIDA / "fig_mc_01_tormenta_mayo_2024.png"
    fig.savefig(destino, dpi=150)
    plt.close(fig)

    print("Marcas calculadas:", {k: f"{v:%Y-%m-%d %H} UT" for k, v in marcas.items()})
    print("Dst mínimo:", int(datos["Dst"].min()), "nT")
    return destino


def figura_componentes() -> Path:
    """Esquema de las componentes del campo en un observatorio del hemisferio norte."""
    fig = plt.figure(figsize=(8, 6.5))
    eje = fig.add_subplot(projection="3d")

    # Campo de ejemplo (valores ilustrativos): declinación 25°, inclinación 45°.
    dec, inc = np.radians(25), np.radians(45)
    h = np.cos(inc)
    x, y, z = h * np.cos(dec), h * np.sin(dec), np.sin(inc)
    # Ejes de dibujo: X = norte, Y = este, Z hacia abajo (se dibuja como -z).
    vectores = [
        ("X (norte)", (x, 0, 0), "tab:blue", (-0.05, -0.12, -0.06)),
        ("Y (este)", (0, y, 0), "tab:orange", (-0.05, 0.03, 0.03)),
        ("Z (vertical,\nhacia abajo)", (0, 0, -z), "tab:green", (0.02, -0.05, -0.05)),
        ("H (horizontal)", (x, y, 0), "tab:purple", (0.02, 0.02, 0.03)),
        ("F (campo total)", (x, y, -z), "black", (0.02, 0.02, -0.06)),
    ]
    for nombre, (vx, vy, vz), color, (dx, dy, dz) in vectores:
        eje.quiver(0, 0, 0, vx, vy, vz, color=color, arrow_length_ratio=0.06, linewidth=2)
        eje.text(vx + dx, vy + dy, vz + dz, nombre, color=color, fontsize=9)

    for a, b in [((x, y, 0), (x, y, -z)), ((0, 0, -z), (x, y, -z)),
                 ((x, 0, 0), (x, y, 0)), ((0, y, 0), (x, y, 0))]:
        eje.plot(*zip(a, b), color="gray", linestyle="--", linewidth=0.8)

    # Arco de D: en el plano horizontal, del norte (X) a H.
    t = np.linspace(0, dec, 30)
    r = 0.3
    eje.plot(r * np.cos(t), r * np.sin(t), 0 * t, color="tab:red")
    eje.text(r * np.cos(dec / 2) + 0.03, r * np.sin(dec / 2), 0.02, "D", color="tab:red",
             fontsize=12)
    # Arco de I: en el plano vertical que contiene a H, de H a F.
    t = np.linspace(0, inc, 30)
    r = 0.4
    eje.plot(r * np.cos(t) * np.cos(dec), r * np.cos(t) * np.sin(dec), -r * np.sin(t),
             color="tab:red")
    eje.text(r * np.cos(inc / 2) * np.cos(dec) + 0.03, r * np.cos(inc / 2) * np.sin(dec),
             -r * np.sin(inc / 2), "I", color="tab:red", fontsize=12)

    eje.set_xlim(0, 0.9)
    eje.set_ylim(0, 0.9)
    eje.set_zlim(-0.9, 0)
    eje.set_box_aspect((1, 1, 1))
    eje.set_xlabel("norte")
    eje.set_ylabel("este")
    eje.set_zlabel("abajo")
    eje.set_xticks([])
    eje.set_yticks([])
    eje.set_zticks([])
    eje.view_init(elev=20, azim=-50)
    eje.set_title("Componentes del campo magnético medidas en un observatorio\n"
                  "D = declinación (de norte a H); I = inclinación (de H a F). "
                  "El Dst usa H.", fontsize=10)
    destino = SALIDA / "fig_mc_02_componentes_campo.png"
    fig.tight_layout()
    fig.savefig(destino, dpi=150)
    plt.close(fig)
    return destino


if __name__ == "__main__":
    SALIDA.mkdir(parents=True, exist_ok=True)
    print(figura_tormenta())
    print(figura_componentes())
