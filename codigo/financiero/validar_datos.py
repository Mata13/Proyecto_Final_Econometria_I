"""Integridad, calidad y acciones corporativas sin alterar originales ni imputar."""

import json
import numpy as np
import pandas as pd

try:
    from . import descargar_datos as d
except ImportError:
    import descargar_datos as d


def cargar_originales():
    """Verifica los 56 archivos; deduplica reutilizaciones, nunca adquisiciones distintas."""
    adquisiciones = {}
    for r in d.vd.leer_csv(d.REGISTRO):
        if not r["ruta_archivo"]:
            continue
        anterior = adquisiciones.get(r["id_adquisicion"])
        if anterior and any(anterior[k] != r[k] for k in
                            ("sha256", "sha256_metadatos", "id_instrumento", "ruta_archivo", "ruta_metadatos")):
            raise ValueError("Reutilización con huellas o rutas discordantes")
        adquisiciones[r["id_adquisicion"]] = r
    datos, registros = {}, {}
    for r in adquisiciones.values():
        x = d.leer_original(r)
        clave = r["id_candidato"] or r["id_referencia"]
        if clave in datos:
            raise ValueError(f"Original ambiguo: {clave}")
        datos[clave], registros[clave] = x, r
    return datos, registros


def fechas_locales(x):
    """El sello diario es medianoche local, nunca la hora bursátil de cierre."""
    x = x.copy()
    idx = pd.DatetimeIndex(x.index)
    if idx.tz is None or str(idx.tz) != "America/New_York":
        raise ValueError("Falta zona horaria US explícita en original seleccionado")
    if not idx.equals(idx.normalize()):
        raise ValueError("Sello diario distinto de medianoche: revisar convención")
    x.index = idx.tz_localize(None).normalize()
    if not x.index.is_unique or not x.index.is_monotonic_increasing:
        raise ValueError("Fechas duplicadas o desordenadas; no se deduplican automáticamente")
    for col in ["Open", "High", "Low", "Close", "Adj Close", "Volume", "Dividends", "Stock Splits"]:
        if col not in x:
            raise ValueError(f"Falta columna {col}")
        # Un texto inesperado se diagnostica antes de cualquier conversión.
        num = pd.to_numeric(x[col], errors="coerce")
        if (x[col].notna() & num.isna()).any():
            raise ValueError(f"Dato no numérico en {col}")
        x[col] = num
    return x


def validar_identidad(cid, candidato, registro):
    meta = json.loads(d.resolver(registro["ruta_metadatos"]).read_text())["metadatos"]
    if (registro["estado_identidad"] != "verificada_preliminarmente"
            or meta.get("symbol") != candidato["ticker_b3"]
            or meta.get("currency") != "USD" or candidato["moneda_b3"] != "USD"
            or meta.get("instrumentType") != "EQUITY"):
        raise ValueError(f"Identidad o moneda discrepante: {cid}")
    inicio, fin = candidato["inicio_tramo_utilizable_b3"], candidato["fin_tramo_utilizable_b3"]
    if (inicio < (registro["inicio_identidad"] or inicio)
            or fin > (registro["fin_identidad"] or fin)):
        raise ValueError(f"Tramo fuera de identidad: {cid}")


def clasificar_fechas(x, sesiones, inicio, fin):
    """Incluye fines de semana/festivos y distingue fila ausente de precio inválido."""
    idx = pd.date_range(inicio, fin)
    y = x.reindex(idx)
    out = pd.DataFrame(index=idx)
    out.index.name = "fecha_sesion"
    out["es_sesion"] = idx.isin(sesiones.index)
    out["fila_disponible"] = idx.isin(x.index)
    out["precio_valido"] = (np.isfinite(y[["Close", "Adj Close"]]).all(axis=1)
                             & y[["Close", "Adj Close"]].gt(0).all(axis=1))
    out["estado"] = np.select(
        [~out.es_sesion & (idx.dayofweek >= 5), ~out.es_sesion,
         ~out.fila_disponible, y[["Close", "Adj Close"]].isna().any(axis=1),
         ~out.precio_valido],
        ["fin_de_semana", "festivo_o_cierre_extraordinario", "sesion_sin_fila",
         "sesion_precio_faltante", "sesion_precio_invalido"], default="sesion_valida")
    # Indicios, sin exclusión ni corrección por OHLC, volumen o precio repetido.
    out["fuera_calendario_con_precio"] = ~out.es_sesion & out.precio_valido
    out["volumen_cero"] = y.Volume.eq(0)
    out["cierre_repetido"] = y.Close.eq(x.Close.shift(1).reindex(idx))
    out["posible_arrastre"] = out.volumen_cero & out.cierre_repetido
    eps = 1e-8
    out["inconsistencia_ohlc"] = ((y.Low > y.High + eps) | (y.Open > y.High + eps)
        | (y.Close > y.High + eps) | (y.Open < y.Low - eps) | (y.Close < y.Low - eps))
    return out


def revisar_acciones(x, sesiones):
    """Diagnóstico local de ajustes; no representa certificación de retorno total.

    Adj/Close suele cambiar por dividendos, no por splits ya incorporados a OHLC.
    Compara el cociente con 1/(1-D/Close_previo), tolerancia relativa 5e-6;
    los desacuerdos son alertas preservadas, nunca correcciones automáticas.
    """
    y = x.reindex(sesiones.index)
    factor = y["Adj Close"] / y.Close
    salto = factor / factor.shift(1)
    esperado = 1 / (1 - y.Dividends / y.Close.shift(1))
    accion = y.Dividends.fillna(0).ne(0) | y["Stock Splits"].fillna(0).ne(0)
    cambio = (salto - 1).abs().gt(5e-6)
    alerta = salto.notna() & ~pd.Series(np.isclose(salto, esperado, rtol=5e-6, atol=0), index=y.index)
    out = pd.DataFrame({"dividendo": y.Dividends, "split_registrado": y["Stock Splits"],
        "factor_adj_close": factor, "razon_factor": salto,
        "razon_factor_dividendo_esperada": esperado, "alerta_factor": alerta,
        "accion_registrada": accion, "cambio_factor": cambio})
    return out.loc[accion | cambio | alerta]


def verificar_huellas_finales(registros):
    for r in registros.values():
        for ruta, sha in [("ruta_archivo", "sha256"), ("ruta_metadatos", "sha256_metadatos")]:
            if d.huella(d.resolver(r[ruta])) != r[sha]:
                raise ValueError("Original modificado durante ejecución")
