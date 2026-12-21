"""Ejecución de cuaderno, suites y auditoría final sin sobrescribir antecedentes."""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient

from ejecutar_estimacion_b3 import LOCAL, RAIZ, guardar_json, sha, verificar_previo, preparar
from estimacion_b3 import exigir


def ejecutar_notebook():
    preparar()
    nb = nbformat.read(RAIZ/"codigo/06_estimacion_b3.ipynb", as_version=4)
    NotebookClient(nb, timeout=600, kernel_name="python3",
                   resources={"metadata": {"path": str(RAIZ)}}).execute()
    nbformat.write(nb, LOCAL/"06_estimacion_b3_ejecutado.ipynb")


def pruebas():
    suites = {"fisicas": ("codigo", "test_fisica_b3.py"),
              "financieras": ("codigo/financiero", "test_*.py"),
              "integracion": ("codigo", "test_conjunta_b3.py"),
              "estimacion": ("codigo", "test_estimacion_b3.py")}
    estado = {}
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", MPLBACKEND="Agg", MPLCONFIGDIR="/tmp/mpl-b3")
    for nombre, (carpeta, patron) in suites.items():
        resultado = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", carpeta,
                                    "-p", patron, "-v"], cwd=RAIZ, env=env,
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        path = LOCAL/f"pruebas_{nombre}.log"
        path.write_text(resultado.stdout)
        print(nombre, resultado.stdout[-250:], flush=True)
        exigir(resultado.returncode == 0 and re.search(r"\nOK\s*$", resultado.stdout) is not None,
               f"Suite {nombre} falló o contiene omisiones; consultar {path}")
        estado[nombre] = {"n": int(re.search(r"Ran (\d+) tests", resultado.stdout).group(1)),
                          "resultado": "OK", "sha256_log": sha(path)}
    guardar_json(LOCAL/"ejecucion_pruebas.json", estado)


def validar():
    _, _, integridad = verificar_previo()
    m = json.loads((LOCAL/"manifiesto_estimacion.json").read_text())
    for campo, raiz in [("fuentes_sha256", RAIZ), ("productos_sha256", LOCAL)]:
        for p, h in m[campo].items():
            exigir(sha(raiz/p) == h, "Huella nueva discrepante: "+p)
    nb_path = LOCAL/"06_estimacion_b3_ejecutado.ipynb"
    nb = nbformat.read(nb_path, as_version=4)
    celdas = [c for c in nb.cells if c.cell_type == "code"]
    exigir([c.execution_count for c in celdas] == list(range(1, len(celdas)+1)), "Orden de celdas")
    exigir(not [o for c in celdas for o in c.outputs if o.output_type == "error"], "Error notebook")
    plantilla = nbformat.read(RAIZ/"codigo/06_estimacion_b3.ipynb", as_version=4)
    exigir(all(not c.outputs and c.execution_count is None for c in plantilla.cells
               if c.cell_type == "code"), "Plantilla contiene salidas")
    rutas = [str(p.relative_to(RAIZ)) for p in LOCAL.rglob("*") if p.is_file()]
    ignoradas = subprocess.check_output(["git", "check-ignore", "--stdin"], cwd=RAIZ,
                                       input="\n".join(rutas)+"\n", text=True).splitlines()
    exigir(set(rutas) == set(ignoradas), "Producto financiero fuera de exclusión Git")
    tracked = subprocess.check_output(["git", "ls-files"], cwd=RAIZ, text=True).splitlines()
    exigir(not any(p.startswith("datos/bursatiles/procesados_locales/") for p in tracked),
           "Derivado financiero versionado")
    suites = json.loads((LOCAL/"ejecucion_pruebas.json").read_text())
    for nombre, registro in suites.items():
        exigir(sha(LOCAL/f"pruebas_{nombre}.log") == registro["sha256_log"], "Log cambió")
    repetir = json.loads((LOCAL/"reproduccion.json").read_text())
    exigir(repetir["coincidentes"] == len(m["productos_sha256"])
           and not repetir["diferencias"], "Reproducción incompleta")
    exigir(sha(nb_path) == repetir["notebook_primera_corrida_sha256"], "Cambió la ejecución del cuaderno")
    for p, h in m["productos_sha256"].items():
        # cierre y selección se preservan; se cotejan en ambas reproducciones.
        path = LOCAL/"reproduccion"/p
        if p not in ["bloques_preseleccionados.csv"]:
            exigir(sha(path) == h, "Producto no reproducido: "+p)
    docs = ["README.md", "ficha_especificacion.md", "lista_de_verificacion.md",
            "docs/especificacion_metodologica_final.html", "docs/itinerario.md",
            "docs/bitacora_investigacion.md", "docs/estimacion_b3.md"]
    guardar_json(LOCAL/"validacion_final.json", {
        "fecha": "2026-12-21 UTC-06:00", **integridad, "pruebas": suites,
        "total_pruebas": sum(s["n"] for s in suites.values()),
        "cuaderno": {"ruta": str(nb_path.relative_to(RAIZ)), "sha256": sha(nb_path),
                      "celdas_codigo": len(celdas), "errores": 0, "orden_consecutivo": True},
        "reproduccion": repetir, "productos_locales_ignorados": len(rutas),
        "sha256_manifiesto_estimacion": sha(LOCAL/"manifiesto_estimacion.json"),
        "documentacion_sha256": {p: sha(RAIZ/p) for p in docs},
        "validacion_codigo_sha256": {p: sha(RAIZ/p) for p in
            ["codigo/validar_estimacion_b3.py", "codigo/test_estimacion_b3.py"]},
        "commits_creados": False, "push": False})
    print("Validación completa", integridad, flush=True)


def reproducir():
    from ejecutar_estimacion_b3 import ejecutar
    m = json.loads((LOCAL/"manifiesto_estimacion.json").read_text())
    destino = LOCAL/"reproduccion"
    ejecutar(destino)
    # La selección congelada es insumo, no salida de la segunda estimación.
    diferencias = []
    for p, h in m["productos_sha256"].items():
        copia = LOCAL/p if p == "bloques_preseleccionados.csv" else destino/p
        if sha(copia) != h:
            diferencias.append(p)
    guardar_json(LOCAL/"reproduccion.json", {"productos_comparados": len(m["productos_sha256"]),
        "coincidentes": len(m["productos_sha256"])-len(diferencias), "diferencias": diferencias,
        "notebook_primera_corrida_sha256": sha(LOCAL/"06_estimacion_b3_ejecutado.ipynb"),
        "segunda_corrida": "misma función pública del notebook; directorio separado"})
    exigir(not diferencias, "Productos no deterministas: "+str(diferencias))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("accion", choices=["preparar", "notebook", "pruebas", "reproducir", "validar"])
    accion = p.parse_args().accion
    {"preparar": preparar, "notebook": ejecutar_notebook, "pruebas": pruebas,
     "reproducir": reproducir, "validar": validar}[accion]()
