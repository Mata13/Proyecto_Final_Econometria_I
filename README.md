# Proyecto final de Econometría I

## Clima espacial y mercados financieros

El proyecto busca investigar si las perturbaciones asociadas al clima espacial pueden tener consecuencias financieras sobre empresas cuyas operaciones, infraestructura o tecnologías sean susceptibles a estos fenómenos.

Partimos de la idea de que las afectaciones tecnológicas, los costos operativos y los cambios en la percepción del riesgo pueden modificar las expectativas de los participantes del mercado y, por tanto, reflejarse en los precios de los activos financieros.

Actualmente contamos con una exploración física inicial, la investigación documental empresarial consolidada y un diagnóstico financiero preliminar de los 28 candidatos. Se recuperaron temporalmente 21 series para comprobar disponibilidad; la adquisición definitiva sigue pendiente. La delimitación definitiva de la investigación y la selección de la metodología econométrica se realizarán una vez evaluada la disponibilidad y compatibilidad de estos datos.

## Organización del repositorio

| Carpeta | Contenido |
|---|---|
| [`docs/`](docs/) | Documentación, fundamentos, avances y planeación de la investigación. |
| [`datos/`](datos/) | Datos recopilados y documentación sobre sus características y adquisición. |
| [`codigo/`](codigo/) | Scripts y notebooks utilizados para el procesamiento y análisis de datos. |
| [`resultados/`](resultados/) | Tablas, figuras y demás resultados generados durante los análisis. |

El archivo `requirements.txt` contiene las dependencias de Python utilizadas en el proyecto.

## Documentos principales

El desarrollo y seguimiento del proyecto se organiza mediante tres documentos:

- [`docs/bitacora_investigacion.md`](docs/bitacora_investigacion.md): registro del estado actual de la investigación, los acuerdos establecidos entre ambos integrantes y los aspectos que todavía necesitamos definir.

- [`docs/itinerario.md`](docs/itinerario.md): actividades que debemos realizar, distribución de responsabilidades y siguientes pasos del proyecto.

- [`docs/borrador_proyecto.md`](docs/borrador_proyecto.md): desarrollo narrativo de la investigación, incluyendo su motivación, fundamentos físicos y económicos, posibles preguntas de investigación, consideraciones de identificación y alternativas metodológicas. Este documento servirá como base para la elaboración del reporte final.

La bitácora y el itinerario son los principales documentos de consulta para el trabajo cotidiano. El borrador permite conservar y desarrollar los fundamentos académicos de la investigación.

Las alternativas planteadas en el borrador no constituyen necesariamente decisiones definitivas. Los acuerdos vigentes se registran en la bitácora.

## Investigación documental empresarial

La carpeta [`docs/investigacion_empresas_candidatas/`](docs/investigacion_empresas_candidatas/) conserva dos investigaciones independientes sobre exposición empresarial y antecedentes tecnológicos. La investigación inicial identificó 14 candidatos; la complementaria cubrió los 15 episodios pendientes de la línea física e identificó 16 candidatos históricos o actuales, incluido un caso no elegible para su evento. Estos conteos no son una muestra ni pérdidas empresariales comprobadas.

Sus principales documentos son:

- [`README.md`](docs/investigacion_empresas_candidatas/README.md): descripción general de la investigación documental y del contenido de la carpeta.

- [`investigacion_inicial/reporte_investigacion_empresas.md`](docs/investigacion_empresas_candidatas/investigacion_inicial/reporte_investigacion_empresas.md): mecanismos de afectación, 14 empresas candidatas, antecedentes históricos y consideraciones de viabilidad financiera.

- [`investigacion_inicial/eventos_documentados_investigacion_empresas.md`](docs/investigacion_empresas_candidatas/investigacion_inicial/eventos_documentados_investigacion_empresas.md): inventario de eventos, fenómenos físicos, variables candidatas y prioridades de adquisición para el cruce físico y empresarial.

- [`investigacion_inicial/references.csv`](docs/investigacion_empresas_candidatas/investigacion_inicial/references.csv) y [`reference-verification.md`](docs/investigacion_empresas_candidatas/investigacion_inicial/reference-verification.md): referencias de la primera investigación, su verificación y limitaciones.

- [`investigacion_complementaria/investigacion_documental_geomagnetica.md`](docs/investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md): reporte y bibliografía de los 15 episodios, acompañado de tres CSV de afectaciones y observaciones, relaciones entre entidades y candidatos, y disponibilidad financiera preliminar.

- [`empresas_candidatas.csv`](docs/investigacion_empresas_candidatas/empresas_candidatas.csv): inventario operativo unificado de 28 registros de identidad bursátil, con tres coincidencias consolidadas y un desdoblamiento histórico de United. Incluye identidades por verificar y advertencias de no elegibilidad; no acredita cobertura de precios ni selecciona la muestra. Sus convenciones y trazabilidad están en el README de la carpeta.

## Datos

Actualmente contamos con dos conjuntos de datos físicos procedentes de NASA OMNIWeb.

| Carpeta | Descripción |
|---|---|
| [`datos/omni_tormentas/`](datos/omni_tormentas/) | Datos correspondientes a ventanas temporales alrededor de tormentas geomagnéticas seleccionadas. |
| [`datos/omni_tormentas_continuo/`](datos/omni_tormentas_continuo/) | Serie horaria continua desde enero de 1998 hasta agosto de 2026, distribuida en bloques temporales. |

El archivo [`datos/referencia_spaceweatherlive_top50.csv`](datos/referencia_spaceweatherlive_top50.csv) contiene información de referencia sobre tormentas geomagnéticas.

Las instrucciones para documentar los datos existentes y las futuras adquisiciones se encuentran en [`datos/instrucciones_documentacion_datos.md`](datos/instrucciones_documentacion_datos.md).

Conforme avance el proyecto, se incorporarán los datos financieros y la información física adicional que resulte pertinente.

El [diagnóstico bursátil](datos/bursatiles/README.md) documenta fuentes, cobertura, identidad, acceso y pendientes de los 28 candidatos. Sus resultados están en el [inventario de disponibilidad](datos/bursatiles/inventario_disponibilidad.csv); no se publican series de precios descargadas.

## Código y resultados

Actualmente la carpeta [`codigo/`](codigo/) contiene los primeros análisis exploratorios de los datos físicos:

- `01_exploracion_omni.ipynb`: exploración de la serie continua de datos OMNI.
- `02_exploracion_tormentas.ipynb`: exploración de las tormentas seleccionadas.
- `omni.py`: funciones auxiliares para trabajar con los datos OMNI.
- `03_exploracion_eventos.ipynb`: exploración descriptiva de los 26 episodios con afectación documentada y las 2 tormentas de control (`datos/omni_eventos/`), con verificación independiente.
- `verificar_omni_eventos.py`, `resumen_eventos.py` y `construir_eventos.py`: verifican los archivos por evento y construyen la tabla maestra de episodios. Orden de ejecución: estos tres scripts y después el cuaderno 03.
- `construir_catalogo.py`: catálogo central de episodios (`resultados/tabla_18_catalogo_episodios.csv` y `.md`): une los 21 eventos por umbral físico (Dst ≤ −200 nT) con los episodios documentados, con sus fechas, Dst y AE, afectaciones, entidades, empresas candidatas y variables físicas asociadas. Se corre después de `construir_eventos.py`.

Los conceptos para cruzar episodios con precios (día 0, fechas de un episodio, ventanas, tormentas de control) están en [`docs/marco_conceptual.md`](docs/marco_conceptual.md), §8.

Las tablas y figuras generadas durante estos análisis se encuentran en [`resultados/`](resultados/).

La línea financiera se encuentra en [`codigo/financiero/`](codigo/financiero/README.md): incluye el script importable [`verificar_disponibilidad.py`](codigo/financiero/verificar_disponibilidad.py), la correspondencia explícita de instrumentos y sus instrucciones de ejecución. La descarga definitiva se implementará por separado. Los notebooks y el módulo físico conservan sus ubicaciones.

La organización y documentación detallada de estos resultados se realizará una vez concluida la etapa actual de documentación de los datos.

## Desarrollo del proyecto

La investigación se desarrolla mediante dos líneas de trabajo complementarias: una dedicada a la adquisición, caracterización y procesamiento de información física, y otra dedicada a la investigación empresarial y al análisis de información financiera.

Ambas líneas se integrarán para evaluar qué fenómenos, empresas y periodos históricos podemos estudiar conjuntamente.

La selección definitiva de las empresas, eventos, variables, hipótesis y metodologías se realizará de manera conjunta, procurando mantener un equilibrio entre fundamento físico y económico, rigor econométrico y viabilidad del proyecto.

Los avances y las actividades correspondientes a cada etapa se mantendrán actualizados en la bitácora y el itinerario de investigación.
