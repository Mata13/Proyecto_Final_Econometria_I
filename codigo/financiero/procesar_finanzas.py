"""Construcción financiera B3 local, sin red, estimación ni cambios de selección."""

import argparse
import json
import platform
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pandas as pd

try:
    from . import validar_datos as v, calendarios as cal
except ImportError:
    import validar_datos as v
    import calendarios as cal

RAIZ = v.d.RAIZ
LOCAL = RAIZ / "datos/bursatiles/procesados_locales"
PUBLICO = RAIZ / "resultados/financiero"
INVENTARIO = RAIZ / "docs/investigacion_empresas_candidatas/empresas_candidatas.csv"
CONTRATO = ["id_candidato", "fecha_sesion", "cierre_anterior_utc", "cierre_utc"]
TRAMOS = {
    "PEG": "1998-01-02", "IRDM": "2009-09-29", "GSAT": "2006-11-02",
    "DE": "1998-01-02", "HAL": "1998-01-02", "SLB": "1998-01-02",
    "RTX": "2022-09-14", "EXC": "2022-02-03", "TRMB": "1998-01-02",
}


def construir_intervalos(cid, x, spy, sesiones, sesiones_spy):
    """Reindexa ANTES de desplazar: una sesión inválida rompe sus dos enlaces."""
    if not sesiones.index.equals(sesiones_spy.index):
        raise ValueError("Sesiones de empresa y SPY distintas; requiere revisión")
    idx = sesiones.index
    a, b = x.reindex(idx), spy.reindex(idx)
    va = np.isfinite(a[["Close", "Adj Close"]]).all(axis=1) & a[["Close", "Adj Close"]].gt(0).all(axis=1)
    vb = np.isfinite(b[["Close", "Adj Close"]]).all(axis=1) & b[["Close", "Adj Close"]].gt(0).all(axis=1)
    horas_compatibles = (sesiones.cierre_utc.notna() & sesiones_spy.cierre_utc.notna()
        & sesiones.cierre_utc.eq(sesiones_spy.cierre_utc)
        & sesiones.cierre_certificado_calendario & sesiones_spy.cierre_certificado_calendario)
    ok = va & vb & horas_compatibles
    elegible = ok & ok.shift(1, fill_value=False)
    s = sesiones.cierre_utc
    out = pd.DataFrame({"id_candidato": cid, "fecha_sesion": idx.strftime("%Y-%m-%d"),
        "cierre_anterior_utc": s.shift(1), "cierre_utc": s,
        "fecha_sesion_anterior": pd.Series(idx, index=idx).shift(1).dt.strftime("%Y-%m-%d"),
        "posicion_sesion": sesiones.posicion_sesion,
        "precio_adj_anterior_empresa": a["Adj Close"].shift(1),
        "precio_adj_empresa": a["Adj Close"],
        "precio_adj_anterior_spy": b["Adj Close"].shift(1), "precio_adj_spy": b["Adj Close"],
        "sesion_abreviada": sesiones.sesion_abreviada,
        "sesion_anterior_abreviada": sesiones.sesion_abreviada.shift(1, fill_value=False)})
    # Sólo se calculan logaritmos tras validar ambos extremos; ninguna reparación.
    out = out.loc[elegible].copy()
    out["r_empresa_pct"] = 100 * (np.log(out.precio_adj_empresa) - np.log(out.precio_adj_anterior_empresa))
    out["r_spy_pct"] = 100 * (np.log(out.precio_adj_spy) - np.log(out.precio_adj_anterior_spy))
    out["duracion_horas"] = (out.cierre_utc - out.cierre_anterior_utc).dt.total_seconds() / 3600
    for col in ["cierre_anterior_utc", "cierre_utc"]:
        out[col] = out[col].map(cal.iso_utc)
    razones = pd.DataFrame(index=idx)
    razones.index.name = "fecha_sesion"
    razones["empresa_actual_valida"], razones["spy_actual_valido"] = va, vb
    razones["empresa_anterior_valida"] = va.shift(1, fill_value=False)
    razones["spy_anterior_valido"] = vb.shift(1, fill_value=False)
    razones["elegible"] = elegible
    razones["cierres_actuales_compatibles"] = horas_compatibles
    razones["cierres_anteriores_compatibles"] = horas_compatibles.shift(1, fill_value=False)
    razones["motivo"] = [
        "sin_cierre_anterior_dentro_tramo" if i == 0 else " | ".join(
            nombre for nombre, pasa in [
                ("empresa_actual_invalida_o_ausente", va.iloc[i]),
                ("empresa_anterior_invalida_o_ausente", va.iloc[i-1]),
                ("spy_actual_invalido_o_ausente", vb.iloc[i]),
                ("spy_anterior_invalido_o_ausente", vb.iloc[i-1]),
                ("cierre_actual_incompatible_o_no_certificado", horas_compatibles.iloc[i]),
                ("cierre_anterior_incompatible_o_no_certificado", horas_compatibles.iloc[i-1])] if not pasa) or "elegible"
        for i in range(len(idx))]
    return out.reset_index(drop=True), razones


def verificar_contrato(x):
    if list(x.columns) != CONTRATO or x.empty:
        raise ValueError("Contrato vacío o con columnas distintas")
    if x.duplicated(["id_candidato", "fecha_sesion"]).any() or x.isna().any().any():
        raise ValueError("Contrato con claves duplicadas o valores ausentes")
    for col in CONTRATO[2:]:
        if not x[col].str.endswith("Z").all():
            raise ValueError("Contrato requiere UTC explícito")
    if not (pd.to_datetime(x.cierre_utc, utc=True) > pd.to_datetime(x.cierre_anterior_utc, utc=True)).all():
        raise ValueError("Intervalo no positivo")


def guardar_json(ruta, valor):
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    temporal.write_text(json.dumps(valor, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    temporal.replace(ruta)


def guardar_csv_publico(x, ruta):
    """Reemplazo atómico: Claude nunca debe leer un contrato a medio escribir."""
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    x.to_csv(temporal, index=False, lineterminator="\n", date_format="%Y-%m-%d")
    temporal.replace(ruta)


def ejecutar():
    """Destinos deliberadamente fijos para no publicar derivados por error de CLI."""
    LOCAL.mkdir(parents=True, exist_ok=True)
    PUBLICO.mkdir(parents=True, exist_ok=True)
    originales, registros = v.cargar_originales()
    historico = json.loads((RAIZ / "resultados/seleccion_b3_validacion.json").read_text())
    huellas_historicas = {r["id_adquisicion"]: (r["sha256"], r["sha256_metadatos"])
                          for r in historico["originales"]}
    huellas_actuales = {r["id_adquisicion"]: (r["sha256"], r["sha256_metadatos"])
                        for r in registros.values()}
    if huellas_historicas != huellas_actuales:
        raise ValueError("Adquisiciones distintas de las verificadas en selección B3")
    candidatos = [r for r in v.d.vd.leer_csv(INVENTARIO) if r["decision_b3"].startswith("Seleccionado")]
    if {r["id_candidato"] for r in candidatos} != set(TRAMOS) or len(candidatos) != 9:
        raise ValueError("Universo distinto del acuerdo: consultar antes de continuar")
    if sum(int(c["pares_consecutivos_potenciales_b3"]) for c in candidatos) != 47230:
        raise ValueError("Cambió la referencia de 47,230 pares: revisar selección")
    spy = v.fechas_locales(originales["SPY"])
    rs = registros["SPY"]
    ms = json.loads(v.d.resolver(rs["ruta_metadatos"]).read_text())["metadatos"]
    if ms.get("symbol") != "SPY" or ms.get("currency") != "USD" or ms.get("instrumentType") != "ETF":
        raise ValueError("Identidad SPY discrepante")
    global_cal = cal.calendario("NYSE Arca", "1998-01-02", "2026-07-31")
    productos, coberturas, estados, acciones, exclusiones = [], [], [], [], []
    serie_spy = None
    for c in candidatos:
        cid = c["id_candidato"]
        inicio, fin = c["inicio_tramo_utilizable_b3"], c["fin_tramo_utilizable_b3"]
        if inicio != TRAMOS[cid] or fin != "2026-07-31":
            raise ValueError(f"Cambió el recorte acordado {cid}; consultar")
        r = registros[cid]
        v.validar_identidad(cid, c, r)
        x = v.fechas_locales(originales[cid]).loc[inicio:fin]
        sesiones = cal.calendario(c["mercado_b3"], inicio, fin)
        sp = global_cal.loc[inicio:fin]
        diag = v.clasificar_fechas(x, sesiones, inicio, fin)
        diag.insert(0, "id_candidato", cid)
        estados.append(diag.reset_index())
        if diag.fuera_calendario_con_precio.any():
            raise ValueError(f"{cid}: precio fuera de calendario; revisar excepción antes de excluir")
        ac = v.revisar_acciones(x, sesiones)
        ac.insert(0, "id_candidato", cid)
        acciones.append(ac.reset_index(names="fecha_sesion"))
        out, motivos = construir_intervalos(cid, x, spy, sesiones, sp)
        motivos.insert(0, "id_candidato", cid)
        exclusiones.append(motivos.reset_index())
        for etiqueta, registro in [("empresa", r), ("spy", rs)]:
            for k in ["id_adquisicion", "id_instrumento", "sha256", "sha256_metadatos"]:
                out[f"{k}_{etiqueta}"] = registro[k]
        out["mercado_empresa"] = c["mercado_b3"]
        out["mercado_spy"] = "NYSE Arca"
        out["moneda"] = "USD"
        out["version_calendario"] = version("exchange_calendars")
        out["version_reglas"] = cal.VERSION_REGLAS
        out["inicio_tramo"], out["fin_tramo"] = inicio, fin
        productos.append(out)
        conteos = diag.estado.value_counts().to_dict()
        coberturas.append({"id_candidato": cid, "inicio_tramo": inicio, "fin_tramo": fin,
            "sesiones_esperadas": len(sesiones), "pares_potenciales_previos": int(c["pares_consecutivos_potenciales_b3"]),
            "intervalos_elegibles": len(out), "diferencia": len(out)-int(c["pares_consecutivos_potenciales_b3"]),
            "sesiones_abreviadas": int(sesiones.sesion_abreviada.sum()),
            "sesiones_sin_fila": conteos.get("sesion_sin_fila", 0),
            "sesiones_precio_faltante": conteos.get("sesion_precio_faltante", 0),
            "sesiones_precio_invalido": conteos.get("sesion_precio_invalido", 0),
            "enlaces_excluidos_horario": int(motivos.motivo.str.contains("incompatible_o_no_certificado").sum()),
            "inconsistencias_ohlc": int(diag.inconsistencia_ohlc.sum()),
            "posibles_arrastres": int(diag.posible_arrastre.sum()),
            "acciones_registradas": int(ac.accion_registrada.sum()),
            "alertas_factor": int(ac.alerta_factor.sum())})
        if cid == "PEG":
            serie_spy, _ = construir_intervalos("SPY", spy, spy, global_cal, global_cal)
    base = pd.concat(productos, ignore_index=True)
    contrato = base[CONTRATO].copy()
    verificar_contrato(contrato)
    diag_spy = v.clasificar_fechas(spy, global_cal, "1998-01-02", "2026-07-31")
    if diag_spy.fuera_calendario_con_precio.any():
        raise ValueError("SPY con precio fuera de calendario")
    diag_spy.insert(0, "id_candidato", "SPY")
    estados.append(diag_spy.reset_index())
    ac_spy = v.revisar_acciones(spy.loc["1998-01-02":"2026-07-31"], global_cal)
    ac_spy.insert(0, "id_candidato", "SPY")
    acciones.append(ac_spy.reset_index(names="fecha_sesion"))
    # Revisiones especiales en productos LOCALES: no duplicar ningún split/dividendo.
    gsat = v.fechas_locales(originales["GSAT"])
    if not np.isclose(gsat.loc["2025-02-11", "Stock Splits"], 1/15, rtol=1e-12):
        raise ValueError("Split GSAT distinto del auditado")
    if (base.loc[base.id_candidato.eq("EXC"), "fecha_sesion_anterior"] < "2022-02-03").any():
        raise ValueError("Intervalo EXC cruza distribución excluida")
    if (base.loc[base.id_candidato.eq("RTX"), "fecha_sesion_anterior"] < "2022-09-14").any():
        raise ValueError("Intervalo RTX anterior al recorte")
    # Una sola observación SPY por intervalo, idéntica aunque se reutilice en varias empresas.
    grupos = base.groupby(["cierre_anterior_utc", "cierre_utc"]).r_spy_pct.nunique()
    if grupos.gt(1).any() or not np.isfinite(base[["r_empresa_pct", "r_spy_pct"]]).all().all():
        raise ValueError("Rendimientos SPY incompatibles o no finitos")
    base.to_csv(LOCAL / "base_financiera_b3.csv", index=False)
    serie_spy.to_csv(LOCAL / "serie_spy.csv", index=False)
    pd.concat(estados, ignore_index=True).to_csv(LOCAL / "clasificacion_fechas.csv", index=False)
    pd.concat(acciones, ignore_index=True).to_csv(LOCAL / "acciones_y_factores.csv", index=False)
    pd.concat(exclusiones, ignore_index=True).to_csv(LOCAL / "elegibilidad_sesiones.csv", index=False)
    detalles = {}
    for cid, fecha in [("GSAT", "2025-02-11"), ("EXC", "2022-02-02")]:
        x = v.fechas_locales(originales[cid])
        posicion = x.index.get_loc(fecha)
        anterior = x.iloc[posicion-1]
        actual = x.iloc[posicion]
        detalles[cid] = {"fecha": fecha, "split_registrado": float(actual["Stock Splits"]),
            "razon_adj_entre_observaciones": float(actual["Adj Close"] / anterior["Adj Close"]),
            "razon_close_entre_observaciones": float(actual.Close / anterior.Close),
            "tratamiento": "original sin modificar; sin aplicar factor adicional" if cid == "GSAT"
            else "fuera de tramo; no se certifica ni reconstruye distribución"}
    guardar_json(LOCAL / "revision_acciones_especiales.json", detalles)
    # Verificación final ANTES de publicar contrato y resumen de cobertura.
    v.verificar_huellas_finales(registros)
    guardar_csv_publico(contrato, PUBLICO / "intervalos_elegibles_b3.csv")
    guardar_csv_publico(pd.DataFrame(coberturas), PUBLICO / "cobertura_b3.csv")
    calendarios_export = []
    for mercado in ["NYSE", "Nasdaq", "NYSE Arca"]:
        ce = cal.calendario(mercado, "1998-01-02", "2026-07-31")
        ce["cierre_utc"] = ce.cierre_utc.map(cal.iso_utc)
        ce.insert(0, "mercado_calendario", mercado)
        calendarios_export.append(ce.reset_index())
    guardar_csv_publico(pd.concat(calendarios_export), PUBLICO / "calendario_sesiones_utc.csv")
    excluidas = pd.concat(exclusiones, ignore_index=True)
    guardar_csv_publico(excluidas.loc[~excluidas.elegible, ["id_candidato", "fecha_sesion", "motivo"]],
                       PUBLICO / "exclusiones_intervalos_b3.csv")
    fuentes = [INVENTARIO, v.d.REGISTRO, RAIZ / "codigo/financiero/instrumentos_proveedores.csv",
        RAIZ / "resultados/seleccion_b3_validacion.json",
        RAIZ / "resultados/tabla_16_serie_continua_dst_ae.csv",
        RAIZ / "datos/bursatiles/auditoria_calidad.md"]
    codigo = [Path(__file__), Path(v.__file__), Path(cal.__file__),
              Path(__file__).with_name("diagnostico_financiero.py")]
    publicos = [PUBLICO / n for n in ["intervalos_elegibles_b3.csv", "cobertura_b3.csv", "calendario_sesiones_utc.csv", "exclusiones_intervalos_b3.csv"]]
    guardar_json(PUBLICO / "validacion_financiera_b3.json", {
        "esquema": 1, "python": platform.python_version(),
        "versiones": {p: version(p) for p in ["pandas", "numpy", "exchange_calendars", "pytz", "tzdata"]},
        "calendario": cal.metadatos_calendario(), "originales_verificados": len(registros),
        "huellas_verificadas_antes_y_despues": 2*len(registros),
        "originales": [{k: r[k] for k in ["id_adquisicion", "id_instrumento", "ruta_archivo", "sha256", "ruta_metadatos", "sha256_metadatos"]} for r in registros.values()],
        "fuentes_sha256": {p.relative_to(RAIZ).as_posix(): v.d.huella(p) for p in fuentes+codigo},
        "productos_compartibles_sha256": {p.name: v.d.huella(p) for p in publicos},
        "productos_locales_sha256": {p.name: v.d.huella(p) for p in LOCAL.glob("*.csv")},
        "pares_potenciales_previos": 47230, "intervalos_elegibles": len(contrato),
        "diferencia": len(contrato)-47230, "cobertura": coberturas,
        "spy": {"sesiones_esperadas": len(global_cal), "intervalos": len(serie_spy),
            "sesiones_invalidas_o_ausentes": int((diag_spy.es_sesion & ~diag_spy.precio_valido).sum()),
            "acciones": len(ac_spy), "alertas_factor": int(ac_spy.alerta_factor.sum())},
        "sincronizacion": "ambos cierres UTC coinciden; falta validar y agregar las horas físicas",
        "exclusiones": "primer cierre de cada tramo; no puentear sesiones inválidas/ausentes ni cierres incompatibles/no certificados",
        "correcciones_imputaciones_filtros_por_magnitud": 0,
        "datos_derivados": "sólo en datos/bursatiles/procesados_locales/ excluido de Git",
    })
    print(f"{len(contrato):,} intervalos; diferencia {len(contrato)-47230:+d}; {2*len(registros)} huellas verificadas")
    return base


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    ejecutar()
