# Investigación documental sobre empresas candidatas

**Selección vigente (2026-12-20):** el [inventario central](empresas_candidatas.csv) se amplió para B3, preservando exactamente los 18 campos previos y las investigaciones originales. Se eligieron nueve empresas y se excluyeron 19 registros. Véanse [fundamento y reproducción](../seleccion_universo_b3.md), [resumen](../../resultados/seleccion_b3_resumen.md) y [relación empresa–episodio](../../resultados/tabla_19_empresa_episodio_b3.csv). Las afirmaciones de muestra/metodología pendientes del cierre documental anterior son antecedentes.

**Alcance de las secciones siguientes:** conservan el cierre documental y los procedimientos anteriores a la selección B3. Las afirmaciones de muestra o metodología pendientes se refieren a esas fechas; las investigaciones originales y sus clasificaciones no se reescriben. La [especificación extensa](../especificacion_metodologica_final.html) y la [ficha](../../ficha_especificacion.md) contienen los acuerdos vigentes.

Esta carpeta reúne evidencia para justificar la exposición física, tecnológica o económica de posibles emisores antes de observar sus rendimientos. Orienta el cruce con la información física y la posterior investigación financiera. El cierre documental del 16 de diciembre de 2026 es provisional: no fija muestra, fenómenos definitivos, hipótesis ni metodología.

Las dos investigaciones se conservan como insumos independientes, con sus identificadores, referencias, clasificaciones y limitaciones originales. El inventario unificado facilita su uso operativo; no reemplaza los reportes ni sus tablas.

## Contenido

| Archivo | Función |
|---|---|
| [investigacion_inicial/reporte_investigacion_empresas.md](investigacion_inicial/reporte_investigacion_empresas.md) | Mecanismos de exposición, 14 candidatos y 14 registros de eventos o afectaciones, algunos de una misma tormenta; bibliografía autónoma y evaluación financiera preliminar. Corte: 2026-12-14. |
| [investigacion_inicial/eventos_documentados_investigacion_empresas.md](investigacion_inicial/eventos_documentados_investigacion_empresas.md) | Cruce de antecedentes con fenómenos y variables físicas candidatas; conserva las prioridades de adquisición planteadas en la investigación inicial. |
| [investigacion_inicial/references.csv](investigacion_inicial/references.csv) | 76 referencias: respaldo, empresas/eventos asociados, enlaces y estado de verificación. |
| [investigacion_inicial/reference-verification.md](investigacion_inicial/reference-verification.md) | Recuperación, correcciones, verificaciones parciales y límites de las fuentes iniciales. |
| [investigacion_complementaria/investigacion_documental_geomagnetica.md](investigacion_complementaria/investigacion_documental_geomagnetica.md) | Investigación de los 15 episodios pendientes proporcionados por la línea física; cronología, hallazgos, relaciones históricas, preevaluación financiera y bibliografía propia. Corte: 2026-12-16. |
| [investigacion_complementaria/afectaciones_geomagneticas.csv](investigacion_complementaria/afectaciones_geomagneticas.csv) | 46 registros de afectaciones, observaciones, mediciones, avisos y mitigaciones. No son 46 tormentas ni pérdidas económicas independientes. Clave: `impact_id`. |
| [investigacion_complementaria/entidades_y_proxies.csv](investigacion_complementaria/entidades_y_proxies.csv) | 31 relaciones entidad–evento(s)–candidato; separa operador, matriz, accionista, contratista y comparable. `NONE` significa que no se identificó alternativa bursátil justificable. |
| [investigacion_complementaria/disponibilidad_financiera.csv](investigacion_complementaria/disponibilidad_financiera.csv) | 37 combinaciones candidato–evento, con proveedores, estados preliminares, acceso y limitaciones. Clave: `candidate_id` + `event_id`. No certifica ventanas completas. |
| [empresas_candidatas.csv](empresas_candidatas.csv) | Inventario operativo unificado para buscar fuentes financieras, identificar instrumentos y comprobar posteriormente su disponibilidad. |

## Cómo interpretar la evidencia

Hay tres comprobaciones diferentes: evidencia documental de una perturbación o mecanismo; exposición económica justificable del emisor a esa tecnología o infraestructura; y precios financieros utilizables para el instrumento y periodo pertinentes. Ninguna sustituye a las otras. Una medición de GIC, una degradación de WAAS o una acción preventiva no demuestra por sí sola daño económico ni reacción bursátil.

Las clases A–D describen el respaldo documental: A, experiencia operativa, medición o mitigación propia de la entidad observada; B, evidencia científico-técnica; C, reconocimiento corporativo de dependencia o riesgo; D, exposición o relación inferida. Se conserva el sujeto: A de FAA/WAAS o Gasum no es A de su proveedor o accionista. La clase tampoco equivale a confianza en la atribución física ni a materialidad económica.

Los reportes incluyen fuentes parciales, extractos indexados y atribuciones retrospectivas. No se reconsultaron fuentes externas durante la consolidación. La disponibilidad «alta» de la primera investigación es una expectativa; «potencial» en la segunda tampoco es una descarga verificada. Las muestras originales de RKLB del 2025-11-12 y 2025-11-13 y el cierre de RTX del 2025-11-12 no acreditan series continuas, ajustes completos ni ventanas de estimación. No se adquirieron nuevas series.

## Inventario unificado: unidad y decisiones

Una fila representa un emisor y tramo de identidad bursátil pertinente, no sólo una marca comercial ni cada vínculo entidad–evento. Los mercados alternativos de un mismo emisor se conservan en la fila; antes de descargar se deberá elegir y verificar instrumento, clase, mercado y moneda. No se presume que dos cotizaciones o un ADS sean intercambiables. Gazprom es un registro pendiente de resolver entre acción local y ADS, no una serie ya identificada.

La cobertura es **14 candidatos iniciales + 16 complementarios − 3 coincidencias + 1 desdoblamiento histórico = 28 registros**. Son 28 registros de identidad bursátil a investigar, no 28 instrumentos elegibles y verificados. Las coincidencias consolidadas son IRDM, SLB y ENB; conservan evidencia de ambas investigaciones y no ganan la condición de afectados por aparecer dos veces.

- Se separan RTN histórico y RTX; Central Maine Power (`CMP98`), CMP Group (`CTP00`) y Energy East (`EAS`); y Nova Scotia Power (`NSI98`) y NS Power Holdings (`NSH99`). No se sustituyen estas identidades por el ticker de una sucesora.
- El registro inicial `CO-UAL` mezclaba la entidad actual con antecedentes operativos antiguos. Se desdobla en `UAL` y `UAL-HIST`, sin inventar ticker, mercado, moneda o fechas de negociación antiguos. El segundo registro no es una empresa descubierta adicional. Su elegibilidad para 2003/2005 sigue pendiente; la acción actual no representa automáticamente esos episodios.
- TSAT no es elegible para Anik 1994 (cotización reportada desde 2021-11-19); CGN no es elegible para Ling'ao en 2004 (reorganización/IPO posterior). Hydro One no cotizaba en 1989/2003: sus vínculos son comparabilidad sectorial, no incidentes propios.
- CMP98 carece de ticker confirmado; NSI98, CTP00 y EAS tienen símbolos secundarios por verificar; NSH99 no hereda retrospectivamente EMA.TO. Fortum requiere verificar su participación en Gasum por fecha y la convención monetaria histórica; Gazprom, clase, mercado, moneda y restricciones. También quedan pendientes otras continuidades y acciones corporativas.
- ENB conserva TSX y el antecedente Nasdaq ENBR en 2001 de la complementaria, además de NYSE reportado en la inicial. Requieren una cronología de mercados; no se empalman automáticamente.
- Las entidades sin alternativa bursátil sustentada permanecen en los originales: las 13 filas `NONE` de la complementaria no se convierten en emisores descargables. Gasum, FAA, PJM, SpaceX y Blue Origin se recuperan a través de relaciones justificadas; sus accionistas, contratistas o comparables no reciben una afectación propia por esa relación. No se crean filas de Hydro-Québec, Transpower ni operadores anónimos por semejanza sectorial.

No se introduce una puntuación de atractivo econométrico ni se selecciona la muestra.

## Campos y convenciones

El CSV usa UTF-8, coma como delimitador y encabezados. `id_candidato` es una clave operativa local, **no un ticker de proveedor**. Se añadieron a la estructura propuesta esta clave, `fechas_eventos` y `elegibilidad_eventos` para separar identificación, cronología y restricciones de uso.

| Campo | Interpretación |
|---|---|
| `id_candidato`, `empresa` | Identidad operativa y nombre del emisor/tramo; se preservan IDs complementarios y se añade UAL-HIST como desdoblamiento. |
| `ticker`, `mercado`, `moneda` | Información reportada, con reservas por fecha y mercado. «Pendiente de verificación» señala ausencia de respaldo suficiente; no se completa por geografía o símbolo. |
| `sector`, `mecanismo_exposicion` | Actividad y canal físico, tecnológico o económico. |
| `tipo_relacion`, `tipo_evidencia` | Vínculo y clase documental con su sujeto; los bloques indican investigación y eventos cuando corresponde. |
| `eventos_documentados` | IDs de antecedentes, incluyendo comparabilidad o vínculos indirectos. No significa afectación propia en todos ellos. |
| `fechas_eventos` | Correspondencia ID=fecha o intervalo de referencia; no es fecha de divulgación ni primera observación bursátil. |
| `situacion_bursatil`, `elegibilidad_eventos` | Estado reportado y advertencias por episodio. Vigencia e instrumento exacto requieren comprobación posterior. |
| `fuentes_financieras_reportadas`, `disponibilidad_preliminar` | Proveedores y expectativas/muestras originales, sin nuevas comprobaciones. Se distinguen diario, ajuste, volumen y cobertura cuando constan. Intradía, opciones, acceso y otros detalles se recuperan del CSV original mediante las referencias. |
| `procedencia`, `referencias_documentales` | `inicial`, `complementaria` o `ambas`; localizadores para recuperar registros y fuentes. |
| `observaciones` | Incertidumbres y limitaciones de atribución, continuidad, materialidad y noticias concurrentes. |

Las listas y bloques se separan con ` | ` (espacio, barra vertical, espacio). El punto y coma dentro de un bloque forma parte del texto original o explicativo. Los eventos dentro de un bloque agrupado de disponibilidad se separan con coma; el contenido siguiente se aplica sólo a esos eventos. No hay correspondencia posicional entre listas de distintos campos: cada relación y condición debe interpretarse con su etiqueta y fuente.

Los prefijos `inicial:` y `complementaria:` evitan colisiones de IDs:

- `inicial:CO-PEG` remite a la tabla empresarial del reporte inicial; `inicial:REF-020`, a su bibliografía y `references.csv`; `inicial:EV-1989-03`, al reporte y al inventario inicial de eventos.
- `complementaria:E08`, `complementaria:I20` y `complementaria:S15` remiten respectivamente al episodio, al registro de afectación y a la bibliografía complementaria.
- `complementaria:entidades_y_proxies.csv#fila=18` es un localizador lógico de fila CSV (encabezado=1), no un ancla de navegador. En `disponibilidad_financiera.csv` también puede recuperarse la fila por su clave candidato–evento. Si se editaran los originales, deberán actualizarse estos localizadores.

Las fechas conocidas siguen ISO: `AAAA-MM-DD`; los intervalos usan `inicio/fin`, con extremos completos. Las fechas parciales conservan su precisión (`AAAA-MM` o año); `2012-01,2012-03` son dos meses separados, no un intervalo continuo. La fecha complementaria es la clave del mínimo proporcionado en su inventario, que puede diferir del día de la afectación. Se conservan diferencias, intervalos multipico y discrepancias de Dst entre fuentes sin modificar OMNI. Para alertas, efectos y divulgación deben consultarse los campos originales, conservando UTC cuando se conoce y sin asignar horas ficticias.

## Campos de selección B3 y mantenimiento actual

Los campos nuevos terminan en `_b3`, salvo `inicio_cobertura_local_identidad`, `fin_cobertura_local_identidad`, `cierres_coincidentes_spy_diagnostico` y `pares_spy_diagnostico`. Identifican instrumento elegido, clase de exposición (1–4), pertinencia Dst/AE, calidad documental, cobertura local, tramo de uso, extremos y número de pares, compatibilidad SPY, episodios propios/adicionales, costo, decisión, justificación y fuentes. Los conteos de episodios distinguen propios, vínculos previos y analogías adicionales (propios es subconjunto de previos). Vacío en tramos/sesiones B3 significa excluido; vacío en conteos diagnósticos significa sin original local, no cero observaciones. `episodios_propios_sin_fecha_b3` conserva SAGD/HAL sin inventar fecha.

La actualización reproducible usa `codigo/financiero/seleccionar_universo_b3.py`; las valoraciones humanas explícitas están en `criterios_seleccion_b3.py`. No se duplica el inventario en otra tabla empresarial completa. La siguiente etapa construirá intervalos continuos de las nueve empresas con SPY y diagnosticará Dst/AE; no requiere ampliar la investigación ni adquirir instrumentos excluidos.

## Procedimiento previo (historial)

La consolidación se realizó mediante revisión documental directa: resolver relaciones e identidades requiere criterio histórico y el volumen es pequeño. No se incorpora un script con equivalencias que aparenten resolver automáticamente esas decisiones. El procedimiento y las convenciones de desarrollo están en [codigo/financiero/README.md](../../codigo/financiero/README.md).

La siguiente intervención revisará los proveedores ya identificados, probará Yahoo Finance mediante yfinance para instrumentos suficientemente identificados y recurrirá a alternativas si falta cobertura. Las fuentes históricas especializadas se evaluarán según aporte y esfuerzo. Se priorizarán precios diarios, precios ajustados, volumen y acciones corporativas en series continuas con historia previa; intradía, opciones e IV quedan para después. Antes de publicar datos se comprobarán acceso y redistribución. Investigación de fuentes, diagnóstico efectivo, adquisición y exploración financiera siguen pendientes.
