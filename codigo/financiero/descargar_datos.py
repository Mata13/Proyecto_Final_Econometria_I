"""Adquisición diaria local de Yahoo; sin red hasta documentar permiso aplicable.

Conserva íntegro el DataFrame de history, no el cuerpo HTTP anterior a yfinance.
No calcula rendimientos, recorta identidades ni modifica precios/monedas.
"""

import argparse
import csv
import hashlib
import json
import uuid
from datetime import date, datetime, timedelta, timezone
from importlib.metadata import version
from pathlib import Path

import pandas as pd

try:
    from . import verificar_disponibilidad as vd
except ImportError:  # ejecución directa desde terminal
    import verificar_disponibilidad as vd

RAIZ = vd.RAIZ
REGISTRO = RAIZ / "datos/bursatiles/registro_descargas.csv"
DESTINO = RAIZ / "datos/bursatiles/descargas_locales"
REFERENCIAS = Path(__file__).with_name("referencias_mercado.csv")
PRINCIPAL = "DE VSAT SLB TRMB ENB FORTUM GSAT H IRDM RTX EXC RKLB DAL".split()
ADICIONAL = "PEG FTS HAL ALK UAL TSAT CGN".split()
CAMPOS = """id_ejecucion id_adquisicion id_instrumento grupo bloque id_candidato id_referencia
nombre ticker_proveedor proveedor mercado moneda tipo_instrumento convencion_rendimiento
inicio_solicitado fin_solicitado fin_api_exclusivo parametros_adquisicion clave_solicitud
fecha_registro_utc fecha_descarga_utc version_yfinance inicio_identidad fin_identidad
primera_fila ultima_fila primera_observacion ultima_observacion numero_filas numero_cierres
filas_sin_cierre fechas_duplicadas orden_temporal variables_recuperadas acciones_corporativas
conteos_no_nulos filas_fuera_periodo
primera_observacion_identidad ultima_observacion_identidad cierres_identidad
estado_identidad metadatos_proveedor ruta_archivo sha256 ruta_metadatos sha256_metadatos
resultado_adquisicion tipo_error errores limitaciones autorizacion_sha256
autorizacion_tipo autorizacion_documento_pendiente""".split()


def huella(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def instrumentos(tipo="todos", bloque="todos", candidatos=None, referencias=None,
                 ruta_mapa=vd.MAPA, ruta_referencias=REFERENCIAS):
    """Selecciona por IDs explícitos; el mapa empresarial es la fuente de símbolos."""
    if tipo not in {"todos", "empresas", "benchmarks"} or bloque not in {"todos", "principal", "adicional"}:
        raise ValueError("Tipo o bloque desconocido")
    if (tipo == "benchmarks" and candidatos is not None) or (tipo == "empresas" and referencias is not None):
        raise ValueError("Selección incompatible con tipo")
    filas = []
    universo = PRINCIPAL if bloque == "principal" else ADICIONAL if bloque == "adicional" else PRINCIPAL + ADICIONAL
    if candidatos is not None and set(candidatos) - set(universo):
        raise ValueError("Candidato fuera del universo/bloque autorizado para esta adquisición")
    if tipo in {"todos", "empresas"}:
        elegidos = set(universo if candidatos is None else candidatos)
        for inst in vd.leer_csv(ruta_mapa):
            if inst["id_candidato"] in elegidos and inst["proveedor"] == "Yahoo Finance" and inst["consultar"] == "si":
                filas.append(dict(inst, id_instrumento=inst["id_registro"], grupo="empresas",
                                  bloque="principal" if inst["id_candidato"] in PRINCIPAL else "adicional",
                                  nombre=inst["id_candidato"], tipo_instrumento="EQUITY",
                                  convencion_rendimiento="acción: Close y Adj Close separados"))
        if len(filas) != len(elegidos) or len({f["id_candidato"] for f in filas}) != len(elegidos):
            raise ValueError("Falta correspondencia única de candidato en mapa")
    if tipo in {"todos", "benchmarks"}:
        refs = vd.leer_csv(ruta_referencias)
        if referencias is not None and set(referencias) - {r["id_referencia"] for r in refs}:
            raise ValueError("Referencia desconocida")
        filas.extend(dict(r, grupo="benchmarks") for r in refs
                     if referencias is None or r["id_referencia"] in referencias)
    if len({r["id_instrumento"] for r in filas}) != len(filas):
        raise ValueError("Instrumento duplicado")
    return filas


def comprobar_autorizacion(ruta):
    """Lee el respaldo: documento revisado o confirmación explícita del usuario.

    La declaración de haber obtenido permiso permite proceder, pero no se presenta
    como una revisión del contrato. No se inventa vigencia si no fue informada.
    """
    if ruta is None:
        return "", "Permiso previo de automatización y alcance de uso/almacenamiento no acreditados"
    try:
        a = json.loads(Path(ruta).read_text(encoding="utf-8"))
        if (a.get("proveedor") != "Yahoo Finance" or not a.get("fuente_permiso")
                or not all(a.get(k) is True for k in ("automatizacion", "uso_academico_interno", "almacenamiento_local"))):
            raise ValueError("Alcance incompleto")
        if a.get("tipo_respaldo") == "declaracion_usuario":
            if not a.get("mensaje_usuario") or not a.get("fecha_confirmacion"):
                raise ValueError("Falta confirmación explícita del usuario")
            date.fromisoformat(a["fecha_confirmacion"])
        elif date.fromisoformat(a["vigente_hasta"]) < datetime.now(timezone.utc).date():
            raise ValueError("Permiso vencido")
        return huella(ruta), ""
    except (OSError, ValueError, KeyError, TypeError) as error:
        return "", f"Autorización no acreditada: {error}"


def consultar_yahoo(ticker, parametros, destino):
    """Único punto de acceso a series; invocado sólo tras comprobar autorización."""
    import yfinance as yf

    yf.set_tz_cache_location(str(Path(destino) / ".cache_yfinance"))
    objeto = yf.Ticker(ticker)
    datos = objeto.history(**parametros)
    try:
        meta = objeto.get_history_metadata()
    except Exception as error:
        meta = {"error_metadatos": f"{type(error).__name__}: {error}"}
    return datos, meta


def resumir(datos, inst, meta):
    r = vd.resumir_serie(datos, meta)
    fechas = r["fechas"]
    identidad = [f for f in fechas if (not inst.get("inicio_identidad") or f >= inst["inicio_identidad"])
                 and (not inst.get("fin_identidad") or f <= inst["fin_identidad"])]
    # Índices y ETF tienen tipos distintos de EQUITY; las otras comprobaciones se conservan.
    identidad_inst = dict(inst, estado_identidad_base=inst.get("estado_identidad_base", "por_contrastar"))
    meta_equity = dict(meta, instrumentType="EQUITY")
    estado = vd.verificar_identidad(identidad_inst, meta_equity)
    if meta.get("instrumentType") != inst["tipo_instrumento"]:
        estado = "pendiente_o_discrepante"
    return dict(primera_fila=datos.index[0].date().isoformat() if len(datos) else "",
                ultima_fila=datos.index[-1].date().isoformat() if len(datos) else "",
                primera_observacion=min(fechas) if fechas else "", ultima_observacion=max(fechas) if fechas else "",
                numero_filas=len(datos), numero_cierres=r["numero_observaciones"],
                filas_sin_cierre=r["filas_sin_cierre"], fechas_duplicadas=int(datos.index.duplicated().sum()),
                orden_temporal=str(datos.index.is_monotonic_increasing),
                variables_recuperadas=vd.json_texto(r["variables"]), acciones_corporativas=vd.json_texto(r["acciones"]),
                conteos_no_nulos=vd.json_texto(r["no_nulos"]),
                primera_observacion_identidad=min(identidad) if identidad else "",
                ultima_observacion_identidad=max(identidad) if identidad else "", cierres_identidad=len(identidad),
                estado_identidad=estado, metadatos_proveedor=vd.json_texto(r["metadatos"]))


def guardar_original(datos, meta, fila, destino):
    """Cada adquisición crea CSV y JSON nuevos; no se deduplica ni se recorta."""
    carpeta = Path(destino) / fila["grupo"]
    carpeta.mkdir(parents=True, exist_ok=True)
    nombre = f"{fila['id_instrumento']}__{fila['clave_solicitud'][:12]}__{fila['id_adquisicion']}"
    archivo = carpeta / f"{nombre}.csv"
    lateral = archivo.with_suffix(".json")
    with archivo.open("x", encoding="utf-8", newline="") as f:
        datos.to_csv(f, index=True, index_label="Date")
    fila.update(ruta_archivo=ruta_portable(archivo), sha256=huella(archivo), ruta_metadatos=ruta_portable(lateral))
    contenido = dict(esquema=1, id_instrumento=fila["id_instrumento"], id_adquisicion=fila["id_adquisicion"],
                     clave_solicitud=fila["clave_solicitud"], sha256=fila["sha256"],
                     index_timezone=str(datos.index.tz) if datos.index.tz else None,
                     index_name=datos.index.name, parametros=json.loads(fila["parametros_adquisicion"]),
                     metadatos=meta, registro=fila.copy())
    with lateral.open("x", encoding="utf-8") as f:
        json.dump(contenido, f, ensure_ascii=False, sort_keys=True, default=str)
    fila["sha256_metadatos"] = huella(lateral)


def ruta_portable(ruta):
    ruta = Path(ruta).resolve()
    return ruta.relative_to(RAIZ).as_posix() if ruta.is_relative_to(RAIZ) else str(ruta)


def resolver(ruta):
    p = Path(ruta)
    return p if p.is_absolute() else RAIZ / p


def leer_original(fila):
    """Verifica integridad y vínculo antes de devolver el DataFrame sin procesar."""
    archivo, lateral = resolver(fila["ruta_archivo"]), resolver(fila["ruta_metadatos"])
    if huella(archivo) != fila["sha256"] or huella(lateral) != fila["sha256_metadatos"]:
        raise ValueError("Huella SHA-256 discrepante")
    meta = json.loads(lateral.read_text(encoding="utf-8"))
    for k in ("id_instrumento", "id_adquisicion", "clave_solicitud", "sha256"):
        if meta[k] != fila[k]:
            raise ValueError(f"Correspondencia discrepante: {k}")
    datos = pd.read_csv(archivo, index_col="Date", float_precision="round_trip")
    if meta["index_timezone"]:
        datos.index = pd.to_datetime(datos.index, utc=True).tz_convert(meta["index_timezone"])
    else:
        datos.index = pd.to_datetime(datos.index)
    datos.index.name = meta["index_name"]
    if len(datos) != int(fila["numero_filas"]) or list(datos.columns) != json.loads(fila["variables_recuperadas"]):
        raise ValueError("Filas/columnas discrepantes")
    return datos


def guardar_registro(ruta, filas):
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    temporal = ruta.with_suffix(".tmp")
    with temporal.open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows({k: f.get(k, "") for k in CAMPOS} for f in filas)
    temporal.replace(ruta)


def descargar(tipo="todos", bloque="todos", candidatos=None, referencias=None,
              inicio="1997-01-01", fin="2026-08-01", registro=REGISTRO,
              destino=DESTINO, refrescar=False, autorizacion=None):
    """Devuelve registros de esta ejecución y añade al historial, sin borrar previos.

    Sin evidencia de permiso registra no_adquirida_condiciones_uso, sin red.
    La reutilización verifica archivo/huellas; nunca usa la caché del diagnóstico.
    """
    a, b = date.fromisoformat(inicio), date.fromisoformat(fin)
    if a > b:
        raise ValueError("Periodo invertido")
    seleccion = instrumentos(tipo, bloque, candidatos, referencias)
    parametros = dict(vd.PARAMETROS, start=inicio, end=(b + timedelta(days=1)).isoformat())
    herramienta = version("yfinance")
    permiso, impedimento = comprobar_autorizacion(autorizacion)
    respaldo = json.loads(Path(autorizacion).read_text(encoding="utf-8")) if permiso and autorizacion else {}
    anteriores = vd.leer_csv(registro) if Path(registro).exists() else []
    ejecucion, nuevas = uuid.uuid4().hex, []
    for inst in seleccion:
        ahora = datetime.now(timezone.utc).isoformat(timespec="seconds")
        clave = hashlib.sha256(vd.json_texto([1, inst["proveedor"], inst["id_instrumento"],
                 inst["ticker_proveedor"], herramienta, parametros,
                 {k: inst.get(k, "") for k in ("inicio_identidad", "fin_identidad", "nombres_esperados", "mercados_esperados", "moneda", "tipo_instrumento")}]).encode()).hexdigest()
        fila = {k: inst.get(k, "") for k in CAMPOS}
        fila.update(id_ejecucion=ejecucion, id_adquisicion="", inicio_solicitado=inicio, fin_solicitado=fin,
                    fin_api_exclusivo=parametros["end"], parametros_adquisicion=vd.json_texto(parametros),
                    clave_solicitud=clave, fecha_registro_utc=ahora, version_yfinance=herramienta,
                    autorizacion_sha256=permiso,
                    autorizacion_tipo=respaldo.get("tipo_respaldo", "documento" if permiso else ""),
                    autorizacion_documento_pendiente=str(respaldo.get("documento_pendiente", False)) if permiso else "")
        compatibles = [f for f in anteriores if f["clave_solicitud"] == clave
                       and f["resultado_adquisicion"] in {"descargada", "reutilizada", "descargada_sin_cierres"}]
        try:
            if impedimento:
                fila.update(resultado_adquisicion="no_adquirida_condiciones_uso", errores=impedimento)
            elif compatibles and not refrescar:
                previa = compatibles[-1]
                leer_original(previa)  # Una adquisición dañada no se reemplaza silenciosamente.
                fila = dict(previa, id_ejecucion=ejecucion, fecha_registro_utc=ahora,
                            resultado_adquisicion="reutilizada", autorizacion_sha256=permiso,
                            autorizacion_tipo=fila["autorizacion_tipo"],
                            autorizacion_documento_pendiente=fila["autorizacion_documento_pendiente"])
            else:
                datos, meta = consultar_yahoo(inst["ticker_proveedor"], parametros, destino)
                fila.update(id_adquisicion=uuid.uuid4().hex, fecha_descarga_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"))
                fila.update(resumir(datos, inst, meta))
                fila["filas_fuera_periodo"] = sum(not a <= x.date() <= b for x in datos.index)
                fila["resultado_adquisicion"] = "descargada" if fila["numero_cierres"] else "descargada_sin_cierres"
                guardar_original(datos, meta, fila, destino)
                leer_original(fila)
        except Exception as error:
            fila.update(resultado_adquisicion="error_adquisicion", tipo_error=vd.clasificar_error(error),
                        errores=f"{type(error).__name__}: {str(error)[:500]}")
        nuevas.append(fila)
        # Registrar cada instrumento completado, incluso si se interrumpe el lote.
        guardar_registro(registro, anteriores + nuevas)
        print(f"{inst['id_instrumento']}: {fila['resultado_adquisicion']}", flush=True)
    return nuevas


def verificar_registro(registro=REGISTRO, destino=DESTINO):
    """Comprueba manifiesto/archivos y conteos básicos, sin red ni procesamiento."""
    filas = vd.leer_csv(registro)
    seleccion = {i["id_instrumento"]: i for i in instrumentos()}
    problemas, revisiones_identidad, rutas, adquisiciones = [], [], set(), set()
    for f in filas:
        inst = seleccion.get(f["id_instrumento"])
        if not inst or any(f[k] != inst.get(k, "") for k in ("ticker_proveedor", "proveedor", "grupo")):
            problemas.append(f"Correspondencia desconocida/discrepante: {f['id_instrumento']}")
        if not f["ruta_archivo"]:
            if f["resultado_adquisicion"] in {"descargada", "reutilizada", "descargada_sin_cierres"}:
                problemas.append(f"Adquisición sin archivo: {f['id_instrumento']}")
            continue
        rutas.add(resolver(f["ruta_archivo"]).resolve())
        try:
            datos = leer_original(f)
            if inst:
                meta = json.loads(resolver(f["ruta_metadatos"]).read_text(encoding="utf-8"))["metadatos"]
                resumen = resumir(datos, inst, meta)
                for k, valor in resumen.items():
                    if k == "estado_identidad" and str(valor) != str(f[k]):
                        revisiones_identidad.append(dict(id_instrumento=f["id_instrumento"],
                            id_adquisicion=f["id_adquisicion"], registrado=f[k], mapa_actual=valor))
                        continue  # Un mapa revisado no altera el registro ni los originales.
                    if str(valor) != str(f[k]):
                        raise ValueError(f"Resumen discrepante: {k}")
                fuera = sum(not f["inicio_solicitado"] <= x.date().isoformat() <= f["fin_solicitado"] for x in datos.index)
                if fuera != int(f["filas_fuera_periodo"]):
                    raise ValueError("Conteo fuera de periodo discrepante")
            adquisiciones.add(f["id_adquisicion"])
        except (OSError, ValueError, KeyError, TypeError) as error:
            problemas.append(f"{f['id_instrumento']}: {error}")
    locales = {p.resolve() for grupo in ("empresas", "benchmarks") for p in (Path(destino) / grupo).glob("*.csv")}
    problemas.extend(f"Archivo sin registro: {p.name}" for p in sorted(locales - rutas))
    return dict(registros=len(filas), adquisiciones_verificadas=len(adquisiciones),
                archivos_registrados=len(rutas), archivos_locales=len(locales), problemas=problemas,
                revisiones_identidad=revisiones_identidad)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tipo", choices=["todos", "empresas", "benchmarks"], default="todos")
    parser.add_argument("--bloque", choices=["todos", "principal", "adicional"], default="todos")
    parser.add_argument("--candidatos", nargs="+")
    parser.add_argument("--referencias", nargs="+")
    parser.add_argument("--inicio", default="1997-01-01")
    parser.add_argument("--fin", default="2026-08-01", help="Inclusivo")
    parser.add_argument("--registro", type=Path, default=REGISTRO)
    parser.add_argument("--destino", type=Path, default=DESTINO)
    parser.add_argument("--refrescar", action="store_true")
    parser.add_argument("--autorizacion", type=Path, help="Evidencia de permiso proveedor, revisada; no credenciales")
    parser.add_argument("--verificar-registro", action="store_true", help="Auditar archivos y registro sin red")
    args = vars(parser.parse_args())
    if args.pop("verificar_registro"):
        auditoria = verificar_registro(args["registro"], args["destino"])
        print(vd.json_texto(auditoria))
        return int(bool(auditoria["problemas"]))
    filas = descargar(**args)
    return 0 if all(f["resultado_adquisicion"] in {"descargada", "reutilizada"} for f in filas) else 1


if __name__ == "__main__":
    raise SystemExit(main())
