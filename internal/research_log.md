# Log de investigación

## 1. Motivación e hipótesis

### Hipótesis principal

Existe un posible canal de transmisión entre la actividad geomagnética y los mercados financieros:

Aumento de actividad geomagnética → Interferencia en servicios de telecomunicaciones y otras tecnologías → Revisión negativa de las expectativas de los participantes del mercado → Impacto en los precios de los activos de empresas expuestas a dichas interferencias.

También se contempla la posibilidad de que exista un impacto financiero sin que necesariamente se materialicen interrupciones de servicios, por ejemplo, mediante cambios en las expectativas sobre riesgos operativos.

### Mecanismo causal

![Diagrama causal](assets/figures/DAG_mecanismo_causal.svg)

Una ventaja para la investigación es que la actividad geomagnética es plausiblemente exógena respecto a las decisiones empresariales y bursátiles, lo que reduce algunos problemas de identificación causal, particularmente la causalidad inversa.

## 2. Posibles preguntas de investigación

### Pregunta sustantiva

¿Existe un efecto diferencial de las tormentas geomagnéticas sobre los rendimientos bursátiles de empresas expuestas a este riesgo?

### Pregunta metodológica

¿En qué medida es posible identificar efectos económicos de fenómenos físicos exógenos de baja frecuencia en mercados financieros caracterizados por elevada variabilidad y numerosos shocks concurrentes?

### Pregunta complementaria

¿Es posible caracterizar la relación entre los rendimientos de empresas susceptibles a interferencias tecnológicas y los de un grupo de empresas de control durante periodos de baja actividad geomagnética, para posteriormente evaluar si dicha relación se modifica durante periodos de alta actividad?

## 3. Delimitación preliminar del alcance

### 3.1. Alcance temporal

- Utilizar datos desde aproximadamente el año 2000 hasta la actualidad, sujeto a su disponibilidad.
- Considerar la periodicidad aproximada de 11 años del ciclo de actividad solar.
- Partir de la hipótesis preliminar de que las principales afectaciones operativas ocurren en periodos no mayores a dos o tres días.
- Trabajar preferentemente con información de frecuencia horaria.
- Considerar ventanas de estudio de tres días antes y tres días después del inicio de cada tormenta, sujetas a revisión según la duración de los episodios y la disponibilidad de datos.

### 3.2. Alcance geográfico

Las afectaciones geomagnéticas suelen ser especialmente relevantes en regiones de altas latitudes geomagnéticas, aunque su distribución depende de la naturaleza e intensidad del fenómeno y de la infraestructura expuesta.

Se buscarán inicialmente empresas con operaciones en regiones susceptibles, particularmente:

- Alaska.
- Canadá.
- Estados Unidos continental.
- Rusia.

La selección deberá considerar la ubicación efectiva de las operaciones e infraestructura de las empresas, no únicamente su domicilio corporativo.

### 3.3. Universo de activos

El análisis se centrará principalmente en activos relacionados con empresas individuales, en lugar de índices amplios de mercado.

La motivación es evitar que el efecto de interés se diluya al incorporar empresas que no presentan una exposición relevante al mecanismo de transmisión propuesto.

Se contempla construir dos grupos:

- Empresas susceptibles a interferencias tecnológicas derivadas de la actividad geomagnética.
- Empresas de comparación con menor exposición al fenómeno.

Los índices de mercado podrán utilizarse como referencias financieras o variables de control.

## 4. Variables y dimensiones de análisis

### 4.1. Actividad geomagnética

- Priorizar indicadores cuantitativos de actividad geomagnética con la mayor resolución disponible, en lugar de utilizar exclusivamente escalas categóricas.
- Evaluar la existencia de umbrales físicamente y económicamente relevantes.
- Considerar la intensidad, duración y momento de ocurrencia de los episodios.
- Evaluar la disponibilidad de información histórica sobre alertas y pronósticos geomagnéticos.

### 4.2. Afectaciones tecnológicas

Evaluar la disponibilidad de información relacionada con:

- Interrupciones de servicios.
- Interferencias tecnológicas que no necesariamente produzcan interrupciones completas.
- Duración y severidad de las afectaciones.
- Empresas, tecnologías y regiones afectadas.

Estos datos permitirían evaluar la plausibilidad del mecanismo de transmisión, aunque su disponibilidad no deberá condicionar necesariamente la totalidad del proyecto.

### 4.3. Variables financieras

Utilizar rendimientos en lugar de niveles de precios para reducir los problemas asociados a tendencias estocásticas y no estacionariedad.

Considerar como variables de interés:

| Variable | Dimensión de análisis |
|---|---|
| Rendimientos | Cambios en la valuación de los activos |
| Volatilidad realizada | Cambios en la variabilidad de los rendimientos |
| Volumen negociado | Cambios en la actividad del mercado |
| Volatilidad implícita | Cambios en las expectativas de incertidumbre |
| Otros activos | Posibles efectos financieros complementarios |

Los rendimientos constituirán el punto de partida. La incorporación de las demás variables dependerá de su disponibilidad y relevancia.

## 5. Características del efecto que interesa investigar

### 5.1. Dinámica temporal

Evaluar si el posible impacto financiero comienza a manifestarse:

- Antes de la tormenta.
- Durante la tormenta.
- Después de la tormenta.

Distinguir entre respuestas anticipadas, contemporáneas y rezagadas, así como entre efectos transitorios y persistentes.

Considerar la influencia de la publicación de alertas geomagnéticas sobre las expectativas del mercado.

Si existe información suficiente, explorar la construcción de un indicador de sorpresa geomagnética que represente la diferencia entre la intensidad esperada y la observada.

### 5.2. Intensidad del fenómeno

Evaluar si existe una relación entre la intensidad de la actividad geomagnética y la magnitud de la respuesta financiera.

Considerar que los umbrales a partir de los cuales aparecen afectaciones físicas, tecnológicas y económicas no necesariamente coinciden.

### 5.3. Evolución histórica de la susceptibilidad

Si la información es suficiente, evaluar si la sensibilidad de las empresas al fenómeno ha cambiado a través del tiempo.

Por ejemplo, como consecuencia de:

- Mejoras tecnológicas.
- Estrategias de prevención y mitigación.
- Cambios en la infraestructura.
- Cambios en la exposición operativa de las empresas.

## 6. Consideraciones de identificación econométrica

### 6.1. Shocks financieros concurrentes

Los rendimientos bursátiles están determinados por numerosos fenómenos que pueden coexistir temporalmente con las tormentas geomagnéticas.

Entre ellos se encuentran los anuncios macroeconómicos, decisiones de política monetaria, noticias políticas y acontecimientos corporativos.

Es plausible asumir que muchos de estos fenómenos no están sistemáticamente asociados con la actividad geomagnética.

Bajo este supuesto, y condicionalmente a los controles pertinentes, su omisión no necesariamente produciría sesgo, aunque podría incrementar la varianza residual y reducir la potencia estadística de las pruebas.

También deberán considerarse las coincidencias accidentales entre eventos, especialmente si la cantidad de tormentas disponibles es reducida.

### 6.2. Exposiciones financieras heterogéneas

Las empresas presentan distintas sensibilidades a los movimientos generales del mercado y a otros factores financieros.

Evaluar si es necesario ajustar los rendimientos por sus respectivas betas de mercado u otros factores relevantes, particularmente en las ventanas de estudio.

Asimismo, considerar que los shocks comunes no necesariamente afectan a todas las empresas con la misma magnitud.

### 6.3. Exposición diferencial al fenómeno geomagnético

La actividad geomagnética puede coincidir temporalmente con las observaciones de todas las empresas de la muestra, pero estas presentan distintos grados de exposición operativa.

Esta heterogeneidad proporciona una dimensión adicional de variación que podría aprovecharse para identificar efectos diferenciales.

### 6.4. Posible endogeneidad de las interrupciones

Las interrupciones tecnológicas no son necesariamente exógenas.

Por ejemplo, una empresa con problemas financieros podría invertir menos en mantenimiento, sufrir más interrupciones y presentar peores rendimientos bursátiles.

En caso de estudiar directamente el efecto de las interrupciones, podría considerarse la actividad geomagnética como una variable instrumental.

Para ello sería necesario justificar:

- **Relevancia:** la actividad geomagnética incrementa la probabilidad o severidad de las interrupciones.
- **Restricción de exclusión:** la actividad geomagnética afecta los rendimientos exclusivamente a través de las interrupciones consideradas.
- **Exogeneidad:** el instrumento no está correlacionado con otros determinantes no observados del resultado.

La existencia de canales alternativos, como las alertas y los cambios en expectativas sin interrupciones efectivas, podría dificultar el cumplimiento de la restricción de exclusión.

## 7. Alternativas metodológicas

La elección de los modelos dependerá de la disponibilidad de información, la variabilidad del fenómeno y la potencia estadística alcanzable.

No se pretende implementar necesariamente todas las metodologías siguientes.

### 7.1. Estudio de eventos

Evaluar la existencia de rendimientos anormales alrededor de episodios de elevada actividad geomagnética.

Comparar su comportamiento con el observado durante periodos sin tormentas y, potencialmente, entre empresas expuestas y empresas de control.

### 7.2. Eventos placebo

Construir ventanas de estudio correspondientes a periodos sin tormentas geomagnéticas.

El objetivo es caracterizar el comportamiento habitual de los rendimientos anormales, incluyendo la variabilidad generada por otros acontecimientos financieros.

Estas ventanas proporcionarían una distribución de referencia para evaluar los resultados observados durante las tormentas reales.

### 7.3. Modelos de panel y efectos fijos

Contemplar la utilización de efectos fijos para controlar:

- Diferencias persistentes entre empresas.
- Shocks temporales comunes de carácter aditivo.

Aprovechar las diferencias en exposición tecnológica entre empresas para estudiar posibles efectos diferenciales.

### 7.4. Modelos de rezagos distribuidos

Evaluar su pertinencia para estudiar la dinámica temporal del efecto, particularmente su anticipación, persistencia o aparición con rezago.

### 7.5. Regresiones aparentemente no relacionadas (SUR)

Considerar un sistema de ecuaciones, con una especificación por empresa, que permita aprovechar la estructura de covarianza de los errores.

Su implementación dependerá de la disponibilidad de regresores específicos por empresa y de las potenciales ganancias de eficiencia.

### 7.6. Variables instrumentales

Considerar esta metodología únicamente si se dispone de información suficiente sobre interrupciones y existe una justificación convincente de los supuestos de identificación.

## 8. Potencia estadística y selección de umbrales

La baja frecuencia de las tormentas geomagnéticas, particularmente las de mayor intensidad, podría constituir una de las principales limitaciones del proyecto.

Evaluar el compromiso entre:

- Seleccionar umbrales bajos que proporcionen más observaciones, pero incluyan episodios con poca relevancia económica.
- Seleccionar umbrales altos que proporcionen una hipótesis física más sólida, pero reduzcan la cantidad de episodios disponibles.

Distinguir entre el número total de observaciones financieras y la cantidad efectiva de episodios geomagnéticos independientes.

Un resultado no significativo podría deberse tanto a la inexistencia de un efecto como a la incapacidad del diseño econométrico para detectar un efecto económicamente razonable.

### Evaluación empírica de la potencia mediante simulación

Contemplar el siguiente procedimiento:

1. **Construir una serie histórica de rendimientos anormales.** Conservar, en la medida de lo posible, sus propiedades estadísticas y estructura de dependencia.
2. **Seleccionar pseudo-eventos.** Replicar la frecuencia, duración y estructura temporal de las tormentas reales.
3. **Inyectar artificialmente un efecto conocido.** Por ejemplo, −0.1%, −0.5%, −1% o −2% por episodio.
4. **Aplicar los modelos econométricos.** Repetir la estimación múltiples veces para evaluar su capacidad de recuperar el efecto introducido.
5. **Comparar tamaño y potencia de las pruebas.** Evaluar las tasas de falsos positivos y la capacidad de detección bajo diferentes magnitudes del efecto.

**Referencia metodológica:**

Brown, S. J. y Warner, J. B. (1985). *Using Daily Stock Returns: The Case of Event Studies*. Journal of Financial Economics.

https://doi.org/10.1016/0304-405X(85)90042-X

## 9. Precauciones y limitaciones metodológicas

Documentar y evaluar, según corresponda:

- Posible sesgo de supervivencia por seleccionar únicamente empresas actualmente cotizadas.
- Posible sesgo por seleccionar umbrales después de observar los resultados financieros.
- Cambios históricos en la exposición tecnológica y financiera de las empresas.
- Disponibilidad y compatibilidad temporal de las series físicas y financieras.
- Dependencia transversal entre los rendimientos de distintas empresas.
- Dependencia temporal entre observaciones pertenecientes a un mismo episodio geomagnético.
- Limitaciones de potencia derivadas de la baja frecuencia del fenómeno.
- Dificultad para observar directamente todos los componentes del mecanismo causal.

Utilizar procedimientos de inferencia que reconozcan las estructuras de dependencia relevantes.

## 10. Primeros pasos

### Fase 1. Disponibilidad de información física

- Identificar y descargar indicadores de actividad geomagnética.
- Evaluar su cobertura histórica, resolución temporal y valores faltantes.
- Realizar un diagnóstico preliminar de la frecuencia, intensidad y duración de los episodios.

### Fase 2. Selección preliminar de empresas

- Identificar empresas con operaciones e infraestructura expuestas a tormentas geomagnéticas.
- Evaluar su modelo de negocio y justificar su susceptibilidad al fenómeno.
- Verificar la liquidez de sus activos y la disponibilidad de información financiera histórica.
- Explorar posibles empresas de control.
- Evaluar la disponibilidad de registros de interrupciones y otros indicadores de afectación tecnológica.

### Fase 3. Viabilidad conjunta de los datos

- Cruzar las series geomagnéticas con los datos financieros.
- Evaluar la cobertura temporal conjunta y la compatibilidad de sus frecuencias.
- Determinar la cantidad de episodios efectivamente disponibles para el análisis.

### Fase 4. Análisis exploratorio

- Explorar las características de los episodios geomagnéticos.
- Proponer umbrales preliminares de afectación tecnológica, apoyándose en evidencia física y operativa.
- Caracterizar la variabilidad de los rendimientos financieros.
- Evaluar preliminarmente la viabilidad estadística del proyecto.

### Fase 5. Definición metodológica

Con base en los resultados de las fases anteriores:

- Delimitar la pregunta principal de investigación.
- Definir la muestra, las variables y las ventanas de estudio.
- Seleccionar una metodología econométrica parsimoniosa.
- Establecer las pruebas de hipótesis y los procedimientos de inferencia.
- Determinar qué análisis complementarios son viables sin ampliar excesivamente el alcance del proyecto.
