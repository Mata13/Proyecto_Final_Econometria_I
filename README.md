# Proyecto final de Econometría I

## Clima espacial y mercados financieros

El proyecto busca investigar si las perturbaciones asociadas al clima espacial pueden tener consecuencias financieras sobre empresas cuyas operaciones, infraestructura o tecnologías sean susceptibles a estos fenómenos.

Partimos de la idea de que las afectaciones tecnológicas, los costos operativos y los cambios en la percepción del riesgo pueden modificar las expectativas de los participantes del mercado y, por tanto, reflejarse en los precios de los activos financieros.

**Acuerdo vigente, 20 de diciembre de 2026:** modelo B3 continuo por regímenes, una regresión por empresa, con beta y sensibilidades constantes, mínimo Dst y máximo AE por intervalo de cierre a cierre UTC, rendimientos logarítmicos ajustados y SPY ajustado como único benchmark. Sin interacciones Dst–AE, términos explícitos de agravamiento/recuperación ni rezagos; umbrales pendientes. Se seleccionaron **nueve de los 28 candidatos**: PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB. La [decisión documentada](docs/seleccion_universo_b3.md) y el [resumen reproducible](resultados/seleccion_b3_resumen.md) detallan tramos, cobertura y exclusiones. Este acuerdo actualiza las alternativas metodológicas de los documentos anteriores; sus ventanas y umbrales físicos no definen la muestra B3.

La [tabla central existente](docs/investigacion_empresas_candidatas/empresas_candidatas.csv) conserva sus 18 campos documentales y añade la selección. El [cruce empresa–episodio–mecanismo](resultados/tabla_19_empresa_episodio_b3.csv) distingue registros propios, exposición potencial y proxies. Se verificaron los 56 originales locales sin modificarlos ni publicar precios. Siguen pendientes la base sincronizada, el diagnóstico físico por intervalo y los rendimientos/modelos; los episodios documentales no delimitan la serie continua.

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

La [auditoría financiera](datos/bursatiles/auditoria_calidad.md) conserva los hallazgos reproducidos y las comprobaciones pendientes. Los [criterios de tratamiento financiero](docs/criterios_tratamiento_datos_financieros.md) explican los fundamentos y distinguen requisitos estructurales, propuestas operativas y decisiones por discutir.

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

El uso financiero previsto es exclusivamente universitario, académico, interno y no comercial. Los originales financieros se conservarán en `datos/bursatiles/descargas_locales/`, excluida de Git. Compartirlos entre integrantes también exige permiso aplicable; la visibilidad del repositorio no concede derechos sobre datos o derivados. Conforme avance el proyecto, se incorporará la información física adicional pertinente.

El [diagnóstico bursátil](datos/bursatiles/README.md) documenta fuentes, cobertura, identidad, acceso y pendientes de los 28 candidatos. Sus resultados están en el [inventario de disponibilidad](datos/bursatiles/inventario_disponibilidad.csv); no se publican series de precios descargadas.

La integridad de adquisición se verificó para los 28 CSV y 28 JSON. La [auditoría de calidad](datos/bursatiles/auditoria_calidad.md) distingue esa integridad de la validez financiera: un cierre no nulo puede ser cero, un precio arrastrado o pertenecer a un vehículo anterior. Ninguna de las dos referencias finlandesas cubre por sí sola toda la historia de Fortum; se conservan separadas y sin benchmark definitivo.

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

La línea financiera se encuentra en [`codigo/financiero/`](codigo/financiero/README.md): incluye el script importable [`verificar_disponibilidad.py`](codigo/financiero/verificar_disponibilidad.py), la correspondencia explícita de instrumentos y sus instrucciones de ejecución. El script independiente [`descargar_datos.py`](codigo/financiero/descargar_datos.py) permite seleccionar bloques, conservar originales locales, reutilizar adquisiciones compatibles y verificar archivos mediante SHA-256. El [registro de descargas](datos/bursatiles/registro_descargas.csv) distingue adquisiciones, reutilizaciones, errores y casos no adquiridos. Las [condiciones y resultados actuales](datos/bursatiles/README.md#preparación-y-ejecución-de-la-adquisición-17-de-diciembre-de-2026) documentan el respaldo de permiso confirmado, los resultados y las validaciones pendientes. Los notebooks y el módulo físico conservan sus ubicaciones.

La organización y documentación detallada de estos resultados se realizará una vez concluida la etapa actual de documentación de los datos.

## Desarrollo del proyecto

La investigación se desarrolla mediante dos líneas de trabajo complementarias: una dedicada a la adquisición, caracterización y procesamiento de información física, y otra dedicada a la investigación empresarial y al análisis de información financiera.

Ambas líneas se integrarán para evaluar qué fenómenos, empresas y periodos históricos podemos estudiar conjuntamente.

La selección empresarial y los acuerdos B3 vigentes se documentan en [seleccion_universo_b3.md](docs/seleccion_universo_b3.md). La etapa siguiente construirá intervalos sincronizados y diagnosticará el soporte de los regímenes, conservando el equilibrio entre fundamento físico y económico y viabilidad.

Los avances y las actividades correspondientes a cada etapa se mantendrán actualizados en la bitácora y el itinerario de investigación.

## Documentos de entrega

- [`ficha_especificacion.md`](ficha_especificacion.md): pregunta, datos, modelo, estimador, errores estándar, qué se reporta, signos esperados e identificación. Marca qué está decidido y qué falta confirmar.
- [`lista_de_verificacion.md`](lista_de_verificacion.md): lista de `Clase_15/05_Reproducibilidad` recorrida, con la evidencia de cada punto.

## Cómo reproducir la parte física

Requiere **Python 3.11.9**. Desde una carpeta nueva:

```bash
git clone https://github.com/Mata13/Proyecto_Final_Econometria_I.git
cd Proyecto_Final_Econometria_I
python -m venv .venv
# Windows: .venv\Scripts\activate    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

Después, en este orden y desde la raíz del repositorio:

1. `python codigo/verificar_omni_eventos.py`: verifica los 28 archivos de `datos/omni_eventos/` (`resultados/tabla_06`).
2. `python codigo/resumen_eventos.py`: resumen físico por ventana (`tabla_07`).
3. `python codigo/construir_eventos.py`: tabla maestra (`tabla_08`).
4. `python codigo/construir_catalogo.py`: catálogo central de episodios (`tabla_18`, `.csv` y `.md`).
5. `codigo/01_exploracion_omni.ipynb`, `codigo/02_exploracion_tormentas.ipynb` y `codigo/03_exploracion_eventos.ipynb`, cada uno con *Restart & Run All* (tablas 01–05 y 09–17, figuras 01–12).

**Semillas:** `np.random.default_rng(2026)` (permutaciones) y `np.random.default_rng(2027)` (bootstrap), en el cuaderno 03. **Verificación:** Dst de OMNI contra el publicado por Kioto (cuaderno 01, tabla 2; cuaderno 03, tabla 13) y la correlación de Spearman calculada por dos vías (cuaderno 03, sección 12). La parte financiera se reproduce con `codigo/financiero/` (ver su README).

## Declaración del uso de inteligencia artificial

> **[Revisar y confirmar antes de entregar: cada integrante completa su parte.]**

- **Claude (Anthropic), usado por Marco:**
  - **Código:** escribió el cuaderno `03_exploracion_eventos.ipynb`; los scripts `verificar_omni_eventos.py`, `resumen_eventos.py`, `construir_eventos.py`, `construir_catalogo.py` y `figuras_marco_conceptual.py`; y en `omni.py`, las funciones y constantes para los archivos por evento (`leer_evento`, `RELLENOS_EVENTO`) la nueva función `version_ae` y la fecha de corte actualizada de `version_dst`.
  - **Redacción:** los README de `datos/`, `docs/marco_conceptual.md`, `docs/plan_datos_eventos.md`, la ficha de especificación, la lista de verificación y esta sección.
  - **Referencias:** búsqueda y verificación de referencias y de las fechas y horas de las afectaciones documentadas.
  - **Revisión:** de los cuadernos 01 y 02.
  - [Marco: confirmar qué partes de los cuadernos 01 y 02 y de `omni.py` escribiste tú.]
- **ChatGPT, usado por Luis:** auditoría independiente de los datos bursátiles descargados (ver `datos/bursatiles/`). [Luis: completar si usaste IA en otra parte: investigación documental, código financiero o redacción.]
- **Confirmamos que:** toda referencia bibliográfica citada se verificó contra la fuente real; ningún resultado numérico proviene de un modelo generativo, porque todas las cifras salen de correr el código sobre los datos; y cada integrante puede explicar cada línea del código que entrega.

## Contribuciones

> **[Revisar y confirmar antes de entregar.]**

| Integrante | Qué hizo |
|---|---|
| Marco [apellidos por llenar] (415119571) | Línea física: descarga de OMNIWeb (serie continua, 19 tormentas y 28 ventanas por evento), cuadernos 01 y 02, revisión y ejecución del cuaderno 03, catálogo de episodios, documentación de los datos físicos |
| Luis [apellidos por llenar] ([número de cuenta]) | Línea empresarial y financiera: investigación documental de afectaciones (E01–E15 y EV), inventario de empresas candidatas, diagnóstico y descarga de datos bursátiles (`codigo/financiero/`), ficha de modelos candidatos |
| Ambos | Pregunta de investigación, muestra (25 episodios), variables físicas (Dst y AE), diseño por ventanas de eventos y decisiones metodológicas |
