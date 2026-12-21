# Actividad geomagnética, clima espacial y mercados financieros

*Borrador del proyecto final de Econometría I*

Este texto conserva el fundamento físico y económico de la investigación y el historial de alternativas. La especificación vigente se desarrolla en el [HTML metodológico](especificacion_metodologica_final.html) y se resume formalmente en la [ficha](../ficha_especificacion.md); el [itinerario](itinerario.md) indica las tareas pendientes.

## Síntesis metodológica vigente — 20 de diciembre de 2026

La pregunta es si la intensidad geomagnética se asocia con la media condicional del rendimiento de empresas potencialmente expuestas, considerando SPY. Se adopta **B3 continuo por regímenes físicos**, con funciones bisagra, una ecuación MCO por empresa y parámetros constantes en su tramo. Se usan rendimientos logarítmicos porcentuales de cierres ajustados, SPY ajustado como única proxy del S&P 500, mínimo Dst y máximo AE por intervalo efectivo cierre a cierre UTC. La activación es independiente; no se incluyen interacción, rezagos, agravamiento/recuperación ni controles macroeconómicos adicionales. La ecuación, escala por 100 nT de exceso, coeficientes y contrastes bilaterales individuales/conjunto se conservan en [HTML, §3 y §6](especificacion_metodologica_final.html#modelo).

El universo definitivo es **PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB**, con los recortes y reservas de la [selección](seleccion_universo_b3.md). Se usa toda la historia continua elegible por firma, sin exigir panel balanceado ni afectación propia en cada episodio. Los 47,230 pares potenciales y los 19 episodios únicos cubiertos son diagnósticos por fechas civiles/ventanas documentales, no observaciones sincronizadas, exposiciones independientes ni capacidad predictiva acreditada.

Los umbrales definitivos quedan pendientes del soporte sincronizado: principales propuestos Dst −100 nT y AE 1,000 nT; sensibilidad Dst −50/−200 y AE 500/1,500 nT, un umbral a la vez, sin seleccionar por significancia. La tabla 16 acredita 250,560 horas completas por índice sin faltantes, duplicados ni códigos de faltante; desde 2021 Dst es provisional y AE *quick look*. Se requieren cierres reales UTC, calendarios, horario de verano y sesiones abreviadas. RTX/EXC tienen tramos relativamente cortos; los coeficientes constantes no implican tecnología o exposición uniforme.

La interpretación será de **asociaciones condicionadas a SPY, sin atribución causal demostrada**. SPY no controla necesariamente todos los factores sistemáticos, sectoriales o macroeconómicos y puede absorber parte de una respuesta geomagnética común. La condición externa del fenómeno no garantiza exogeneidad econométrica. Faltan sincronización, diagnóstico de soporte, congelación de umbrales/inferencia y estimación. HAC y la política de multiplicidad conservan el estado de propuestas operativas del HTML.

El [registro de decisiones](especificacion_metodologica_final.html#decisiones) documenta motivación, restricción, consecuencias, alternativa, valor y recursos de cada simplificación. Placebos, AR/CAR, paneles, SUR, instrumentos, dinámica y otros controles son antecedentes o extensiones, no requisitos adicionales de B3.

## Antecedentes de planteamiento y alternativas — texto histórico

**Todo el desarrollo que sigue conserva discusiones anteriores al cierre B3.** Sus expresiones de selección, pregunta o metodología pendientes, y sus ventanas/benchmarks alternativos no describen el estado vigente. Se mantienen para preservar la evolución del razonamiento y los fundamentos reutilizables; no deben trasladarse al reporte como acuerdos actuales.

## Motivación y planteamiento del problema

La idea original del proyecto consiste en investigar si existe una relación entre la actividad geomagnética y el comportamiento de los mercados financieros. En particular, nos interesa explorar si las perturbaciones asociadas al clima espacial pueden tener consecuencias sobre la valuación de empresas cuyas actividades económicas dependen de tecnologías susceptibles a estos fenómenos.

Si bien podríamos comenzar estudiando directamente la relación estadística entre un indicador de actividad geomagnética y un índice bursátil, consideramos importante establecer primero un posible mecanismo de transmisión. Esto nos permitirá formular hipótesis con fundamento económico, orientar la selección de variables y activos y contar con un marco adecuado para interpretar los resultados.

Nuestra hipótesis de trabajo parte de que una perturbación física puede interferir con el funcionamiento de determinadas tecnologías y que, si estas interferencias tienen relevancia económica, podrían modificar las expectativas de los participantes del mercado y reflejarse en los precios de los activos financieros.

![Diagrama causal inicial](assets/figures/DAG_mecanismo_causal.svg)

El diagrama representa el mecanismo planteado inicialmente para la actividad geomagnética. Conforme hemos ampliado la investigación al clima espacial, consideramos que la misma lógica puede ser útil para otros fenómenos, siempre que se justifique su relación con las tecnologías y empresas estudiadas.

Las interferencias en sistemas de comunicación satelital, navegación u otras infraestructuras pueden traducirse en costos adicionales, interrupciones, pérdidas de ingresos o incrementos en la percepción del riesgo operativo. Sin embargo, no necesariamente tendría que materializarse una interrupción para que exista una respuesta financiera. La publicación de una alerta, la anticipación de posibles afectaciones o la revelación de vulnerabilidades tecnológicas podrían modificar las expectativas de los inversionistas antes de que ocurra la tormenta.

Tampoco debemos asumir que toda afectación tecnológica tendrá consecuencias bursátiles. Una interrupción breve, prevista o adecuadamente mitigada podría tener una relevancia económica insuficiente para modificar la valuación de una empresa. Incluso es posible que otras empresas se beneficien de la demanda de tecnologías de mitigación. Por ello nos interesa distinguir entre la existencia del mecanismo físico, sus consecuencias operativas y su posible trascendencia financiera, sin presuponer el signo de la respuesta.

Conviene separar cinco dimensiones de este mecanismo. La intensidad física describe el fenómeno; la exposición, qué activos o procesos entran en contacto con él; la vulnerabilidad, qué tan susceptibles son esos activos; la mitigación, cómo se modifica la consecuencia operativa; y la materialidad económica, cuánto importa esa consecuencia para el emisor. Una intensidad global elevada no determina por sí sola la perturbación local ni el daño, y una señal tecnológica observable puede tener un peso pequeño dentro de una empresa diversificada. Esta distinción permite formular respuestas financieras heterogéneas sin suponer que todas las empresas expuestas sufrirán pérdidas.

Una característica favorable para la investigación es que la actividad geomagnética es plausiblemente exógena respecto a las decisiones empresariales y bursátiles. Esto reduce algunos problemas de identificación causal, particularmente la causalidad inversa, aunque no garantiza por sí mismo que podamos identificar adecuadamente sus efectos financieros.

## Delimitación del fenómeno físico

En el planteamiento inicial utilizábamos las tormentas geomagnéticas como punto de partida. La investigación documental permitió reconocer que las afectaciones tecnológicas pueden originarse en distintos fenómenos relacionados con la actividad solar y que no es adecuado atribuirlas todas a la actividad geomagnética.

Las tormentas geomagnéticas son perturbaciones de la magnetosfera terrestre y pueden dar lugar a corrientes inducidas, alteraciones ionosféricas, perturbaciones del campo magnético y arrastre orbital. Las tormentas de radiación solar, asociadas con aumentos del flujo de protones energéticos, pueden afectar componentes electrónicos, aumentar la exposición a radiación y degradar las comunicaciones en regiones polares. Las fulguraciones solares pueden alterar la ionosfera mediante radiación electromagnética y producir apagones de radio. Por otra parte, las variaciones de las poblaciones de electrones energéticos son relevantes para procesos de carga y anomalías satelitales.

Estos fenómenos pueden tener un origen solar común y coexistir temporalmente, pero no son físicamente equivalentes. Algunos casos de modificaciones de rutas aéreas documentados, por ejemplo, estuvieron relacionados principalmente con radiación solar o apagones de radio, y no necesariamente con una tormenta geomagnética.

Por este motivo hemos ampliado el marco conceptual de la etapa exploratoria hacia el clima espacial. Esto no implica que vayamos a estudiar todos los fenómenos de manera simultánea. Podríamos estudiarlos por separado para conservar una interpretación física clara, agruparlos como episodios de clima espacial o agruparlos según el mecanismo tecnológico cuando distintos fenómenos tengan consecuencias operativas comparables. Esta última opción resulta interesante, pero su pertinencia dependerá de la evidencia física y económica. También se consideró construir un indicador compuesto, aunque inicialmente no parece necesario introducir ponderaciones o métodos de reducción de dimensionalidad que dificulten su interpretación.

La coexistencia de fenómenos significa además que una ampliación del universo físico no necesariamente incrementará de forma proporcional el número de observaciones independientes.

## Empresas, tecnologías y antecedentes documentales

La propuesta inicial de estudiar el Nasdaq partía de que incorpora numerosas empresas tecnológicas. Sin embargo, pertenecer a ese sector no implica necesariamente estar expuesto a interferencias geomagnéticas. Incluso dentro de una misma industria, la susceptibilidad puede variar según la tecnología, ubicación de las operaciones, naturaleza de la infraestructura y capacidad de mitigación. Un índice amplio podría diluir la respuesta de las empresas que realmente nos interesa estudiar.

Por ello hemos acordado priorizar activos de empresas cuya exposición al fenómeno pueda justificarse a partir de sus actividades económicas. Los índices bursátiles siguen siendo útiles como referencias para caracterizar el comportamiento del mercado o controlar factores de riesgo sistemático. También resulta interesante considerar empresas de comparación con menor exposición tecnológica y características financieras similares, aunque la composición de los grupos dependerá de la disponibilidad de información.

La distribución geográfica de las afectaciones es heterogénea. Inicialmente contemplamos regiones de altas latitudes geomagnéticas, como Alaska y Canadá, y otras zonas de Estados Unidos y Rusia. La ubicación de las operaciones o de la infraestructura, y no únicamente el domicilio corporativo, es lo que debe orientar esta dimensión. En el caso satelital también importan las características de las órbitas. No hemos delimitado definitivamente las geografías ni los mercados bursátiles que utilizaremos.

La investigación documental realizada identificó inicialmente 14 empresas cotizadas candidatas y 14 registros de eventos y afectaciones. El [reporte de investigación empresarial](investigacion_empresas_candidatas/investigacion_inicial/reporte_investigacion_empresas.md) conserva los antecedentes, mecanismos y referencias detallados. Entre los sectores identificados se encuentran las redes eléctricas (PSEG, Hydro One y Fortis), donde las corrientes geomagnéticamente inducidas pueden afectar la infraestructura de transmisión; los operadores satelitales (Iridium, Globalstar, Viasat y Telesat), expuestos a anomalías electrónicas y, según su órbita, arrastre atmosférico; y la agricultura de precisión (Deere), que depende de sistemas GNSS para el posicionamiento y guiado.

También encontramos exposición en servicios de perforación direccional (Halliburton y SLB), cuyos instrumentos de orientación pueden verse afectados por perturbaciones magnéticas, y en aviación (United, Delta y Alaska Air), por sus dependencias de comunicaciones, navegación y condiciones de radiación. Los oleoductos y gasoductos (Enbridge) constituyen otra posibilidad, debido a la relación de las corrientes inducidas con sistemas de protección catódica.

La calidad de la evidencia no es homogénea. En algunos casos encontramos afectaciones de la propia empresa o de sus productos y clientes; en otros, únicamente evidencia sectorial, reconocimiento corporativo del riesgo o exposición inferida a partir de la tecnología. Una empresa con más documentación sobre interrupciones no necesariamente presenta mayor exposición que otra para la cual no encontramos registros públicos. Debemos distinguir la susceptibilidad tecnológica, la relevancia económica de dicha susceptibilidad y la calidad de las fuentes que la respaldan.

La [investigación complementaria](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md) examinó los 15 episodios de la línea física que quedaban pendientes. Los antecedentes de Central Maine Power ofrecen un contraste dentro de una misma infraestructura: se reportaron disparos de capacitores en mayo de 1998 y de filtros de un compensador estático en abril de 2000, mientras que en noviembre de 2004 y mayo de 2005 se midieron corrientes elevadas sin impacto conocido. El disparo de un generador registrado en marzo de 2001 tuvo una causa alternativa propuesta. Estos registros no prueban pérdidas financieras y tampoco bastan para atribuir a una sola variable física las diferencias operativas, pero muestran por qué medir una perturbación y observar una falla son resultados distintos. Su divulgación retrospectiva y reproducción por terceros requieren conservar las reservas de las fuentes ([S02](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#s02)).

También es necesario distinguir al operador observado de su matriz histórica, accionistas minoritarios, proveedores y empresas comparables. Gasum aporta mediciones repetidas en un gasoducto; sus participaciones históricas de Fortum y Gazprom no convierten a estos accionistas en operadores directamente afectados. Raytheon histórica y RTX son proveedores vinculados a WAAS; Rocket Lab fabricó las sondas de la misión ESCAPADE cuyo lanzamiento por Blue Origin fue aplazado en noviembre de 2025. En ninguno de esos vínculos se acreditó una pérdida propia del candidato cotizado. Enbridge como comparable de Gasum e Iridium como comparable de Starlink requieren además justificar diferencias geográficas, de infraestructura y órbita. La evidencia tecnológica respalda un mecanismo, pero no establece automáticamente una afectación empresarial o un grupo de control ([relaciones y limitaciones](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#5-empresas-entidades-y-alternativas)).

Algunos antecedentes, como Hydro-Québec en 1989, los satélites Anik en 1994 o Starlink en febrero de 2022, son útiles para justificar los mecanismos aunque la entidad no tuviera un activo bursátil directamente utilizable en el momento del evento o el episodio quede fuera de la cobertura física actual. Otros casos, como las tormentas de Halloween de 2003, las desviaciones de rutas polares en 2005 y 2012, las afectaciones eléctricas en Suecia en 2023 y la tormenta Gannon de mayo de 2024, permiten examinar distintos mecanismos dentro de la etapa exploratoria.

Las correspondencias documentadas entre empresas y episodios permiten justificar mecanismos de exposición, pero no delimitan todas las combinaciones susceptibles de análisis. Como propuesta para discutir al integrar ambas líneas, podríamos estudiar una empresa durante otros episodios, aunque no se haya documentado una afectación propia, si su exposición tecnológica, operativa o económica era justificable en esa fecha, el episodio presentaba mecanismos físicos pertinentes y existe información de la identidad bursátil correspondiente. Una afectación GNSS puede motivar estudiar otras empresas dependientes de esa tecnología durante episodios comparables, anteriores o posteriores, sin atribuirles el incidente original. Adquirir series continuas de las 20 identidades verificadas preliminarmente mantiene abiertas esas posibilidades; los bloques de adquisición no son una muestra definitiva.

Los registros documentales no constituyen necesariamente episodios independientes: una misma tormenta puede dar lugar a varias afectaciones. Tampoco son una muestra representativa de todos los eventos, pues la documentación pública puede favorecer casos severos o empresas visibles. Utilizaremos estos antecedentes para orientar la interpretación física y económica, no como criterio único para seleccionar los episodios de estimación.

## Caracterización de la actividad física y de los episodios

Antes de definir cómo incorporaremos los fenómenos de clima espacial en un modelo econométrico, necesitamos conocer las propiedades de los indicadores disponibles y comprender qué representan físicamente.

Aunque existen escalas discretizadas que clasifican las tormentas según su intensidad, nos interesa explorar directamente indicadores cuantitativos de actividad geomagnética. Esto nos permitiría estudiar con mayor flexibilidad la relación entre la intensidad del fenómeno y sus posibles consecuencias tecnológicas y financieras.

Una cuestión particularmente importante es determinar si existe algún umbral a partir del cual la actividad geomagnética comienza a producir afectaciones relevantes.

Si nuestro mecanismo de transmisión depende de interferencias tecnológicas, no necesariamente sería razonable esperar una relación lineal entre la intensidad geomagnética y los rendimientos bursátiles a lo largo de todo el rango de actividad observado.

Es posible que, por debajo de determinada intensidad, las perturbaciones no tengan consecuencias operativas relevantes. En ese caso, incluir indiscriminadamente observaciones de baja intensidad en una especificación lineal podría diluir el efecto que buscamos identificar.

Sin embargo, debemos distinguir entre un umbral físico, a partir del cual existe una perturbación relevante; uno operativo, a partir del cual se afecta el funcionamiento de una tecnología; y uno económico, a partir del cual las afectaciones pueden modificar las expectativas financieras.

Estos umbrales no necesariamente coinciden y podrían variar según las características de las empresas y tecnologías estudiadas.

Por ello, una de las primeras tareas consistirá en caracterizar empíricamente la actividad geomagnética, identificar episodios de distintas intensidades y contrastarlos, cuando sea posible, con evidencia de afectaciones tecnológicas.

La futura correspondencia entre empresas y episodios debería integrar los eventos con afectaciones documentadas, los preseleccionados por la línea física y otros que se identifiquen sistemáticamente en las series físicas continuas. Para cada combinación habrá que contrastar los mecanismos físicos presentes, la exposición empresarial vigente y la información financiera de la identidad pertinente. Esta ampliación se propone para discusión conjunta; todavía no establece reglas definitivas ni una matriz empresa–evento.

La selección definitiva de umbrales deberá apoyarse en esta información y establecerse sin utilizar los resultados bursátiles de los eventos como criterio de selección.

### Dimensión histórica

La actividad solar presenta un ciclo de aproximadamente 11 años, lo que implica que la frecuencia e intensidad de las tormentas geomagnéticas pueden variar considerablemente a lo largo del tiempo.

Inicialmente contemplamos utilizar información desde aproximadamente el año 2000 hasta la actualidad, buscando abarcar un periodo suficientemente amplio y sujeto a la disponibilidad conjunta de información física y financiera.

No obstante, ampliar el horizonte histórico también introduce algunas consideraciones. Las tecnologías utilizadas por las empresas, su exposición operativa y sus estrategias de mitigación pueden cambiar considerablemente durante este periodo.

Una tormenta de determinada intensidad podría tener consecuencias diferentes en distintos momentos históricos. Las afectaciones anteriores podrían impulsar aprendizaje operativo, medidas preventivas e inversiones que modifiquen la vulnerabilidad; también los participantes del mercado podrían aprender sobre la exposición empresarial. Estos mecanismos son posibilidades por investigar, no efectos demostrados ni necesariamente identificables con los datos disponibles.

Si contamos con información suficiente, sería interesante explorar si la susceptibilidad de las empresas ha cambiado con el tiempo, por ejemplo, como resultado de mejoras tecnológicas o estrategias de prevención. En caso contrario, estos cambios deberán reconocerse como una posible limitación del análisis.

Hasta el momento contamos con información horaria del producto OMNI 2 de NASA/GSFC. La descarga está organizada en 19 archivos correspondientes a tormentas o grupos seleccionados inicialmente y cinco archivos de una serie continua que abarca del 1 de enero de 1998 al 1 de agosto de 2026. Las variables disponibles incluyen B, temperatura, densidad y velocidad del viento solar, Dst y AE. La definición exacta de las variables, los criterios originales de selección y el tratamiento de valores de relleno se documentarán junto a los archivos.

La revisión preliminar reportada por el equipo identificó 250 560 observaciones horarias consecutivas, Dst entre −422 y 77 nT, ausencia de rellenos identificados en Dst y AE, rellenos en algunas variables del viento solar y coincidencia exacta de Dst en las 2 520 horas comunes a ambos conjuntos. Estos resultados deben quedar respaldados por el código y la documentación. La serie continua nos permitirá evaluar criterios de selección alternativos sin limitarnos a la descarga inicial de tormentas.

Es importante que el indicador físico se relacione con el mecanismo tecnológico de interés. Dst y AE representan aspectos diferentes de la perturbación geomagnética; no son mediciones intercambiables. Dst podría ser útil para caracterizar tormentas, pero las corrientes inducidas en redes eléctricas dependen también de variaciones magnéticas locales, el subsuelo y la infraestructura. De manera similar, el arrastre de un satélite depende de la órbita y de la densidad atmosférica, no únicamente de un índice global.

Entre el indicador físico y el resultado económico podrían observarse variables tecnológicas intermedias. Los reportes de WAAS documentan reducciones de disponibilidad de modalidades de aproximación, como LPV y LPV200, durante varios episodios de 2003 a 2026. Su cobertura y duración ofrecen una medida de degradación de un servicio concreto; no equivalen a un fallo general del GPS ni demuestran cancelaciones o costos de una aerolínea. Para vincularlas con resultados empresariales habría que conocer usuarios, rutas, alternativas de navegación y materialidad. Estas variables podrían ayudar a examinar eslabones del mecanismo, aunque su disponibilidad y comparabilidad temporal deben evaluarse; incorporarlas como controles también podría absorber parte del canal que se busca estudiar ([S15](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#s15), [S23](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#s23), [S36](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#s36)).

Por ello estamos considerando, además de los datos existentes, índices como Kp, ap, Hp60 y ap60 para la caracterización geomagnética, flujos de protones y rayos X para radiación solar y fulguraciones, y flujos de electrones energéticos para mecanismos satelitales. Las condiciones del viento solar, como Bz y presión dinámica, pueden ayudar a comprender el origen de las perturbaciones. Según el mecanismo, podrían ser útiles mediciones locales del campo magnético y su tasa de cambio (dB/dt), estimaciones del campo geoeléctrico, indicadores ionosféricos como TEC y ROTI, medidas de centelleo, F10.7 y densidad termosférica.

Estas variables no representan un compromiso de adquisición. Priorizaremos indicadores generales con cobertura histórica extensa y acceso sencillo, y consideraremos los especializados si son relevantes para los mecanismos candidatos. Además, algunos indicadores son transformaciones relacionadas, como Kp y ap, por lo que su inclusión simultánea no necesariamente aporta información independiente.

El caso Starlink de febrero de 2022, asociado a perturbaciones geomagnéticas relativamente modestas y ausente de la selección inicial de 19 archivos, ejemplifica por qué no debemos asumir que un umbral elevado de Dst es adecuado para todas las tecnologías. Examinaremos los indicadores alrededor de los eventos documentados para comprender qué variables caracterizan mejor cada mecanismo. Después podremos proponer reglas reproducibles de identificación y separación de episodios que consideren intensidad, duración, coexistencia de fenómenos y disponibilidad de datos.

## Dimensión temporal y formación de expectativas

Otro aspecto importante es comprender la escala temporal en la que ocurren los fenómenos físicos y su compatibilidad con los mecanismos de formación de precios en los mercados financieros.

Partimos de la idea preliminar de que las principales afectaciones operativas podrían concentrarse en periodos de aproximadamente dos o tres días. Por ello, inicialmente nos interesa explorar información de frecuencia horaria y considerar ventanas de estudio que comprendan tres días antes y tres días después del inicio de cada tormenta.

Estas ventanas deberán revisarse posteriormente a partir de la duración real de los episodios y de la disponibilidad de información.

La resolución temporal es importante porque una respuesta financiera podría manifestarse y revertirse dentro de una misma sesión bursátil, pasando inadvertida si únicamente utilizamos precios diarios.

Sin embargo, trabajar con datos horarios también podría reducir considerablemente la cobertura histórica disponible. Será necesario evaluar el compromiso entre resolución temporal y cantidad de episodios observables.

Además, los fenómenos geomagnéticos ocurren de manera continua, mientras que los mercados financieros tienen horarios de negociación, días inhábiles y periodos de cierre. Esto deberá considerarse al sincronizar ambas fuentes de información.

La fecha calendario de un precio diario no identifica su instante efectivo de cierre. Distinguiremos la fecha local y sesión del mercado, sus aperturas, cierres e interrupciones, el tiempo UTC del fenómeno y la fecha de divulgación de información. Dos mercados con la misma etiqueta de fecha pueden incorporar información distinta por sus horarios. Los calendarios implementados en bibliotecas permiten detectar discrepancias, pero sus excepciones históricas deben contrastarse antes de interpretar una ausencia como dato faltante. La regla definitiva de correspondencia entre eventos y sesiones permanece abierta.

### Anticipación y formación de expectativas

La ocurrencia física de una tormenta no necesariamente coincide con el momento en el que los participantes del mercado reciben información sobre ella.

Una alerta geomagnética podría publicarse antes de que se materialicen las perturbaciones, permitiendo que las empresas adopten medidas preventivas y que los inversionistas incorporen los riesgos potenciales a sus expectativas.

También podría suceder que las consecuencias económicas se conozcan varios días después del evento.

Por ello, nos interesa evaluar si la posible respuesta financiera comienza a manifestarse antes, durante o después de la tormenta, así como distinguir entre efectos transitorios y persistentes.

Si existe información histórica suficiente sobre alertas y pronósticos, podríamos explorar un indicador de **sorpresa geomagnética**, entendido como la diferencia entre la intensidad esperada del fenómeno y la finalmente observada.

Desde una perspectiva financiera, una tormenta severa previamente anticipada podría generar una respuesta menor que otra de menor intensidad, pero cuyas consecuencias resulten inesperadas.

La revisión de expectativas podría producirse aun cuando una alerta no termine en una afectación operativa. Operadores, fabricantes, accionistas y proveedores de tecnologías de mitigación podrían experimentar consecuencias diferentes, incluso de signos opuestos. La mitigación podría reducir pérdidas esperadas, mientras otros participantes podrían percibir nuevas oportunidades o costos. No presuponemos que esas respuestas existan ni que puedan distinguirse econométricamente. Habrá que reconstruir alertas, pronósticos e información pública disponible en cada momento, sin utilizar revelaciones retrospectivas como si el mercado las hubiera conocido entonces.

La incorporación de esta dimensión dependerá de la disponibilidad de información y de su relevancia dentro del alcance definitivo del proyecto.

La ampliación al clima espacial añade una dificultad: las fulguraciones, las partículas energéticas y las perturbaciones geomagnéticas pueden manifestarse en momentos distintos de un mismo episodio solar. Un movimiento financiero previo al mínimo de Dst podría responder a otro fenómeno que ya ocurrió, en lugar de ser una anticipación de la tormenta geomagnética. Conviene distinguir el inicio y máximo de cada fenómeno, las alertas, las afectaciones operativas, la divulgación pública y los estudios retrospectivos. Cuando no se conozcan las horas exactas, conservaremos la precisión temporal de las fuentes sin imponer una hora arbitraria.

Los registros de CMP publicados retrospectivamente y los informes periódicos de WAAS ilustran esta separación: la fecha del documento localizado no establece la primera información pública disponible sobre el incidente. Una atribución técnica posterior puede justificar el mecanismo sin haber formado parte de las expectativas contemporáneas. Tampoco un aviso preventivo acredita una interrupción realizada. Según la pregunta, será necesario distinguir exposición a una perturbación de exposición a información nueva sobre sus consecuencias, evitando utilizar conocimiento posterior como señal contemporánea.

## Variables financieras de interés

Aunque el mecanismo inicial se plantea en términos de un impacto sobre los precios de los activos, consideramos más conveniente trabajar principalmente con rendimientos.

Esto permitirá reducir los problemas econométricos asociados al uso de niveles de precios, particularmente aquellos derivados de tendencias estocásticas y posibles raíces unitarias.

No obstante, la respuesta financiera al fenómeno podría manifestarse de distintas maneras.

Una tormenta geomagnética podría incrementar la incertidumbre sobre las operaciones de una empresa sin producir necesariamente una reducción sistemática en su rendimiento medio.

Por ello, además de los rendimientos, nos interesa explorar la disponibilidad de otras variables. La volatilidad realizada podría servir para estudiar cambios en la magnitud de las fluctuaciones bursátiles, el volumen negociado para examinar la actividad de los participantes del mercado, y la volatilidad implícita para investigar cambios en las expectativas de incertidumbre a partir del mercado de opciones. También podrían considerarse otros activos financieros si aportan una dimensión relevante al problema.

Los rendimientos constituirán el punto de partida. La incorporación de las demás variables no representa un compromiso metodológico, sino un conjunto de posibilidades que deberán evaluarse durante el análisis exploratorio.

Su interpretación dependerá de la identidad del instrumento y de la convención de precios. Un ticker actual puede incorporar historia de otra empresa o de un vehículo anterior, y las fusiones, quiebras o escisiones pueden cambiar la exposición económica aun dentro de una serie continua. La auditoría distingue tramos bursátiles preliminares; sus límites no prueban por sí solos continuidad económica. Habrá que justificar qué negocios y derechos financieros representa cada periodo antes de relacionarlo con la exposición tecnológica.

Los rendimientos simples expresan cambios relativos del precio; los logarítmicos, diferencias de sus logaritmos, requieren precios estrictamente positivos y se acumulan sumando. En ambos casos deben compararse unidades compatibles. Close puede incorporar splits aunque no se active el autoajuste de la biblioteca; Adj Close pretende incorporar además distribuciones bajo la convención del proveedor, que debe verificarse. Las distribuciones en especie y escisiones exigen atención particular: un cambio de precio de la acción remanente no equivale necesariamente al rendimiento total del accionista. Tampoco una variación entre dos observaciones disponibles representa siempre una sola sesión si falta información intermedia. Los [criterios de tratamiento financiero](criterios_tratamiento_datos_financieros.md) desarrollan estos fundamentos sin adoptar aún la convención definitiva.

## Identificación del efecto financiero

Una de las principales dificultades del proyecto es que los rendimientos bursátiles están determinados simultáneamente por numerosos fenómenos.

Los anuncios macroeconómicos, las decisiones de política monetaria, las noticias políticas, los resultados corporativos y los cambios en las expectativas generales del mercado pueden producir movimientos importantes en los precios de los activos, independientemente de la actividad geomagnética.

Por lo tanto, observar una caída en el precio de una acción durante una tormenta no constituye, por sí mismo, evidencia de que haya sido ocasionada por ella.

Además, difícilmente podremos identificar y controlar exhaustivamente todos los acontecimientos financieros que ocurran durante el periodo de estudio.

### Shocks concurrentes y variabilidad financiera

Una consideración favorable es que resulta plausible asumir que muchos de estos acontecimientos financieros no están sistemáticamente asociados con la actividad geomagnética.

Bajo este supuesto, su omisión no necesariamente produciría un sesgo en la estimación del efecto de las tormentas, aunque sí podría incrementar la variabilidad de los rendimientos y dificultar su identificación estadística.

Por ejemplo, una decisión de política monetaria podría coincidir accidentalmente con una tormenta geomagnética y producir movimientos bursátiles mucho mayores que los atribuibles al fenómeno físico.

Si contamos con numerosos episodios independientes, podríamos esperar que las consecuencias de estas coincidencias accidentales tiendan a compensarse parcialmente. Sin embargo, si disponemos de pocas tormentas, algunos acontecimientos financieros particulares podrían dominar los resultados.

El caso ESCAPADE muestra esta dificultad de manera concreta: el aplazamiento del lanzamiento del 12 al 13 de noviembre de 2025 coincidió con un 10-Q de Rocket Lab presentado el 10 de noviembre y fue seguido por noticias del lanzamiento exitoso. Una respuesta bursátil en esas fechas podría reflejar resultados corporativos, la misión o el clima espacial, además de otros acontecimientos. La existencia de dos precios puntuales en la documentación no permite separar esos canales ni demostrar un retorno atribuible a la tormenta ([S29](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#s29), [S68](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#s68), [S77](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#s77)).

Esto hace necesario evaluar no solamente la especificación de los modelos, sino también la cantidad de información disponible y la capacidad estadística para distinguir el efecto de interés de la variabilidad habitual del mercado.

### Sensibilidades financieras heterogéneas

Las empresas también presentan distintas sensibilidades a los movimientos generales del mercado.

Por ejemplo, ante un anuncio de política monetaria, dos empresas podrían experimentar movimientos bursátiles de magnitudes diferentes debido a sus características financieras, incluso cuando ninguna de ellas esté siendo afectada por una tormenta geomagnética.

Por ello, una comparación directa entre empresas expuestas y poco expuestas podría resultar insuficiente.

Será necesario evaluar si conviene ajustar sus rendimientos por sus respectivas betas de mercado u otros factores financieros relevantes.

La finalidad de estos ajustes sería caracterizar el comportamiento habitual de cada empresa frente a movimientos generales del mercado y reducir la posibilidad de confundir diferencias de exposición financiera con diferencias de exposición geomagnética.

La heterogeneidad también puede provenir del propio canal económico. Un operador podría afrontar costos preventivos, un accionista minoritario recibir una exposición diluida y un proveedor de tecnologías resistentes experimentar expectativas de demanda adicional o mayores obligaciones de servicio. La mitigación puede reducir pérdidas sin eliminar costos, y una interrupción breve puede carecer de materialidad para una matriz diversificada. Por tanto, no cabe imponer un signo negativo común ni inferir magnitudes comparables a partir de la intensidad física o del sector. Los vínculos de RTN/RTX con WAAS motivan estas posibilidades, sin documentar cuál de ellas se materializó en sus precios.

Las diferencias en exposición tecnológica y financiera hacen especialmente interesante considerar una comparación entre empresas expuestas y comparables de menor exposición, tanto durante los episodios de clima espacial como en periodos de referencia sin el fenómeno. La existencia de rendimientos anormales durante las tormentas no sería por sí misma suficiente; habría que establecer si su comportamiento es sistemáticamente distinto del habitual. Más adelante desarrollamos las herramientas econométricas que podrían permitirnos llevar a cabo esta comparación.

Si consiguiéramos información sobre interrupciones, también podríamos estudiar directamente su relación con los rendimientos. En este caso surgiría un problema adicional de endogeneidad: por ejemplo, una empresa con problemas financieros podría invertir menos en mantenimiento, sufrir más interrupciones y presentar peores rendimientos. La actividad geomagnética podría considerarse como un instrumento, aunque su validez dependería de supuestos que discutimos más adelante.

## Frecuencia de los eventos y potencia estadística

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

### Evaluación empírica de la potencia

Una posibilidad para evaluar la viabilidad estadística del proyecto consiste en realizar simulaciones utilizando las propias series financieras.

La idea sería construir una serie histórica de rendimientos anormales que preserve, en la medida de lo posible, las propiedades estadísticas y dependencias de los datos. Seleccionaríamos pseudo-eventos que reproduzcan la estructura temporal de las tormentas reales e introduciríamos artificialmente efectos conocidos, por ejemplo de −0.1%, −0.5%, −1% o −2% por episodio. Al aplicar repetidamente las metodologías consideradas podríamos evaluar su capacidad para recuperar los efectos introducidos, así como la frecuencia con que encontramos efectos cuando estos no existen.

Esto nos permitiría comparar el desempeño de distintas metodologías bajo condiciones similares a las de nuestra muestra y evaluar qué magnitudes de efecto podríamos razonablemente detectar.

La simulación no tendría como finalidad sustituir el análisis empírico, sino ayudarnos a comprender sus capacidades y limitaciones.

**Referencia metodológica:**

Brown, S. J. y Warner, J. B. (1985). *Using Daily Stock Returns: The Case of Event Studies*. Journal of Financial Economics.

https://doi.org/10.1016/0304-405X(85)90042-X

## Posibles metodologías econométricas

A partir de nuestras discusiones estamos considerando las siguientes propuestas metodológicas, cada una motivada por una característica del problema o una dificultad de identificación. Las evaluaremos después de contrastar los datos físicos y financieros, conocer la cantidad efectiva de episodios y delimitar la pregunta de investigación. Las ecuaciones que se presentan son ejemplos de cómo podríamos formular los modelos, no especificaciones que ya hayamos seleccionado.

### Modelos de mercado y rendimientos anormales

Las empresas presentan distintas sensibilidades a los movimientos generales del mercado. Por ejemplo, ante un anuncio de política monetaria, dos empresas podrían experimentar caídas de distinta magnitud simplemente por sus diferentes exposiciones al riesgo sistemático, independientemente de la actividad geomagnética.

Comparar directamente sus rendimientos podría llevarnos a confundir diferencias en sus características financieras con diferencias en su susceptibilidad al fenómeno físico.

Los modelos de mercado y, eventualmente, los modelos multifactoriales permitirían caracterizar el comportamiento habitual de los rendimientos de cada empresa en función de sus sensibilidades a determinados factores financieros.

La referencia tendrá que ser compatible con la moneda, horarios, cobertura y magnitud económica del rendimiento empresarial. Un índice de precios, un índice de rendimiento total y un ETF ajustado por distribuciones no son intercambiables. Las dos referencias finlandesas adquiridas difieren en composición y cobertura, por lo que no se empalman para completar artificialmente la historia de Fortum. La disponibilidad de un índice tampoco basta para asignarle el papel de factor financiero ni decidir que su inclusión no absorbe parte del mecanismo de interés.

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

Un rendimiento anormal no implica necesariamente la existencia de un efecto geomagnético. También puede originarse por noticias particulares, factores omitidos o fluctuaciones habituales del mercado.

Además, será necesario evaluar la estabilidad temporal de las sensibilidades estimadas y evitar utilizar factores financieros que puedan absorber parte del efecto que pretendemos estudiar.

### Estudios de eventos

Las tormentas geomagnéticas son fenómenos localizados temporalmente, cuya posible influencia financiera podría concentrarse en periodos relativamente cortos alrededor de su ocurrencia.

Una estimación que utilice indiscriminadamente toda la historia disponible podría diluir respuestas que únicamente se manifiestan durante episodios específicos de elevada actividad geomagnética.

Los estudios de eventos permitirían organizar el análisis financiero alrededor de cada tormenta, definiendo ventanas temporales anteriores, contemporáneas y posteriores al evento.

Si trabajamos con rendimientos anormales, podríamos calcular su efecto acumulado dentro de cada ventana:

$$
CAR_{i,e}(a,b)=\sum_{k=a}^{b}AR_{i,t_e+k}
$$

donde $t_e$ representa el momento de referencia del episodio geomagnético $e$.

Esto permitiría estudiar si existen respuestas financieras alrededor de las tormentas, cuándo comienzan a manifestarse, cuál es su magnitud acumulada, si se anticipan y si los movimientos son persistentes o se revierten.

La metodología requiere definir adecuadamente qué constituye un episodio, cuál será su momento de referencia y qué extensión tendrán las ventanas de estudio.

Además, identificar rendimientos anormales durante una tormenta no permite atribuirlos automáticamente a ella, especialmente cuando existen otros acontecimientos financieros concurrentes.

### Eventos placebo y pseudo-eventos

Los rendimientos anormales también existen durante periodos sin actividad geomagnética relevante. Difícilmente podremos identificar y controlar todos los acontecimientos macroeconómicos, políticos y empresariales que los generan.

Por lo tanto, necesitamos alguna referencia que nos permita evaluar si el comportamiento financiero observado durante las tormentas es realmente distinguible de la variabilidad habitual del mercado.

Podríamos seleccionar ventanas temporales en las que no hayan ocurrido tormentas geomagnéticas y aplicar sobre ellas el mismo procedimiento utilizado para analizar los eventos reales.

Mediante la selección repetida de estos pseudo-eventos sería posible construir una distribución empírica de referencia para los estadísticos de interés, como el rendimiento anormal acumulado promedio.

Esta distribución incorporaría indirectamente la variabilidad generada por los distintos acontecimientos que normalmente afectan los mercados, incluso cuando no podamos identificarlos individualmente.

De esta manera, podríamos evaluar qué tan frecuente sería obtener resultados similares a los observados durante las tormentas en ausencia del fenómeno geomagnético.

Las ventanas placebo deberán ser razonablemente comparables con las ventanas reales en términos de duración, periodo histórico y condiciones financieras previas.

También será importante preservar las estructuras de dependencia temporal y transversal relevantes. Si ampliamos el fenómeno de interés, tendremos que revisar qué significa una ventana sin eventos: un periodo sin tormentas geomagnéticas no necesariamente está libre de otras perturbaciones relevantes de clima espacial.

Este procedimiento no elimina automáticamente posibles problemas de identificación causal, pero puede proporcionar una referencia estadística más representativa que aquella obtenida mediante supuestos distribucionales demasiado restrictivos.

### Comparación entre grupos de empresas

Si el mecanismo de transmisión propuesto opera mediante interferencias tecnológicas, sería razonable esperar que sus consecuencias financieras dependan del grado de exposición operativa de cada empresa.

Además, estudiar únicamente empresas susceptibles dificultaría distinguir entre movimientos asociados al fenómeno geomagnético y movimientos originados por otros acontecimientos que afectan simultáneamente a los mercados.

Una posibilidad consiste en construir un grupo de empresas expuestas y otro de empresas con características financieras comparables, pero con menor exposición tecnológica al fenómeno.

Podríamos caracterizar primero la relación habitual entre ambos grupos durante periodos de baja actividad geomagnética y posteriormente evaluar si dicha relación se modifica durante las tormentas.

Por ejemplo, podríamos construir un diferencial entre sus rendimientos anormales promedio:

$$
S_t=\overline{AR}_t^{E}-\overline{AR}_t^{C}
$$

donde $E$ representa al grupo de empresas expuestas y $C$ al grupo de comparación.

El comportamiento de este diferencial durante periodos con y sin tormentas permitiría estudiar si las empresas susceptibles presentan una respuesta financiera sistemáticamente distinta.

Esta estrategia introduciría una dimensión temporal, al comparar periodos de alta y baja actividad geomagnética, y otra transversal, al comparar empresas con distintos grados de exposición.

La utilidad del enfoque dependerá de la calidad del grupo de comparación y de nuestra capacidad para justificar las diferencias de exposición tecnológica.

También será necesario considerar que ambos grupos podrían presentar distintas sensibilidades financieras, tendencias históricas o exposiciones sectoriales.

El efecto estimado tendría una interpretación relativa entre grupos, por lo que no necesariamente representaría el efecto financiero total de las tormentas.

### Modelos de panel y efectos fijos

La cobertura financiera disponible cambia a lo largo del tiempo. Exigir un panel balanceado durante todo el periodo excluiría instrumentos recientes o restringiría fuertemente las fechas; un panel no balanceado conservaría más historia, pero introduciría cambios de composición. Las ventanas disponibles por empresa y episodio ofrecen otra alternativa por evaluar. Debemos distinguir falta de exposición, inexistencia histórica del instrumento y ausencia de información financiera: ninguna equivale a un rendimiento cero ni demuestra selección aleatoria del universo.

Al estudiar simultáneamente distintas empresas a través del tiempo, podríamos encontrar características individuales no observadas que influyen sistemáticamente en sus rendimientos, así como acontecimientos temporales que afectan de manera simultánea a varias empresas.

Controlar explícitamente cada una de estas características y acontecimientos podría resultar difícil o inviable.

Los modelos de panel con efectos fijos permitirían controlar diferencias persistentes entre empresas y shocks temporales comunes de carácter aditivo.

Una posible especificación sería:

$$
r_{i,t}=\alpha_i+\lambda_t+\theta(E_iD_t)+\varepsilon_{i,t}
$$

donde $\alpha_i$ y $\lambda_t$ representan los efectos fijos de empresa y periodo, respectivamente; $E_i$ es el grado de exposición tecnológica de la empresa y $D_t$ indica la ocurrencia de un episodio geomagnético relevante.

En este planteamiento, la identificación del parámetro $\theta$ provendría de las diferencias de exposición entre empresas y de la variación temporal de la actividad geomagnética.

La metodología permitiría investigar si, durante las tormentas, las empresas más expuestas presentan una respuesta diferencial después de controlar determinadas fuentes de heterogeneidad individual y temporal.

Los efectos fijos temporales absorben el componente común aditivo de los shocks, pero no necesariamente sus efectos heterogéneos sobre cada empresa. Por ello, podría seguir siendo necesario considerar las distintas sensibilidades financieras.

Además, al introducir efectos fijos temporales no sería posible identificar separadamente el efecto directo de una variable geomagnética común a todas las empresas. La identificación se apoyaría en su interacción con las diferencias de exposición.

También deberá evaluarse si la cantidad de empresas y episodios disponibles justifica utilizar un modelo de panel o si una comparación más sencilla entre grupos proporciona resultados equivalentes para nuestros objetivos.

### Modelos de rezagos distribuidos

La respuesta de los mercados financieros no necesariamente coincide temporalmente con la ocurrencia física de una tormenta.

Los inversionistas podrían reaccionar anticipadamente a la publicación de alertas, ajustar sus expectativas durante el evento o incorporar información sobre sus consecuencias económicas una vez que estas se conozcan.

Por tanto, una especificación exclusivamente contemporánea podría resultar insuficiente para caracterizar el mecanismo de transmisión.

Los modelos de rezagos distribuidos permitirían evaluar cómo se distribuye temporalmente la posible respuesta financiera.

Una especificación simplificada podría ser:

$$
r_{i,t}=\alpha_i+\sum_{k=0}^{K}\theta_kD_{t-k}+\beta_i'X_t+\varepsilon_{i,t}
$$

Los coeficientes $\theta_k$ representarían la respuesta financiera asociada a la ocurrencia de una tormenta en distintos momentos anteriores.

También podrían incorporarse adelantos de la variable geomagnética para investigar la existencia de movimientos financieros previos al evento, potencialmente relacionados con la publicación anticipada de información.

Esta metodología permitiría estudiar efectos contemporáneos o rezagados, la velocidad de incorporación de información, la duración y magnitud acumulada de la respuesta, y su posible reversión.

La incorporación de numerosos rezagos incrementaría la cantidad de parámetros que deben estimarse y podría reducir considerablemente la precisión de los resultados.

Además, debido a la duración de las tormentas, las observaciones consecutivas de actividad geomagnética podrían presentar una elevada correlación, dificultando la identificación de efectos correspondientes a momentos específicos.

Su utilización dependerá de la resolución temporal disponible y de la cantidad efectiva de episodios.

### Regresiones aparentemente no relacionadas (SUR)

Si decidimos estudiar empresas individuales, podría resultar conveniente establecer una especificación econométrica particular para cada una, considerando sus propias características financieras, tecnológicas y operativas.

Sin embargo, aunque estas ecuaciones se formulen individualmente, es probable que sus términos de error estén correlacionados debido a acontecimientos financieros comunes que no hayan sido incorporados explícitamente en los modelos.

Los modelos SUR (*Seemingly Unrelated Regressions*) permitirían estimar conjuntamente un sistema de ecuaciones de la forma:

$$
r_{i,t}=\alpha_i+\theta_iD_t+\beta_i'X_{i,t}+\varepsilon_{i,t}
$$

considerando la estructura de covarianza contemporánea entre sus términos de error:

$$
\operatorname{Cov}(\boldsymbol{\varepsilon}_t)=\Sigma
$$

La estimación conjunta podría generar ganancias de eficiencia al aprovechar información sobre la dependencia entre empresas que no sería utilizada al estimar cada ecuación de manera independiente.

Además, permitiría conservar especificaciones particulares por empresa y realizar contrastes conjuntos sobre sus respuestas al fenómeno geomagnético.

Las ganancias de eficiencia dependerán de la estructura de covarianza de los errores y de las diferencias entre los regresores de cada ecuación.

En particular, si todas las ecuaciones utilizan exactamente los mismos regresores y observaciones, los estimadores SUR de los coeficientes coinciden con los obtenidos mediante mínimos cuadrados ordinarios por separado.

Asimismo, SUR no resuelve por sí mismo problemas de endogeneidad, mala especificación o escasez de episodios geomagnéticos.

Por ello, su utilización tendría mayor justificación si contamos con información operativa o financiera específica para cada empresa que amerite construir ecuaciones diferenciadas.

### Variables instrumentales

Si conseguimos información sobre interrupciones de servicios, podría resultar interesante estudiar directamente el mecanismo que conecta las afectaciones tecnológicas con los rendimientos bursátiles.

Sin embargo, las interrupciones podrían ser endógenas respecto a los resultados financieros de las empresas.

Por ejemplo, una empresa con problemas financieros podría reducir sus gastos de mantenimiento, experimentar más interrupciones y presentar simultáneamente peores rendimientos. En este caso, una regresión directa podría atribuir a las interrupciones efectos que en realidad se originan en otros problemas empresariales.

La actividad geomagnética podría considerarse como un posible instrumento de las interrupciones tecnológicas, aprovechando que su ocurrencia no está determinada por las decisiones empresariales.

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

Para justificar la utilización de la actividad geomagnética como instrumento sería necesario establecer su relevancia para explicar las interrupciones, su exogeneidad respecto a otros determinantes no observados de los rendimientos y la restricción de exclusión, de acuerdo con la cual su efecto financiero opera exclusivamente a través de las interrupciones consideradas.

La restricción de exclusión podría resultar particularmente difícil de justificar, dado que los inversionistas podrían reaccionar a alertas o cambios en las expectativas sobre riesgos operativos sin que necesariamente se materialicen interrupciones.

Además, la baja frecuencia de las tormentas y la posible escasez de información sobre afectaciones tecnológicas podrían generar problemas de instrumentos débiles.

Por ello, esta metodología se mantiene como una alternativa condicionada a la disponibilidad de datos y a la posibilidad de justificar adecuadamente sus supuestos.

### Simulación y evaluación del desempeño en muestras finitas

La baja frecuencia de las tormentas geomagnéticas podría limitar considerablemente la capacidad de las metodologías anteriores para detectar efectos económicamente relevantes.

Incluso si un modelo está correctamente especificado desde una perspectiva teórica, sus estimadores y procedimientos de inferencia podrían presentar un desempeño insuficiente dadas las características de nuestra muestra.

Mediante simulaciones sobre las propias series financieras, podríamos evaluar el comportamiento de distintas metodologías al introducir efectos conocidos en ventanas correspondientes a pseudo-eventos.

Esto permitiría comparar la capacidad de recuperar la magnitud de los efectos introducidos, la variabilidad de las estimaciones, la frecuencia de falsos positivos, la potencia ante efectos de distintas magnitudes y la sensibilidad al número de episodios disponibles.

La simulación podría funcionar como una herramienta de diagnóstico para decidir qué especificaciones son razonablemente viables antes de realizar las pruebas definitivas.

También permitiría establecer un marco más adecuado para interpretar resultados estadísticamente no significativos.

Las simulaciones deberán procurar conservar las propiedades relevantes de los datos financieros, particularmente su variabilidad y sus estructuras de dependencia.

Los resultados estarán condicionados por la forma en que se construyan los pseudo-eventos y se introduzcan artificialmente los efectos. Por tanto, no sustituirán la justificación económica ni los supuestos de identificación de cada metodología.

### Criterios para la selección metodológica

Las metodologías anteriores no necesariamente son excluyentes. Algunas podrían utilizarse de manera complementaria, mientras que otras podrían representar alternativas para abordar un mismo problema.

Por ejemplo, un estudio de eventos podría combinarse con un modelo de mercado para construir rendimientos anormales, una comparación entre grupos de empresas y un procedimiento de eventos placebo, sin necesidad de recurrir a especificaciones econométricas considerablemente más complejas.

La selección definitiva dependerá de la pregunta de investigación, la congruencia con el mecanismo económico, la calidad y resolución de los datos, el número efectivo de episodios independientes, los supuestos de identificación y la precisión y potencia de las pruebas. También deberemos valorar la complejidad de cada método frente a la información adicional que pueda proporcionar.

La intención no es incorporar todas las herramientas econométricas estudiadas durante el curso, sino seleccionar aquellas que permitan responder de manera rigurosa y parsimoniosa la pregunta de investigación.

Una metodología sencilla, correctamente especificada y con limitaciones bien identificadas puede resultar más informativa que un modelo complejo cuyos parámetros no puedan estimarse con suficiente precisión.

Por ello, la elección metodológica se realizará una vez concluido el análisis exploratorio, evitando establecer anticipadamente compromisos que no estén respaldados por las características reales de la información.

## Limitaciones y precauciones metodológicas

La selección exclusiva de empresas actualmente cotizadas podría introducir un sesgo de supervivencia al excluir empresas que estuvieron expuestas durante periodos anteriores. También debemos considerar los cambios de infraestructura, estrategias de mitigación, fusiones, reorganizaciones y discontinuidades bursátiles. Que una empresa cotice hoy no implica que su activo actual sea una continuación directa de las acciones que existían al ocurrir un evento antiguo.

Los episodios de CMP corresponden a identidades sucesivas de Central Maine Power, CMP Group y Energy East; Nova Scotia Power y NS Power Holdings también requieren distinguirse históricamente. RTN anterior a la fusión no se reemplaza automáticamente por RTX, ni United histórica por la serie de la entidad actual. Telesat ofrece un antecedente tecnológico en 1994, pero TSAT sólo comenzó a cotizar en 2021; de forma análoga, la acción posterior de CGN no permite estudiar Ling'ao en 2004. Reconstruir el emisor y el instrumento pertinentes evita atribuir precios de una sucesora a un activo que no existía. Utilizar un accionista o comparable como proxy cambia la exposición económica estudiada y exige justificar su alcance; no restaura la serie inexistente del operador ([identidades históricas](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md#5-empresas-entidades-y-alternativas)).

Condicionar todas las combinaciones empresa–evento a afectaciones conocidas también podría sesgar la selección hacia episodios con fallas visibles o mayor documentación. La ausencia de un incidente localizado no prueba ausencia de exposición o efecto, y tampoco demuestra un efecto financiero. Examinar combinaciones justificadas por mecanismos, independientemente de sus movimientos bursátiles, permitiría evaluar esa limitación sin transferir incidentes entre empresas ni asumir que la exposición fue constante.

La selección de empresas, umbrales y ventanas a partir de los resultados financieros podría favorecer artificialmente asociaciones significativas. Por ello los criterios deben justificarse antes del contraste definitivo, mediante evidencia física, económica y de disponibilidad de datos. A su vez, los rendimientos de distintas empresas pueden estar correlacionados y las observaciones de una misma tormenta no son necesariamente independientes. La inferencia deberá reconocer estas estructuras de dependencia, en lugar de asumir que todas las observaciones aportan información independiente.

La detección de valores extremos también debe separarse de su exclusión. Una variación grande puede ser un movimiento económico, un ajuste corporativo o un error; su magnitud no permite decidirlo. Descartarla automáticamente podría eliminar precisamente los shocks que buscamos estudiar y alterar las colas y la volatilidad. Los umbrales diagnósticos activarán comprobaciones; cualquier corrección o exclusión requerirá evidencia independiente de la respuesta observada alrededor de tormentas. Los originales permanecerán separados de las transformaciones y se conservarán sus motivos para reconstruir los datos analizados.

La información sobre alertas, afectaciones y divulgación tampoco será necesariamente completa. Una atribución física realizada retrospectivamente puede ser útil para justificar el mecanismo, pero no representa información disponible para los inversionistas en el momento del episodio. Estas diferencias, junto con los horarios de negociación, la coexistencia de otros shocks y la baja frecuencia de eventos, condicionarán la interpretación del efecto y la precisión de las estimaciones.

La investigación inicial cuenta con 76 referencias: 11 fuentes primarias y una secundaria reconsultadas, seis verificadas parcialmente, 57 recuperadas sin reconsulta independiente y una con problemas de acceso. Estos enlaces son portables, pero no todas las afirmaciones han sido verificadas exhaustivamente. Priorizaremos las fuentes que respalden el eje finalmente seleccionado y conservaremos las limitaciones del [registro de verificación](investigacion_empresas_candidatas/investigacion_inicial/reference-verification.md). La complementaria mantiene su propia bibliografía y método de consulta, con extractos y fuentes secundarias identificados; sus mediciones y atribuciones no equivalen a pérdidas empresariales o respuestas financieras comprobadas.

## Integración de la información y delimitación de la investigación

La recopilación de datos físicos y la investigación empresarial han avanzado inicialmente en paralelo. La revisión complementaria de los 15 episodios pendientes cierra provisionalmente la búsqueda documental empresarial. Aún debemos localizar los antecedentes de ambas investigaciones en las series físicas y obtener información adicional relevante cuando haga falta. Para cruzar ambos registros se conservarán fechas, fuentes, fenómenos y datos relacionados, distinguiendo cuando sea posible entre el momento físico, la afectación y su divulgación. La existencia de evidencia técnica para un episodio no garantiza identificar un emisor con una afectación económica propia.

La adquisición de las series bursátiles requiere investigar las fuentes y comprobar preliminarmente sus instrumentos y cobertura. Se priorizan precios diarios, precios ajustados, volumen y acciones corporativas en series continuas con suficiente historia previa cuando sea posible; intradía, opciones y volatilidad implícita se evaluarán después según su pertinencia. La auditoría posterior ya contrasta cobertura efectiva, calendarios y anomalías; quedan por completar la corroboración de continuidad, ajustes y la implementación del procesamiento. La disponibilidad nominal de un proveedor o una muestra puntual no demuestra qué observaciones existen para cada empresa ni sus limitaciones. También interesa caracterizar su comportamiento habitual y evaluar posibles referencias financieras o empresas comparables. Las condiciones de automatización, almacenamiento, uso académico interno, intercambio entre los dos integrantes y uso de productos derivados forman parte de la viabilidad de cada fuente; la redistribución pública no es un requisito de adquisición. El proyecto tiene fines exclusivamente universitarios y no comerciales. Al 17 de diciembre local (18 de diciembre UTC) se adquirieron series de 20 empresas y ocho referencias generales, tras confirmar el usuario que obtuvo el permiso previo; el documento está por anexar. Finlandia requiere distinguir OMX Helsinki All-Share PI, con último cierre en 2015, de OMX Helsinki 25, disponible desde 2013; no se empalman ni asignan benchmarks definitivos. El registro de disponibilidad anterior se conserva como diagnóstico, separado de las adquisiciones concretas.

Al integrar ambas líneas, examinaremos primero si los indicadores disponibles representan razonablemente el mecanismo tecnológico que podría afectar a cada empresa. Después estudiaremos la correspondencia de dichos indicadores con los eventos documentados y, finalmente, cruzaremos los episodios con los periodos efectivos de cotización y de exposición tecnológica. Esto implica considerar los horarios y calendarios de los mercados, la resolución temporal y la disponibilidad de suficientes observaciones anteriores y posteriores. No será suficiente conocer el número total de tormentas o la extensión histórica de los precios por separado.

Como antecedente del procesamiento ya se reprodujo una [auditoría de los originales financieros](../datos/bursatiles/auditoria_calidad.md) y se prepararon los [fundamentos de tratamiento](criterios_tratamiento_datos_financieros.md). La integridad de archivos quedó comprobada, pero no equivale a calidad financiera completa; quedan corroboraciones de continuidad, calendarios y ajustes. Los criterios estructurales de consistencia se distinguen de propuestas operativas y decisiones conjuntas pendientes. Aún no se implementaron funciones definitivas de validación ni se construyeron series procesadas, rendimientos definitivos o exploración financiera.

Con estos resultados podremos comparar la viabilidad de estudiar redes eléctricas, operadores satelitales, agricultura de precisión, perforación, aviación u otros mecanismos identificados. También podremos valorar si resulta más interesante centrarnos en la exposición diferencial entre empresas o en una dimensión como las alertas y la percepción de riesgo. No pretendemos implementar todos estos ejes. Buscaremos uno principal y, únicamente si resulta razonable, algún análisis complementario.

La evaluación deberá considerar el fundamento físico, la relevancia tecnológica y económica, la calidad de la evidencia, la cobertura conjunta, el número efectivo de episodios, la variabilidad financiera y las posibilidades de identificación y potencia. No necesitamos sintetizar esas dimensiones en una puntuación arbitraria, sino entender por qué una combinación de fenómenos, empresas y datos ofrece mejores condiciones para responder nuestra pregunta.

## Posibles preguntas de investigación

A partir de las discusiones realizadas hasta el momento hemos identificado tres orientaciones complementarias. Desde la dimensión económica nos interesa preguntar si existe un efecto diferencial del clima espacial sobre los rendimientos bursátiles de empresas expuestas al riesgo tecnológico correspondiente. Desde una perspectiva metodológica, nos interesa conocer en qué medida es posible identificar efectos económicos de fenómenos físicos exógenos de baja frecuencia en mercados caracterizados por elevada variabilidad y numerosos shocks concurrentes. También podríamos estudiar si la relación habitual entre empresas susceptibles y empresas de comparación se modifica durante periodos de elevada actividad física.

Estas orientaciones no son necesariamente excluyentes. El análisis cruzado nos permitirá decidir cuál será la pregunta principal y cuáles podrían convertirse en preguntas complementarias. Entonces delimitaremos las hipótesis que queremos contrastar, la muestra, las variables, los episodios y ventanas de estudio, el modelo y la inferencia. El objetivo es que estas decisiones respondan al fundamento físico y económico y a las características reales de los datos, manteniendo un equilibrio entre rigor, simplicidad y viabilidad.

Este borrador se irá actualizando conforme avance la investigación y podrá servir de base para redactar el reporte final una vez que hayamos realizado la estimación, las verificaciones y la interpretación de los resultados. Las tareas actuales se encuentran en el [itinerario](itinerario.md), y el estado de los acuerdos se conserva en la [bitácora](bitacora_investigacion.md).
