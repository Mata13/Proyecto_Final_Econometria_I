# Preparación editorial y rutas de entrega

> **Estado posterior:** este documento es un registro histórico. El repositorio ya es privado, los requisitos se reorganizaron ([correspondencia](../entornos/README.md)) y la [guía de reproducción](reproducibilidad_entrega_final.md) describe el estado vigente.

> **Estado al 22 de diciembre de 2026:** se integraron los textos estudiantiles en `docs/reporte_final.pdf` y `README.md`, con las figuras editoriales de este plan. Véase el [cierre vigente](cierre_entrega_estudiantes.md). La descripción «no se crea todavía» que sigue corresponde al trabajo histórico del PR #6; las rutas financieras permanecen pendientes porque el origen sigue público.

El destino reservado para el texto estudiantil es `docs/reporte_final.pdf`.
No se crea todavía ese archivo ni se sustituye el README. Este documento es
una guía técnica de integración. La rectificación obligatoria está en la
[fe de erratas de CTRL-2001-11-24](fe_erratas_CTRL-2001-11-24.md).

Los respaldos tendrán su destino en `resultados/reporte_final/`. Por ahora esta
carpeta contiene únicamente figuras físicas/editoriales y comprobantes de cierre.
Los cuadros y gráficos financieros permanecen en
`resultados/entrega_final_local/`, ignorados, y en su candidato privado histórico.
No se copian al árbol público durante este cierre.

## Correspondencia para el texto estudiantil

Todas las referencias de la tercera columna se resuelven **desde `docs/reporte_final.pdf`**.
El [mapa completo por archivo](../resultados/reporte_final/mapa_rutas_entrega.csv)
añade huellas, disponibilidad y clase de evidencia; registra también rutas
pendientes y no las presenta como enlaces disponibles en GitHub.
Las dos cachés `.cache_yfinance` del candidato histórico aparecen como
**EXCLUIDAS**, sin destino ni enlace: no forman parte de los originales que
deben entregarse. Consultar el filtro de transferencia del cierre técnico.

| Evidencia local | Destino definitivo | Referencia relativa desde el reporte |
|---|---|---|
| `resultados/entrega_final_local/principal/` | `resultados/reporte_final/principal/` | `../resultados/reporte_final/principal/<archivo>` |
| `resultados/entrega_final_local/complementarios/` | `resultados/reporte_final/complementarios/` | `../resultados/reporte_final/complementarios/<archivo>` |
| `resultados/entrega_final_local/auditoria/` | `resultados/reporte_final/auditoria/` | `../resultados/reporte_final/auditoria/<archivo>` |
| `resultados/entrega_final_local/reproduccion_certificada/` | `resultados/reporte_final/reproduccion_certificada/` | `../resultados/reporte_final/reproduccion_certificada/<archivo>` |
| `resultados/entrega_final_local/reproduccion/` | `resultados/reporte_final/reproduccion/` | `../resultados/reporte_final/reproduccion/<archivo>` (intento histórico incompleto) |
| `datos/bursatiles/descargas_locales/` | misma ruta, sólo en privado | `../datos/bursatiles/descargas_locales/<archivo>` |
| `datos/bursatiles/procesados_locales/` | misma ruta, sólo en privado | `../datos/bursatiles/procesados_locales/<archivo>` |
| Originales físicos y catálogo histórico | sus rutas actuales | `../datos/...` o `../resultados/...`, junto con la fe de erratas |

Los ocho gráficos del principal histórico siguen en su copia original. Para la
dispersión de regímenes, **seleccionar la versión editorial siguiente**, en vez
de la copia de `principal/figuras/` que aún dice «umbrales propuestos».
No se reescriben las rutas internas de los manifiestos originales: expresan
procedencia histórica, y se traducen mediante el mapa nuevo.

## Figuras listas para integración

Generación sin descarga ni ejecución de análisis:

```bash
PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg MPLCONFIGDIR=/tmp/mpl-cierre-academico \
  python3 codigo/figuras_reporte_final.py
PYTHONDONTWRITEBYTECODE=1 python3 codigo/validar_cierre_academico.py
```

Usa NumPy, pandas y Matplotlib del entorno B3 instalado; las versiones y huellas
quedan en [el manifiesto editorial](../resultados/reporte_final/figuras/manifiesto_figuras_reporte.json).
Los originales conservan sus nombres y bytes. La figura de mayo reutiliza la
función original con otro destino y la leyenda solicitada. La dispersión lee los
extremos definitivos ya agregados y comprueba sus conteos contra la tabla 04;
conserva puntos, cortes y escala. El evento lee su archivo OMNI local y la
maestra documental; conserva las marcas del mínimo Dst y del lanzamiento y los
umbrales de referencia históricos. La marca de lanzamiento no acredita el
instante exacto de pérdida de satélites. No se reestiman modelos ni se recalcula
la agregación física B3.

| Figura seleccionada | Referencia Markdown desde el reporte | Procedencia y cambio |
|---|---|---|
| Mayo de 2024 | `../resultados/reporte_final/figuras/fig_mc_01_tormenta_mayo_2024.png` | Elaboración del proyecto con OMNI 2 horario / WDC Kyoto. «umbral de la exploración física inicial». |
| Dispersión principal B3 | `../resultados/reporte_final/figuras/fig_b3d_05_dispersion_regimenes_principal.png` | Elaboración del proyecto con productos físicos definitivos. «umbrales de la especificación principal B3», D100/A1000. |
| EV-2022-02, dos paneles | `../resultados/reporte_final/figuras/EV-2022-02.png` | Elaboración del proyecto; NASA/GSFC OMNIWeb y WDC Kyoto. Dst provisional y AE quick look; unidades nT, tiempo UT. Fuentes documentales y sus DOI en la maestra/manifiesto. |
| Mecanismo causal | `../resultados/reporte_final/figuras/DAG_mecanismo_causal.svg` | Diagrama conceptual del proyecto, presentado en `docs/borrador_proyecto.md`; no es identificación causal demostrada. Versión legible con fondo blanco y texto oscuro, sin cambiar nodos/aristas. Autoría individual no acreditada dentro del SVG: confirmar con el equipo para contribuciones. |
| Fases del Dst | `assets/figures/fases_tormenta_dst_pennati2026.jpg` | Archivo original disponible. Pennati, Ekelund, Hu, Peng y Markidis (2026), Fig. 1, DOI 10.1016/j.jocs.2026.102821; adaptación de Echer et al. (2011), según la atribución documentada en `marco_conceptual.md`. |

Atribución preparada para la última figura: «Reproducida sin cambios de Pennati
et al. (2026), Fig. 1, [artículo](https://doi.org/10.1016/j.jocs.2026.102821).
Los autores la adaptaron de Echer et al. (2011).
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)».
La atribución y licencia están registradas en el marco conceptual existente.
En este cierre se localizó la [ficha editorial primaria](https://www.sciencedirect.com/science/article/pii/S1877750326000396),
que identifica el artículo y el acceso abierto Creative Commons; el acceso
directo al texto/PDF falló. Queda pendiente conservar un comprobante primario
del subtipo CC BY 4.0 y del pie de Fig. 1 antes de declarar esa verificación
bibliográfica independiente completada. No se altera ni se sustituye el JPG.

El SVG original `docs/assets/figures/DAG_mecanismo_causal.svg` también existe,
se analiza como XML válido y conserva su huella. Su texto claro sobre fondo
transparente pierde contraste en páginas blancas: por eso se prepara un derivado
editorial vectorial. No se asigna una licencia nueva al diagrama.

### Vista de integración de las figuras nuevas

![Tormenta de mayo de 2024: versión editorial](../resultados/reporte_final/figuras/fig_mc_01_tormenta_mayo_2024.png)

![Regímenes de la especificación principal B3](../resultados/reporte_final/figuras/fig_b3d_05_dispersion_regimenes_principal.png)

![EV-2022-02: Dst y AE, con marcas temporales](../resultados/reporte_final/figuras/EV-2022-02.png)

![Mecanismo conceptual del proyecto](../resultados/reporte_final/figuras/DAG_mecanismo_causal.svg)

![Fases de la tormenta, Pennati et al. (2026), Fig. 1; atribución anterior](assets/figures/fases_tormenta_dst_pennati2026.jpg)

PNG, JPG y SVG estático son formatos de imagen utilizables en Markdown de
GitHub. El validador comprueba existencia, decodificación, SVG sin scripts ni
recursos externos y resolución relativa desde el reporte reservado. No se
afirma haber probado una página remota nueva: no hay commit ni publicación.
Los nuevos archivos deben incorporarse posteriormente para verse en GitHub;
los respaldos financieros requieren además visibilidad privada confirmada.

Los pasos privados, la clasificación de insumos y las limitaciones están en
[el cierre técnico](cierre_academico.md).
