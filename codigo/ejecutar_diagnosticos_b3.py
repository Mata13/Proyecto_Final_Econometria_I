"""Ejecuta plantillas B3 con Jupyter sin sobrescribir los cuadernos fuente.

No descarga ni regenera finanzas/calendarios. La salida conjunta queda local.
"""
import argparse
from pathlib import Path

import nbformat
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parents[1]
LOCAL = RAIZ / "datos/bursatiles/procesados_locales/conjunta_b3"


def ejecutar(tipo):
    rutas = {
        "fisico": ("codigo/04_diagnostico_fisico_b3.ipynb",
                   "resultados/fisica_b3/definitivo/04_diagnostico_fisico_b3_ejecutado.ipynb"),
        "conjunto": ("codigo/05_diagnostico_conjunto_b3.ipynb",
                     "datos/bursatiles/procesados_locales/conjunta_b3/05_diagnostico_conjunto_b3_ejecutado.ipynb"),
        "financiero": ("codigo/financiero/04_diagnostico_financiero_b3.ipynb",
                       "datos/bursatiles/procesados_locales/conjunta_b3/04_diagnostico_financiero_b3_revalidado.ipynb"),
    }
    origen, salida = (RAIZ / p for p in rutas[tipo])
    nb = nbformat.read(origen, as_version=4)
    # Redirigir la ejecución financiera a una carpeta nueva con enlaces de
    # lectura a los insumos auditados. Sus siete tablas/figuras no se pisan.
    if tipo == "financiero":
        original = LOCAL.parent
        destino = LOCAL / "revalidacion_financiera"
        destino.mkdir(parents=True, exist_ok=True)
        for patron in ("*.csv", "*.json"):
            for archivo in original.glob(patron):
                enlace = destino / archivo.name
                if not enlace.exists():
                    enlace.symlink_to(archivo)
        for cell in nb.cells:
            if cell.cell_type == "code":
                cell.source = cell.source.replace(
                    "from codigo.financiero.diagnostico_financiero import diagnosticar",
                    "import codigo.financiero.diagnostico_financiero as diagnostico\n"
                    "LOCAL = LOCAL / 'conjunta_b3/revalidacion_financiera'\n"
                    "diagnostico.LOCAL = LOCAL\n"
                    "diagnosticar = diagnostico.diagnosticar")
    NotebookClient(nb, timeout=600, kernel_name="python3",
                   resources={"metadata": {"path": str(RAIZ)}}).execute()
    salida.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(nb, salida)
    print(salida.relative_to(RAIZ))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("tipo", choices=["fisico", "conjunto", "financiero"])
    ejecutar(p.parse_args().tipo)
