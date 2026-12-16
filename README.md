# Proyecto final de Econometría I

## Clima espacial y mercados financieros

El proyecto busca investigar si las perturbaciones asociadas al clima espacial pueden tener consecuencias financieras sobre empresas cuyas operaciones, infraestructura o tecnologías sean susceptibles a estos fenómenos.

Partimos de la idea de que las afectaciones tecnológicas, los costos operativos y los cambios en la percepción del riesgo pueden modificar las expectativas de los participantes del mercado y, por tanto, reflejarse en los precios de los activos financieros.

Actualmente nos encontramos en una etapa de recopilación, documentación y análisis exploratorio de información física, empresarial y financiera. La delimitación definitiva de la investigación y la selección de la metodología econométrica se realizarán una vez evaluada la disponibilidad y compatibilidad de estos datos.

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

La carpeta [`docs/investigacion_empresas_candidatas/`](docs/investigacion_empresas_candidatas/) contiene los resultados de la investigación documental realizada para identificar empresas potencialmente expuestas a fenómenos del clima espacial y antecedentes de afectaciones tecnológicas.

Sus principales documentos son:

- [`README.md`](docs/investigacion_empresas_candidatas/README.md): descripción general de la investigación documental y del contenido de la carpeta.

- [`reporte_investigacion_empresas.md`](docs/investigacion_empresas_candidatas/reporte_investigacion_empresas.md): reporte de los mecanismos de afectación, empresas candidatas, antecedentes históricos y consideraciones sobre la viabilidad del análisis financiero.

- [`eventos_documentados_investigacion_empresas.md`](docs/investigacion_empresas_candidatas/eventos_documentados_investigacion_empresas.md): inventario de eventos identificados en la investigación documental, fenómenos físicos asociados, variables candidatas y prioridades de adquisición de datos. Su propósito es facilitar el cruce entre la información física y empresarial.

- [`references.csv`](docs/investigacion_empresas_candidatas/references.csv): inventario de referencias bibliográficas utilizadas en la investigación.

- [`reference-verification.md`](docs/investigacion_empresas_candidatas/reference-verification.md): registro de la verificación de referencias y sus limitaciones.

## Datos

Actualmente contamos con dos conjuntos de datos físicos procedentes de NASA OMNIWeb.

| Carpeta | Descripción |
|---|---|
| [`datos/omni_tormentas/`](datos/omni_tormentas/) | Datos correspondientes a ventanas temporales alrededor de tormentas geomagnéticas seleccionadas. |
| [`datos/omni_tormentas_continuo/`](datos/omni_tormentas_continuo/) | Serie horaria continua desde enero de 1998 hasta agosto de 2026, distribuida en bloques temporales. |

El archivo [`datos/referencia_spaceweatherlive_top50.csv`](datos/referencia_spaceweatherlive_top50.csv) contiene información de referencia sobre tormentas geomagnéticas.

Las instrucciones para documentar los datos existentes y las futuras adquisiciones se encuentran en [`datos/instrucciones_documentacion_datos.md`](datos/instrucciones_documentacion_datos.md).

Conforme avance el proyecto, se incorporarán los datos financieros y la información física adicional que resulte pertinente.

## Código y resultados

Actualmente la carpeta [`codigo/`](codigo/) contiene los primeros análisis exploratorios de los datos físicos:

- `01_exploracion_omni.ipynb`: exploración de la serie continua de datos OMNI.
- `02_exploracion_tormentas.ipynb`: exploración de las tormentas seleccionadas.
- `omni.py`: funciones auxiliares para trabajar con los datos OMNI.

Las tablas y figuras generadas durante estos análisis se encuentran en [`resultados/`](resultados/).

La organización y documentación detallada de estos resultados se realizará una vez concluida la etapa actual de documentación de los datos.

## Desarrollo del proyecto

La investigación se desarrolla mediante dos líneas de trabajo complementarias: una dedicada a la adquisición, caracterización y procesamiento de información física, y otra dedicada a la investigación empresarial y al análisis de información financiera.

Ambas líneas se integrarán para evaluar qué fenómenos, empresas y periodos históricos podemos estudiar conjuntamente.

La selección definitiva de las empresas, eventos, variables, hipótesis y metodologías se realizará de manera conjunta, procurando mantener un equilibrio entre fundamento físico y económico, rigor econométrico y viabilidad del proyecto.

Los avances y las actividades correspondientes a cada etapa se mantendrán actualizados en la bitácora y el itinerario de investigación.