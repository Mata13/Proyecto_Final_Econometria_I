# Bitácora de investigación

## Actividad geomagnética y mercados financieros

## 1. Motivación y planteamiento inicial

La idea original del proyecto consiste en investigar si existe una relación entre la actividad geomagnética y el comportamiento de los mercados financieros. En particular, nos interesa explorar si las tormentas geomagnéticas pueden tener consecuencias sobre la valuación de empresas cuyas actividades económicas dependen de tecnologías susceptibles a este tipo de fenómenos.

Si bien podríamos comenzar estudiando directamente la relación estadística entre algún indicador de actividad geomagnética y el comportamiento de un índice bursátil, consideramos importante establecer primero un posible mecanismo de transmisión entre ambos fenómenos. Esto nos permitirá formular hipótesis con un fundamento económico, orientar la selección de variables y activos, y contar con un marco adecuado para interpretar los resultados que eventualmente obtengamos.

Nuestra hipótesis inicial parte del siguiente mecanismo:

**Aumento de la actividad geomagnética → Interferencias tecnológicas → Cambios en las expectativas económicas de los participantes del mercado → Impacto en los precios de los activos financieros.**

![Diagrama causal](assets/figures/DAG_mecanismo_causal.svg)

La idea es que ciertas perturbaciones geomagnéticas pueden interferir con el funcionamiento de tecnologías como los sistemas de comunicación satelital, navegación y otras infraestructuras de las que dependen las operaciones de determinadas empresas. Estas afectaciones podrían traducirse en costos adicionales, interrupciones de servicios, pérdidas de ingresos o incrementos en la percepción del riesgo operativo.

Sin embargo, no necesariamente tendría que materializarse una interrupción de servicios para que exista una respuesta financiera. La publicación de una alerta, la anticipación de posibles afectaciones o la revelación de vulnerabilidades tecnológicas podrían modificar las expectativas de los inversionistas incluso antes de que ocurra la tormenta.

Por otro lado, tampoco debemos asumir que toda afectación tecnológica tendrá consecuencias bursátiles. Una interrupción breve, prevista o adecuadamente mitigada podría tener una relevancia económica insuficiente para modificar la valuación de una empresa.

Por ello, nos interesa distinguir entre la existencia de un mecanismo físico, sus consecuencias operativas y su posible trascendencia financiera.

Una característica favorable para la investigación es que la actividad geomagnética es plausiblemente exógena respecto a las decisiones empresariales y bursátiles. Esto reduce algunos problemas de identificación causal, particularmente la causalidad inversa, aunque no garantiza por sí mismo que podamos identificar adecuadamente sus efectos financieros.

## 2. Delimitación del universo de empresas y activos

La propuesta inicial de estudiar el Nasdaq parte de que este índice incorpora numerosas empresas tecnológicas. Sin embargo, pertenecer al sector tecnológico no implica necesariamente estar expuesto a interferencias ocasionadas por la actividad geomagnética.

Incluso dentro de una misma industria, la susceptibilidad de las empresas puede variar considerablemente dependiendo de las tecnologías que utilizan, la ubicación de su infraestructura, la naturaleza de sus operaciones y sus capacidades de mitigación.

Además, al estudiar un índice amplio estaríamos incorporando empresas que posiblemente no tienen una exposición relevante al fenómeno. Esto podría diluir el efecto que queremos medir, dificultando su identificación incluso cuando existan consecuencias financieras importantes para algunas de ellas.

Por esta razón, consideramos más conveniente comenzar estudiando activos relacionados directamente con empresas individuales, cuya exposición al fenómeno pueda justificarse a partir de sus actividades económicas.

También resulta interesante contemplar la construcción de dos grupos de empresas:

- Empresas con una exposición operativa relevante a interferencias geomagnéticas.
- Empresas con características financieras comparables, pero con menor exposición al fenómeno.

La comparación entre ambos grupos podría ayudarnos a distinguir los efectos asociados al riesgo geomagnético de otros movimientos generales del mercado.

Los índices bursátiles no quedan descartados. Podrían utilizarse como referencias para caracterizar el comportamiento general del mercado, controlar factores de riesgo sistemático o, eventualmente, evaluar la trascendencia agregada del fenómeno.

### 2.1. Dimensión geográfica

Las afectaciones geomagnéticas presentan una distribución geográfica heterogénea y suelen ser especialmente relevantes en regiones de altas latitudes geomagnéticas, aunque esto depende del tipo de perturbación y de la infraestructura considerada.

Por ello, nos interesa explorar inicialmente empresas con operaciones en regiones como Alaska, Canadá, Estados Unidos continental y Rusia.

La selección no deberá basarse únicamente en el domicilio corporativo de las empresas, sino en la ubicación efectiva de sus operaciones e infraestructura tecnológica.

También será necesario evaluar la disponibilidad y liquidez de los activos financieros correspondientes, así como la posibilidad de obtener información histórica suficientemente extensa y comparable.

## 3. Caracterización del fenómeno físico

Antes de definir cómo incorporaremos la actividad geomagnética en un modelo econométrico, necesitamos conocer las propiedades de los indicadores disponibles y comprender qué representan físicamente.

Aunque existen escalas discretizadas que clasifican las tormentas según su intensidad, nos interesa explorar directamente indicadores cuantitativos de actividad geomagnética. Esto nos permitiría estudiar con mayor flexibilidad la relación entre la intensidad del fenómeno y sus posibles consecuencias tecnológicas y financieras.

Una cuestión particularmente importante es determinar si existe algún umbral a partir del cual la actividad geomagnética comienza a producir afectaciones relevantes.

Si nuestro mecanismo de transmisión depende de interferencias tecnológicas, no necesariamente sería razonable esperar una relación lineal entre la intensidad geomagnética y los rendimientos bursátiles a lo largo de todo el rango de actividad observado.

Es posible que, por debajo de determinada intensidad, las perturbaciones no tengan consecuencias operativas relevantes. En ese caso, incluir indiscriminadamente observaciones de baja intensidad en una especificación lineal podría diluir el efecto que buscamos identificar.

Sin embargo, debemos distinguir entre tres tipos de umbrales:

- **Físico:** intensidad a partir de la cual existe una perturbación relevante.
- **Operativo:** intensidad a partir de la cual la perturbación afecta el funcionamiento de una tecnología.
- **Económico:** intensidad o severidad a partir de la cual las afectaciones pueden modificar las expectativas financieras.

Estos umbrales no necesariamente coinciden y podrían variar según las características de las empresas y tecnologías estudiadas.

Por ello, una de las primeras tareas consistirá en caracterizar empíricamente la actividad geomagnética, identificar episodios de distintas intensidades y contrastarlos, cuando sea posible, con evidencia de afectaciones tecnológicas.

La selección definitiva de umbrales deberá apoyarse en esta información y evitar depender exclusivamente de los resultados bursátiles obtenidos.

### 3.1. Dimensión histórica

La actividad solar presenta un ciclo de aproximadamente 11 años, lo que implica que la frecuencia e intensidad de las tormentas geomagnéticas pueden variar considerablemente a lo largo del tiempo.

Inicialmente contemplamos utilizar información desde aproximadamente el año 2000 hasta la actualidad, buscando abarcar un periodo suficientemente amplio y sujeto a la disponibilidad conjunta de información física y financiera.

No obstante, ampliar el horizonte histórico también introduce algunas consideraciones. Las tecnologías utilizadas por las empresas, su exposición operativa y sus estrategias de mitigación pueden cambiar considerablemente durante este periodo.

Una tormenta de determinada intensidad podría tener consecuencias diferentes en distintos momentos históricos.

Si contamos con información suficiente, sería interesante explorar si la susceptibilidad de las empresas ha cambiado con el tiempo, por ejemplo, como resultado de mejoras tecnológicas o estrategias de prevención. En caso contrario, estos cambios deberán reconocerse como una posible limitación del análisis.

## 4. Dimensión temporal del mecanismo de transmisión

Otro aspecto importante es comprender la escala temporal en la que ocurren los fenómenos físicos y su compatibilidad con los mecanismos de formación de precios en los mercados financieros.

Partimos de la idea preliminar de que las principales afectaciones operativas podrían concentrarse en periodos de aproximadamente dos o tres días. Por ello, inicialmente nos interesa explorar información de frecuencia horaria y considerar ventanas de estudio que comprendan tres días antes y tres días después del inicio de cada tormenta.

Estas ventanas deberán revisarse posteriormente a partir de la duración real de los episodios y de la disponibilidad de información.

La resolución temporal es importante porque una respuesta financiera podría manifestarse y revertirse dentro de una misma sesión bursátil, pasando inadvertida si únicamente utilizamos precios diarios.

Sin embargo, trabajar con datos horarios también podría reducir considerablemente la cobertura histórica disponible. Será necesario evaluar el compromiso entre resolución temporal y cantidad de episodios observables.

Además, los fenómenos geomagnéticos ocurren de manera continua, mientras que los mercados financieros tienen horarios de negociación, días inhábiles y periodos de cierre. Esto deberá considerarse al sincronizar ambas fuentes de información.

### 4.1. Anticipación y formación de expectativas

La ocurrencia física de una tormenta no necesariamente coincide con el momento en el que los participantes del mercado reciben información sobre ella.

Una alerta geomagnética podría publicarse antes de que se materialicen las perturbaciones, permitiendo que las empresas adopten medidas preventivas y que los inversionistas incorporen los riesgos potenciales a sus expectativas.

También podría suceder que las consecuencias económicas se conozcan varios días después del evento.

Por ello, nos interesa evaluar si la posible respuesta financiera comienza a manifestarse antes, durante o después de la tormenta, así como distinguir entre efectos transitorios y persistentes.

Si existe información histórica suficiente sobre alertas y pronósticos, podríamos explorar un indicador de **sorpresa geomagnética**, entendido como la diferencia entre la intensidad esperada del fenómeno y la finalmente observada.

Desde una perspectiva financiera, una tormenta severa previamente anticipada podría generar una respuesta menor que otra de menor intensidad, pero cuyas consecuencias resulten inesperadas.

La incorporación de esta dimensión dependerá de la disponibilidad de información y de su relevancia dentro del alcance definitivo del proyecto.

## 5. Variables financieras de interés

Aunque el mecanismo inicial se plantea en términos de un impacto sobre los precios de los activos, consideramos más conveniente trabajar principalmente con rendimientos.

Esto permitirá reducir los problemas econométricos asociados al uso de niveles de precios, particularmente aquellos derivados de tendencias estocásticas y posibles raíces unitarias.

No obstante, la respuesta financiera al fenómeno podría manifestarse de distintas maneras.

Una tormenta geomagnética podría incrementar la incertidumbre sobre las operaciones de una empresa sin producir necesariamente una reducción sistemática en su rendimiento medio.

Por ello, además de los rendimientos, nos interesa explorar la disponibilidad de información sobre:

| Variable | Aspecto que permitiría estudiar |
|---|---|
| Rendimientos | Cambios en la valuación de los activos. |
| Volatilidad realizada | Cambios en la magnitud de las fluctuaciones bursátiles. |
| Volumen negociado | Cambios en la actividad de los participantes del mercado. |
| Volatilidad implícita | Cambios en las expectativas de incertidumbre reflejadas en el mercado de opciones. |
| Otros activos financieros | Posibles manifestaciones complementarias del fenómeno. |

Los rendimientos constituirán el punto de partida. La incorporación de las demás variables no representa un compromiso metodológico, sino un conjunto de posibilidades que deberán evaluarse durante el análisis exploratorio.

## 6. Identificación del efecto financiero

Una de las principales dificultades del proyecto es que los rendimientos bursátiles están determinados simultáneamente por numerosos fenómenos.

Los anuncios macroeconómicos, las decisiones de política monetaria, las noticias políticas, los resultados corporativos y los cambios en las expectativas generales del mercado pueden producir movimientos importantes en los precios de los activos, independientemente de la actividad geomagnética.

Por lo tanto, observar una caída en el precio de una acción durante una tormenta no constituye, por sí mismo, evidencia de que haya sido ocasionada por ella.

Además, difícilmente podremos identificar y controlar exhaustivamente todos los acontecimientos financieros que ocurran durante el periodo de estudio.

### 6.1. Shocks concurrentes y variabilidad financiera

Una consideración favorable es que resulta plausible asumir que muchos de estos acontecimientos financieros no están sistemáticamente asociados con la actividad geomagnética.

Bajo este supuesto, su omisión no necesariamente produciría un sesgo en la estimación del efecto de las tormentas, aunque sí podría incrementar la variabilidad de los rendimientos y dificultar su identificación estadística.

Por ejemplo, una decisión de política monetaria podría coincidir accidentalmente con una tormenta geomagnética y producir movimientos bursátiles mucho mayores que los atribuibles al fenómeno físico.

Si contamos con numerosos episodios independientes, podríamos esperar que las consecuencias de estas coincidencias accidentales tiendan a compensarse parcialmente. Sin embargo, si disponemos de pocas tormentas, algunos acontecimientos financieros particulares podrían dominar los resultados.

Esto hace necesario evaluar no solamente la especificación de los modelos, sino también la cantidad de información disponible y la capacidad estadística para distinguir el efecto de interés de la variabilidad habitual del mercado.

### 6.2. Sensibilidades financieras heterogéneas

Las empresas también presentan distintas sensibilidades a los movimientos generales del mercado.

Por ejemplo, ante un anuncio de política monetaria, dos empresas podrían experimentar movimientos bursátiles de magnitudes diferentes debido a sus características financieras, incluso cuando ninguna de ellas esté siendo afectada por una tormenta geomagnética.

Por ello, una comparación directa entre empresas expuestas y poco expuestas podría resultar insuficiente.

Será necesario evaluar si conviene ajustar sus rendimientos por sus respectivas betas de mercado u otros factores financieros relevantes.

La finalidad de estos ajustes sería caracterizar el comportamiento habitual de cada empresa frente a movimientos generales del mercado y reducir la posibilidad de confundir diferencias de exposición financiera con diferencias de exposición geomagnética.

### 6.3. Rendimientos anormales y exposición diferencial

Una posible forma de abordar estas dificultades consiste en estudiar rendimientos anormales mediante una metodología de estudio de eventos.

La idea sería estimar primero el comportamiento esperado de los rendimientos de una empresa en función de su relación habitual con el mercado y, posteriormente, analizar las desviaciones respecto a dicho comportamiento alrededor de las tormentas geomagnéticas.

Sin embargo, es importante reconocer que pueden existir rendimientos anormales tanto durante las tormentas como en su ausencia. Estos pueden originarse por noticias particulares, factores omitidos o fluctuaciones financieras habituales.

Por ello, no sería suficiente observar si existen rendimientos anormales durante las tormentas. Tendríamos que evaluar si su comportamiento es sistemáticamente diferente del observado durante periodos sin tormentas.

Adicionalmente, podríamos aprovechar las diferencias de exposición tecnológica entre empresas.

Si nuestro mecanismo de transmisión es correcto, esperaríamos que las empresas más susceptibles al fenómeno presenten una respuesta diferente a la de empresas con menor exposición, una vez consideradas sus características financieras habituales.

Esta comparación temporal y transversal podría constituir una estrategia relativamente sencilla para investigar el fenómeno sin necesidad de modelar explícitamente todos los acontecimientos que afectan los mercados.

### 6.4. Eventos placebo

Otra posibilidad consiste en construir ventanas de estudio correspondientes a periodos en los que no hayan ocurrido tormentas geomagnéticas.

Estas ventanas, denominadas eventos placebo o pseudo-eventos, permitirían caracterizar el comportamiento habitual de los rendimientos anormales en presencia de la diversidad de acontecimientos que normalmente afectan los mercados financieros.

Al comparar los resultados de las tormentas reales con los obtenidos en estas ventanas, podríamos evaluar qué tan extraordinaria es la respuesta financiera observada.

La utilidad de este procedimiento dependerá de que las ventanas sean razonablemente comparables en aspectos como su duración, contexto histórico y condiciones financieras previas.

Este enfoque no permitiría controlar individualmente todos los acontecimientos macroeconómicos y corporativos, pero podría proporcionar una distribución de referencia más representativa de la variabilidad financiera que enfrenta nuestro problema de investigación.

### 6.5. Endogeneidad de las interrupciones tecnológicas

Si eventualmente conseguimos información sobre interrupciones de servicios, podríamos intentar estudiar de manera más directa su relación con los rendimientos bursátiles.

Sin embargo, las interrupciones tecnológicas no necesariamente son exógenas.

Por ejemplo, una empresa con problemas financieros podría invertir menos en el mantenimiento de su infraestructura, experimentar más interrupciones y presentar simultáneamente peores rendimientos bursátiles.

En ese caso, una asociación entre interrupciones y rendimientos podría estar capturando otros problemas empresariales.

Una posibilidad metodológica sería considerar la actividad geomagnética como variable instrumental de las interrupciones. Para ello tendríamos que justificar, entre otros aspectos, que:

- La actividad geomagnética incrementa efectivamente la probabilidad o severidad de las interrupciones.
- Su ocurrencia es exógena respecto a otros determinantes no observados de los rendimientos.
- Su efecto sobre los rendimientos opera exclusivamente a través de las interrupciones que estamos considerando.

Este último supuesto, conocido como restricción de exclusión, podría resultar particularmente difícil de sostener si los inversionistas reaccionan a las alertas o a posibles riesgos operativos incluso cuando no se materializan interrupciones.

Por ello, esta metodología se mantiene únicamente como una alternativa que dependerá de la información disponible y de la posibilidad de justificar sus supuestos.

## 7. Frecuencia de los eventos y potencia estadística

La baja frecuencia de las tormentas geomagnéticas, particularmente de aquellas con suficiente intensidad para producir afectaciones tecnológicas relevantes, podría constituir una de las principales limitaciones del proyecto.

Existe un compromiso importante al seleccionar los umbrales de actividad geomagnética.

Un umbral relativamente bajo permitiría incorporar una mayor cantidad de episodios, pero posiblemente incluiría fenómenos sin trascendencia operativa o económica.

Por el contrario, un umbral elevado podría proporcionar una hipótesis física y económica más convincente, pero reducir considerablemente la cantidad de observaciones disponibles.

También debemos distinguir entre la cantidad total de observaciones y la cantidad efectiva de información sobre el fenómeno de interés.

Por ejemplo, disponer de información horaria de numerosas empresas durante varios años no implica necesariamente contar con una muestra grande de tormentas independientes. Las observaciones correspondientes a una misma tormenta podrían estar relacionadas tanto temporalmente como entre empresas.

Esto condicionará la complejidad de los modelos que razonablemente podamos utilizar.

Podríamos contar con suficiente información histórica para estimar las betas de mercado de las empresas y, simultáneamente, disponer de muy pocos episodios para estimar con precisión su sensibilidad a la actividad geomagnética.

Por ello, antes de definir las especificaciones econométricas, nos interesa conocer:

- La cantidad de episodios independientes disponibles.
- Su distribución por intensidad y duración.
- La cobertura histórica conjunta de las variables.
- La variabilidad habitual de los rendimientos.
- La magnitud del efecto que sería económicamente razonable esperar.

Un resultado estadísticamente no significativo podría deberse tanto a la inexistencia de un efecto como a la incapacidad del diseño para detectar un efecto económicamente relevante.

### 7.1. Evaluación empírica de la potencia

Una posibilidad para evaluar la viabilidad estadística del proyecto consiste en realizar simulaciones utilizando las propias series financieras.

En términos generales, el procedimiento sería:

1. **Construir una serie histórica de rendimientos anormales**, procurando conservar sus propiedades estadísticas y estructuras de dependencia.
2. **Seleccionar pseudo-eventos** que reproduzcan las características temporales de las tormentas reales.
3. **Inyectar artificialmente efectos conocidos**, por ejemplo, de −0.1%, −0.5%, −1% o −2% por episodio.
4. **Aplicar las metodologías econométricas consideradas**, repitiendo el procedimiento múltiples veces.
5. **Evaluar el tamaño y la potencia de las pruebas**, determinando con qué frecuencia detectamos los efectos introducidos y con qué frecuencia encontramos efectos cuando estos no existen.

Esto nos permitiría comparar el desempeño de distintas metodologías bajo condiciones similares a las de nuestra muestra y evaluar qué magnitudes de efecto podríamos razonablemente detectar.

La simulación no tendría como finalidad sustituir el análisis empírico, sino ayudarnos a comprender sus capacidades y limitaciones.

**Referencia metodológica:**

Brown, S. J. y Warner, J. B. (1985). *Using Daily Stock Returns: The Case of Event Studies*. Journal of Financial Economics.

https://doi.org/10.1016/0304-405X(85)90042-X

## 8. Posibles metodologías econométricas

A partir de las consideraciones anteriores han surgido distintas alternativas metodológicas, cada una motivada por una característica particular del problema de investigación o por alguna dificultad que podríamos enfrentar al intentar identificar el efecto financiero de la actividad geomagnética.

Por ahora, ninguna constituye una decisión definitiva. Su pertinencia deberá evaluarse una vez que conozcamos las características de los datos, la cantidad efectiva de episodios disponibles y hayamos delimitado la pregunta de investigación.

### 8.1. Modelos de mercado y rendimientos anormales

**Motivación.** Las empresas presentan distintas sensibilidades a los movimientos generales del mercado. Por ejemplo, ante un anuncio de política monetaria, dos empresas podrían experimentar caídas de distinta magnitud simplemente por sus diferentes exposiciones al riesgo sistemático, independientemente de la actividad geomagnética.

Comparar directamente sus rendimientos podría llevarnos a confundir diferencias en sus características financieras con diferencias en su susceptibilidad al fenómeno físico.

**Utilidad.** Los modelos de mercado y, eventualmente, los modelos multifactoriales permitirían caracterizar el comportamiento habitual de los rendimientos de cada empresa en función de sus sensibilidades a determinados factores financieros.

Una especificación inicial podría ser:

$$
r_{i,t}=\alpha_i+\beta_i r_{m,t}+\varepsilon_{i,t}
$$

A partir de este modelo podríamos calcular los rendimientos anormales:

$$
AR_{i,t}=r_{i,t}-\widehat{r}_{i,t}
$$

Estos representarían la parte del rendimiento observado que no puede explicarse mediante el comportamiento habitual de la empresa respecto a los factores considerados.

Su utilización podría reducir la variabilidad financiera ajena al fenómeno de interés y facilitar la comparación entre empresas con distintas características.

**Consideraciones.** Un rendimiento anormal no implica necesariamente la existencia de un efecto geomagnético. También puede originarse por noticias particulares, factores omitidos o fluctuaciones habituales del mercado.

Además, será necesario evaluar la estabilidad temporal de las sensibilidades estimadas y evitar utilizar factores financieros que puedan absorber parte del efecto que pretendemos estudiar.

### 8.2. Estudios de eventos

**Motivación.** Las tormentas geomagnéticas son fenómenos localizados temporalmente, cuya posible influencia financiera podría concentrarse en periodos relativamente cortos alrededor de su ocurrencia.

Una estimación que utilice indiscriminadamente toda la historia disponible podría diluir respuestas que únicamente se manifiestan durante episodios específicos de elevada actividad geomagnética.

**Utilidad.** Los estudios de eventos permitirían organizar el análisis financiero alrededor de cada tormenta, definiendo ventanas temporales anteriores, contemporáneas y posteriores al evento.

Si trabajamos con rendimientos anormales, podríamos calcular su efecto acumulado dentro de cada ventana:

$$
CAR_{i,e}(a,b)=\sum_{k=a}^{b}AR_{i,t_e+k}
$$

donde $t_e$ representa el momento de referencia del episodio geomagnético $e$.

Esto permitiría estudiar:

- La existencia de respuestas financieras alrededor de las tormentas.
- El momento en el que comienzan a manifestarse.
- Su magnitud acumulada.
- La posible anticipación del fenómeno por parte del mercado.
- La persistencia o reversión de los movimientos observados.

**Consideraciones.** La metodología requiere definir adecuadamente qué constituye un episodio, cuál será su momento de referencia y qué extensión tendrán las ventanas de estudio.

Además, identificar rendimientos anormales durante una tormenta no permite atribuirlos automáticamente a ella, especialmente cuando existen otros acontecimientos financieros concurrentes.

### 8.3. Eventos placebo y pseudo-eventos

**Motivación.** Los rendimientos anormales también existen durante periodos sin actividad geomagnética relevante. Difícilmente podremos identificar y controlar todos los acontecimientos macroeconómicos, políticos y empresariales que los generan.

Por lo tanto, necesitamos alguna referencia que nos permita evaluar si el comportamiento financiero observado durante las tormentas es realmente distinguible de la variabilidad habitual del mercado.

**Utilidad.** Podríamos seleccionar ventanas temporales en las que no hayan ocurrido tormentas geomagnéticas y aplicar sobre ellas el mismo procedimiento utilizado para analizar los eventos reales.

Mediante la selección repetida de estos pseudo-eventos sería posible construir una distribución empírica de referencia para los estadísticos de interés, como el rendimiento anormal acumulado promedio.

Esta distribución incorporaría indirectamente la variabilidad generada por los distintos acontecimientos que normalmente afectan los mercados, incluso cuando no podamos identificarlos individualmente.

De esta manera, podríamos evaluar qué tan frecuente sería obtener resultados similares a los observados durante las tormentas en ausencia del fenómeno geomagnético.

**Consideraciones.** Las ventanas placebo deberán ser razonablemente comparables con las ventanas reales en términos de duración, periodo histórico y condiciones financieras previas.

También será importante preservar las estructuras de dependencia temporal y transversal relevantes.

Este procedimiento no elimina automáticamente posibles problemas de identificación causal, pero puede proporcionar una referencia estadística más representativa que aquella obtenida mediante supuestos distribucionales demasiado restrictivos.

### 8.4. Comparación entre grupos de empresas

**Motivación.** Si el mecanismo de transmisión propuesto opera mediante interferencias tecnológicas, sería razonable esperar que sus consecuencias financieras dependan del grado de exposición operativa de cada empresa.

Además, estudiar únicamente empresas susceptibles dificultaría distinguir entre movimientos asociados al fenómeno geomagnético y movimientos originados por otros acontecimientos que afectan simultáneamente a los mercados.

**Utilidad.** Una posibilidad consiste en construir un grupo de empresas expuestas y otro de empresas con características financieras comparables, pero con menor exposición tecnológica al fenómeno.

Podríamos caracterizar primero la relación habitual entre ambos grupos durante periodos de baja actividad geomagnética y posteriormente evaluar si dicha relación se modifica durante las tormentas.

Por ejemplo, podríamos construir un diferencial entre sus rendimientos anormales promedio:

$$
S_t=\overline{AR}_t^{E}-\overline{AR}_t^{C}
$$

donde $E$ representa al grupo de empresas expuestas y $C$ al grupo de comparación.

El comportamiento de este diferencial durante periodos con y sin tormentas permitiría estudiar si las empresas susceptibles presentan una respuesta financiera sistemáticamente distinta.

Esta estrategia introduciría dos dimensiones de comparación:

- Una dimensión temporal, entre periodos de alta y baja actividad geomagnética.
- Una dimensión transversal, entre empresas con distintos grados de exposición.

**Consideraciones.** La utilidad del enfoque dependerá de la calidad del grupo de comparación y de nuestra capacidad para justificar las diferencias de exposición tecnológica.

También será necesario considerar que ambos grupos podrían presentar distintas sensibilidades financieras, tendencias históricas o exposiciones sectoriales.

El efecto estimado tendría una interpretación relativa entre grupos, por lo que no necesariamente representaría el efecto financiero total de las tormentas.

### 8.5. Modelos de panel y efectos fijos

**Motivación.** Al estudiar simultáneamente distintas empresas a través del tiempo, podríamos encontrar características individuales no observadas que influyen sistemáticamente en sus rendimientos, así como acontecimientos temporales que afectan de manera simultánea a varias empresas.

Controlar explícitamente cada una de estas características y acontecimientos podría resultar difícil o inviable.

**Utilidad.** Los modelos de panel con efectos fijos permitirían controlar diferencias persistentes entre empresas y shocks temporales comunes de carácter aditivo.

Una posible especificación sería:

$$
r_{i,t}=\alpha_i+\lambda_t+\theta(E_iD_t)+\varepsilon_{i,t}
$$

donde:

- $\alpha_i$ representa el efecto fijo asociado a cada empresa.
- $\lambda_t$ representa el efecto fijo asociado a cada periodo.
- $E_i$ representa el grado de exposición tecnológica de la empresa.
- $D_t$ representa la ocurrencia de un episodio geomagnético relevante.

En este planteamiento, la identificación del parámetro $\theta$ provendría de las diferencias de exposición entre empresas y de la variación temporal de la actividad geomagnética.

La metodología permitiría investigar si, durante las tormentas, las empresas más expuestas presentan una respuesta diferencial después de controlar determinadas fuentes de heterogeneidad individual y temporal.

**Consideraciones.** Los efectos fijos temporales absorben el componente común aditivo de los shocks, pero no necesariamente sus efectos heterogéneos sobre cada empresa. Por ello, podría seguir siendo necesario considerar las distintas sensibilidades financieras.

Además, al introducir efectos fijos temporales no sería posible identificar separadamente el efecto directo de una variable geomagnética común a todas las empresas. La identificación se apoyaría en su interacción con las diferencias de exposición.

También deberá evaluarse si la cantidad de empresas y episodios disponibles justifica utilizar un modelo de panel o si una comparación más sencilla entre grupos proporciona resultados equivalentes para nuestros objetivos.

### 8.6. Modelos de rezagos distribuidos

**Motivación.** La respuesta de los mercados financieros no necesariamente coincide temporalmente con la ocurrencia física de una tormenta.

Los inversionistas podrían reaccionar anticipadamente a la publicación de alertas, ajustar sus expectativas durante el evento o incorporar información sobre sus consecuencias económicas una vez que estas se conozcan.

Por tanto, una especificación exclusivamente contemporánea podría resultar insuficiente para caracterizar el mecanismo de transmisión.

**Utilidad.** Los modelos de rezagos distribuidos permitirían evaluar cómo se distribuye temporalmente la posible respuesta financiera.

Una especificación simplificada podría ser:

$$
r_{i,t}=\alpha_i+\sum_{k=0}^{K}\theta_kD_{t-k}+\beta_i'X_t+\varepsilon_{i,t}
$$

Los coeficientes $\theta_k$ representarían la respuesta financiera asociada a la ocurrencia de una tormenta en distintos momentos anteriores.

También podrían incorporarse adelantos de la variable geomagnética para investigar la existencia de movimientos financieros previos al evento, potencialmente relacionados con la publicación anticipada de información.

Esta metodología permitiría estudiar:

- La existencia de efectos contemporáneos o rezagados.
- La velocidad de incorporación de información al mercado.
- La duración de la respuesta financiera.
- La magnitud del efecto acumulado.
- La posible reversión de los movimientos iniciales.

**Consideraciones.** La incorporación de numerosos rezagos incrementaría la cantidad de parámetros que deben estimarse y podría reducir considerablemente la precisión de los resultados.

Además, debido a la duración de las tormentas, las observaciones consecutivas de actividad geomagnética podrían presentar una elevada correlación, dificultando la identificación de efectos correspondientes a momentos específicos.

Su utilización dependerá de la resolución temporal disponible y de la cantidad efectiva de episodios.

### 8.7. Regresiones aparentemente no relacionadas (SUR)

**Motivación.** Si decidimos estudiar empresas individuales, podría resultar conveniente establecer una especificación econométrica particular para cada una, considerando sus propias características financieras, tecnológicas y operativas.

Sin embargo, aunque estas ecuaciones se formulen individualmente, es probable que sus términos de error estén correlacionados debido a acontecimientos financieros comunes que no hayan sido incorporados explícitamente en los modelos.

**Utilidad.** Los modelos SUR (*Seemingly Unrelated Regressions*) permitirían estimar conjuntamente un sistema de ecuaciones de la forma:

$$
r_{i,t}=\alpha_i+\theta_iD_t+\beta_i'X_{i,t}+\varepsilon_{i,t}
$$

considerando la estructura de covarianza contemporánea entre sus términos de error:

$$
\operatorname{Cov}(\boldsymbol{\varepsilon}_t)=\Sigma
$$

La estimación conjunta podría generar ganancias de eficiencia al aprovechar información sobre la dependencia entre empresas que no sería utilizada al estimar cada ecuación de manera independiente.

Además, permitiría conservar especificaciones particulares por empresa y realizar contrastes conjuntos sobre sus respuestas al fenómeno geomagnético.

**Consideraciones.** Las ganancias de eficiencia dependerán de la estructura de covarianza de los errores y de las diferencias entre los regresores de cada ecuación.

En particular, si todas las ecuaciones utilizan exactamente los mismos regresores y observaciones, los estimadores SUR de los coeficientes coinciden con los obtenidos mediante mínimos cuadrados ordinarios por separado.

Asimismo, SUR no resuelve por sí mismo problemas de endogeneidad, mala especificación o escasez de episodios geomagnéticos.

Por ello, su utilización tendría mayor justificación si contamos con información operativa o financiera específica para cada empresa que amerite construir ecuaciones diferenciadas.

### 8.8. Variables instrumentales

**Motivación.** Si conseguimos información sobre interrupciones de servicios, podría resultar interesante estudiar directamente el mecanismo que conecta las afectaciones tecnológicas con los rendimientos bursátiles.

Sin embargo, las interrupciones podrían ser endógenas respecto a los resultados financieros de las empresas.

Por ejemplo, una empresa con problemas financieros podría reducir sus gastos de mantenimiento, experimentar más interrupciones y presentar simultáneamente peores rendimientos. En este caso, una regresión directa podría atribuir a las interrupciones efectos que en realidad se originan en otros problemas empresariales.

**Utilidad.** La actividad geomagnética podría considerarse como un posible instrumento de las interrupciones tecnológicas, aprovechando que su ocurrencia no está determinada por las decisiones empresariales.

Conceptualmente, se buscaría aislar aquella parte de la variabilidad de las interrupciones que puede explicarse mediante la actividad geomagnética y utilizarla para investigar su efecto sobre los rendimientos.

Una representación simplificada mediante dos etapas sería:

$$
M_{i,t}=\pi_0+\pi_1G_t+\pi'X_{i,t}+u_{i,t}
$$

$$
r_{i,t}=\alpha_i+\theta\widehat{M}_{i,t}+\beta'X_{i,t}+\varepsilon_{i,t}
$$

donde $G_t$ representa la actividad geomagnética y $M_{i,t}$ las afectaciones o interrupciones tecnológicas de la empresa.

Bajo los supuestos de identificación correspondientes, esta metodología podría proporcionar una estimación causal del efecto de las interrupciones, asociada a la variación inducida por el fenómeno físico.

**Consideraciones.** Para justificar la utilización de la actividad geomagnética como instrumento sería necesario establecer:

- **Relevancia:** que la actividad geomagnética explique una parte suficiente de la variabilidad de las interrupciones.
- **Exogeneidad:** que no esté correlacionada con otros determinantes no observados de los rendimientos.
- **Restricción de exclusión:** que su efecto financiero opere exclusivamente a través de las interrupciones consideradas.

La restricción de exclusión podría resultar particularmente difícil de justificar, dado que los inversionistas podrían reaccionar a alertas o cambios en las expectativas sobre riesgos operativos sin que necesariamente se materialicen interrupciones.

Además, la baja frecuencia de las tormentas y la posible escasez de información sobre afectaciones tecnológicas podrían generar problemas de instrumentos débiles.

Por ello, esta metodología se mantiene como una alternativa condicionada a la disponibilidad de datos y a la posibilidad de justificar adecuadamente sus supuestos.

### 8.9. Simulación y evaluación del desempeño en muestras finitas

**Motivación.** La baja frecuencia de las tormentas geomagnéticas podría limitar considerablemente la capacidad de las metodologías anteriores para detectar efectos económicamente relevantes.

Incluso si un modelo está correctamente especificado desde una perspectiva teórica, sus estimadores y procedimientos de inferencia podrían presentar un desempeño insuficiente dadas las características de nuestra muestra.

**Utilidad.** Mediante simulaciones sobre las propias series financieras, podríamos evaluar el comportamiento de distintas metodologías al introducir efectos conocidos en ventanas correspondientes a pseudo-eventos.

Esto permitiría comparar:

- La capacidad de recuperar la magnitud de los efectos introducidos.
- La variabilidad de las estimaciones.
- La frecuencia de falsos positivos.
- La potencia estadística frente a distintas magnitudes del efecto.
- La sensibilidad de los resultados al número de episodios disponibles.

La simulación podría funcionar como una herramienta de diagnóstico para decidir qué especificaciones son razonablemente viables antes de realizar las pruebas definitivas.

También permitiría establecer un marco más adecuado para interpretar resultados estadísticamente no significativos.

**Consideraciones.** Las simulaciones deberán procurar conservar las propiedades relevantes de los datos financieros, particularmente su variabilidad y sus estructuras de dependencia.

Los resultados estarán condicionados por la forma en que se construyan los pseudo-eventos y se introduzcan artificialmente los efectos. Por tanto, no sustituirán la justificación económica ni los supuestos de identificación de cada metodología.

### 8.10. Criterios para la selección metodológica

Las metodologías anteriores no necesariamente son excluyentes. Algunas podrían utilizarse de manera complementaria, mientras que otras podrían representar alternativas para abordar un mismo problema.

Por ejemplo, un estudio de eventos podría combinarse con un modelo de mercado para construir rendimientos anormales, una comparación entre grupos de empresas y un procedimiento de eventos placebo, sin necesidad de recurrir a especificaciones econométricas considerablemente más complejas.

La selección definitiva deberá considerar:

- La pregunta de investigación que finalmente se establezca.
- La congruencia de la metodología con el mecanismo económico propuesto.
- La disponibilidad, calidad y resolución de los datos.
- La cantidad efectiva de episodios geomagnéticos independientes.
- La posibilidad de justificar los supuestos de identificación.
- La precisión de los estimadores y la potencia de las pruebas.
- La complejidad adicional de implementación respecto a la información que proporciona cada metodología.

La intención no es incorporar todas las herramientas econométricas estudiadas durante el curso, sino seleccionar aquellas que permitan responder de manera rigurosa y parsimoniosa la pregunta de investigación.

Una metodología sencilla, correctamente especificada y con limitaciones bien identificadas puede resultar más informativa que un modelo complejo cuyos parámetros no puedan estimarse con suficiente precisión.

Por ello, la elección metodológica se realizará una vez concluido el análisis exploratorio, evitando establecer anticipadamente compromisos que no estén respaldados por las características reales de la información.

## 9. Precauciones y limitaciones

Conforme avancemos en el proyecto, será importante documentar aquellas decisiones y características de los datos que puedan condicionar la interpretación de los resultados.

Entre las principales consideraciones identificadas hasta ahora se encuentran:

- **Sesgo de supervivencia:** seleccionar únicamente empresas actualmente cotizadas podría excluir empresas que estuvieron expuestas al fenómeno durante periodos anteriores.
- **Selección de umbrales:** establecerlos después de observar los resultados financieros podría favorecer artificialmente la obtención de asociaciones estadísticamente significativas.
- **Cambios históricos:** la exposición tecnológica y financiera de las empresas puede variar a lo largo del periodo estudiado.
- **Dependencia transversal:** los rendimientos de diferentes empresas pueden estar correlacionados, especialmente durante acontecimientos comunes.
- **Dependencia temporal:** las observaciones correspondientes a una misma tormenta no necesariamente representan realizaciones independientes.
- **Compatibilidad de frecuencias:** las diferencias entre la resolución y los horarios de las series físicas y financieras pueden limitar los efectos que sea posible observar.
- **Observabilidad del mecanismo:** podría no ser posible obtener información directa sobre todas las etapas del mecanismo de transmisión.
- **Potencia estadística:** la ausencia de resultados significativos no necesariamente implicará la inexistencia de consecuencias económicas.

Estas consideraciones deberán incorporarse tanto en la selección de los modelos como en los procedimientos de inferencia, incluyendo, cuando corresponda, el uso de errores estándar que reconozcan las estructuras de dependencia relevantes.

## 10. Posibles preguntas de investigación

A partir de las discusiones realizadas hasta el momento, identificamos tres posibles orientaciones para el proyecto.

### Orientación económica y financiera

¿Existe un efecto diferencial de las tormentas geomagnéticas sobre los rendimientos bursátiles de empresas expuestas a este riesgo?

Esta pregunta se centra en investigar la trascendencia financiera del fenómeno físico y su relación con las características operativas de las empresas.

### Orientación metodológica

¿En qué medida es posible identificar efectos económicos de fenómenos físicos exógenos de baja frecuencia en mercados financieros caracterizados por elevada variabilidad y numerosos shocks concurrentes?

Esta orientación reconoce que la identificación del fenómeno constituye por sí misma un problema econométrico interesante. Permitiría estudiar las capacidades y limitaciones de distintas metodologías, independientemente de que encontremos evidencia de un efecto financiero.

### Orientación comparativa

¿Es posible caracterizar la relación entre empresas susceptibles a interferencias tecnológicas y empresas de control durante periodos de baja actividad geomagnética, para posteriormente evaluar si dicha relación se modifica durante periodos de alta actividad?

Esta pregunta plantea estudiar el fenómeno a partir de cambios en relaciones financieras previamente caracterizadas, en lugar de intentar explicar directamente todos los movimientos bursátiles.

Estas orientaciones no son necesariamente excluyentes. El análisis exploratorio nos permitirá determinar cuál resulta más interesante y viable como pregunta principal y cuáles podrían mantenerse como aspectos complementarios.

## 11. Plan de acción

En esta etapa no buscamos definir todavía una especificación econométrica definitiva. Primero necesitamos comprender las características de la información disponible y determinar qué preguntas podemos responder razonablemente con ella.

### Fase 1. Caracterización y disponibilidad de información física

El primer paso consiste en identificar y descargar indicadores de actividad geomagnética, conocer su significado físico y evaluar su cobertura histórica y resolución temporal.

A partir de esta información podremos realizar una caracterización preliminar de la frecuencia, intensidad y duración de las tormentas, así como identificar posibles criterios para delimitar episodios relevantes.

### Fase 2. Selección preliminar de empresas

Posteriormente, buscaremos empresas cuyas actividades económicas presenten una exposición justificable al mecanismo de transmisión propuesto.

Evaluaremos la ubicación de sus operaciones, las tecnologías de las que dependen, la liquidez de sus activos y la disponibilidad de información financiera histórica.

También exploraremos la posibilidad de identificar empresas de comparación y obtener registros de interrupciones u otros indicadores de afectación tecnológica.

### Fase 3. Evaluación de la disponibilidad conjunta de información

Una vez identificadas las fuentes físicas y financieras, será necesario evaluar su compatibilidad.

Esto implica conocer el periodo histórico común, las frecuencias disponibles y la cantidad de episodios geomagnéticos que efectivamente podrían incorporarse al análisis financiero.

Esta etapa nos permitirá determinar si las preferencias iniciales respecto a resolución horaria, extensión histórica y selección de empresas son viables o requieren modificaciones.

### Fase 4. Análisis exploratorio

Con la información recopilada, realizaremos un análisis exploratorio orientado a comprender las características del problema.

Nos interesa conocer la distribución de intensidades y duraciones de las tormentas, explorar posibles umbrales de afectación tecnológica, caracterizar la variabilidad de los rendimientos y evaluar preliminarmente las relaciones financieras entre las empresas seleccionadas.

También podremos realizar una primera evaluación de la cantidad efectiva de información y de las magnitudes de efecto que sería razonable intentar identificar.

El objetivo de esta etapa no será buscar inmediatamente resultados estadísticamente significativos, sino adquirir suficiente conocimiento sobre los datos para formular una pregunta de investigación bien delimitada.

### Fase 5. Delimitación definitiva y diseño econométrico

Una vez concluidas las etapas anteriores, tendremos mejores elementos para:

- Definir la pregunta principal de investigación.
- Establecer las hipótesis que queremos contrastar.
- Delimitar la muestra, las variables y las ventanas de estudio.
- Seleccionar las metodologías econométricas adecuadas.
- Evaluar sus supuestos, potencia y limitaciones.
- Determinar qué análisis complementarios vale la pena incorporar.

A partir de este momento comenzaremos a trabajar bajo un marco metodológico más definido.

La intención es que las decisiones finales respondan tanto al fundamento físico y económico del fenómeno como a las características reales de la información, manteniendo un equilibrio entre rigor metodológico, simplicidad y viabilidad.

---

## Consideración final

Este documento constituye un registro de las ideas, hipótesis, inquietudes y alternativas que han surgido durante la discusión inicial del proyecto.

Su propósito no es establecer anticipadamente todas las actividades que deberán realizarse ni comprometer la implementación de todas las metodologías consideradas.

Por el contrario, busca proporcionar un marco de referencia que nos permita organizar el análisis exploratorio, reconocer las implicaciones de nuestras decisiones y delimitar progresivamente una pregunta de investigación que pueda responderse de manera rigurosa con los recursos y la información disponibles.
