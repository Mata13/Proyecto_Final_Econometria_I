# Bitácora de investigación


## 21 de diciembre de 2026 (UTC−6) — Estimación econométrica B3

Asistencia: Codex, por solicitud explícita de implementar y ejecutar la etapa.
Se partió de `master` limpio, `dbb1b5f`, alineado con `origin/master`; no se
hicieron commits ni push. Se leyeron HTML, ficha, verificación, selección,
tratamiento/procesamiento financiero, diagnóstico físico definitivo,
procedimiento/reporte conjunto, itinerario y esta bitácora. Se reutilizó la base
sincronizada existente: nueve empresas, 47,220 filas y 7,185 intervalos únicos,
SPY ajustado único y recortes intactos. No se balanceó, descargó ni reconstruyó
preprocesamiento alguno; no se instalaron ni actualizaron paquetes.

Antes de estimar se registró el [cierre metodológico](estimacion_b3.md) y su
huella, configuración y selección de bloques en `cierre_previo.json` local.
Principal MDA D100/A1000, funciones bisagra por 100 nT de exceso y rendimientos
logarítmicos porcentuales, intercepto y parámetros constantes. La propuesta se
confirmó por representación documental, activaciones/bloques, variación separable,
multicolinealidad y concentración ya auditadas; sin consultar coeficientes.
Se explicitaron las restricciones de RTX/EXC (35 activaciones Dst en 26 bloques,
ocho aisladas, concentración de Z², tramos recientes y calidad provisional).
Se seleccionaron previamente los tres bloques principales por Z² de cada
bisagra/empresa, tolerancia cero: 54 selecciones y 41 intervalos de bloque
únicos por empresa para exclusiones individuales diagnósticas.

Se implementaron módulos reutilizables MCO QR, verificación SVD/GELSD,
HAC Bartlett y diagnósticos. Principal L=5 sesiones previstas, n/(n-p),
con pesos según distancia real en posiciones originales, sin comprimir huecos
ni imputar; L=10/20 y HC1 complementarios. z bilaterales, IC marginales 95% y
Wald chi² asintóticos; Holm 5% para 18 gamma principales y familia secundaria
separada de nueve Wald. Los IC no son simultáneos. Se estimaron 72
especificaciones (cuatro modelos y cuatro sensibilidades MDA por empresa),
siempre con idéntica muestra. Sin interacciones, rezagos en media, recuperación
ni controles adicionales; sin cambiar reglas tras resultados.

Se generaron distribución/QQ/evolución y volatilidad anual de residuos,
ACF de residuos/cuadrados por distancia real, Koenker–BP/BG5/ARCH5 auxiliares,
correlaciones contemporáneas con N por pareja, leverage/studentizados/Cook/
DFFITS/DFBETAS y exclusiones individuales de bloques conservando posiciones.
Estas exclusiones no reemplazan el principal ni justifican eliminar filas.
El reporte interpreta asociaciones condicionadas a SPY y la otra bisagra,
separa magnitud, precisión, significancia y robustez, y conserva limitaciones
y alternativas del HTML. Las pruebas residuales no acreditan exogeneidad.
HAC no resuelve endogeneidad, omisiones, quiebres, covarianza transversal de
todos los estimadores ni pocos episodios independientes.

Los resultados financieros se conservan únicamente en
`datos/bursatiles/procesados_locales/estimacion_b3/`: tablas principales, Holm,
Wald, modelos/sensibilidades, residuos/influencia, trece figuras, reporte,
notebook ejecutado y manifiestos. La plantilla `codigo/06_estimacion_b3.ipynb`
queda sin salidas. Se actualizaron ficha, HTML, lista, itinerario y README.
No se copian estimaciones financieras a documentación versionable.

Validación: 101 pruebas aprobadas, sin omisiones (23 físicas, 38 financieras,
19 de integración y 21 nuevas de estimación). QR/SVD y ortogonalidad;
HAC contiguo estándar y HC1 frente a statsmodels 0.14.1; dos cálculos
independientes con huecos (kernel denso y suma doble), pruebas adversariales,
simetría/PSD y familias/IC contrastados. Se preservan los 350 archivos
preexistentes de datos/resultados y se verifican 102 huellas de manifiestos
previos; las pruebas financieras revalidan además los 56 originales.
La segunda corrida usa salida separada y compara tablas/figuras/reporte por
SHA-256. Logs, comparación y validación final quedan locales. Jupyter requirió
la autorización de la herramienta para sockets locales, sin consultas externas.

Pendientes humanos: revisión final de cifras/bibliografía, comprensión del
código y anexar el permiso anunciado. No condicionan esta ejecución local
a nuevas adquisiciones ni a cambiar la muestra. Los registros siguientes
se conservan como historia de decisiones anteriores.

**21 de diciembre de 2026 (UTC−6) — Correcciones técnicas de la auditoría del PR**

Sobre `feat/b3-integrated-diagnostics`, HEAD `a9de2fa77fffedaeb6982f785f985bc50ad4ae5e`, se corrigieron dos detalles sin ampliar el alcance: el validador ya no exige HEAD `55bd84be`; conserva por separado la base histórica de la intervención, el commit de generación de productos y el commit utilizado en su validación/reproducción posterior, con compatibilidad para el manifiesto anterior. La normalización UTC rechaza instantes subsegundo antes de formatearlos, incluidas fracciones textuales menores que la resolución del parser y columnas ya parseadas; no crea coincidencias por truncamiento. Las representaciones equivalentes de segundos enteros siguen siendo admisibles.

Se añadieron dos pruebas de regresión, se reejecutó el notebook conjunto y se actualizaron las huellas/manifiestos afectados. Aprobaron 23 pruebas físicas, 38 financieras y 19 de integración (80 en total). Los 51 productos existentes comparados (CSV, figuras y reporte local) conservaron exactamente sus SHA-256 y los 256 archivos protegidos permanecieron íntegros. El [procedimiento conjunto](diagnostico_conjunto_b3.md) documenta los nuevos campos de procedencia y las comprobaciones. No se estimaron modelos ni cambiaron decisiones metodológicas; no hubo commits ni push. Asistencia: Codex.

**21 de diciembre de 2026 (UTC−6) — Sincronización definitiva y diagnóstico conjunto previo a B3**

Se partió de `master` limpio en `55bd84be`. Se leyeron la especificación y los antecedentes financieros/físicos y se reutilizaron directamente el contrato financiero original y la base local. No se reconstruyeron calendarios, duplicó el contrato ni cambiaron dependencias. Se adaptó el cuaderno físico 04 al modo definitivo y a pandas 2.1.1, conservando el módulo de agregación y los provisionales. Las plantillas quedan sin salidas; las ejecuciones se guardan separadas.

Resultado: **47,220 empresa–intervalos, 7,185 intervalos únicos**, cobertura completa Dst/AE, cero horas parciales o faltantes y coincidencia entre ambas implementaciones y el catálogo. Respecto del provisional sólo faltan diez filas en dos intervalos de junio de 2005 por cierre SPY/AMEX no certificado. Cinco huecos empresariales explicados cortan bloques; no se puentean. En los intervalos comunes no cambian extremos, horarios ni calidad. D100/A1000 propuesto produce 6,583 intervalos únicos inactivos, 44 sólo Dst, 428 sólo AE y 130 ambos; 120 bloques Dst y 422 AE con tolerancia 0. La representación de los 19 episodios no cambia.

La unión se valida uno a uno sobre las cuatro claves; se preservan todos los rendimientos elegibles, tramos, alertas y metadatos. Se construyeron base local, notebook conjunto y diagnósticos de las nueve configuraciones: rango algebraico/numérico, SVD y condición comparable, correlaciones/VIF incluyendo SPY, variabilidad ortogonal, leverage y concentración por intervalos/bloques. La geometría sólo recibe X; no utiliza rendimientos empresariales. Los productos y cifras derivados de SPY permanecen en la carpeta local ignorada, junto con el reporte consolidado y manifiestos. Los productos exclusivamente físicos se separan en `resultados/fisica_b3/definitivo/`.

Se ejecutaron los notebooks físico definitivo, conjunto y financiero; el financiero redirige sus salidas para conservar las anteriores. Se corrieron las pruebas existentes de ambas líneas y las nuevas de integración; las huellas y repetición de productos se documentan en `conjunta_b3/validacion_final.json` local. Jupyter requirió superar la limitación de sockets del aislamiento mediante la autorización de la herramienta; no hubo acceso externo. Originales, catálogos, provisional y productos financieros anteriores se comparan con la huella previa.

El [reporte físico definitivo](reporte_fisico_b3_definitivo.md) y el [procedimiento conjunto](diagnostico_conjunto_b3.md) documentan hallazgos, simplificaciones, consecuencias y alternativas. Siguen pendientes revisar umbrales, soporte RTX/EXC, dependencia temporal/transversal, HAC (ancho de banda/huecos), familia de pruebas y multiplicidad. Las nueve combinaciones son diagnóstico; las sensibilidades posteriores cambian un umbral a la vez. No se estimaron B3/M0/MD/MA ni coeficientes, residuos empresariales, valores p o ajuste; no se cerraron decisiones metodológicas. No hubo descargas, commits ni push. Asistencia: Codex; revisión y decisiones de Marco y Luis pendientes.

## Registros anteriores (se conservan a su fecha)

**20 de diciembre de 2026 (UTC−6) — Armonización documental de la especificación B3**

Intervención exclusivamente documental en `feat/add_financial_data`, iniciada con el árbol de trabajo limpio. Se armonizaron el [HTML metodológico](especificacion_metodologica_final.pdf), la [ficha de la materia](../ficha_especificacion.md), la [lista de verificación](../lista_de_verificacion.md), README principal, borrador, itinerario y documentación especializada. El HTML conserva su diseño, diagramas, ecuaciones, unidades, escala por 100 nT de exceso e hipótesis; se actualizó el universo cerrado y se añadieron las cifras de sus episodios cubiertos. No se adoptaron decisiones metodológicas adicionales: HAC, multiplicidad, bordes horarios y umbrales definitivos siguen pendientes de configuración/acuerdo.

La jerarquía queda explícita: HTML para especificación extensa y registro de decisiones; ficha para síntesis formal; itinerario para estado/secuencia; esta bitácora para evolución histórica; documentos especializados para evidencia y procedimientos. Borrador, comparación de modelos, plan físico anterior y conceptos de estudio de eventos se conservan señalados como antecedentes. AR/CAR, ventanas, placebos y benchmarks por mercado no son requisitos vigentes B3. La matriz del HTML conserva decisión, motivación, supuesto/restricción, consecuencias, alternativa y valor/recursos para explorarla; las alternativas no se vuelven tareas obligatorias.

**Verificación numérica independiente y local:** se leyó la tabla 19, se filtró `episodio_relevante_cubierto_b3=si`, se deduplicó `id_episodio` y se unió con los extremos de la tabla 18. Se confirmaron **82 vínculos y 19 episodios únicos**. Con interpolación lineal en posición `(n−1)p`, percentiles 10/25/50 de −Dst mínimo: **201.6/215/237 nT**; AE máximo: **1182.2/1503/1664 nT**. Cobertura estricta Dst −50/−100/−200: **19/18/17 de 19**; AE 500/1000/1500: **19/19/14 de 19**. Se conserva la revisión previa de 23 episodios como antecedente. Son extremos de ventanas documentales y conteos preliminares por fechas civiles, sin validar umbrales definitivos, capacidad predictiva ni exposiciones sincronizadas. No se regeneraron las tablas.

La suma de los pares potenciales de las nueve seleccionadas en el inventario confirma **47,230**, sin convertirlos en observaciones sincronizadas ni réplicas independientes. Se contrastó la tabla 16: **250,560 horas por índice**, sin horas faltantes, duplicados ni códigos de faltante; Dst provisional y AE quick look desde 2021 impiden inferir calidad homogénea. Se explicitaron cierres UTC efectivos/calendarios/horario de verano/sesiones abreviadas, tramos cortos RTX/EXC, proxies físicas, parámetros constantes como supuesto y límites de SPY: factores omitidos y posible absorción de respuesta geomagnética común. La interpretación es de asociaciones condicionadas, sin causalidad demostrada.

Se verifican referencias internas y conservación de bloques visuales/matemáticos mediante lectura de archivos. Las comprobaciones físicas históricas mantienen su procedencia, sin reejecutar notebooks ni presentarlas como nuevas. Las pruebas financieras de sincronización, estimación e inferencia permanecen sin marcar. La revisión global comprobó 907 enlaces internos de los Markdown/HTML versionados, sin destinos ni anclas ausentes, y cotejó las 56 huellas originales contra el manifiesto, sin discrepancias. Persisten referencias históricas incompatibles en los notebooks protegidos: 01 dice sólo Dst, 02 remite a una regla anterior de la ficha y 03 plantea día 0/ventanas. El README las identifica como antecedentes; no se alteran los notebooks. No se detectan especificaciones actuales incompatibles en la documentación armonizada. Las huellas antes/después permiten comprobar que datos originales, scripts, notebooks, inventario empresarial, catálogos y resultados generados permanecen intactos. El manifiesto histórico de selección se conserva: su huella de `criterios_tratamiento_datos_financieros.md` describe la versión anterior a esta armonización, no certifica el nuevo texto.

**Pendientes:** implementar y validar cierres/intervalos, bordes y acciones corporativas en los tramos seleccionados; construir después la base continua sincronizada y diagnosticar soporte/bloques; acordar umbrales definitivos y reglas de inferencia antes de estimar. Principales propuestos Dst −100 nT y AE 1,000 nT, con cuatro sensibilidades de un umbral a la vez y sin selección por significancia. Anexar el permiso anunciado y confirmar referencias, contribuciones y comprensión individual antes de entregar. No se modificó la selección empresarial ni se fijaron umbrales; no hubo descargas, construcción de base, cálculo de rendimientos, regresiones, commit ni push. Codex asistió en esta armonización documental y en los cálculos de comprobación sobre CSV existentes.

## Registro de selección previo (se conserva a su fecha)

**20 de diciembre de 2026 (UTC−6) — Selección empresarial definitiva B3**

Se adoptan los acuerdos proporcionados por el equipo: B3 global continuo por regímenes, una regresión por empresa, beta y sensibilidades constantes, mínimo Dst y máximo AE por cierre a cierre UTC, rendimiento logarítmico ajustado y SPY ajustado único; sin interacciones Dst–AE, términos explícitos de agravamiento/recuperación ni rezagos. Los umbrales siguen pendientes. Este acuerdo actualiza las alternativas de los registros históricos siguientes.

Se reutilizaron investigaciones, inventario empresarial, correspondencias, disponibilidad, registro, referencias y auditoría, sin nuevas consultas ni descargas. Se evaluaron 28 registros: **nueve seleccionados (PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB) y 19 excluidos**, con decisiones individuales en el [inventario ampliado](investigacion_empresas_candidatas/empresas_candidatas.csv). Sus 18 campos originales se conservaron exactamente. Se distinguen registros propios, exposición potencial, proxies económicos y evidencia insuficiente; ni falta de incidentes propios ni movimientos bursátiles determinan la selección.

La simplificación US/USD evita monedas y calendarios internacionales con SPY. Se admiten canales geomagnéticos indirectamente representados por Dst/AE: GIC, campo para MWD, ionosfera/GNSS y calentamiento/arrastre LEO. VSAT/TSAT, aerolíneas y RKLB no ingresan automáticamente por fenómenos dominados por partículas/R/S o vínculos insuficientes. Las extranjeras e históricas conservan su documentación sin reconstruirlas. IRDM empieza tras GHL, GSAT desde su tramo documentado, EXC desde 2022-02-03 para no cruzar la distribución CEG pendiente, y RTX desde el contrato WAAS de 2022-09-14. Las cinco series largas usan cierres desde 1998-01-02. Todos los finales son 2026-07-31.

El [script local reproducible](../codigo/financiero/seleccionar_universo_b3.py) verificó las 56 huellas y pares de cierres ajustados finitos/positivos de empresa y SPY, sin calcular rendimientos. Examinó 784 combinaciones del catálogo y conservó 314 relaciones sustentadas: 82 vínculos cubiertos de las seleccionadas corresponden a 19 episodios únicos. Las analogías adicionales se distinguen de los vínculos previos y no se convierten en daños empresariales. Las ventanas existentes sólo comprueban disponibilidad documental cercana, no delimitan B3. El [informe](seleccion_universo_b3.md), [resumen](../resultados/seleccion_b3_resumen.md) y [manifiesto](../resultados/seleccion_b3_validacion.json) documentan conteos, fuentes, restricciones y reproducción.

Al inicio `feat/add_financial_data` no contenía los últimos cambios de master. Se integraron con `git merge --no-commit --no-ff master`, sin conflictos, preservando catálogo, datos y cuadernos recibidos. La integración queda abierta sin commit; no hubo commit ni push. No se calcularon rendimientos, correlaciones ni regresiones, se fijaron umbrales ni se hizo diagnóstico estadístico detallado de Dst/AE. La siguiente etapa construirá la base continua sincronizada y verificará soporte de regímenes; no requiere resolver instrumentos excluidos. La constancia de coeficientes y los índices globales son simplificaciones con límites, no estabilidad tecnológica ni causalidad comprobadas.

## Registro anterior (se conserva como historial)

**Actualización: 17 de diciembre de 2026, UTC−6 — Auditoría financiera documentada y fundamentos de tratamiento**

Se conservan los acuerdos de la reunión del 15 de diciembre; esta actualización registra avances y la secuencia de trabajo, sin fijar muestra ni metodología.

## Lo que ya acordamos

- Investigar la posible relación entre fenómenos de clima espacial y los rendimientos bursátiles de empresas cuya exposición pueda justificarse por sus tecnologías, infraestructura u operaciones. Durante la exploración contemplaremos la posibilidad de incluir otros fenómenos geomagnéticos, además de las tormentas geomagnéticas.
- Partir de un mecanismo físico, tecnológico y económico que permita explicar por qué el mercado podría reaccionar, tanto ante afectaciones reales como ante alertas preventivas antes de ocurridos los eventos.
- Desde el lado financiero, utilizar empresas individuales con exposición justificable al fenómeno natural. 
- Completar ambas líneas de adquisición de datos, tanto del fenómeno  físico, como del lado financiero, y analizarlos de manera cruzada para definir el alcance definitivo a partir de la plausibilidad permitida por la información disponible.
- **Marco** se encarga de los datos físicos; **Luis**, de la investigación empresarial y de los datos bursátiles. La integración, delimitación del proyecto y decisiones metodológicas se realizan entre ambos. Documentaremos los datos, procedimientos y avances para que puedan utilizarse en conjunto. Las nuevas propuestas se discutirán antes de incorporarlas como decisiones del equipo.

## Cómo va el proyecto

Contamos con dos conjuntos de datos horarios de OMNI 2: 19 archivos de tormentas seleccionadas y cinco archivos de una serie continua del 1 de enero de 1998 al 1 de agosto de 2026. Ya se realizó una revisión exploratoria de los datos; falta completar su documentación y comprobar la cobertura de los eventos encontrados en la investigación empresarial.

La [investigación documental](investigacion_empresas_candidatas/README.md) inicial identificó 14 candidatos y 14 registros de eventos o afectaciones, algunos pertenecientes a una misma tormenta. Concluimos la investigación complementaria de los 15 episodios pendientes: sus CSV contienen 46 registros de afectaciones, observaciones, mediciones y medidas preventivas; 31 relaciones entre entidades y candidatos; y 37 combinaciones candidato–evento preevaluadas. No son eventos independientes ni pérdidas económicas comprobadas.

La complementaria aporta contrastes de CMP con y sin impacto conocido, mediciones en Gasum y degradación de servicios WAAS. Los vínculos bursátiles incluyen matrices históricas, accionistas minoritarios, contratistas y comparables: no todos son operadores afectados. No se localizaron pérdidas monetarias específicas verificables de los candidatos en esos 15 episodios; sólo constan muestras puntuales de precios de RKLB y RTX, sin ventanas completas comprobadas. Parte de las fuentes requiere relectura del original.

Consolidamos el [universo empresarial](investigacion_empresas_candidatas/empresas_candidatas.csv): 14 candidatos iniciales y 16 complementarios, tres coincidencias (IRDM, SLB y ENB) y separación de United histórica y actual dan 28 registros de identidad bursátil. Se conservan emisores históricos, instrumentos pendientes de identificar y casos no elegibles para sus eventos; no es la muestra definitiva. Las referencias e inventarios originales permanecen independientes.

Concluimos una primera evaluación de fuentes y disponibilidad de los 28 candidatos para el objetivo diario 1997-01-01–2026-08-01. El [diagnóstico documentado](../datos/bursatiles/README.md), el [inventario operativo](../datos/bursatiles/inventario_disponibilidad.csv) y el [script reutilizable](../codigo/financiero/README.md) conservan 37 combinaciones instrumento/fuente, sin publicar precios. Se recuperaron temporalmente 21 series Yahoo mediante yfinance 0.2.64; 20 coincidieron preliminarmente en nombre, mercado, moneda, símbolo y tipo de instrumento. Gazprom mantiene pendiente la continuidad histórica. Trece candidatos aportaron observaciones cercanas a sus episodios; no constituyen una muestra seleccionada ni validación de sesiones completas.

El acceso automatizado resultó utilizable para DE, VSAT, SLB, TRMB, ENB.TO y FORTUM.HE, además de instrumentos recientes como H.TO, GSAT, IRDM, RTX, EXC, RKLB y DAL. Fortum sólo se recuperó desde 2000; Hydro One desde 2015-11-17. TSAT, IRDM, RKLB, RTX y EXC incorporan historia de vehículos o predecesoras; se separaron cobertura recibida y tramo atribuible. UAL actual, TSAT y CGN no representan sus episodios antiguos. Gazprom sólo entregó cierres 2010–2022, insuficientes para 2000–2003. PEG/1989 queda fuera del objetivo de búsqueda y FTS/HAL/ALK carecen de episodio propio fechado.

Los sondeos Yahoo UALAQ, CTP, EAS y RTN fallaron por identificación/metadatos; no prueban inexistencia de precios históricos. Se documentaron UALAQ.OB y su cancelación en 2006, el canje Central Maine/CMP Group y la separación RTN/RTX; NSI98/NSH99 aún requieren maestro primario. Se revisaron CRSP/WRDS, TMX Daily Record, QuoteMedia, Nordic HistoricalView, LSEG/Datastream, SEP/Nasdaq Data Link y Alpha Vantage; para Gazprom, MOEX ISS y documentación de los DR. TAQ e IvyDB permanecen fuera de prioridad. Ningún acceso especializado se confirmó ni se contrató. Los términos de Yahoo y la redistribución de datos de todos los proveedores requieren comprobación antes de adquirir/publicar series.

La actualización del 17 de diciembre amplía el alcance operativo a las 20 identidades preliminarmente verificadas: bloque principal de 13 (DE, VSAT, SLB, TRMB, ENB, FORTUM, GSAT, H, IRDM, RTX, EXC, RKLB, DAL) y adicional de siete (PEG, FTS, HAL, ALK, UAL, TSAT, CGN). No se detectaron discrepancias de símbolos con el mapa ni se modificó la investigación original. Los ocho candidatos restantes conservan sus posibilidades y limitaciones anteriores.

Se implementó [descargar_datos.py](../codigo/financiero/descargar_datos.py), independiente e importable, con selección de empresas/referencias, parámetros explícitos, originales locales sin recortes, metadatos, huellas SHA-256, historial de adquisiciones y auditoría. Se identificaron documentalmente siete referencias: S&P 500, Nasdaq-100, SPY, QQQ, S&P/TSX Composite, OMX Helsinki PI y Hang Seng; se distinguen índices de precios de ETF con distribuciones, sin asignarlos todavía a empresas. Se recuperaron sus series y una octava referencia, OMX Helsinki 25, ante el truncamiento de OMXHPI en 2015. OMXH25 comienza en 2013 y alcanza julio de 2026; ambas cestas se conservan separadas, sin empalmar ni asignar benchmark definitivo.

**Resultado ejecutado:** primero se registraron 27 casos sin adquisición por falta de permiso. Después el usuario confirmó expresamente haberlo obtenido y solicitó proceder; se registró esa declaración localmente, sin inventar vigencia ni afirmar revisión del documento por anexar. Se adquirieron **20/20 empresas y 8/8 referencias** con yfinance 0.2.64. El [registro](../datos/bursatiles/registro_descargas.csv) conserva 57 filas: 27 pendientes anteriores, un error DNS resuelto al habilitar red, 28 adquisiciones únicas y una reutilización de DE sin red. Los 28 CSV y 28 JSON permanecen en `descargas_locales/`, excluidos de Git. El proyecto es académico, interno y no comercial; no se modificó la visibilidad ni se publicaron datos. El usuario incorporará el permiso y datos al repositorio privado bajo su autorización.

Se recibieron 175,585 filas y 172,299 cierres no nulos, sin duplicados, desorden ni filas fuera del periodo. Las 20 empresas reproducen exactamente extremos y conteos del diagnóstico previo, incluyendo límites de identidad. Se conservan 3,286 filas sin cierre: FTS 72, ENB 71, TSX 72, OMXHPI 2,936, HSI 121 y OMXH25 14. Son filas sin OHLC ni acciones distintas de cero, sin clasificación de calendario en la adquisición; la auditoría posterior amplía ese diagnóstico. El código de difusión TSX resultó `TSI` con mercado Toronto; se corrigió el criterio del mapa y se conserva la alerta original en el registro/JSON, con reevaluación informativa sin reescribir archivos. El [reporte bursátil](../datos/bursatiles/README.md) contiene cobertura por instrumento, condiciones y pendientes.

Se corrigieron localmente las ejecuciones sin caché o sin alternativas para conservar la evidencia anterior y su fecha, distinguiendo la acción de la ejecución. Los periodos/parámetros distintos requieren una salida independiente. El inventario publicado del diagnóstico no se regeneró ni perdió trazabilidad. Pasan 19 pruebas sin red: ocho originales, cuatro específicas de conservación y siete de adquisición con datos sintéticos temporales. La auditoría verifica las 57 filas de historial y los 56 archivos de las 28 adquisiciones, sin inconsistencias y con una reevaluación informativa de identidad TSX. No sustituye la validación financiera detallada.

**Propuesta para discusión conjunta:** las correspondencias documentales no agotan las combinaciones empresa–episodio posibles. Podríamos estudiar otros episodios si hay mecanismo físico pertinente, exposición vigente e identidad bursátil con datos. El ejemplo GNSS justifica investigar otras dependencias tecnológicas, sin transferir incidentes ajenos. Consideraríamos episodios documentados, preseleccionados por la línea física y otros identificados sistemáticamente en series continuas. También se propone examinar aprendizaje operativo y del mercado, inversiones y mitigación, anticipación y revisión de expectativas sin fallas realizadas, y efectos diferentes o de signos opuestos entre operadores, fabricantes, accionistas y proveedores de mitigación. Son mecanismos hipotéticos, sin existencia o identificabilidad presupuesta; no se usará conocimiento retrospectivo como información contemporánea. El borrador integra estas ideas sin fijar matriz de exposición, muestra ni metodología.

### Auditoría posterior a la adquisición

ChatGPT realizó una auditoría independiente del commit `0df32e7c6381124e8685c7cdd5df23cbd1beca12`; sus resultados fueron aportados por el usuario para reproducción, sin recibir su código. La [auditoría documentada](../datos/bursatiles/auditoria_calidad.md) reproduce las 56 huellas, los conteos de filas y cierres no nulos, 108,929 cierres empresariales dentro de tramos preliminares y 11,495 fuera, las tres anomalías de precios y los ocho conteos de extremos propuestos. Con exchange_calendars 4.13.1 se reproducen los contrastes de sesiones, incluidas las 69 señales de arrastre de Fortum y los problemas de referencias finlandesas. Se precisó el hueco de 261 sesiones de OMXHPI y se conservaron las diferencias frente a la versión instalada 4.5.3. HKEX respalda cierres extraordinarios; las fuentes y límites de corroboración se detallan en el documento. No se descargaron nuevas series.

Los [fundamentos metodológicos](criterios_tratamiento_datos_financieros.md) establecen como requisitos estructurales preservar originales, identificar instrumentos y fechas, exigir precios positivos para logaritmos, distinguir duración de intervalos y justificar correcciones sin seleccionar por respuesta bursátil a tormentas. Se propone combinar calendario, volumen y repetición para señalar arrastres, versionar los contrastes y usar umbrales sólo como diagnóstico. Son propuestas operativas revisables, no nuevos acuerdos metodológicos del equipo.

Quedan por discutir y corroborar continuidad económica, ajustes de escisiones/distribuciones, referencias de Fortum, convenciones de rendimiento, faltantes, ventanas, alineación con eventos y estructura de muestra. La cobertura se amplía de nueve empresas desde 1997 a veinte desde noviembre de 2021; exigir balance completo modificaría sustancialmente el periodo o universo. Se mantiene la posibilidad de estudiar otros episodios con exposición justificable, sin seleccionar por magnitud o signo del rendimiento.

Siguen pendientes anexar el documento del permiso, completar las corroboraciones, implementar validación/procesamiento, construir series y rendimientos definitivos y realizar exploración financiera. Los cocientes temporales de la auditoría no son una base procesada. Después corresponderá integrar mecanismos físicos, exposición por fecha y episodios, y decidir conjuntamente el diseño. Las actividades de cada integrante están en el [itinerario](itinerario.md).

## Lo que definiremos después del cruce de datos

- Qué fenómenos e indicadores físicos estudiaremos, qué intensidades son relevantes y cómo delimitaremos los episodios, a partir del análisis conjunto de ambos conjuntos de datos.
- Qué empresas y posibles grupos de comparación podemos utilizar, según su exposición y la disponibilidad y calidad real de sus precios.
- Qué periodo histórico y frecuencia de datos son viables, cuántos episodios independientes podremos estudiar y cómo sincronizaremos los datos físicos con las sesiones bursátiles.
- La pregunta e hipótesis definitivas, las ventanas de estudio, los factores financieros de referencia y la metodología econométrica. Su elección dependerá de la evidencia anterior, de los supuestos de identificación y de la potencia estadística alcanzable.

El [borrador del proyecto](borrador_proyecto.md) desarrolla la justificación y las alternativas que hemos discutido. Por ahora, esas alternativas no son especificaciones definitivas.

En las siguientes actualizaciones anotaremos brevemente lo que acordemos, por qué y qué falta revisar, incluyendo la fecha. La ficha de especificación se preparará al final para la entrega, a partir de lo que realmente se haya acordado y realizado.


## Preparación de evidencia para entrega · 21 dic 2026

Sobre `feat/final-delivery`, con base `9afa08bf5613fff223ff6b7fddd7492b49dbf630` coincidente con master remoto, se consultaron la guía, rúbrica y plantilla oficiales. GitHub confirmó que el origen sigue público. Por instrucción del usuario se preparó la evidencia completa localmente, cubierta por una exclusión Git nueva; no se cambió visibilidad ni se publicaron datos.

Se añadieron ejecutores de preparación y reproducción, un inventario con significado/unidades/procedencia, ocho tablas de presentación obtenidas de CSV existentes y ocho copias de figuras. Los complementarios conservan modelos, sensibilidades, influencia, bloques, residuos y dependencia. Se generó un cierre transitivo exacto del entorno B3 sin sustituir los requisitos históricos. Los índices [técnico](evidencia_reporte_final.pdf) y [de reproducción](reproducibilidad_entrega_final.md) explican rutas, métodos y límites; no se redactó el reporte académico ni se sustituyó el README.

La auditoría detectó una sola fuente documental desactualizada en el manifiesto de selección: corresponde al documento de criterios de `34fc3f8`, ampliado en `78eae59`. Se conservaron fuente histórica, diff y manifiesto anterior. En la copia nueva se reejecutó la selección con criterios congelados y se exigió inventario empresarial idéntico. Se reconstruyeron rendimientos desde originales y se contrastaron las covarianzas reales mediante una implementación HAC separada, además de consolidar QR/SVD, statsmodels, identidades, física, Holm y calendario.

La prueba en `/tmp/econometria_entrega_limpia_20261221_b` empezó sin derivados financieros locales, reconstruyó el flujo definitivo y ejecutó 102 pruebas. Tras una interrupción del ejecutor se retomaron explícitamente pruebas, repetición y validación; los comandos/retornos constan en `resultados/entrega_final_local/reproduccion_certificada/ejecucion.json`. Se compararon 97 productos: 96 idénticos por SHA; el reporte técnico difiere exclusivamente en su conteo de archivos previos. Los veinte CSV históricos adicionales también coinciden. El intento anterior fallido por sockets se conserva; no se marca como completado.

No se certifica todo el historial desde cero: el calendario provisional exige 4.13.1 y el entorno disponible mantiene 4.5.3. Sus productos versionados se usan como referencia comparativa, sin entrar en las matrices de estimación. Tampoco se instaló un entorno en otra máquina. El candidato local incluye originales, metadatos, código, requisitos y resultados; queda pendiente incorporarlo sólo al repositorio privado autorizado, coordinar recepción/acceso y completar la revisión humana. No se modificaron decisiones metodológicas, productos anteriores, declaraciones personales, contribuciones o verificación bibliográfica. Sin nuevas investigaciones, datos, paquetes, commits ni push.

## Integración de los textos estudiantiles · 22 dic 2026

Por solicitud de los estudiantes, Codex integró `README_final.md` como README de la raíz y revisó el reporte recibido en `docs/reporte_final.pdf`, conservando su redacción, estructura, metodología y alcance. Se cotejaron los cuadros y cifras con los productos originales y el índice de evidencia: el límite superior del IC de AE para SLB se redondeó de 0.0619 a 0.0620. Se precisó el extremo de cobertura física del README y se añadió la fuente de los Wald de la tabla de sensibilidad, sin cambiar resultados. Las versiones editoriales del PR #6 y los originales/manifiestos se conservaron.

El usuario confirmó que Marco revisó la bibliografía, aprobó la declaratoria conjunta de IA y comprende el proyecto; Luis revisó y aprobó el desarrollo narrativo y metodológico del reporte. Se registran esas confirmaciones con su alcance, sin atribuir verificaciones personales adicionales. Declaratoria y contribuciones se integran según el texto estudiantil. La lista y los estados documentales remiten al [cierre vigente](cierre_entrega_estudiantes.md).

GitHub confirmó nuevamente origen público y PR #6 integrado en la base `f85cb59`. La transferencia financiera autorizada condicionalmente queda pendiente; no se copiaron originales, evidencia financiera ni cachés a los destinos de entrega. El candidato y los manifiestos históricos se preservan. Las rutas privadas faltantes se contrastaron con el mapa y las huellas locales; no se declaran disponibles desde un clon.

Se ajustó únicamente la preparación del ejecutor de reproducción para el futuro clon privado: commit actual, retiro de procesados sólo del árbol/índice de la copia, originales seleccionados por el listado permitido y rechazo de salidas existentes. Se probó esa preparación con archivos sintéticos e índice temporal, sin commits ni ejecución de B3. El [comprobante final](../resultados/reporte_final/auditoria/integracion_estudiantil/verificacion_final.json) registra integridad de los archivos iniciales, cifras, rutas, candidato y figuras. No se instalaron paquetes, ejecutaron nuevos análisis ni reestimaron modelos. HEAD e índice del proyecto se conservan; sin commits ni push. Permanecen las limitaciones históricas de entorno limpio y calendario provisional y los pendientes de privacidad, permiso documental, recepción y revisión final.

## Reorganización, prueba en otra computadora y revisión editorial · 22 dic 2026

Asistencia: Claude, por solicitud de Marco, sobre `d3b52b3`. Sin commits ni push: los cambios quedan para revisión de Marco.

**Archivos.** Se eliminó `README_final.md`, cuyo contenido ya estaba en el README. `requirements.txt` pasa a ser el entorno definitivo y los requisitos históricos se reúnen en `entornos/`, con las mismas versiones y una [tabla de correspondencia](../entornos/README.md) de rutas y huellas. Se actualizaron las rutas en tres programas, sin tocar cálculos, y en la documentación. Se añadió `.gitattributes` para que Git no altere los finales de línea. Los manifiestos históricos no se modificaron.

**Prueba.** Una primera prueba, sobre `aa6360a`, fue parcial porque faltaban 206 archivos que `.gitignore` excluye. Luis los incorporó en `d3b52b3` y se repitió el flujo definitivo completo en otra computadora, con el entorno instalado desde cero y a partir de los originales: 102 pruebas aprobadas y ninguna discrepancia analítica. El detalle está en la [guía de reproducción](reproducibilidad_entrega_final.md#prueba-en-otra-computadora).

**Edición de README y reporte.** Se sustituyó la nomenclatura interna por «modelo por regímenes» y los umbrales se expresan en nT. Se retiraron estados internos, enlaces de coordinación y etiquetas de consulta de las referencias; el alcance de esa consulta queda en el [índice de evidencia](evidencia_reporte_final.pdf#alcance-de-la-consulta-bibliográfica). Se añadió al apartado 11 la segunda prueba de reproducción. No cambiaron preguntas, hipótesis, especificaciones, resultados ni conclusiones: las 116 cifras de las cinco tablas del reporte coinciden con sus CSV. En la declaratoria de IA y las contribuciones sólo se cambió la denominación del modelo.

**Aprobación.** Marco y Luis aprobaron la versión final. Luis aprobó la declaratoria de IA y las contribuciones, y confirmó que puede explicar el código; Marco comunicó sus respuestas y el acceso de los profesores al repositorio. Queda pendiente anexar el documento de permiso de los datos.
