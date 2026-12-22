# Proyecto final de Econometría I

> **Rectificación documental de cierre:** [CTRL-2001-11-24](docs/fe_erratas_CTRL-2001-11-24.md) tiene afectación operativa documentada en S02; su etiqueta histórica de control no acredita ausencia de afectación. B3 permanece congelado. [Preparación editorial y rutas](docs/preparacion_reporte_final.md).

## Clima espacial y mercados financieros

El proyecto busca investigar si las perturbaciones asociadas al clima espacial pueden tener consecuencias financieras sobre empresas cuyas operaciones, infraestructura o tecnologías sean susceptibles a estos fenómenos.

Partimos de la idea de que las afectaciones tecnológicas, los costos operativos y los cambios en la percepción del riesgo pueden modificar las expectativas de los participantes del mercado y, por tanto, reflejarse en los precios de los activos financieros.

**Acuerdo vigente, cierre del 21 de diciembre de 2026:** modelo B3 continuo por regímenes, una regresión por empresa, con beta y sensibilidades constantes, mínimo Dst y máximo AE por intervalo de cierre a cierre UTC, rendimientos logarítmicos porcentuales de cierres ajustados y SPY ajustado como único benchmark. Activación independiente por funciones bisagra aditivas, estimación MCO, sin interacciones Dst–AE, términos explícitos de agravamiento/recuperación, rezagos ni controles macroeconómicos adicionales. Se utiliza toda la serie elegible por empresa, sin panel balanceado. Los umbrales definitivos son c_D=100 y c_A=1000 en intensidad positiva; cuatro sensibilidades de un umbral a la vez, sin seleccionar por significancia. MCO con HAC Bartlett de cinco sesiones originales, corrección n/(n-p), inferencia asintótica y dos familias Holm predefinidas. Se seleccionaron **nueve de los 28 candidatos**: PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB. La [decisión documentada](docs/seleccion_universo_b3.md) y el [resumen reproducible](resultados/seleccion_b3_resumen.md) detallan tramos, cobertura y exclusiones. Este acuerdo actualiza las alternativas metodológicas de los documentos anteriores; sus ventanas y umbrales físicos no definen la muestra B3.

La [tabla central existente](docs/investigacion_empresas_candidatas/empresas_candidatas.csv) conserva sus 18 campos documentales y añade la selección. El [cruce empresa–episodio–mecanismo](resultados/tabla_19_empresa_episodio_b3.csv) distingue registros propios, exposición potencial y proxies. Se verificaron los 56 originales locales sin modificarlos ni publicar precios. La base sincronizada y los diagnósticos previos a estimación están completados, según el [procedimiento conjunto](docs/diagnostico_conjunto_b3.md). La etapa de estimación e inferencia se describe en el [procedimiento B3](docs/estimacion_b3.md); los episodios documentales no delimitan la serie continua.

La [tabla 16](resultados/tabla_16_serie_continua_dst_ae.csv) acredita 250,560 horas por índice, sin horas faltantes, duplicados ni códigos de faltante. Dst es provisional y AE *quick look* desde 2021: completitud no equivale a calidad homogénea. Los **47,230 pares potenciales** históricos dan **47,220 intervalos sincronizados** tras las diez exclusiones financieras documentadas de junio de 2005; son 7,185 intervalos temporales únicos, sin implicar independencia. El cruce identifica 19 episodios únicos cubiertos, con extremos de ventanas documentales; el [HTML](docs/especificacion_metodologica_final.html#cobertura-19) detalla la comprobación, sin presentarla como validación de umbrales o capacidad predictiva. Los cierres UTC, horario de verano, abreviadas y cobertura horaria completa se revalidaron sobre el contrato financiero vigente. RTX/EXC tienen tramos cortos y posible soporte limitado; SPY no controla todos los factores y puede absorber respuesta geomagnética común. La interpretación será de asociaciones condicionadas a SPY, sin atribución causal demostrada.


## Estimación B3 · 21 dic 2026

Se reutiliza la base sincronizada: nueve firmas, 47,220 filas, sin balancear.
Se estiman 72 especificaciones (M0/MD/MA/MDA y cuatro sensibilidades MDA por
empresa). Principal D100/A1000 con HAC5; sensibilidades HAC10/20 y HC1.
Se ponderan pares según posiciones originales de sesiones, sin comprimir huecos.
Holm al 5%: 18 contrastes físicos principales y nueve Wald en familia secundaria.
Los IC 95% son marginales. Las inferencias son asintóticas.

- [Decisiones, fórmulas, motivación y limitaciones](docs/estimacion_b3.md).
- [Plantilla reproducible sin salidas](codigo/06_estimacion_b3.ipynb).
- Módulos: `codigo/estimacion_b3.py`, `codigo/diagnosticos_estimacion_b3.py`,
  `codigo/ejecutar_estimacion_b3.py` y `codigo/validar_estimacion_b3.py`.
- Productos de auditoría, resultados y reporte: **`datos/bursatiles/procesados_locales/estimacion_b3/`**,
  íntegramente excluida de Git. Incluye `reporte_estimacion_b3.md`,
  `coeficientes_principales.csv`, `contrastes_fisicos_holm.csv`,
  `wald_conjunto_holm.csv`, `comparacion_modelos.csv`, sensibilidades,
  residuos/influencia, `exclusiones_bloques.csv`, trece figuras,
  `06_estimacion_b3_ejecutado.ipynb`, `manifiesto_estimacion.json`,
  `cierre_previo.json`, pruebas y `validacion_final.json`.

Reproducción con originales y cierre/selección locales ya disponibles, sin red
ni reconstruir finanzas/física (entorno instalado en
`requirements-estimacion-b3.txt`; no se instala durante la corrida):

```bash
OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg MPLCONFIGDIR=/tmp/mpl-b3 python3 codigo/validar_estimacion_b3.py notebook
OPENBLAS_NUM_THREADS=1 python3 codigo/validar_estimacion_b3.py pruebas
OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg MPLCONFIGDIR=/tmp/mpl-b3 python3 codigo/validar_estimacion_b3.py reproducir
python3 codigo/validar_estimacion_b3.py validar
```

Jupyter requiere sockets locales. En otra copia con insumos sincronizados auditados,
`python3 codigo/validar_estimacion_b3.py preparar` crea el cierre y la selección
antes de estimar; el comando de notebook también lo hace si faltan. Un cierre
existente se verifica y nunca se reemplaza. El cierre y los 54 bloques preseleccionados
se guardaron antes de estimar y se preservan; no se vuelven a seleccionar por
resultados. La segunda corrida usa salida separada. QR/SVD, ortogonalidad,
HAC estándar contiguo y dos referencias sintéticas con huecos verifican los
cálculos; se comprueba simetría/PSD e integridad de los 350 archivos previos.
Las cifras financieras permanecen en el reporte local. Ausencia de significancia
no demuestra ausencia de efecto; significancia no prueba causalidad. RTX/EXC
requieren especial reserva por concentración y pocos bloques físicos. HAC no
resuelve endogeneidad, omisiones, quiebres ni dependencia transversal de todos
los estimadores. No se hicieron descargas, commits ni push.

## Antecedente: sincronización definitiva y diagnóstico conjunto · 21 dic 2026

Se reutilizaron el contrato y la base financiera local de `master` `55bd84be`, sin
descargas ni cambios de dependencias. La agregación física definitiva conserva
47,220 filas y cobertura completa Dst/AE; coincide por dos implementaciones.
Los provisionales y originales permanecen íntegros. No se estimó ningún modelo.

- [Reporte físico definitivo](docs/reporte_fisico_b3_definitivo.md): regímenes, bloques, concentración, duración, episodios y diferencias del provisional.
- [Procedimiento, productos y límites](docs/diagnostico_conjunto_b3.md): reproducción y decisiones pendientes.
- [Notebook conjunto sin salidas](codigo/05_diagnostico_conjunto_b3.ipynb): integración y geometría del diseño con SPY.
- Base conjunta, reporte consolidado numérico, figuras y cuadernos financieros ejecutados: `datos/bursatiles/procesados_locales/conjunta_b3/`, excluida de Git.

En aquel diagnóstico D100/A1000 seguía siendo propuesta; el cierre de estimación posterior la confirma. Las nueve combinaciones diagnostican soporte;
las sensibilidades econométricas posteriores modifican un umbral a la vez.
Rango, estabilidad numérica, soporte e inferencia se distinguen explícitamente.
HAC, tratamiento de huecos y multiplicidad requieren revisión conjunta.

## Organización del repositorio

| Carpeta | Contenido |
|---|---|
| [`docs/`](docs/) | Documentación, fundamentos, avances y planeación de la investigación. |
| [`datos/`](datos/) | Datos recopilados y documentación sobre sus características y adquisición. |
| [`codigo/`](codigo/) | Scripts y notebooks utilizados para el procesamiento y análisis de datos. |
| [`resultados/`](resultados/) | Tablas, figuras y demás resultados generados durante los análisis. |

El archivo `requirements.txt` contiene las dependencias de Python utilizadas en el proyecto.

## Documentos principales

Las funciones documentales se distribuyen así; las decisiones vigentes no se infieren de propuestas históricas:

| Documento | Función |
|---|---|
| [HTML metodológico](docs/especificacion_metodologica_final.html) | Especificación extensa B3, ecuación, unidades, hipótesis y registro de decisiones: motivación, supuesto, consecuencias, alternativa y valor/recursos para explorarla. |
| [Ficha de especificación](ficha_especificacion.md) | Síntesis formal en el formato de la materia. |
| [Itinerario](docs/itinerario.md) | Estado y secuencia de implementación. |
| [Bitácora](docs/bitacora_investigacion.md) | Evolución histórica y cambios de decisiones. |
| [Selección B3](docs/seleccion_universo_b3.md) y documentos especializados | Evidencia, procedimientos y restricciones particulares; el inventario y los resultados conservan trazabilidad. |
| [Borrador](docs/borrador_proyecto.md), [modelos candidatos](docs/modelos_candidatos_econometria.html) y [plan físico anterior](docs/plan_datos_eventos.md) | Fundamentos y antecedentes explícitos; sus diseños alternativos no son requisitos de B3. |

La [auditoría financiera](datos/bursatiles/auditoria_calidad.md) conserva los hallazgos reproducidos y las comprobaciones pendientes. Los [criterios de tratamiento financiero](docs/criterios_tratamiento_datos_financieros.md) explican los fundamentos y distinguen requisitos estructurales, propuestas operativas y decisiones por discutir.

## Investigación documental empresarial

La carpeta [`docs/investigacion_empresas_candidatas/`](docs/investigacion_empresas_candidatas/) conserva dos investigaciones independientes sobre exposición empresarial y antecedentes tecnológicos. La investigación inicial identificó 14 candidatos; la complementaria cubrió los 15 episodios pendientes de la línea física e identificó 16 candidatos históricos o actuales, incluido un caso no elegible para su evento. Estos conteos no son una muestra ni pérdidas empresariales comprobadas.

Sus principales documentos son:

- [`README.md`](docs/investigacion_empresas_candidatas/README.md): descripción general de la investigación documental y del contenido de la carpeta.

- [`investigacion_inicial/reporte_investigacion_empresas.md`](docs/investigacion_empresas_candidatas/investigacion_inicial/reporte_investigacion_empresas.md): mecanismos de afectación, 14 empresas candidatas, antecedentes históricos y consideraciones de viabilidad financiera.

- [`investigacion_inicial/eventos_documentados_investigacion_empresas.md`](docs/investigacion_empresas_candidatas/investigacion_inicial/eventos_documentados_investigacion_empresas.md): inventario de eventos, fenómenos físicos, variables candidatas y prioridades de adquisición para el cruce físico y empresarial.

- [`investigacion_inicial/references.csv`](docs/investigacion_empresas_candidatas/investigacion_inicial/references.csv) y [`reference-verification.md`](docs/investigacion_empresas_candidatas/investigacion_inicial/reference-verification.md): referencias de la primera investigación, su verificación y limitaciones.

- [`investigacion_complementaria/investigacion_documental_geomagnetica.md`](docs/investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md): reporte y bibliografía de los 15 episodios, acompañado de tres CSV de afectaciones y observaciones, relaciones entre entidades y candidatos, y disponibilidad financiera preliminar.

- [`empresas_candidatas.csv`](docs/investigacion_empresas_candidatas/empresas_candidatas.csv): inventario operativo unificado de 28 registros de identidad bursátil, con tres coincidencias consolidadas y un desdoblamiento histórico de United. Conserva identidades por verificar y advertencias de no elegibilidad de los 18 campos históricos; los campos B3 añadidos documentan la selección definitiva, recortes y pares potenciales, sin acreditar sincronización. Sus convenciones y trazabilidad están en el README de la carpeta.

## Datos

Actualmente contamos con dos conjuntos de datos físicos procedentes de NASA OMNIWeb.

| Carpeta | Descripción |
|---|---|
| [`datos/omni_tormentas/`](datos/omni_tormentas/) | Datos correspondientes a ventanas temporales alrededor de tormentas geomagnéticas seleccionadas. |
| [`datos/omni_tormentas_continuo/`](datos/omni_tormentas_continuo/) | Serie horaria continua desde enero de 1998 hasta agosto de 2026, distribuida en bloques temporales. |

El archivo [`datos/referencia_spaceweatherlive_top50.csv`](datos/referencia_spaceweatherlive_top50.csv) contiene información de referencia sobre tormentas geomagnéticas.

Las instrucciones para documentar los datos existentes y las futuras adquisiciones se encuentran en [`datos/instrucciones_documentacion_datos.md`](datos/instrucciones_documentacion_datos.md).

El uso financiero previsto es exclusivamente universitario, académico, interno y no comercial. Los originales financieros se conservarán en `datos/bursatiles/descargas_locales/`, excluida de Git. Compartirlos entre integrantes también exige permiso aplicable; la visibilidad del repositorio no concede derechos sobre datos o derivados. B3 utiliza las series Dst/AE existentes; otras adquisiciones son alternativas futuras, no requisitos actuales.

El [diagnóstico bursátil](datos/bursatiles/README.md) documenta fuentes, cobertura, identidad, acceso y pendientes de los 28 candidatos. Sus resultados están en el [inventario de disponibilidad](datos/bursatiles/inventario_disponibilidad.csv); no se publican series de precios descargadas.

La integridad de adquisición se verificó para los 28 CSV y 28 JSON. La [auditoría de calidad](datos/bursatiles/auditoria_calidad.md) distingue esa integridad de la validez financiera: un cierre no nulo puede ser cero, un precio arrastrado o pertenecer a un vehículo anterior. Ninguna de las dos referencias finlandesas cubre por sí sola toda la historia de Fortum; se conservan separadas como antecedente de una empresa excluida, sin condicionar el benchmark SPY ya acordado para B3.

## Código y resultados

Actualmente la carpeta [`codigo/`](codigo/) contiene los primeros análisis exploratorios de los datos físicos:

- `01_exploracion_omni.ipynb`: exploración de la serie continua de datos OMNI.
- `02_exploracion_tormentas.ipynb`: exploración de las tormentas seleccionadas.
- `omni.py`: funciones auxiliares para trabajar con los datos OMNI.
- `03_exploracion_eventos.ipynb`: exploración descriptiva de los 26 episodios con afectación documentada y las 2 tormentas de control (`datos/omni_eventos/`), con verificación independiente.
- `verificar_omni_eventos.py`, `resumen_eventos.py` y `construir_eventos.py`: verifican los archivos por evento y construyen la tabla maestra de episodios. Orden de ejecución: estos tres scripts y después el cuaderno 03.
- `construir_catalogo.py`: catálogo central de episodios (`resultados/tabla_18_catalogo_episodios.csv` y `.md`): une los 21 eventos por umbral físico (Dst ≤ −200 nT) con los episodios documentados, con sus fechas, Dst y AE, afectaciones, entidades, empresas candidatas y variables físicas asociadas. Se corre después de `construir_eventos.py`.

El [`marco conceptual`](docs/marco_conceptual.md), §8, conserva cronología y conceptos del estudio de eventos como antecedentes. En B3 no se elige día 0 ni se estiman AR/CAR: se utilizan intervalos efectivos cierre a cierre UTC y toda la serie elegible.

Las tablas y figuras generadas durante estos análisis se encuentran en [`resultados/`](resultados/).

**Lectura de los notebooks físicos protegidos:** sus textos conservan referencias históricas al estudio de eventos. El cuaderno 01 todavía describe el uso exclusivo de Dst; el 02 remite a una regla anterior de la ficha y el 03 discute día 0/ventanas. Esas indicaciones no son acuerdos B3 vigentes, que utiliza Dst y AE en la serie continua; los análisis físicos se conservan sin modificar notebooks ni resultados.

La línea financiera se encuentra en [`codigo/financiero/`](codigo/financiero/README.md): incluye el script importable [`verificar_disponibilidad.py`](codigo/financiero/verificar_disponibilidad.py), la correspondencia explícita de instrumentos y sus instrucciones de ejecución. El script independiente [`descargar_datos.py`](codigo/financiero/descargar_datos.py) permite seleccionar bloques, conservar originales locales, reutilizar adquisiciones compatibles y verificar archivos mediante SHA-256. El [registro de descargas](datos/bursatiles/registro_descargas.csv) distingue adquisiciones, reutilizaciones, errores y casos no adquiridos. Las [condiciones y resultados actuales](datos/bursatiles/README.md#preparación-y-ejecución-de-la-adquisición-17-de-diciembre-de-2026) documentan el respaldo de permiso confirmado, los resultados y las validaciones pendientes. Los notebooks y el módulo físico conservan sus ubicaciones.

La [lista de verificación](lista_de_verificacion.md) distingue evidencia física registrada, comprobaciones documentales actuales y pruebas de sincronización y estimación ejecutadas, junto con las confirmaciones humanas pendientes.

## Desarrollo del proyecto

La investigación se desarrolla mediante dos líneas de trabajo complementarias: una dedicada a la adquisición, caracterización y procesamiento de información física, y otra dedicada a la investigación empresarial y al análisis de información financiera.

Ambas líneas se integrarán para evaluar qué fenómenos, empresas y periodos históricos podemos estudiar conjuntamente.

La selección empresarial y los acuerdos B3 vigentes se documentan en [seleccion_universo_b3.md](docs/seleccion_universo_b3.md). La sincronización y el diagnóstico de soporte ya están ejecutados; el siguiente paso es revisar conjuntamente umbrales e inferencia antes de autorizar la estimación.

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
- **ChatGPT/Codex, usado por Luis:** auditoría independiente de los datos bursátiles descargados (ver `datos/bursatiles/`), armonización documental del 20 de diciembre y asistencia en la implementación/ejecución B3 del 21 de diciembre, con módulos, pruebas, cuaderno y reporte local (ver bitácora). [Luis: completar si usaste IA en otra parte: investigación documental, código financiero o redacción.]
- **Confirmación pendiente de cada integrante:** verificar las fuentes reales de su bibliografía respetando los estados parciales del registro empresarial; confirmar la procedencia de sus cifras y que puede explicar cada línea del código que entrega. La armonización documental verifica cifras locales y no certifica todas las referencias externas.

## Contribuciones

> **[Revisar y confirmar antes de entregar.]**

| Integrante | Qué hizo |
|---|---|
| Marco [apellidos por llenar] (415119571) | Línea física: descarga de OMNIWeb (serie continua, 19 tormentas y 28 ventanas por evento), cuadernos 01 y 02, revisión y ejecución del cuaderno 03, catálogo de episodios, documentación de los datos físicos |
| Luis [apellidos por llenar] ([número de cuenta]) | Línea empresarial y financiera: investigación documental de afectaciones (E01–E15 y EV), inventario de empresas candidatas, diagnóstico y descarga de datos bursátiles (`codigo/financiero/`), ficha de modelos candidatos |
| Ambos | Pregunta de investigación, modelo B3 continuo por regímenes, universo de nueve empresas, variables Dst/AE, SPY ajustado y decisiones metodológicas; el diseño previo por ventanas se conserva como antecedente |
