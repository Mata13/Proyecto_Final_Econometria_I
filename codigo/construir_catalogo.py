"""Catálogo centralizado de episodios: une los definidos por umbral físico y los documentados.

Cada fila es un **episodio físico** (una tormenta o perturbación con su ventana de datos).
Un episodio puede venir de dos criterios, o de los dos a la vez:

- **Umbral físico:** Dst <= -200 nT en la serie continua OMNI 1998-2026. Las horas que
  cumplen se agrupan en un evento cuando entre una y otra pasan 14 días o menos.
- **Afectación documentada:** las listas de Luis (E01-E15 y EV-...) y la investigación del
  17 dic (EV-2001-11-06). Varios identificadores de Luis pueden ser el mismo episodio.

Un evento por umbral se asigna al episodio documentado cuya ventana contiene su mínimo de
Dst. Los episodios por umbral sin afectación documentada son las tormentas de control.

Entradas:

- datos/omni_tormentas_continuo/: serie continua (para la regla del umbral);
- datos/omni_eventos/*.lst: datos de cada ventana (Dst y AE por episodio);
- resultados/tabla_08_eventos_maestro.csv: fechas, afectación y divulgación
  (la genera codigo/construir_eventos.py, que debe correr antes);
- docs/investigacion_empresas_candidatas/: listas, entidades y empresas candidatas de Luis.

Salidas: resultados/tabla_18_catalogo_episodios.csv (completa) y
resultados/tabla_18_catalogo_episodios.md (vista resumida para leer en GitHub).
Uso, desde la raíz del repositorio:

    python codigo/construir_catalogo.py
"""

import re
from pathlib import Path

import pandas as pd

import omni
from resumen_eventos import CARPETA_EVENTOS

RAIZ = Path(__file__).resolve().parents[1]
CONTINUA = RAIZ / "datos" / "omni_tormentas_continuo"
MAESTRA = RAIZ / "resultados" / "tabla_08_eventos_maestro.csv"
INVESTIGACION = RAIZ / "docs" / "investigacion_empresas_candidatas"
AFECTACIONES_E = INVESTIGACION / "investigacion_complementaria" / "afectaciones_geomagneticas.csv"
ENTIDADES = INVESTIGACION / "investigacion_complementaria" / "entidades_y_proxies.csv"
EMPRESAS = INVESTIGACION / "empresas_candidatas.csv"
INVENTARIO_EV = INVESTIGACION / "investigacion_inicial" / "eventos_documentados_investigacion_empresas.md"
AFECTACIONES_EV = RAIZ / "datos" / "eventos" / "afectaciones_ev.csv"
SALIDA_CSV = RAIZ / "resultados" / "tabla_18_catalogo_episodios.csv"
SALIDA_MD = RAIZ / "resultados" / "tabla_18_catalogo_episodios.md"

UMBRAL_DST = -200          # nT: regla física de la propuesta inicial
DIAS_PARA_UNIR = 14        # tramos a 14 días o menos son el mismo evento
UMBRAL_AE = 1000           # nT: horas con AE alto (mismo umbral del cuaderno 03)
# Primer día con precios en datos/bursatiles/README.md (periodo 1997-01-01 a 2026-08-01).
INICIO_PRECIOS = pd.Timestamp("1997-01-02")

# Identificadores de Luis que comparten la ventana física de un episodio.
IDS_LUIS = {
    "EV-2003-HAL": ["EV-2003-HAL", "EV-2003-UA24", "EV-2003-HF", "EV-2003-SE"],
    "EV-2012-01": ["EV-2012-01/03 (enero)"],
    "EV-2012-03": ["EV-2012-01/03 (marzo)"],
    "EV-2024-GAN": ["EV-2024-GAN", "EV-2024-DE", "EV-2024-NZ"],
}
# Episodios que no vienen de las listas de Luis.
FUERA_DE_LISTA_LUIS = {"EV-2001-11-06", "CTRL-2001-11-24", "CTRL-2025-01-01"}
# Mecanismo de los episodios de la investigación del 17 dic que no están en el inventario de
# Luis (datos/eventos/afectaciones_ev.csv: falla del transformador T4 de Halfway Bush por GIC).
MECANISMO_INVESTIGACION_PROPIA = {"EV-2001-11-06": "Geomagnética; GIC"}

# Regla del proyecto para E01-E15, cuyos registros traen el mecanismo pero no las variables:
# mecanismo documentado por Luis -> variables físicas que lo describen. Para los EV-... se
# usan las variables que Luis anotó en su inventario. Revisar con el equipo.
VARIABLES_POR_MECANISMO = [
    ("GIC", "Dst, AE, dB/dt, campo geoeléctrico"),
    ("potencial", "Dst, AE, dB/dt, campo geoeléctrico"),
    ("armónicos", "Dst, AE, dB/dt"),
    ("ionosfera", "Dst, Kp, TEC"),
    ("plasma", "Dst, Kp, TEC"),
    ("GNSS", "Dst, Kp, TEC"),
    ("arrastre orbital", "Dst, Kp, ap, F10.7, densidad termosférica"),
    ("declinación", "AE, Kp, dB/dt"),
    ("Fulguración", "flujo de rayos X"),
    ("actividad solar concurrente", "Dst, Kp, AE, flujo de protones, flujo de rayos X"),
]


def eventos_por_umbral() -> pd.DataFrame:
    """Eventos de la serie continua con Dst <= -200 nT, uniendo tramos a <= 14 días."""
    dst = omni.marcar_rellenos(omni.leer_omni(CONTINUA), omni.RELLENOS)["Dst"]
    horas = dst[dst <= UMBRAL_DST]
    evento = (horas.index.to_series().diff() > pd.Timedelta(days=DIAS_PARA_UNIR)).cumsum()
    resumen = pd.DataFrame({
        "regla_inicio_ut": horas.index.to_series().groupby(evento.values).min(),
        "regla_fin_ut": horas.index.to_series().groupby(evento.values).max(),
        "regla_horas_dst_le_200": horas.groupby(evento.values).size(),
        "regla_dst_min_ut": horas.groupby(evento.values).idxmin(),
    })
    resumen["id_regla"] = "R-" + resumen["regla_dst_min_ut"].dt.strftime("%Y-%m-%d")
    return resumen.reset_index(drop=True)


def fisica_por_ventana() -> pd.DataFrame:
    """Dst y AE de cada ventana de datos/omni_eventos (sin códigos de faltante)."""
    filas = []
    for archivo in sorted(CARPETA_EVENTOS.glob("*.lst")):
        datos = omni.marcar_rellenos(omni.leer_evento(archivo), omni.RELLENOS_EVENTO)
        filas.append({
            "id_episodio": archivo.stem.split("_")[0],
            "ventana_inicio_ut": datos.index.min(), "ventana_fin_ut": datos.index.max(),
            "dst_min_nT": datos["Dst"].min(), "dst_min_ut": datos["Dst"].idxmin(),
            "dst_max_nT": datos["Dst"].max(),
            "ae_max_nT": datos["AE"].max(), "ae_max_ut": datos["AE"].idxmax(),
            "ae_min_nT": datos["AE"].min(),
            "horas_dst_le_200": int((datos["Dst"] <= UMBRAL_DST).sum()),
            "horas_ae_ge_1000": int((datos["AE"] >= UMBRAL_AE).sum()),
        })
    return pd.DataFrame(filas)


def unir_sin_repetir(textos) -> str:
    """Une textos separados por '; ' sin repetir piezas (sin importar mayúsculas), en orden."""
    piezas = [p.strip() for t in textos if isinstance(t, str) for p in t.split(";")]
    unicas = {}
    for pieza in piezas:
        if pieza:
            unicas.setdefault(pieza.lower(), pieza)
    return "; ".join(unicas.values())


def episodio_de_id_luis(id_luis: str) -> list:
    """Episodios (ventanas) a los que pertenece un identificador de las listas de Luis."""
    if id_luis == "EV-2012-01/03":
        return ["EV-2012-01", "EV-2012-03"]
    for episodio, ids in IDS_LUIS.items():
        if id_luis in ids:
            return [episodio]
    return [id_luis]


def documentacion_e() -> pd.DataFrame:
    """Afectaciones, entidades y mecanismos de E01-E15 (registros de Luis)."""
    registros = pd.read_csv(AFECTACIONES_E)
    nombres = (pd.read_csv(ENTIDADES).drop_duplicates("entity_id")
                 .set_index("entity_id")["affected_entity"])
    registros["entidad"] = registros["entity_id"].map(nombres).fillna(registros["entity_id"])
    registros["afectacion"] = registros["entidad"] + ": " + registros["documented_impact"]
    return registros.groupby("event_id").agg(
        fecha_documentada=("event_date", unir_sin_repetir),
        entidades_afectadas=("entidad", unir_sin_repetir),
        afectaciones_documentadas=("afectacion", lambda s: " | ".join(s)),
        fenomeno_documentado=("physical_phenomenon", unir_sin_repetir),
    )


def variables_por_mecanismo(fenomeno: str) -> str:
    """Variables físicas asociadas a un mecanismo según VARIABLES_POR_MECANISMO."""
    variables = [v for clave, v in VARIABLES_POR_MECANISMO if clave.lower() in fenomeno.lower()]
    return unir_sin_repetir([v.replace(",", ";") for v in variables]).replace(";", ",")


def variables_inventario_ev() -> dict:
    """Fenómenos y variables por identificador EV-... del inventario de Luis (tabla markdown)."""
    salida = {}
    for linea in INVENTARIO_EV.read_text(encoding="utf-8").splitlines():
        if re.match(r"^\| EV-", linea):
            celdas = [c.strip() for c in linea.strip("|").split("|")]
            salida[celdas[0]] = {"fecha": celdas[2], "fenomeno": celdas[3], "variables": celdas[4]}
    return salida


def empresas_por_episodio() -> dict:
    """Empresas candidatas de Luis que mencionan cada episodio en `eventos_documentados`."""
    empresas = pd.read_csv(EMPRESAS)
    salida: dict = {}
    for fila in empresas.itertuples():
        etiqueta = f"{fila.empresa} ({fila.ticker})" if len(str(fila.ticker)) <= 8 else fila.empresa
        for id_luis in re.findall(r"(EV-[0-9A-Z/-]+|E\d\d)", str(fila.eventos_documentados)):
            for episodio in episodio_de_id_luis(id_luis):
                salida.setdefault(episodio, []).append(etiqueta)
    return {k: "; ".join(dict.fromkeys(v)) for k, v in salida.items()}


def criterio(fila: pd.Series) -> str:
    """Texto del criterio por el que el episodio está en el catálogo."""
    documentado = fila["tipo"] == "evento"
    if pd.notna(fila["id_regla"]):
        return ("Umbral físico (Dst <= -200 nT) y afectación documentada" if documentado
                else "Umbral físico (Dst <= -200 nT) sin afectación documentada: tormenta de control")
    if fila["dst_min_nT"] <= UMBRAL_DST:
        return "Afectación documentada; Dst <= -200 nT en su ventana, antes de la serie continua"
    return "Afectación documentada; no cumple el umbral (Dst > -200 nT)"


def main() -> None:
    maestra = pd.read_csv(MAESTRA)
    catalogo = fisica_por_ventana().merge(
        maestra[["id_evento", "tipo", "origen", "fenomeno", "afectacion_inicio_utc",
                 "divulgacion", "descripcion", "entidades"]],
        left_on="id_episodio", right_on="id_evento", how="left", validate="one_to_one",
    ).drop(columns="id_evento")

    # Cada evento por umbral se asigna a la ventana que contiene su mínimo de Dst.
    reglas = eventos_por_umbral()
    asignacion = {}
    for regla in reglas.itertuples():
        dentro = catalogo[(catalogo["ventana_inicio_ut"] <= regla.regla_dst_min_ut)
                          & (catalogo["ventana_fin_ut"] >= regla.regla_dst_min_ut)]
        if len(dentro) != 1:
            raise SystemExit(f"{regla.id_regla}: cae en {len(dentro)} ventanas; revisar")
        asignacion[dentro["id_episodio"].iloc[0]] = regla.Index
    catalogo["fila_regla"] = catalogo["id_episodio"].map(asignacion)
    catalogo = catalogo.merge(reglas, left_on="fila_regla", right_index=True, how="left")
    catalogo = catalogo.drop(columns=["fila_regla", "regla_dst_min_ut"])

    # Documentación: E01-E15 de los registros de Luis; EV-... de afectaciones_ev.csv.
    doc_e = documentacion_e()
    inventario = variables_inventario_ev()
    empresas = empresas_por_episodio()
    es_e = catalogo["id_episodio"].isin(doc_e.index)
    catalogo["ids_luis"] = catalogo["id_episodio"].map(
        lambda i: "" if i in FUERA_DE_LISTA_LUIS else "; ".join(IDS_LUIS.get(i, [i])))
    catalogo["en_lista_luis"] = catalogo["ids_luis"] != ""
    catalogo["entidades_afectadas"] = catalogo["entidades"]
    catalogo["afectaciones_documentadas"] = catalogo["descripcion"]
    catalogo["fenomeno_documentado"] = catalogo["fenomeno"]
    for columna in ["entidades_afectadas", "afectaciones_documentadas", "fenomeno_documentado"]:
        catalogo.loc[es_e, columna] = catalogo.loc[es_e, "id_episodio"].map(doc_e[columna])

    # Dos fechas: la física (mismo criterio para todos) y la que anotó la fuente documental.
    catalogo["fecha_evento_ut"] = catalogo["dst_min_ut"].dt.strftime("%Y-%m-%d")

    def fecha_documentada(fila: pd.Series) -> str:
        if fila["id_episodio"] in doc_e.index:
            return doc_e.loc[fila["id_episodio"], "fecha_documentada"]
        ids = ["EV-2012-01/03"] if fila["id_episodio"].startswith("EV-2012") else IDS_LUIS.get(
            fila["id_episodio"], [fila["id_episodio"]])
        fechas = [f"{i}: {inventario[i]['fecha']}" for i in ids if i in inventario]
        if fechas:
            return " | ".join(fechas)
        if fila["tipo"] == "evento" and isinstance(fila["afectacion_inicio_utc"], str):
            return f"{fila['afectacion_inicio_utc'][:10]} (afectación, investigación del 17 dic)"
        return ""

    catalogo["fecha_documentada"] = catalogo.apply(fecha_documentada, axis=1)
    catalogo["empresas_candidatas_luis"] = catalogo["id_episodio"].map(empresas).fillna("")

    def variables(fila: pd.Series) -> tuple:
        ids_inventario = [i for i in IDS_LUIS.get(fila["id_episodio"], [fila["id_episodio"]])
                          if i in inventario]
        if fila["id_episodio"].startswith("EV-2012"):
            ids_inventario = ["EV-2012-01/03"]
        if ids_inventario:
            return (unir_sin_repetir(inventario[i]["variables"].replace(",", ";")
                                     for i in ids_inventario).replace(";", ","),
                    "inventario EV de Luis")
        mecanismo = MECANISMO_INVESTIGACION_PROPIA.get(fila["id_episodio"], fila["fenomeno_documentado"])
        if fila["tipo"] == "evento" and isinstance(mecanismo, str):
            return variables_por_mecanismo(mecanismo), "regla del proyecto (mecanismo -> variables)"
        return "", "sin afectación documentada"

    catalogo[["variables_fisicas_asociadas", "origen_variables"]] = catalogo.apply(
        lambda f: pd.Series(variables(f)), axis=1)
    catalogo["usa_dst_o_ae"] = catalogo["variables_fisicas_asociadas"].str.contains(r"\b(?:Dst|AE)\b")
    catalogo["criterio"] = catalogo.apply(criterio, axis=1)
    catalogo["dentro_periodo_precios"] = catalogo["dst_min_ut"] >= INICIO_PRECIOS

    columnas = [
        "id_episodio", "fecha_evento_ut", "fecha_documentada", "ids_luis", "id_regla", "criterio", "tipo", "en_lista_luis",
        "dentro_periodo_precios", "origen",
        "ventana_inicio_ut", "ventana_fin_ut", "regla_inicio_ut", "regla_fin_ut",
        "dst_min_nT", "dst_min_ut", "dst_max_nT", "ae_max_nT", "ae_max_ut", "ae_min_nT",
        "horas_dst_le_200", "horas_ae_ge_1000",
        "afectacion_inicio_utc", "divulgacion",
        "entidades_afectadas", "afectaciones_documentadas", "empresas_candidatas_luis",
        "fenomeno_documentado", "variables_fisicas_asociadas", "origen_variables", "usa_dst_o_ae",
    ]
    catalogo = catalogo[columnas].sort_values("dst_min_ut").reset_index(drop=True)
    catalogo.to_csv(SALIDA_CSV, index=False)
    escribir_vista_md(catalogo, len(reglas))
    print(catalogo[["id_episodio", "id_regla", "dst_min_nT", "ae_max_nT", "en_lista_luis",
                    "criterio"]].to_string(index=False))
    print(f"\n{len(catalogo)} episodios ({len(reglas)} por umbral físico, "
          f"{int(catalogo['en_lista_luis'].sum())} de las listas de Luis) en "
          f"{SALIDA_CSV.relative_to(RAIZ)}")


def escribir_vista_md(catalogo: pd.DataFrame, n_reglas: int) -> None:
    """Vista resumida en markdown; la tabla completa es el CSV."""
    def texto(valor) -> str:
        if pd.isna(valor) or valor == "":
            return "—"
        if isinstance(valor, pd.Timestamp):
            return valor.strftime("%Y-%m-%d %H UT")
        if isinstance(valor, float):
            return f"{valor:.0f}"
        return str(valor).replace("|", "/")

    vista = [
        ("Episodio", "id_episodio"), ("Fecha del evento (día del Dst mín, UT)", "fecha_evento_ut"),
        ("Fecha documentada", "fecha_documentada"), ("IDs de Luis", "ids_luis"), ("Evento por umbral", "id_regla"),
        ("Criterio", "criterio"), ("Ventana de datos (UT)", None),
        ("Dst mín (nT)", "dst_min_nT"), ("Hora Dst mín", "dst_min_ut"), ("Dst máx (nT)", "dst_max_nT"),
        ("AE máx (nT)", "ae_max_nT"), ("Hora AE máx", "ae_max_ut"), ("AE mín (nT)", "ae_min_nT"),
        ("Entidades afectadas", "entidades_afectadas"), ("Empresas candidatas (Luis)", "empresas_candidatas_luis"),
        ("Variables físicas asociadas", "variables_fisicas_asociadas"),
    ]
    lineas = [
        "# Catálogo de episodios (tabla 18)",
        "",
        "Generado por `codigo/construir_catalogo.py`; no editar a mano. La tabla completa, con",
        "afectaciones, fechas de afectación y divulgación y más columnas, es",
        "`tabla_18_catalogo_episodios.csv`. Diccionario de columnas: `datos/eventos/README.md`.",
        "",
        f"{len(catalogo)} episodios: {n_reglas} cumplen el umbral físico (Dst <= -200 nT) en la serie",
        f"continua 1998-2026 y {int(catalogo['en_lista_luis'].sum())} vienen de las listas de Luis.",
        "",
        "| " + " | ".join(t for t, _ in vista) + " |",
        "|" + "---|" * len(vista),
    ]
    for _, fila in catalogo.iterrows():
        celdas = []
        for _, columna in vista:
            if columna is None:
                celdas.append(f"{fila['ventana_inicio_ut']:%Y-%m-%d} a {fila['ventana_fin_ut']:%Y-%m-%d}")
            else:
                celdas.append(texto(fila[columna]))
        lineas.append("| " + " | ".join(celdas) + " |")
    SALIDA_MD.write_text("\n".join(lineas) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
