"""Audita el cierre editorial sin modificar insumos, B3, Git o el candidato.

Produce sólo mapas y comprobantes nuevos en resultados/reporte_final/.
La instantánea integridad_antes.json es el ancla de esta intervención.
"""
import csv
import hashlib
import json
import os
import posixpath
import re
import subprocess
from pathlib import Path
import xml.etree.ElementTree as ET

from PIL import Image

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ / "resultados/reporte_final"
AUD = SALIDA / "auditoria"
LOCAL = RAIZ / "resultados/entrega_final_local"
DOCUMENTOS_EDITABLES = {
    "README.md", "docs/marco_conceptual.md", "docs/plan_datos_eventos.md",
    "datos/eventos/README.md", "datos/omni_eventos/README.md",
    "docs/investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md",
    "docs/evidencia_reporte_final.pdf", "docs/reproducibilidad_entrega_final.md",
    "docs/reporte_fisico_b3_definitivo.md", "resultados/README_entrega_final.md",
}
EXCLUIR = {".git", "__pycache__", ".pytest_cache", ".ipynb_checkpoints", ".cache", ".agents", ".codex", ".aws"}


def es_cache(p):
    return any(x.startswith(".cache") or x in {"__pycache__", ".pytest_cache", ".ipynb_checkpoints"}
               for x in Path(p).parts)


def fuera_entrega(p):
    return (es_cache(p) or Path(p).suffix in {".pyc", ".pkl", ".key", ".pem", ".db"}
            or Path(p).name.startswith((".env", "credentials", "api_keys")))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def guardar(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=RAIZ)


def tabla(p, filas):
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)


def clase(ruta):
    if fuera_entrega(ruta):
        return "EXCLUIR de entrega; cache/sesion/temporal, no insumo B3"
    if any(x in Path(ruta).parts for x in ["provisional", "reproduccion", "documentacion_base"]):
        return "historico; provisional también requerido por el contraste heredado"
    if ruta.startswith(("codigo/", "entornos/", "requirements", "datos/omni_tormentas_continuo/",
                         "datos/bursatiles/descargas_locales/")):
        return "reproduccion B3; consultar insumos_reproduccion.csv para dependencias exactas"
    if ruta.startswith("datos/bursatiles/") and "/procesados_locales/" not in ruta:
        return "metadato/seleccion/calendario o documentacion de adquisicion B3"
    if "/procesados_locales/" in ruta or "/complementarios/" in ruta:
        return "complementario regenerable; referencia congelada para auditoria"
    return "evidencia complementaria o documental"


def main():
    antes = json.loads((AUD / "integridad_antes.json").read_text())
    faltan, cambios = [], []
    for s, h in antes["archivos_sha256"].items():
        p = RAIZ / s
        if not p.is_file():
            faltan.append(s)
        elif sha(p) != h:
            cambios.append(s)
    assert not faltan, f"Faltan originales: {faltan}"
    assert set(cambios) <= DOCUMENTOS_EDITABLES, f"Cambio no editorial: {set(cambios) - DOCUMENTOS_EDITABLES}"
    assert antes["index_sha256"] == sha(RAIZ / ".git/index"), "Cambió el índice Git"
    assert git("rev-parse", "HEAD").decode().strip() == antes["base_git"], "Cambió HEAD"
    for s in cambios:
        assert sha(AUD / "documentos_base" / s) == antes["archivos_sha256"][s]

    # Correspondencia exhaustiva de la colección local sin duplicar su contenido.
    filas = []
    origenes = [p for p in sorted(LOCAL.rglob("*")) if p.is_file()
                and "paquete_privado" not in p.parts and p.name != "manifiesto_paquete_privado.json"]
    for p in origenes:
        relativo = str(p.relative_to(LOCAL))
        destino = "resultados/reporte_final/" + relativo
        enlace = posixpath.relpath(destino, "docs")
        assert posixpath.normpath(posixpath.join("docs", enlace)) == destino
        q = RAIZ / destino
        filas.append({"origen_local": str(p.relative_to(RAIZ)), "destino_entrega": destino,
                      "referencia_desde_docs_reporte_final": enlace, "sha256_origen": sha(p),
                      "clase": clase(relativo),
                      "disponibilidad": "disponible" if q.exists() else "pendiente de incorporacion privada"})
    # También traducir las rutas de origen E/C/F usadas directamente por el índice.
    entradas = list(csv.DictReader((LOCAL / "inventario_evidencia.csv").open()))
    entradas += [{"ruta_exacta": f["ruta"]} for f in csv.DictReader((LOCAL / "insumos_reproduccion.csv").open())]
    mapeados = {f["origen_local"] for f in filas}
    for f in entradas:
        s = f["ruta_exacta"]
        if s in mapeados:
            continue
        p = RAIZ / s
        assert p.is_file(), f"Origen ausente: {s}"
        destino = s
        conversiones = {
            "datos/bursatiles/procesados_locales/estimacion_b3/": "complementarios/estimacion/",
            "datos/bursatiles/procesados_locales/conjunta_b3/": "complementarios/conjunta/",
            "datos/bursatiles/procesados_locales/diagnostico/": "complementarios/financiero/",
            "resultados/fisica_b3/definitivo/": "complementarios/fisica_definitiva/",
        }
        for prefijo, carpeta in conversiones.items():
            if s.startswith(prefijo):
                relativo = carpeta + s[len(prefijo):]
                copia = LOCAL / relativo
                if copia.is_file() and sha(copia) == sha(p):
                    destino = "resultados/reporte_final/" + relativo
        privado = s.startswith(("datos/bursatiles/descargas_locales/", "datos/bursatiles/procesados_locales/"))
        estado = "pendiente de incorporacion privada" if privado or not (RAIZ / destino).exists() else "disponible"
        enlace = posixpath.relpath(destino, "docs")
        if fuera_entrega(s):
            destino, enlace, estado = "", "", "EXCLUIDO; conservar solo como antecedente local"
        elif enlace:
            assert posixpath.normpath(posixpath.join("docs", enlace)) == destino
        filas.append({"origen_local": s, "destino_entrega": destino,
                      "referencia_desde_docs_reporte_final": enlace, "sha256_origen": sha(p),
                      "clase": clase(s), "disponibilidad": estado})
        mapeados.add(s)
    manifiesto = json.loads((SALIDA / "figuras/manifiesto_figuras_reporte.json").read_text())
    for nombre, h in manifiesto["productos_sha256"].items():
        destino = "resultados/reporte_final/figuras/" + nombre
        assert sha(RAIZ / destino) == h
        filas.append({"origen_local": destino, "destino_entrega": destino,
                      "referencia_desde_docs_reporte_final": posixpath.relpath(destino, "docs"),
                      "sha256_origen": h, "clase": "figura editorial seleccionada",
                      "disponibilidad": "disponible local; sin commit"})
    for s in ["docs/assets/figures/DAG_mecanismo_causal.svg", "docs/assets/figures/fases_tormenta_dst_pennati2026.jpg"]:
        filas.append({"origen_local": s, "destino_entrega": s,
                      "referencia_desde_docs_reporte_final": posixpath.relpath(s, "docs"),
                      "sha256_origen": sha(RAIZ / s), "clase": "activo original; ver atribucion documental",
                      "disponibilidad": "versionado"})
    tabla(SALIDA / "mapa_rutas_entrega.csv", filas)

    # Copia del inventario de entradas como clasificación nueva, sin tocar el anterior.
    insumos = list(csv.DictReader((LOCAL / "insumos_reproduccion.csv").open()))
    clasificados = []
    for f in insumos:
        clasificados.append({**f, "clase_cierre": clase(f["ruta"]),
                             "nota": "La columna necesario del inventario original prevalece; no se depuran entradas."})
    tabla(SALIDA / "clasificacion_insumos.csv", clasificados)

    # Revisar el candidato congelado: no se actualiza ni se sobrescribe.
    paquete = LOCAL / "paquete_privado"
    pm = json.loads((LOCAL / "manifiesto_paquete_privado.json").read_text())
    discrepancias, enlaces_origen, plan = [], [], []
    for s, h in pm["archivos_sha256"].items():
        p, q = paquete / s, RAIZ / s
        if not p.is_file() or sha(p) != h:
            discrepancias.append(s)
        if q.is_file() and os.path.samefile(p, q):
            enlaces_origen.append(s)
        accion = "conservar actual; revisar diferencia" if q.exists() else "copiar solo tras confirmar privado"
        if q.is_file() and sha(q) == h:
            accion = "identico; no copiar"
        if fuera_entrega(s):
            accion = "EXCLUIR; NO TRANSFERIR cache/sesion/temporal"
        plan.append({"ruta_candidato": s, "sha256_candidato": h,
                     "accion_futura": accion, "clase": clase(s)})
    assert not discrepancias and not enlaces_origen
    tabla(SALIDA / "plan_incorporacion_privada.csv", plan)
    transferibles = [f for f in plan if not fuera_entrega(f["ruta_candidato"])]
    tabla(SALIDA / "archivos_transferibles_privados.csv", transferibles)

    # Integridad de todos los insumos/figuras que realmente consume el dibujado.
    for s, h in manifiesto["fuentes_originales_sha256"].items():
        assert sha(RAIZ / s) == h, f"Fuente editorial alterada: {s}"
    imagenes = []
    seleccionadas = [SALIDA / "figuras" / n for n in manifiesto["productos_sha256"]]
    seleccionadas += [RAIZ / "docs/assets/figures/fases_tormenta_dst_pennati2026.jpg",
                      RAIZ / "docs/assets/figures/DAG_mecanismo_causal.svg"]
    for p in seleccionadas:
        if p.suffix == ".svg":
            raiz = ET.parse(p).getroot()
            assert not any(e.tag.split("}")[-1] in {"script", "foreignObject", "image"} for e in raiz.iter())
            assert not any(k.lower().startswith("on") or ("href" in k and not v.startswith("#"))
                           for e in raiz.iter() for k, v in e.attrib.items())
            dimension = raiz.attrib.get("viewBox")
        else:
            with Image.open(p) as im:
                dimension = list(im.size)
                im.verify()
        imagenes.append({"ruta": str(p.relative_to(RAIZ)), "dimension": dimension, "sha256": sha(p)})

    # Enlaces reales nuevos + referencias destinadas al reporte aún reservado.
    documentos = DOCUMENTOS_EDITABLES | {"docs/fe_erratas_CTRL-2001-11-24.md", "docs/preparacion_reporte_final.pdf", "docs/cierre_academico.md"}
    rotos = []
    for s in sorted(documentos):
        p = RAIZ / s
        for enlace in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', p.read_text()):
            if re.match(r"[a-zA-Z]+:|#", enlace):
                continue
            ruta = enlace.split("#")[0]
            # Los enlaces históricos a productos ignorados se conservan; deben existir localmente.
            if not (p.parent / ruta).exists():
                rotos.append({"documento": s, "enlace": enlace})

    # No imprime coincidencias: sólo ruta/línea/tipo. No detecta todo secreto posible.
    patrones = {
        "github_token": re.compile(rb"gh[pousr]_[A-Za-z0-9]{30,}"),
        "github_fine_grained": re.compile(rb"github_pat_[A-Za-z0-9_]{40,}"),
        "aws_access_key": re.compile(rb"(?:AKIA|ASIA)[A-Z0-9]{16}"),
        "private_key": re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
        "bearer_literal": re.compile(rb"Bearer\s+[A-Za-z0-9._-]{35,}"),
        "url_password": re.compile(rb"https?://[^\s/:<>]+:[^\s/@<>]{4,}@"),
    }
    hallazgos = []
    archivos = [p for p in sorted(RAIZ.rglob("*")) if p.is_file() and not es_cache(p)
                and not any(x in p.parts for x in EXCLUIR)]
    for p in archivos:
        contenido = p.read_bytes()
        if b"\0" in contenido[:8192]:
            continue
        for tipo, patron in patrones.items():
            for m in patron.finditer(contenido):
                hallazgos.append({"ruta": str(p.relative_to(RAIZ)), "linea": contenido[:m.start()].count(b"\n") + 1, "tipo": tipo})
    caches_paquete = sorted(str(p.relative_to(paquete)) for p in paquete.rglob("*")
                            if p.is_file() and fuera_entrega(p))
    caches_transferibles = [f["ruta_candidato"] for f in transferibles if fuera_entrega(f["ruta_candidato"])]
    rastreados = git("ls-files", "-z").decode().split("\0")
    sensibles_seguidos = [s for s in rastreados if s.startswith(("datos/bursatiles/descargas_locales/", "datos/bursatiles/procesados_locales/", "resultados/entrega_final_local/"))]
    revision = {
        "archivos_escaneados": len(archivos), "credenciales_alta_confianza": hallazgos,
        "alcance_secretos": "Archivos actuales y candidato; patrones de alta confianza, sin garantía exhaustiva ni auditoría de todo el historial Git; no se escanean cachés de proveedor excluidas de la entrega.",
        "caches_en_candidato_historico": caches_paquete, "caches_en_lista_transferible": caches_transferibles,
        "archivos_transferibles_privados": len(transferibles), "financieros_ignorados_seguidos": sensibles_seguidos,
        "cache_local_proveedor": "datos/bursatiles/.cache y datos/bursatiles/descargas_locales/.cache_yfinance; ignoradas. La segunda se copió históricamente al candidato: excluida ahora del plan de transferencia sin borrar el antecedente.",
        "paquete_archivos_verificados": len(plan), "discrepancias_paquete": discrepancias,
        "enlaces_fisicos_con_origen": enlaces_origen, "enlaces_relativos_rotos": rotos,
        "mapa_rutas_filas": len(filas), "insumos_clasificados": len(insumos),
        "imagenes": imagenes, "render_github_remoto_probado": False,
        "reporte_academico_creado": (RAIZ / "docs/reporte_final.pdf").exists(),
    }
    guardar(AUD / "revision_entrega.json", revision)
    assert not hallazgos and not caches_transferibles and not sensibles_seguidos
    nuevos = sorted(str(p.relative_to(RAIZ)) for p in archivos
                    if str(p.relative_to(RAIZ)) not in antes["archivos_sha256"])
    guardar(AUD / "integridad_despues.json", {
        "base_git": antes["base_git"], "archivos_originales_comprobados": len(antes["archivos_sha256"]),
        "archivos_originales_identicos": len(antes["archivos_sha256"]) - len(cambios),
        "documentos_modificados": cambios, "archivos_faltantes": faltan,
        "productos_datos_codigo_historicos_alterados": [], "archivos_nuevos": nuevos,
        "index_git_identico": True, "head_git_identico": True, "b3_reejecutado": False,
        "commit_realizado": False, "push_realizado": False,
    })
    # Dos enlaces apuntan a comprobantes producidos por esta misma ejecución.
    rotos = [f for f in rotos if not ((RAIZ / f["documento"]).parent / f["enlace"].split("#")[0]).exists()]
    revision["enlaces_relativos_rotos"] = rotos
    guardar(AUD / "revision_entrega.json", revision)
    assert not rotos, f"Enlaces relativos rotos: {rotos}"
    print(f"Integridad: {len(antes['archivos_sha256'])} originales comprobados; {len(cambios)} cambios documentales autorizados.")
    print(f"Candidato: {len(plan)} archivos íntegros; mapa: {len(filas)} rutas; insumos: {len(insumos)}.")
    print(f"Cachés históricas: {len(caches_paquete)}, excluidas de {len(transferibles)} archivos transferibles; sin credenciales de alta confianza detectadas.")
    print("Enlaces/imágenes correctos; índice y HEAD idénticos.")


if __name__ == "__main__":
    main()
