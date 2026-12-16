# Bitácora de investigación

**Actualización: 16 de diciembre de 2026 — Cierre documental provisional y preparación financiera**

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

Iniciamos la etapa de investigación de fuentes y disponibilidad financiera con el inventario y el [procedimiento de trabajo](../codigo/financiero/README.md) preparados; las consultas, comprobaciones y descargas todavía están pendientes. Revisaremos los proveedores ya reportados, después Yahoo Finance mediante yfinance para identidades claras y alternativas cuando falte cobertura. Priorizaremos series diarias continuas, precios ajustados, volumen y acciones corporativas, con historia previa suficiente cuando sea posible y revisión de acceso y redistribución. El código financiero futuro se agrupará en `codigo/financiero/`; adquisición y diagnóstico serán scripts separados y los notebooks se dedicarán principalmente a exploración. Las actividades de cada integrante se encuentran en el [itinerario](itinerario.md).

## Lo que definiremos después del cruce de datos

- Qué fenómenos e indicadores físicos estudiaremos, qué intensidades son relevantes y cómo delimitaremos los episodios, a partir del análisis conjunto de ambos conjuntos de datos.
- Qué empresas y posibles grupos de comparación podemos utilizar, según su exposición y la disponibilidad y calidad real de sus precios.
- Qué periodo histórico y frecuencia de datos son viables, cuántos episodios independientes podremos estudiar y cómo sincronizaremos los datos físicos con las sesiones bursátiles.
- La pregunta e hipótesis definitivas, las ventanas de estudio, los factores financieros de referencia y la metodología econométrica. Su elección dependerá de la evidencia anterior, de los supuestos de identificación y de la potencia estadística alcanzable.

El [borrador del proyecto](borrador_proyecto.md) desarrolla la justificación y las alternativas que hemos discutido. Por ahora, esas alternativas no son especificaciones definitivas.

En las siguientes actualizaciones anotaremos brevemente lo que acordemos, por qué y qué falta revisar, incluyendo la fecha. La ficha de especificación se preparará al final para la entrega, a partir de lo que realmente se haya acordado y realizado.
