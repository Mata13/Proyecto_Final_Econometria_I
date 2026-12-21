"""Calendarios de acciones US; sólo reglas instaladas y evidencia local, sin red."""

from importlib.metadata import version
import inspect
import hashlib
from pathlib import Path

import exchange_calendars as xc
import pandas as pd

VERSION_REGLAS = "b3-us-2"
FUENTE_NYSE_HISTORICA = "https://www.ltadvisors.net/Info/research/closings.pdf"
FUENTE_SPY_TRASLADO = "https://www.sec.gov/Archives/edgar/data/884394/000095012309003326/y01192be485bpos.htm"
# XNAS/NASDAQ y NYSE American/Arca son alias XNYS en esta biblioteca.
# Se declara el mercado del instrumento sin inventar calendarios independientes.
MERCADOS = {
    "NYSE": "XNYS", "Nasdaq": "NASDAQ", "NYSE Arca": "NYSE",
    "Nasdaq (antes NYSE American)": "NASDAQ",
    "Nasdaq (antes NYSE)": "NASDAQ",
}
CIERRES_EXTRAORDINARIOS = {
    "2025-01-09": {
        "motivo": "Duelo nacional por Jimmy Carter; cierre de acciones US",
        "evidencia_local": "datos/bursatiles/auditoria_calidad.md#R13",
        "fuente": "https://nasdaqtrader.com/TraderNews.aspx?id=ECA2024-632",
    }
}


def calendario(mercado, inicio, fin):
    """Horas previstas de cierre, con DST y sesiones abreviadas de XNYS.

    No reconstruye la última transacción de cada valor ni suspensiones individuales.
    No se infieren sesiones a partir de los precios disponibles.
    """
    if mercado not in MERCADOS:
        raise ValueError(f"Mercado sin calendario autorizado: {mercado}")
    cal = xc.get_calendar(MERCADOS[mercado], start=inicio, end=fin)
    x = cal.schedule.loc[inicio:fin, ["close"]].copy()
    x.index = pd.DatetimeIndex(x.index).tz_localize(None).normalize()
    x.index.name = "fecha_sesion"
    x = x.drop(index=pd.to_datetime(list(CIERRES_EXTRAORDINARIOS)), errors="ignore")
    x = x.rename(columns={"close": "cierre_utc"})
    x["cierre_utc"] = pd.to_datetime(x.cierre_utc, utc=True)
    # El documento histórico de NYSE (revisado a noviembre 2008), p. 21,
    # registra el cierre efectivo anticipado, omitido por exchange_calendars.
    if mercado == "NYSE" and pd.Timestamp("2005-06-01") in x.index:
        x.loc["2005-06-01", "cierre_utc"] = pd.Timestamp("2005-06-01T19:56:00Z")
    x["cierre_certificado_calendario"] = True
    x["observacion_calendario"] = "reglas de calendario; no certifica última transacción del valor"
    if mercado == "NYSE Arca":
        # SPY cotizaba en AMEX antes del traslado de 2009-02-24. Las dos
        # bibliotecas no dan un calendario AMEX independiente. Ante la
        # interrupción específica NYSE de 2005, no atribuir sin evidencia
        # el cierre NYSE ni el ordinario al precio diario SPY de AMEX.
        if pd.Timestamp("2005-06-01") in x.index:
            x.loc["2005-06-01", "cierre_utc"] = pd.NaT
            x.loc["2005-06-01", "cierre_certificado_calendario"] = False
            x.loc["2005-06-01", "observacion_calendario"] = "SPY/AMEX: cierre efectivo pendiente de corroboración en interrupción NYSE"
    x["sesion_abreviada"] = x.cierre_utc.dt.tz_convert("America/New_York").dt.hour.lt(16)
    x["posicion_sesion"] = range(len(x))
    return x


def metadatos_calendario():
    cal = xc.get_calendar("XNYS")
    fuente = Path(inspect.getfile(type(cal)))
    import exchange_calendars.us_holidays as holidays
    archivos = [fuente, Path(inspect.getfile(holidays))]
    import zoneinfo
    return {
        "biblioteca": "exchange_calendars", "version": version("exchange_calendars"),
        "reglas_locales": VERSION_REGLAS, "zona": "America/New_York",
        "alias_mercados": MERCADOS, "excepciones": CIERRES_EXTRAORDINARIOS,
        "excepciones_horarias": {
            "1999-12-31": {"tratamiento": "conservar 13:00 ET de XNYS; PMC 4.4.0 discrepa", "fuente": FUENTE_NYSE_HISTORICA, "pagina": 19},
            "2005-06-01": {"NYSE": "19:56:00Z", "Nasdaq": "20:00:00Z según regla ordinaria",
                "SPY_AMEX": "no certificado; excluir enlaces adyacentes sin puentear",
                "fuente_NYSE": FUENTE_NYSE_HISTORICA, "pagina": 21, "fuente_traslado_SPY": FUENTE_SPY_TRASLADO},
        },
        "fuentes_codigo": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in archivos},
        "fuente_versionada": f"https://github.com/gerrymanoim/exchange_calendars/tree/{version('exchange_calendars')}",
        "tzdata_paquete": version("tzdata"), "rutas_zoneinfo": list(zoneinfo.TZPATH),
        "limitaciones": [
            "Horarios programados; no son una cinta de últimas transacciones ni cierres específicos de cada valor.",
            "Alias US comparten reglas XNYS; historia de traslados de GSAT/EXC no certificada sesión a sesión.",
            "SPY/AMEX en 2005-06-01 no tiene cierre corroborado: precio conservado, dos enlaces por empresa no elegibles.",
            "Las reglas históricas no equivalen a verificación contra todos los avisos originales de bolsa.",
            "La excepción Carter se añade de forma idempotente a la biblioteca instalada; no se descargan calendarios.",
        ],
    }


def comprobar_compatibilidad(empresa, spy):
    """Exige mismas sesiones y ambos extremos UTC; no alinea sólo fechas civiles."""
    if not empresa.index.equals(spy.index) or not empresa.cierre_utc.equals(spy.cierre_utc):
        raise ValueError("Calendarios empresa/SPY incompatibles: revisar antes de procesar")


def iso_utc(x):
    if pd.isna(x):
        return ""
    return pd.Timestamp(x).tz_convert("UTC").isoformat().replace("+00:00", "Z")
