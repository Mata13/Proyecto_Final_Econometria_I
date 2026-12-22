"""Registra integridad y reproducibilidad de la entrega B3 sin estimar modelos.

Uso: capturar antes de repetir los tres cuadernos; comprobar después de las
pruebas. La instantánea histórica se proporciona desde el inicio de la tarea.
Los manifiestos y logs completos se guardan sólo en la carpeta local ignorada.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

import nbformat

import conjunta_b3 as cb


def productos_deterministas():
    rutas = list(cb.FIS.rglob("*")) + list(cb.LOCAL.rglob("*"))
    return {str(p.relative_to(cb.RAIZ)): cb.sha256(p) for p in sorted(rutas)
            if p.is_file() and not p.is_symlink() and p.suffix in (".csv", ".png", ".md")}


def guardar(nombre, datos):
    (cb.LOCAL/nombre).write_text(json.dumps(datos, ensure_ascii=False, indent=2)+"\n")


def capturar():
    guardar("reproducibilidad_antes.json", productos_deterministas())


def referencias_commits(manifiesto_conjunto, commit_reproduccion):
    """Distingue procedencia, generación y validación; acepta manifiestos v1."""
    return {
        "commit_base_intervencion": manifiesto_conjunto.get(
            "commit_base_intervencion", cb.COMMIT_BASE_INTERVENCION),
        "commit_generacion_productos": manifiesto_conjunto.get(
            "commit_reproduccion", manifiesto_conjunto.get("commit_base")),
        "commit_reproduccion": commit_reproduccion,
    }


def comprobar():
    historico = json.loads((cb.LOCAL/"integridad_previa.json").read_text())
    cambios = [p for p,h in historico.items() if cb.sha256(cb.RAIZ/p) != h]
    cb.exigir(not cambios, f"Archivos protegidos modificados: {cambios}")
    antes = json.loads((cb.LOCAL/"reproducibilidad_antes.json").read_text())
    despues = productos_deterministas()
    cb.exigir(antes == despues, "Productos no reproducidos: " + str(
        [p for p in set(antes)|set(despues) if antes.get(p)!=despues.get(p)]))
    cuadernos = [cb.FIS/"04_diagnostico_fisico_b3_ejecutado.ipynb",
                 cb.LOCAL/"05_diagnostico_conjunto_b3_ejecutado.ipynb",
                 cb.LOCAL/"04_diagnostico_financiero_b3_revalidado.ipynb"]
    registros = []
    for path in cuadernos:
        nb = nbformat.read(path,as_version=4)
        celdas = [c for c in nb.cells if c.cell_type=="code"]
        errores = [o for c in celdas for o in c.outputs if o.output_type=="error"]
        cb.exigir(not errores, "Error en cuaderno: "+path.name)
        cb.exigir([c.execution_count for c in celdas]==list(range(1,len(celdas)+1)),
                  "Celdas no ejecutadas consecutivamente: "+path.name)
        registros.append({"ruta":str(path.relative_to(cb.RAIZ)),"sha256":cb.sha256(path),
                          "celdas_codigo":len(celdas),"errores":0,"orden_consecutivo":True})
    guardar("ejecuciones_notebooks.json",registros)
    pruebas={}
    for nombre in ("fisicas","financieras","integracion"):
        path=cb.LOCAL/f"pruebas_{nombre}.log"
        log=path.read_text()
        cb.exigir(re.search(r"\nOK\s*$",log) is not None,"Pruebas no aprobadas: "+nombre)
        cuenta=int(re.search(r"Ran (\d+) tests",log).group(1))
        pruebas[nombre]={"pruebas":cuenta,"resultado":"OK","sha256_log":cb.sha256(path)}
    locales=[str(p.relative_to(cb.RAIZ)) for p in cb.LOCAL.rglob("*") if p.is_file()]
    ignorados=subprocess.check_output(["git","check-ignore","--stdin"],input="\n".join(locales)+"\n",
                                     cwd=cb.RAIZ,text=True).splitlines()
    cb.exigir(set(locales)==set(ignorados),"Producto financiero fuera de exclusión Git")
    versionados=subprocess.check_output(["git","ls-files"],cwd=cb.RAIZ,text=True).splitlines()
    cb.exigir(not any(p.startswith("datos/bursatiles/procesados_locales/") for p in versionados),
              "Derivado financiero versionado")
    for nombre in ("04_diagnostico_fisico_b3.ipynb","05_diagnostico_conjunto_b3.ipynb"):
        nb=nbformat.read(cb.RAIZ/"codigo"/nombre,as_version=4)
        cb.exigir(all(not c.outputs and c.execution_count is None for c in nb.cells if c.cell_type=="code"),
                  "Plantilla con salidas: "+nombre)
    # Los manifiestos también deben describir las fuentes/productos efectivos.
    manifiesto_conjunto = json.loads((cb.LOCAL/"manifiesto_validacion.json").read_text())
    for path,base in [(cb.FIS/"manifiesto_fisico.json",cb.FIS),
                      (cb.LOCAL/"manifiesto_validacion.json",cb.LOCAL)]:
        m=json.loads(path.read_text())
        for p,h in m["fuentes_sha256"].items(): cb.exigir(cb.sha256(cb.RAIZ/p)==h,"Fuente cambió: "+p)
        for p,h in m["productos_sha256"].items(): cb.exigir(cb.sha256(base/p)==h,"Producto cambió: "+p)
    commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=cb.RAIZ,text=True).strip()
    guardar("validacion_final.json",{
        "fecha_revision":"2026-12-21 UTC-06:00","archivos_protegidos_comparados":len(historico),
        "archivos_protegidos_modificados":cambios,"huellas_protegidos":historico,
        "reproduccion_productos":len(antes),"productos_reproducidos_sha256":despues,
        "pruebas":pruebas,"total_pruebas":sum(x["pruebas"] for x in pruebas.values()),
        "cuadernos_ejecutados":registros,"productos_locales_ignorados":len(locales),
        "sha256_manifiesto_conjunto":cb.sha256(cb.LOCAL/"manifiesto_validacion.json"),
        "sha256_manifiesto_fisico":cb.sha256(cb.FIS/"manifiesto_fisico.json"),
        **referencias_commits(manifiesto_conjunto, commit),
        "codigo_validacion_sha256":{str(p.relative_to(cb.RAIZ)):cb.sha256(p) for p in
            [Path(__file__),cb.RAIZ/"codigo/test_conjunta_b3.py",cb.RAIZ/"codigo/ejecutar_diagnosticos_b3.py",
             cb.RAIZ/"entornos/requirements-conjunta-b3.txt"]},
        "modelos_estimados":[],"commits_creados":False,"push":False})
    print(f"Integridad: {len(historico)} archivos; reproducción: {len(antes)} productos; "
          f"pruebas: {sum(x['pruebas'] for x in pruebas.values())}; tres cuadernos sin errores.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("accion",choices=["capturar","comprobar"])
    accion=parser.parse_args().accion
    capturar() if accion=="capturar" else comprobar()
