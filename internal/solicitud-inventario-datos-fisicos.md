# Inventario y caracterización de los datos físicos del proyecto

## 1. Contexto y objetivo de esta solicitud

Retoma el proyecto de Econometría en el que hemos estado trabajando en esta sesión, particularmente la recopilación de datos científicos relacionados con la actividad geomagnética.

Estamos coordinando dos líneas de trabajo paralelas: la caracterización de los fenómenos físicos y la investigación de empresas cuyas operaciones pueden verse afectadas por ellos. El propósito es cruzar posteriormente ambas líneas para determinar qué combinaciones de fenómenos, indicadores físicos, mecanismos tecnológicos y empresas permiten formular una pregunta de investigación económicamente fundamentada y estadísticamente viable.

La investigación documental empresarial ha identificado que las afectaciones tecnológicas no se originan exclusivamente en tormentas geomagnéticas. También existen mecanismos relacionados con tormentas de radiación solar, fulguraciones y otros procesos del clima espacial. Algunos de estos fenómenos pueden coexistir o producir consecuencias operativas similares, aunque sus mecanismos físicos sean diferentes.

Por ello, antes de decidir si conviene ampliar la recopilación de datos científicos, necesitamos entender claramente qué información tenemos actualmente, por qué se eligió y qué posibilidades y limitaciones ofrece.

**Tu tarea es construir un inventario efectivo de los datos físicos disponibles en el proyecto, utilizando el contexto de esta sesión, los archivos originales, los diccionarios de datos, los scripts y los resultados de validación que estén a tu alcance.** No te limites a proponer un formato de inventario o a devolver una lista de preguntas: completa el documento con la información que puedas recuperar y comprobar.

En esta etapa no queremos definir la muestra definitiva, seleccionar un modelo econométrico, estudiar rendimientos bursátiles ni descargar indiscriminadamente nuevas variables. Buscamos documentar el trabajo existente y preparar la siguiente etapa exploratoria.

## 2. Información de partida

El equipo tiene identificados los siguientes conjuntos de archivos. Localízalos dentro del entorno de trabajo; las rutas pueden variar respecto a las indicadas aquí.

```text
datos/
├── omni_tormentas/
│   ├── 19 archivos .lst correspondientes a tormentas o grupos de tormentas
│   └── formato_omni.txt
└── omni_tormentas_continuo/
    ├── 1998-2008.lst
    ├── 2009-2019.lst
    ├── 2020-2023.lst
    ├── 2024-2025.lst
    ├── 2026-enero-agosto.lst
    └── datos_continuo.txt
```

Según la revisión de calidad reportada el 13 de diciembre de 2026:

- La serie principal procede de NASA/GSFC OMNIWeb (OMNI 2), con resolución horaria y cobertura del 1998-01-01 00:00 al 2026-08-01 23:00 UT.
- Contiene 250 560 horas, sin duplicados ni huecos temporales reportados.
- Las variables son año, día del año, hora, B, temperatura, densidad y velocidad del viento solar, Dst y AE.
- Dst y AE no presentan valores de relleno detectados; el rango reportado de Dst es de −422 a 77 nT.
- Se reportaron 528 horas con relleno en B, 5 190 en temperatura, 5 740 en densidad y 1 058 en velocidad. Los códigos respectivos reportados son `999.9`, `9999999.`, `999.9` y `9999.`.
- En las 2 520 horas comparadas entre la serie continua y la selección inicial, Dst resultó idéntico.
- Los 19 archivos de selección inicial se emplearon en esa revisión como comprobación de consistencia respecto a la serie continua, no como catálogo exhaustivo de episodios.

Toma estas cifras como resultados previos reportados, no como una validación nueva. Contrástalas con los scripts, outputs y archivos accesibles. Si ya existen comprobaciones reproducibles, reutilízalas; ejecuta únicamente las verificaciones adicionales necesarias para completar el inventario. Si algo no coincide, documenta la discrepancia y su posible origen sin corregir silenciosamente los datos.

## 3. Procedimiento de trabajo

1. Revisa el historial disponible de esta sesión para recuperar las decisiones originales de recopilación, incluyendo por qué se eligieron determinadas variables, fuentes, fechas y resoluciones.
2. Inspecciona los archivos `.lst`, sus diccionarios y los scripts, notebooks, README y resultados de validación relacionados. Identifica también otros conjuntos de datos físicos que ya existan en el proyecto, si los hay.
3. Recupera las referencias oficiales de los productos utilizados a partir de la documentación existente. Si tienes acceso a fuentes externas, consulta la documentación oficial únicamente cuando sea necesario para aclarar definiciones, unidades, convenciones o versiones; proporciona URLs directas y distingue lo comprobado de lo pendiente.
4. Construye el inventario de productos, archivos y variables, así como la explicación del criterio de selección inicial de tormentas, conforme a los apartados siguientes.
5. Formula un diagnóstico breve sobre la utilidad de las series disponibles para la etapa exploratoria y sobre las ampliaciones que podrían aportar información adicional.

**Distingue siempre entre decisiones documentadas originalmente, resultados verificados en los archivos, resultados de revisiones previas, interpretaciones actuales y propuestas futuras.** Si el motivo original de una elección no puede recuperarse del historial o de la documentación, no lo inventes ni lo presentes como una decisión tomada: registra «no documentado» y, si procede, ofrece una justificación retrospectiva identificada como tal.

Si no puedes acceder directamente al entorno donde están los datos, aprovecha el material efectivamente disponible, identifica qué comprobaciones no pudiste realizar y entrega un inventario parcial claramente señalado. No afirmes haber inspeccionado archivos o ejecutado código que no hayas podido utilizar.

## 4. Inventario de productos y archivos

### 4.1. Conjuntos de datos

Construye una ficha por producto o conjunto lógico de datos, agrupando los fragmentos temporales cuando compartan estructura y fuente. Incluye:

| Campo | Información requerida |
|---|---|
| Identificación | Nombre exacto del producto, proveedor e institución |
| Fuente | URL de descarga, documentación oficial y referencia bibliográfica, cuando exista |
| Archivos | Rutas, formato, diccionario asociado y relación entre fragmentos |
| Extracción | Fecha de descarga, parámetros de consulta, versión y procedimiento reproducible, si se conocen |
| Cobertura | Intervalo solicitado e intervalo efectivamente observado |
| Frecuencia | Resolución nativa de las mediciones y resolución del archivo distribuido |
| Tiempo | Zona horaria, significado del timestamp y periodo de agregación |
| Calidad | Faltantes, códigos de relleno, flags, duplicados, huecos y revisiones |
| Transformaciones | Concatenación, limpieza, conversiones y agregaciones realizadas |
| Justificación | Motivo original de selección y uso previsto |
| Limitaciones | Restricciones físicas, estadísticas o temporales y asuntos pendientes |

Diferencia explícitamente la serie continua de la selección inicial de tormentas, sus propósitos y su grado de solapamiento.

### 4.2. Archivos individuales

Incluye una tabla compacta de los archivos de datos efectivamente encontrados. Para cada archivo registra ruta, producto, intervalo observado, número de registros, variables o diccionario asociado, y observaciones de calidad relevantes. Señala si un archivo corresponde a un fragmento continuo, una ventana de evento o algún otro criterio.

No confundas las fechas de los nombres de archivo con la primera y última observación efectiva de su contenido. Tampoco sumes como observaciones distintas los registros que aparecen tanto en la serie continua como en las ventanas seleccionadas.

## 5. Inventario de variables y significado físico

Genera una tabla con una fila por variable y definición de producto. Cuando una variable aparezca en múltiples archivos con la misma definición, no dupliques innecesariamente su ficha; si cambia su definición, resolución o versión, registra la diferencia.

Incluye como mínimo los siguientes campos:

| Campo | Información requerida |
|---|---|
| `variable_id` | Identificador estable dentro del inventario |
| Nombre y columna | Nombre oficial, posición o nombre de campo en el archivo |
| Producto | Conjunto de datos del que procede |
| Definición física | Qué representa, cómo se obtiene y qué interpretación tienen sus valores |
| Unidad y convención | Unidad, signo, sistema de coordenadas o marco de referencia, si aplica |
| Resolución | Frecuencia nativa y frecuencia del archivo |
| Cobertura y calidad | Primera y última observación válida, faltantes, códigos de relleno, flags y rango observado, cuando se puedan comprobar |
| Familia física | Viento solar, respuesta geomagnética, radiación, ionosfera, etc. |
| Papel físico | Condición de origen, indicador de perturbación, medición próxima a una afectación tecnológica, etc. |
| Justificación original | Por qué se descargó y qué papel se pensaba darle |
| Utilidad potencial | Para qué mecanismos tecnológicos podría servir y qué no permite medir directamente |
| Fuente y estado | Documentación específica y grado de comprobación |

Para el conjunto OMNI presta especial atención a las siguientes cuestiones:

- **B:** confirma si corresponde a la magnitud del campo magnético interplanetario, una componente concreta u otra definición; no infieras su significado únicamente a partir del nombre.
- **Temperatura, densidad y velocidad:** confirma qué magnitudes del viento solar representan, sus unidades y el motivo original de inclusión.
- **Dst y AE:** explica qué sistemas de corrientes o perturbaciones caracterizan, cómo se interpretan, qué diferencias físicas existen entre ambos y por qué uno no necesariamente sustituye al otro. Distingue los índices globales de mediciones locales.
- **Campos temporales:** documenta cómo se construye el timestamp a partir del año, día del año y hora, incluyendo la convención temporal.
- **Calidad y versiones:** distingue ausencia de códigos de relleno detectados de ausencia de incertidumbre de medición. Identifica, cuando sea posible, si los datos son definitivos, provisionales o revisados, y si su disponibilidad histórica equivale o no a disponibilidad en tiempo real.

Queremos poder interpretar cada columna sin depender de recordar lo que se discutió en esta sesión. Una explicación física breve pero precisa es suficiente; no necesitamos un tratado de física solar.

## 6. Criterios de la selección inicial de 19 archivos

Recupera y documenta, en la medida de lo posible, las siguientes decisiones:

- De dónde provienen las fechas seleccionadas: catálogo, literatura, criterio de intensidad Dst, selección manual u otro procedimiento.
- Qué representan las fechas y los valores en nT de los nombres de los archivos, incluida su convención de signo.
- Si los valores de los nombres son mínimos observados en los archivos, cifras reportadas por una fuente externa u otra referencia.
- Cómo se definieron las ventanas de extracción, incluyendo márgenes anteriores y posteriores al evento.
- Por qué algunos archivos contienen varios días o perturbaciones, y si existe un criterio de agrupación o separación de episodios.
- Si la selección es exhaustiva bajo una regla documentada o únicamente ilustrativa.
- Cómo se realizó la comprobación de consistencia de las 2 520 horas y si se compararon iguales versiones y convenciones temporales.

Incluye una tabla con los 19 archivos (o los efectivamente localizados), con las columnas `file`, `start_utc`, `end_utc`, `minimum_dst_nt`, `minimum_dst_time_utc`, `selection_reason`, `source` y `notes`. Si alguna magnitud no se puede calcular o recuperar, utiliza `NA` y explica el motivo.

Distingue el número de archivos, el número de intervalos horarios y el número de episodios físicos independientes. No presupongas que 19 archivos equivalen a 19 tormentas independientes. No reconstruyas una regla de selección a partir de los nombres como si fuera el criterio original.

## 7. Utilidad de los datos para el nuevo alcance exploratorio

La investigación documental empresarial identificó preliminarmente los siguientes mecanismos y grupos de empresas:

| Mecanismo tecnológico | Empresas candidatas | Indicadores físicos que podrían resultar pertinentes (por evaluar) |
|---|---|---|
| Corrientes geomagnéticamente inducidas en redes eléctricas | PEG, Hydro One (H), FTS | Dst, AE, Kp/ap, Hp60/ap60; variación magnética local y campo geoeléctrico |
| Arrastre orbital y anomalías en satélites | IRDM, GSAT, VSAT, TSAT | Actividad geomagnética, densidad termosférica, F10.7, flujos de partículas por energía |
| Degradación de GNSS en agricultura de precisión | DE | Actividad geomagnética e indicadores ionosféricos como TEC, ROTI o centelleo |
| Alteraciones de mediciones magnéticas en perforación direccional | HAL, SLB | Actividad geomagnética y perturbaciones magnéticas locales |
| Degradación de HF/GNSS y riesgos de radiación en aviación | UAL, DAL, ALK | Actividad geomagnética, protones energéticos, rayos X y variables ionosféricas |
| Corrientes inducidas en ductos | ENB | Perturbación magnética local y campo geoeléctrico |

Esta tabla sirve únicamente para orientar la evaluación física; no demuestra afectaciones propias de las empresas ni establece una muestra definitiva. Algunos indicadores son aproximaciones generales y otros requieren información específica de la tecnología o localización. No presupongas que todas las empresas de una misma industria tienen idéntica exposición.

Evalúa brevemente:

1. Qué mecanismos pueden caracterizarse razonablemente con las variables que ya tenemos y cuáles no están suficientemente representados.
2. Qué diferencias hay entre medir actividad geomagnética general y medir una perturbación relevante para una tecnología concreta.
3. Si incorporar Kp/ap o Hp60/ap60 complementaría Dst y AE, teniendo presente que Kp/ap y Hp60/ap60 son pares de transformaciones relacionadas y no mediciones independientes entre sí.
4. Si disponer de flujos de protones (por ejemplo, ≥10 MeV), flujos de rayos X (0.1–0.8 nm) o electrones energéticos permitiría distinguir otras familias de fenómenos de clima espacial. No equipares la carga electrónica de satélites con una tormenta de protones solares.
5. Qué información adicional sería necesaria para estudiar mecanismos más específicos, como corrientes inducidas, arrastre orbital o perturbaciones GNSS, y cuáles de esas extensiones conviene posponer para mantener sencillo el proyecto.

Para los indicadores adicionales que consideres útiles, registra nombre, familia, unidad, fuente potencial, resolución, cobertura histórica estimada o comprobada, utilidad y dificultad de incorporación. Distingue claramente **ya disponible**, **candidato a descargar** y **extensión opcional**. No realices nuevas descargas masivas ni definas indicadores compuestos en esta etapa.

## 8. Preparación del siguiente análisis exploratorio y cruce con empresas

Después de completar el inventario, necesitamos poder caracterizar las series continuas mediante distribuciones, valores extremos, duración de perturbaciones, coincidencias y rezagos entre variables, y conteos de episodios bajo unos pocos criterios físicamente justificados. Sugiere un procedimiento sencillo para hacerlo, indicando qué insumos y reglas habría que acordar antes de implementarlo.

La otra línea de trabajo organizará empresas, tecnologías, regiones de exposición, fechas de afectaciones documentadas y cobertura de datos financieros. El cruce se realizará posteriormente en tres niveles:

- **Coherencia física y económica:** indicador físico × mecanismo tecnológico × empresa.
- **Contraste documental:** series físicas × episodios de afectación documentada, preservando la incertidumbre de las fechas y atribuciones.
- **Viabilidad empírica:** episodios físicos × periodo de exposición empresarial × cobertura financiera, para contar cuántos episodios utilizables existen realmente.

Para preparar ese intercambio, indica cómo podría estructurarse más adelante un catálogo de episodios físicos (`physical_events.csv`) con los campos:

`episode_id`, `phenomenon_family`, `variable_id`, `event_rule`, `threshold`, `start_utc`, `end_utc`, `peak_utc`, `peak_value`, `duration_hours`, `data_quality`, `overlap_group`, `notes`.

Conserva separadas las familias de fenómenos y permite reconocer episodios coincidentes. Los identificadores de episodios físicos serán distintos de los identificadores de afectaciones documentales. Mantener la serie continua permitirá estudiar también periodos de baja actividad y construir referencias sin eventos.

No es necesario generar todavía ese catálogo definitivo. Si ya existen conteos o catálogos preliminares, documéntalos como tales junto con sus reglas. No selecciones umbrales en función del comportamiento de las acciones ni trates cada hora de una tormenta como un shock independiente.

## 9. Entregables

Genera archivos reales en el entorno del proyecto cuando tengas capacidad de hacerlo. Utiliza el directorio de documentación ya existente o una ubicación sencilla que no interfiera con el trabajo actual; informa sus rutas exactas. Si no puedes crear archivos, entrega el Markdown completo y el contenido CSV en un formato que se pueda guardar directamente.

### Entregable principal: `physical-data-inventory.md`

Documento autónomo, en español, que incluya:

- Resumen del estado actual de los datos y decisiones recuperadas.
- Inventario de productos y archivos, con fuentes y procedimiento de extracción.
- Diccionario de variables con interpretación física, motivación y calidad.
- Criterios de selección de las tormentas iniciales y tabla de ventanas.
- Evaluación de utilidad para los mecanismos tecnológicos candidatos.
- Variables adicionales que valdría la pena considerar, sin compromiso de descarga.
- Próximos pasos propuestos y preguntas pendientes que requieran discusión del equipo.
- Referencias portables con URLs directas a documentación oficial o fuentes originales.

### Entregable complementario: `physical_data_inventory.csv`

Una fila por variable y definición de producto, con encabezados estables y codificación UTF-8. Incluye como mínimo:

```text
variable_id,product_id,variable_name,source_field,definition,unit,convention,phenomenon_family,physical_role,native_frequency,file_frequency,first_valid_utc,last_valid_utc,missing_count,fill_codes,original_selection_reason,potential_use,limitations,source_url,verification_status,notes
```

Conserva los campos desconocidos como `NA`; no los completes por analogía con otros productos. Las explicaciones extensas pueden quedar en el Markdown, vinculadas mediante `variable_id`.

Las tablas de archivos y tormentas pueden permanecer dentro del Markdown; no es necesario crear más CSV ni modificar la estructura del repositorio, salvo que ya exista un formato equivalente que convenga reutilizar.

## 10. Restricciones y cierre

- Conserva los datos originales, scripts y decisiones previas. No sobrescribas archivos de datos, no cambies criterios de limpieza y no sustituyas versiones de series sin autorización.
- No repitas descargas ni análisis ya realizados si sus resultados son suficientes para el inventario.
- No desarrolles una nueva infraestructura de procesamiento ni estimes modelos financieros o econométricos.
- No atribuyas a una variable una capacidad de explicar afectaciones empresariales que aún no ha sido evaluada.
- No inventes motivaciones originales, referencias, unidades, timestamps, estadísticas ni resultados de validación.
- Mantén un estilo explicativo y conciso, adecuado para que otro integrante del equipo pueda interpretar y reproducir el trabajo sin tener acceso al historial de esta sesión.

Al finalizar, comprueba la coherencia entre el Markdown y el CSV, la correspondencia de variables con los diccionarios disponibles y la trazabilidad de las afirmaciones. Resume qué archivos generaste, qué verificaste realmente, qué información recuperaste del historial, qué cuestiones siguen abiertas y qué propones evaluar a continuación.

El objetivo es que el equipo pueda utilizar este inventario como punto de partida común, cruzarlo con la investigación empresarial y decidir posteriormente, con fundamento físico, económico y estadístico, cuál será el eje o los ejes definitivos del proyecto.
