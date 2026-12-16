# Bitácora de investigación

**Actualización: 16 de diciembre de 2026 — Diagnóstico financiero preliminar**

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

La siguiente intervención deberá confirmar permisos y tramos, implementar descarga independiente y validar calendarios, cobertura, ajustes y acciones corporativas. Se propone empezar por los 13 candidatos con evidencia cercana; los casos históricos difíciles quedan pendientes de acceso/maestro sin excluirlos. La adquisición definitiva no está completada; tampoco se fijan muestra, metodología ni alineación entre episodios y sesiones. El borrador ya contempla estas reservas y no necesitó modificación. Las actividades de cada integrante se encuentran en el [itinerario](itinerario.md).

## Lo que definiremos después del cruce de datos

- Qué fenómenos e indicadores físicos estudiaremos, qué intensidades son relevantes y cómo delimitaremos los episodios, a partir del análisis conjunto de ambos conjuntos de datos.
- Qué empresas y posibles grupos de comparación podemos utilizar, según su exposición y la disponibilidad y calidad real de sus precios.
- Qué periodo histórico y frecuencia de datos son viables, cuántos episodios independientes podremos estudiar y cómo sincronizaremos los datos físicos con las sesiones bursátiles.
- La pregunta e hipótesis definitivas, las ventanas de estudio, los factores financieros de referencia y la metodología econométrica. Su elección dependerá de la evidencia anterior, de los supuestos de identificación y de la potencia estadística alcanzable.

El [borrador del proyecto](borrador_proyecto.md) desarrolla la justificación y las alternativas que hemos discutido. Por ahora, esas alternativas no son especificaciones definitivas.

En las siguientes actualizaciones anotaremos brevemente lo que acordemos, por qué y qué falta revisar, incluyendo la fecha. La ficha de especificación se preparará al final para la entrega, a partir de lo que realmente se haya acordado y realizado.
