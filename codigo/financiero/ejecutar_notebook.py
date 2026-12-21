"""Ejecuta la plantilla sin guardar salidas financieras en el archivo versionable."""

import nbformat
from nbclient import NotebookClient

from .procesar_finanzas import LOCAL, RAIZ


def ejecutar():
    plantilla = RAIZ / "codigo/financiero/04_diagnostico_financiero_b3.ipynb"
    notebook = nbformat.read(plantilla, as_version=4)
    NotebookClient(notebook, timeout=300, kernel_name="python3",
                   resources={"metadata": {"path": str(RAIZ)}}).execute()
    destino = LOCAL / "diagnostico_financiero_b3_ejecutado.ipynb"
    nbformat.write(notebook, destino)
    print(f"Notebook ejecutado exclusivamente en {destino.relative_to(RAIZ)}")


if __name__ == "__main__":
    ejecutar()
