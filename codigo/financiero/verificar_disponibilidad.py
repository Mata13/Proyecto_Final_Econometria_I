"""Diagnóstico diario de Yahoo Finance; guarda metadatos, nunca precios.

Las decisiones de identidad están en instrumentos_proveedores.csv. El inventario
documental es la fuente de episodios; no se interpreta id_candidato como ticker.
"""

import argparse
import calendar
import csv
import hashlib
import json
import re
import time
import unicodedata
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
CANDIDATOS = RAIZ / "docs/investigacion_empresas_candidatas/empresas_candidatas.csv"
MAPA = Path(__file__).with_name("instrumentos_proveedores.csv")
SALIDA = RAIZ / "datos/bursatiles/inventario_disponibilidad.csv"
CACHE = RAIZ / "datos/bursatiles/.cache"
ESQUEMA = 1
PARAMETROS = dict(interval="1d", auto_adjust=False, back_adjust=False, actions=True,
                  repair=False, keepna=True, prepost=False, rounding=False,
                  raise_errors=True, timeout=20)
CAMPOS = [
    "id_registro", "id_candidato", "empresa", "instrumento", "ticker_proveedor",
    "mercado", "moneda", "proveedor", "metodo_acceso", "url_fuente",
    "frecuencia", "inicio_solicitado", "fin_solicitado", "fin_api_exclusivo",
    "primera_observacion", "ultima_observacion", "numero_observaciones",
    "numero_filas_respuesta", "filas_sin_cierre", "fechas_duplicadas",
    "primera_observacion_identidad", "ultima_observacion_identidad",
    "observaciones_identidad", "variables_disponibles", "conteos_no_nulos",
    "precios_ajustados", "acciones_corporativas", "cobertura_eventos",
    "estado_identidad", "estado_disponibilidad", "estado_consulta", "tipo_error",
    "acceso", "redistribucion", "fecha_consulta", "version_yfinance",
    "parametros_consulta", "metadatos_proveedor", "url_identidad",
    "limitaciones", "observaciones",
    "accion_ejecucion", "fecha_revision",
]


def leer_csv(ruta):
    with Path(ruta).open(encoding="utf-8-sig", newline="") as archivo:
        return list(csv.DictReader(archivo))


def guardar_csv(ruta, filas):
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_suffix(".tmp")
    with temporal.open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows({k: fila.get(k, "") for k in CAMPOS} for fila in filas)
    temporal.replace(ruta)


def json_texto(objeto):
    return json.dumps(objeto, ensure_ascii=False, sort_keys=True)


def normalizar(texto):
    return "".join(c for c in unicodedata.normalize("NFKD", texto.lower())
                   if c.isalnum())


def intervalo_fecha(texto):
    """Expande sólo para buscar observaciones; conserva precisión en el resultado."""
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", texto):
        return date.fromisoformat(texto), date.fromisoformat(texto)
    if re.fullmatch(r"\d{4}-\d{2}", texto):
        anio, mes = map(int, texto.split("-"))
        return date(anio, mes, 1), date(anio, mes, calendar.monthrange(anio, mes)[1])
    if re.fullmatch(r"\d{4}", texto):
        return date(int(texto), 1, 1), date(int(texto), 12, 31)
    raise ValueError(f"Fecha documental no reconocida: {texto}")


def extraer_eventos(texto):
    eventos = []
    for bloque in texto.split(" | "):
        if "=" not in bloque:
            continue
        identificador, fechas = bloque.split("=", 1)
        for tramo in fechas.split(","):
            extremos = tramo.split("/")
            inicio = intervalo_fecha(extremos[0])[0]
            fin = intervalo_fecha(extremos[-1])[1]
            eventos.append((identificador, tramo, inicio, fin))
    return eventos


def cobertura_eventos(texto, fechas, instrumento, inicio, fin, margen=7):
    """Evidencia ±7 días calendario; nunca decide sesiones faltantes o alineación."""
    resultado = []
    minimo = date.fromisoformat(instrumento["inicio_identidad"]) if instrumento["inicio_identidad"] else None
    maximo = date.fromisoformat(instrumento["fin_identidad"]) if instrumento["fin_identidad"] else None
    for identificador, original, a, b in extraer_eventos(texto):
        fila = dict(evento=identificador, fecha_documental=original)
        if (minimo and b < minimo) or (maximo and a > maximo):
            fila["estado"] = ("fuera_tramo_consultado_continuidad_pendiente"
                              if instrumento["estado_identidad_base"] == "continuidad_pendiente"
                              else "no_elegible_identidad")
        elif b < inicio or a > fin:
            fila["estado"] = "fuera_periodo_solicitado"
        elif fechas is None:
            fila["estado"] = "sin_comprobacion"
        else:
            antes = [d for d in fechas if a - timedelta(days=margen) <= d < a]
            durante = [d for d in fechas if a <= d <= b]
            despues = [d for d in fechas if b < d <= b + timedelta(days=margen)]
            fila.update(antes=len(antes), durante=len(durante), despues=len(despues),
                        anterior_cercana=max(antes).isoformat() if antes else "",
                        posterior_cercana=min(despues).isoformat() if despues else "",
                        estado="observaciones_cercanas" if antes or durante or despues else "sin_observaciones_cercanas")
            if a < inicio or b > fin or (minimo and a < minimo) or (maximo and b > maximo):
                fila["estado"] += "_intervalo_parcial"
        resultado.append(fila)
    return resultado or [{"estado": "sin_evento_fechado"}]


def clasificar_error(error):
    nombre, mensaje = type(error).__name__, str(error).lower()
    if "ratelimit" in nombre.lower() or any(s in mensaje for s in ("429", "too many requests", "rate limit", "403", "401", "unauthorized", "forbidden")):
        return "restriccion_proveedor"
    if any(s in mensaje for s in ("resolve", "dns", "connect", "timeout", "timed out", "ssl", "certificate", "curl: (6)", "curl: (7)")):
        return "conexion"
    if "tzmissing" in nombre.lower():
        return "identificacion_o_metadatos_no_resueltos"
    if "pricesmissing" in nombre.lower():
        return "ausencia_aparente_cobertura"
    return "otro_error_consulta"


def resumir_serie(datos, metadatos):
    """No devuelve niveles de precios. Filas sin Close no son observaciones."""
    validas = datos.loc[datos["Close"].notna()] if "Close" in datos else datos.iloc[:0]
    fechas = sorted(set(x.date().isoformat() for x in validas.index))
    claves = ["symbol", "longName", "shortName", "exchangeName", "fullExchangeName",
              "currency", "instrumentType", "firstTradeDate", "exchangeTimezoneName"]
    return dict(estado="recuperada" if len(validas) else "vacia_no_concluyente",
                fechas=fechas, numero_observaciones=len(validas),
                numero_filas_respuesta=len(datos), filas_sin_cierre=len(datos) - len(validas),
                fechas_duplicadas=len(validas) - len(fechas),
                variables=list(datos.columns),
                no_nulos={str(c): int(datos[c].notna().sum()) for c in datos},
                acciones={c: int((datos[c].fillna(0) != 0).sum())
                          for c in ("Dividends", "Stock Splits", "Capital Gains") if c in datos},
                metadatos={k: metadatos[k] for k in claves if k in metadatos})


def consultar_yahoo(ticker, inicio, fin, cache=CACHE, refrescar=False):
    import yfinance as yf

    parametros = dict(PARAMETROS, start=inicio.isoformat(), end=(fin + timedelta(days=1)).isoformat())
    clave = hashlib.sha256(json_texto([ESQUEMA, yf.__version__, ticker, parametros]).encode()).hexdigest()
    cache = Path(cache)
    cache.mkdir(parents=True, exist_ok=True)
    archivo = cache / f"{clave}.json"
    if archivo.exists() and not refrescar:
        return json.loads(archivo.read_text(encoding="utf-8"))
    yf.set_tz_cache_location(str(cache / "yfinance"))
    resultado = dict(ticker_cache=ticker, fecha_consulta=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                     version=yf.__version__, parametros=parametros, fechas=None, metadatos={})
    try:
        objeto = yf.Ticker(ticker)
        datos = objeto.history(**parametros)
        # El método público puede hacer una solicitud auxiliar de metadatos.
        try:
            metadatos = objeto.get_history_metadata()
        except Exception as error:
            metadatos = {}
            resultado["error_metadatos"] = type(error).__name__
        resultado.update(resumir_serie(datos, metadatos))
    except Exception as error:
        resultado.update(estado="error_consulta", tipo_error=clasificar_error(error),
                         error=f"{type(error).__name__}: {str(error)[:500]}")
    temporal = archivo.with_suffix(".tmp")
    temporal.write_text(json_texto(resultado), encoding="utf-8")
    temporal.replace(archivo)
    return resultado


def leer_consulta_cache(ticker, inicio, fin, cache, version=None):
    """Lee resúmenes compatibles sin importar yfinance ni consultar la red."""
    parametros = dict(PARAMETROS, start=inicio.isoformat(), end=(fin + timedelta(days=1)).isoformat())
    compatibles = []
    for p in Path(cache).glob("*.json"):
        c = json.loads(p.read_text(encoding="utf-8"))
        if (c.get("ticker_cache") == ticker and c.get("parametros") == parametros
                and (version is None or c.get("version") == version)):
            compatibles.append(c)
    return max(compatibles, key=lambda c: c["fecha_consulta"]) if compatibles else None


def verificar_identidad(instrumento, metadatos):
    nombre = normalizar(metadatos.get("longName", "") + metadatos.get("shortName", ""))
    nombres = instrumento["nombres_esperados"].split("|")
    mercado = metadatos.get("exchangeName", "")
    mercados = instrumento["mercados_esperados"].split("|")
    comprobaciones = [bool(nombre) and any(normalizar(n) in nombre for n in nombres if n),
                     mercado in mercados, metadatos.get("currency") == instrumento["moneda"],
                     metadatos.get("symbol", "").upper() == instrumento["ticker_proveedor"].upper(),
                     metadatos.get("instrumentType") == "EQUITY"]
    if all(comprobaciones):
        if instrumento["estado_identidad_base"] == "continuidad_pendiente":
            return "emisor_actual_verificado_continuidad_pendiente"
        return "verificada_preliminarmente"
    return "pendiente_o_discrepante"


def diagnosticar(candidatos=None, inicio="1997-01-01", fin="2026-08-01",
                 ruta_candidatos=CANDIDATOS, ruta_mapa=MAPA, salida=SALIDA,
                 cache=CACHE, refrescar=False, solo_cache=False, alternativas=False):
    """Devuelve filas del subconjunto y conserva otras filas existentes en salida.

    solo_cache permite regenerar el inventario sin red, incluso sin yfinance.
    Los errores también se conservan; refrescar fuerza una nueva comprobación.
    """
    inicio, fin = date.fromisoformat(inicio), date.fromisoformat(fin)
    if inicio > fin:
        raise ValueError("El inicio debe ser anterior o igual al fin")
    empresas = {x["id_candidato"]: x for x in leer_csv(ruta_candidatos)}
    elegidos = set(empresas) if candidatos is None else set(candidatos)
    if elegidos - empresas.keys():
        raise ValueError(f"Candidatos desconocidos: {sorted(elegidos - empresas.keys())}")
    mapa = leer_csv(ruta_mapa)
    if len({x["id_registro"] for x in mapa}) != len(mapa):
        raise ValueError("id_registro duplicado en correspondencia")
    if set(empresas) - {x["id_candidato"] for x in mapa}:
        raise ValueError("Hay candidatos sin correspondencia explícita")
    anteriores = {f["id_registro"]: f for f in leer_csv(salida)} if Path(salida).exists() else {}
    parametros = dict(PARAMETROS, start=inicio.isoformat(), end=(fin + timedelta(days=1)).isoformat())
    for inst in mapa:
        previa = anteriores.get(inst["id_registro"])
        if inst["id_candidato"] in elegidos and previa and (
                previa["inicio_solicitado"] != inicio.isoformat()
                or previa["fin_solicitado"] != fin.isoformat()
                or (previa["parametros_consulta"] and json.loads(previa["parametros_consulta"]) != parametros)):
            raise ValueError("Periodo/parámetros distintos: utilice un inventario independiente con salida/--salida")
    filas, consultas = [], {}
    for instrumento in mapa:
        candidato = instrumento["id_candidato"]
        if candidato not in elegidos:
            continue
        empresa = empresas[candidato]
        fila = {k: instrumento.get(k, "") for k in CAMPOS}
        fila.update(empresa=empresa["empresa"], frecuencia="diaria", inicio_solicitado=inicio.isoformat(),
                    fin_solicitado=fin.isoformat(), fin_api_exclusivo=(fin + timedelta(days=1)).isoformat(),
                    estado_identidad=instrumento["estado_identidad_base"],
                    url_fuente=instrumento["url_fuente"], observaciones=instrumento["notas"],
                    fecha_consulta=datetime.now(timezone.utc).isoformat(timespec="seconds"))
        fechas = None
        consultar = instrumento["consultar"] == "si" or (alternativas and instrumento["consultar"] == "alternativa")
        accion = "omitida"
        if consultar and not solo_cache:
            ticker = instrumento["ticker_proveedor"]
            from importlib.metadata import version
            reutilizada = ticker in consultas or (not refrescar and leer_consulta_cache(
                ticker, inicio, fin, cache, version("yfinance")) is not None)
            if ticker not in consultas:
                consultas[ticker] = consultar_yahoo(ticker, inicio, fin, cache, refrescar)
                print(f"{ticker}: {consultas[ticker]['estado']}", flush=True)
                time.sleep(0.5)
            consulta = consultas[ticker]
            accion = "reutilizada" if reutilizada else ("error_consulta_nueva" if consulta["estado"] == "error_consulta" else "consulta_nueva")
        elif consultar and solo_cache:
            # Consultar la misma clave mediante un lector local, sin importar yfinance.
            consulta = leer_consulta_cache(instrumento["ticker_proveedor"], inicio, fin, cache)
            accion = "reutilizada" if consulta else "sin_cache"
        else:
            consulta = None
        revision = datetime.now(timezone.utc).isoformat(timespec="seconds")
        previa = anteriores.get(instrumento["id_registro"])
        if consulta is None and previa:
            # Omitir/reproducir sin caché no equivale a obtener evidencia nueva.
            fila = dict(previa, accion_ejecucion=accion, fecha_revision=revision)
            filas.append(fila)
            continue
        fila.update(accion_ejecucion=accion, fecha_revision=revision)
        if consulta:
            metadatos = consulta.get("metadatos", {})
            fila.update(estado_consulta=consulta["estado"], tipo_error=consulta.get("tipo_error", ""),
                        fecha_consulta=consulta["fecha_consulta"], version_yfinance=consulta["version"],
                        parametros_consulta=json_texto(consulta["parametros"]),
                        metadatos_proveedor=json_texto(metadatos))
            fila["estado_disponibilidad"] = consulta["estado"]
            if consulta.get("error"):
                fila["limitaciones"] += " | " + consulta["error"]
            if consulta["estado"] == "recuperada":
                fila["estado_identidad"] = verificar_identidad(instrumento, metadatos)
                todas = [date.fromisoformat(d) for d in consulta["fechas"]]
                fechas = [d for d in todas if (not instrumento["inicio_identidad"] or d.isoformat() >= instrumento["inicio_identidad"])
                          and (not instrumento["fin_identidad"] or d.isoformat() <= instrumento["fin_identidad"])]
                for campo in ["numero_observaciones", "numero_filas_respuesta", "filas_sin_cierre", "fechas_duplicadas"]:
                    fila[campo] = consulta[campo]
                fila.update(primera_observacion=min(todas).isoformat(), ultima_observacion=max(todas).isoformat(),
                            primera_observacion_identidad=min(fechas).isoformat() if fechas else "",
                            ultima_observacion_identidad=max(fechas).isoformat() if fechas else "",
                            observaciones_identidad=len(fechas), variables_disponibles=" | ".join(consulta["variables"]),
                            conteos_no_nulos=json_texto(consulta["no_nulos"]),
                            precios_ajustados="Adj Close separado; OHLC sin autoajuste; Yahoo puede incorporar splits en OHLC" if consulta["no_nulos"].get("Adj Close", 0) else "no_comprobado",
                            acciones_corporativas=json_texto(consulta["acciones"]))
                if fila["estado_identidad"] != "verificada_preliminarmente":
                    fila["estado_disponibilidad"] = "recuperada_identidad_pendiente"
                elif not fechas or min(fechas) > inicio + timedelta(days=7) or max(fechas) < fin - timedelta(days=7):
                    fila["estado_disponibilidad"] = "recuperada_cobertura_parcial"
                else:
                    fila["estado_disponibilidad"] = "recuperada_identidad_verificada"
        else:
            fila.update(estado_consulta="no_consultada", estado_disponibilidad=instrumento["estado_sin_consulta"])
        eventos = cobertura_eventos(empresa["fechas_eventos"], fechas, instrumento, inicio, fin)
        if fila["estado_identidad"] == "pendiente_o_discrepante":
            for evento in eventos:
                if evento["estado"].startswith("observaciones_cercanas"):
                    evento["estado"] = "observaciones_instrumento_identidad_pendiente"
        fila["cobertura_eventos"] = json_texto(eventos)
        # La no elegibilidad no borra la evidencia de una consulta exitosa o fallida.
        if all(e["estado"] == "no_elegible_identidad" for e in eventos):
            fila["estado_disponibilidad"] = "no_elegible_eventos_documentados"
        if any(e["estado"].startswith("sin_observaciones_cercanas") for e in eventos) and fila["estado_disponibilidad"] == "recuperada_identidad_verificada":
            fila["estado_disponibilidad"] = "recuperada_cobertura_parcial"
        filas.append(fila)
    nuevas = {f["id_registro"]: f for f in filas}
    anteriores.update(nuevas)
    guardar_csv(salida, list(anteriores.values()))
    return filas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidatos", nargs="+", help="IDs separados por espacios; omitir para todos")
    parser.add_argument("--inicio", default="1997-01-01")
    parser.add_argument("--fin", default="2026-08-01", help="Inclusivo; Yahoo recibe el día siguiente")
    parser.add_argument("--salida", type=Path, default=SALIDA)
    parser.add_argument("--cache", type=Path, default=CACHE)
    parser.add_argument("--refrescar", action="store_true", help="Reconsultar también errores previos")
    parser.add_argument("--solo-cache", action="store_true", help="Regenerar sin acceso a red")
    parser.add_argument("--alternativas", action="store_true", help="Consultar también cotizaciones alternativas")
    args = parser.parse_args()
    if args.refrescar and args.solo_cache:
        parser.error("--refrescar y --solo-cache son incompatibles")
    filas = diagnosticar(**vars(args))
    print(f"{len(filas)} registros; {len(set(f['id_candidato'] for f in filas))} candidatos; salida: {args.salida}")


if __name__ == "__main__":
    main()
