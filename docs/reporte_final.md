# Actividad geomagnética y rendimientos bursátiles de empresas potencialmente expuestas

**Proyecto final de Econometría I — Facultad de Ciencias, UNAM, semestre 2027-I**

Marcos Mata Rodriguez (415119571) · Luis Gerardo Canales Ocampo (310072410)

22 de diciembre de 2026

## Resumen

Investigamos si la intensidad de la actividad geomagnética se asocia contemporáneamente con los rendimientos bursátiles de empresas cuya infraestructura, productos o servicios pueden estar expuestos a sus consecuencias tecnológicas, una vez considerado el comportamiento general del mercado. La investigación documental y la exploración de las series físicas orientaron la delimitación del fenómeno, la elección de los índices Dst y AE, la selección de nueve empresas estadounidenses y la especificación de un modelo continuo por regímenes. Construimos 47,220 observaciones empresa–intervalo, correspondientes a 7,185 intervalos únicos de cierre bursátil a cierre bursátil, entre 1998 y 2026, sin balancear las historias de las empresas. Estimamos una regresión por empresa con el rendimiento de SPY y funciones bisagra de los extremos físicos, umbrales de 100 nT para la intensidad Dst y 1000 nT para AE, y covarianza HAC de Bartlett a cinco sesiones. Ninguno de los 18 contrastes individuales rechaza su hipótesis nula al 5% después de Holm; en la familia secundaria de nueve contrastes conjuntos, EXC rechaza (p ajustado 0.0139), aunque su resultado es sensible al umbral Dst y se apoya en un número limitado de bloques de actividad. La incorporación de los regresores físicos aporta poco ajuste global adicional. El análisis no permite sostener una asociación contemporánea en media condicional robusta entre los índices y los rendimientos en el universo estudiado; tampoco permite concluir que no existan efectos económicos, dinámicos o sobre otras dimensiones financieras. Documentamos la sensibilidad, las limitaciones y la reproducción de la especificación definitiva.

**Palabras clave:** actividad geomagnética, rendimientos bursátiles, regresión por regímenes, mínimos cuadrados ordinarios, errores estándar HAC, contrastes múltiples.

## 1. Motivación y planteamiento

La valuación de una empresa depende de las expectativas sobre sus flujos económicos futuros y los riesgos asociados a ellos. Parte de estos riesgos puede tener un origen ajeno a las condiciones habituales del mercado. Las perturbaciones del clima espacial constituyen un ejemplo: pueden modificar el entorno en el cual operan tecnologías esenciales para la transmisión eléctrica, las comunicaciones, la navegación o la perforación direccional. Una interrupción, una medida de protección, una modificación de los costos o la percepción de una mayor vulnerabilidad pueden llevar a los participantes del mercado a revisar sus expectativas y, eventualmente, reflejarse en el precio de una acción.

Partimos de este mecanismo, en lugar de buscar directamente una correlación entre un índice físico y un índice bursátil agregado. No basta con que ocurra una tormenta para que exista una consecuencia tecnológica; tampoco toda consecuencia tecnológica tiene materialidad económica suficiente para afectar la valuación. La exposición, vulnerabilidad, mitigación y materialidad varían entre empresas. Una alerta puede modificar expectativas antes del episodio, una afectación puede conocerse después o una empresa puede beneficiarse de una mayor demanda de soluciones de mitigación. No presuponemos un signo negativo para la respuesta financiera.

![Mecanismo conceptual de transmisión](../resultados/reporte_final/figuras/DAG_mecanismo_causal.svg)

*Figura 1. Mecanismo conceptual de transmisión de la actividad geomagnética hacia los rendimientos bursátiles. Elaboración del proyecto. Las relaciones representan canales hipotéticos, no relaciones causalmente identificadas por el modelo econométrico.*

Nuestra intención inicial era acercarnos a este mecanismo mediante un estudio de los episodios documentados. El avance de la investigación física, documental y financiera nos llevó a modificar esa idea. Encontramos fenómenos que no podían medirse con los mismos indicadores, empresas cuya exposición estaba respaldada indirectamente, episodios con afectaciones que no coincidían con las tormentas de máxima intensidad y diferencias importantes en la disponibilidad de información histórica. Además, restringir la estimación a los episodios en los que ya se había reportado una afectación podía limitar indebidamente la pregunta: una empresa podría responder a otras perturbaciones similares sin que hubiera una pérdida propia documentada.

La especificación final es una primera aproximación reducida a esta relación. Su objetivo no consiste en reconstruir todo el mecanismo de la Figura 1, ni en estimar el costo económico de una tormenta. Consiste en examinar si encontramos evidencia de una asociación contemporánea en la media condicional de los rendimientos, dadas una representación de la intensidad física, una aproximación a los regímenes de posible interacción y un control general de mercado. A lo largo del reporte explicamos qué decisiones permitieron hacer viable esa pregunta y qué aspectos quedaron fuera de su alcance.

## 2. Marco conceptual físico

### 2.1 Qué es el clima espacial

Llamamos clima espacial al conjunto de condiciones variables que la actividad del Sol impone al entorno de la Tierra. El término reúne fenómenos distintos, y conviene separarlos desde el principio porque no afectan a las mismas tecnologías ni se miden igual. La Administración Nacional Oceánica y Atmosférica de Estados Unidos (NOAA) los ordena en tres escalas: los apagones de radio, que clasifica por el flujo de rayos X de las fulguraciones; las tormentas de radiación solar, que clasifica por el flujo de partículas energéticas; y las tormentas geomagnéticas, que clasifica con el índice Kp (NOAA SWPC, s. f.-c). Los tres pueden nacer de una misma erupción y coincidir en el tiempo, pero nuestro trabajo estudia sólo el tercero.

Una tormenta geomagnética es una perturbación mayor de la magnetosfera, la región dominada por el campo magnético terrestre, y ocurre cuando el viento solar le transfiere energía de manera muy eficiente (NOAA SWPC, s. f.-b). Gonzalez et al. (1994) la definen con un criterio que nos resulta especialmente útil: es el intervalo en que un campo eléctrico interplanetario intenso y prolongado energiza el sistema lo bastante para que la corriente de anillo supere un umbral del índice Dst. La definición ya une el proceso físico con una magnitud observable, que es el paso que necesitamos para llevar el fenómeno a un análisis cuantitativo.

### 2.2 Cómo se produce una perturbación geomagnética

Las tormentas más intensas se originan en las eyecciones de masa coronal, grandes expulsiones de plasma y campo magnético desde la corona solar. Las más rápidas dirigidas hacia la Tierra llegan en unas 15 a 18 horas; las lentas tardan varios días (NOAA SWPC, s. f.-a). También hay tormentas asociadas a corrientes de viento solar rápido que alcanzan y comprimen al viento lento. Suelen ser menos intensas, aunque pueden depositar energía durante más tiempo (NOAA SWPC, s. f.-b).

Que una de estas estructuras llegue a la Tierra no basta para producir una tormenta severa. Importa sobre todo la orientación del campo magnético que transporta. Si apunta hacia el sur de forma sostenida, es opuesto al campo terrestre en el lado diurno de la magnetosfera y la transferencia de energía se vuelve eficiente (NOAA SWPC, s. f.-b). Esa energía intensifica dos sistemas de corrientes que serán centrales para nosotros. Uno es la corriente de anillo, que circula alrededor de la Tierra en el espacio cercano. El otro son los electrochorros aurorales, corrientes intensas que fluyen en la alta atmósfera de las regiones polares. Ambos perturban el campo magnético que se mide en el suelo, pero lo hacen en lugares y con ritmos distintos.

La evolución típica de una tormenta se reconoce en el campo magnético de baja latitud. Primero puede observarse un aumento repentino, causado por la compresión de la magnetosfera. Sigue la fase principal, en la que el campo disminuye de forma marcada mientras crece la corriente de anillo, y después una recuperación gradual (World Data Center for Geomagnetism, Kyoto, s. f.-b).

La tormenta de mayo de 2024, conocida como Gannon, permite ver la secuencia en nuestros datos. Con la llegada de la perturbación el campo interplanetario giró hacia el sur, la velocidad del viento solar aumentó de forma abrupta y el Dst cayó hasta −406 nT a las 02 h UT del 11 de mayo. La recuperación tomó varios días (Figura 2).

![Tormenta de mayo de 2024](../resultados/reporte_final/figuras/fig_mc_01_tormenta_mayo_2024.png)

*Figura 2. Tormenta del 10–11 de mayo de 2024: componente norte-sur del campo interplanetario, velocidad del viento solar y Dst. Elaboración propia con datos horarios de OMNI 2 (NASA/GSFC); Dst del World Data Center for Geomagnetism, Kyoto. La línea de −200 nT corresponde a la exploración física histórica, no a la especificación econométrica.*

### 2.3 Manifestaciones que alcanzan la infraestructura tecnológica

Una tormenta geomagnética llega a la tecnología por varios caminos. En nuestro estudio nos interesan cuatro.

El primero es la inducción eléctrica. Las corrientes de la alta atmósfera cambian con rapidez durante una tormenta, y esos cambios inducen corrientes casi continuas en conductores largos conectados a tierra, como las líneas de transmisión. Se les llama corrientes geomagnéticamente inducidas, o GIC por sus siglas en inglés. Al entrar en un transformador pueden saturar su núcleo, calentarlo, distorsionar la forma de onda y disparar equipos de protección. En un caso extremo contribuyen a un apagón parcial o total (NOAA SWPC, s. f.-d). El mismo proceso genera corrientes en los ductos metálicos.

El segundo es el calentamiento de la atmósfera superior. Al recibir energía, la termosfera se expande y aumenta la densidad en las altitudes donde orbitan los satélites de órbita baja, que experimentan entonces mayor arrastre. El tercero es la alteración de la ionosfera: las variaciones de su densidad modifican la trayectoria de las señales de radio y producen errores en la navegación por satélite (NOAA SWPC, s. f.-b). El cuarto es la perturbación directa del campo magnético local, que afecta a los instrumentos que lo usan como referencia. Es el caso de la perforación direccional, donde magnetómetros alojados en la sarta permiten calcular la dirección del pozo a partir de una estimación del campo terrestre (Reay et al., 2005).

Estos caminos comparten origen, pero no son equivalentes. La corriente inducida en una red depende del terreno y del diseño de la red; el arrastre de un satélite, de su altitud; el error de posicionamiento, del receptor y de la ionosfera que atraviesa la señal. Ningún indicador global resume por sí solo todas esas condiciones, y esta es la principal cautela con que utilizamos los dos índices que describimos a continuación.

### 2.4 Dst y AE: dos miradas complementarias

El índice Dst (*disturbance storm time*) representa la perturbación, simétrica alrededor del eje magnético, de la componente horizontal del campo en el ecuador magnético. Se calcula cada hora con cuatro observatorios de baja latitud. Sus valores negativos reflejan principalmente la intensificación de la corriente de anillo, y los positivos, la compresión de la magnetosfera por el viento solar (World Data Center for Geomagnetism, Kyoto, s. f.-b). Cuanto más negativo es el Dst, más intensa es la tormenta a escala global.

El índice AE (*auroral electrojet*) mira a otra región. Se construye con observatorios distribuidos a lo largo de la zona auroral del hemisferio norte: en cada instante se toman la mayor y la menor desviación entre estaciones, y su diferencia mide la actividad total de los electrochorros aurorales (World Data Center for Geomagnetism, Kyoto, s. f.-a). Un AE elevado indica corrientes intensas en latitudes altas, aunque la corriente de anillo no se haya desarrollado tanto.

De ahí proviene su complementariedad. El Dst resume la magnitud global de la tormenta; el AE registra la actividad de alta latitud, más cercana a los procesos que inducen corrientes en el suelo. Los dos suelen aumentar juntos, pero no contienen la misma información. Borovsky y Shprits (2017) advierten que el Dst no basta para identificar todas las tormentas: sigue bien a la corriente de anillo, pero representa mal otros procesos, como la densidad de la termosfera o la precipitación auroral, y las corrientes inducidas se relacionan más con el comportamiento magnético de alta latitud. Además, los máximos de ambos índices no tienen por qué coincidir en el tiempo; en las tormentas estudiadas por Loewe y Prölss (1997), la actividad promedio de AE alcanza su máximo antes que el mínimo de Dst.

Nuestros datos muestran esa diferencia. En los 7,185 intervalos entre cierres bursátiles consecutivos que usa el proyecto, la correlación de Pearson entre la intensidad de Dst y la de AE es de 0.70. Es una asociación clara, pero lejos de la redundancia. Con las referencias de −100 nT para Dst y 1000 nT para AE, 130 intervalos presentan ambos índices activos, 44 sólo Dst y 428 sólo AE (Figura 3). Si hubiéramos conservado un único índice, habríamos perdido una parte de la actividad que el otro sí registra.

![Regímenes de activación con umbrales de 100 nT para Dst y 1000 nT para AE](../resultados/reporte_final/figuras/fig_b3d_05_dispersion_regimenes_principal.png)

*Figura 3. Intensidad de Dst y de AE en cada intervalo entre cierres consecutivos. Las líneas señalan −100 nT de Dst y 1000 nT de AE; los colores distinguen los intervalos en que se activa uno, otro, ambos o ninguno. Elaboración propia con datos de OMNI 2 (NASA/GSFC) e índices del World Data Center for Geomagnetism, Kyoto.*

### 2.5 Alcance y límites de los indicadores

Utilizamos Dst y AE como indicadores indirectos. Describen el estado del entorno magnético, no lo que ocurre dentro de una instalación. Ninguno mide las corrientes inducidas en una línea, el error de un receptor de navegación, la densidad atmosférica a la altura de un satélite ni la declinación magnética en un pozo. El Dst promedia la perturbación alrededor del planeta y no dice dónde fue mayor; tampoco recoge su parte asimétrica, que puede superar a la simétrica mientras la tormenta se desarrolla (World Data Center for Geomagnetism, Kyoto, s. f.-b). El AE resume una red desigual de estaciones del hemisferio norte y no representa un sitio particular, y su promedio horario suaviza picos que duran minutos.

La calidad de las series tampoco es uniforme. Tomamos ambos índices del conjunto horario OMNI 2 de la NASA (King y Papitashvili, 2005), que cubre sin faltantes las 250,560 horas del 1 de enero de 1998 al 1 de agosto de 2026. Sin embargo, el Dst es definitivo hasta 2020 y provisional desde 2021, mientras que el AE es provisional hasta 2020 y de tipo *quick look*, es decir, preliminar, desde 2021 (NASA SPDF, s. f.). Los valores recientes todavía pueden revisarse.

Por último, debemos distinguir dos usos de los umbrales que aparecen en nuestro trabajo. En la exploración física inicial buscamos tormentas con Dst ≤ −200 nT, el límite de las tormentas severas en la clasificación de Loewe y Prölss (1997). Con esa regla sólo califican 183 horas de toda la serie. Fue un criterio para construir un catálogo de episodios y conocer el fenómeno. La especificación econométrica definitiva es otra: emplea las series continuas, con −100 nT para Dst y 1000 nT para AE como configuración principal, y cada índice se activa de manera independiente. Superar estrictamente uno de esos umbrales en la escala de intensidad señala una condición física en la que la exposición resulta plausible; la igualdad no activa la bisagra. No demuestra que haya ocurrido una afectación.

---

## 3. Evidencia documental de afectaciones y exposición tecnológica

### 3.1 Cómo leímos la evidencia

Antes de estimar la relación bursátil, buscamos en la documentación pública razones para pensar que la actividad geomagnética puede importar a ciertas empresas. La primera etapa reunió 14 registros de eventos y afectaciones; la segunda examinó 15 episodios adicionales y localizó 46 registros. Esos números no equivalen a otras tantas tormentas ni a otras tantas pérdidas, porque una sola perturbación puede dejar varios registros y muchos de ellos son mediciones o medidas preventivas.

La lectura del material nos obligó a separar cuatro situaciones que suelen confundirse. Hablamos de *afectación documentada* cuando una fuente identifica qué sistema falló, se degradó o tuvo que protegerse. Hablamos de *exposición potencial* cuando una empresa opera o vende una tecnología susceptible, aunque no se conozca un incidente propio. Llamamos *analogía tecnológica* al razonamiento que traslada lo observado en un operador a otro con infraestructura parecida. Y reservamos el término *consecuencia financiera verificada* para los casos en que una fuente cuantifica un costo o una pérdida y dice de quién. Pasar de una categoría a la siguiente requiere evidencia adicional; no lo hacemos por inferencia.

### 3.2 Redes eléctricas

El antecedente más conocido ocurrió en Québec el 13 de marzo de 1989. La red de Hydro-Québec colapsó en menos de un minuto y la provincia quedó a oscuras durante más de nueve horas (Hydro-Québec, s. f.). El caso contiene además una lección metodológica. El apagón ocurrió a las 07:44 UT, unas diecisiete horas antes de que el Dst alcanzara su mínimo de −589 nT. Boteler (2019) lo vincula con una subtormenta que coincidió con la llegada de la segunda perturbación solar, cuando el Dst todavía no llegaba a su valor más extremo, y advierte que sería engañoso atribuir el apagón al tamaño de la tormenta medido con ese índice. La afectación y el máximo global de la tormenta son, por tanto, momentos distintos, y un indicador de actividad auroral aporta información que el Dst no ofrece por sí solo.

Durante la misma tormenta se dañaron los transformadores elevadores de la unidad 1 de la central de Salem, en Nueva Jersey. La Comisión Reguladora Nuclear de Estados Unidos los presenta como ejemplo de daño por corrientes inducidas (U.S. Nuclear Regulatory Commission, 2012). El informe anual de 2002 de Public Service Enterprise Group (PEG) documenta una participación de una filial del grupo en Salem (Public Service Enterprise Group, 2003); no comprobamos mediante ese documento la titularidad exacta en 1989. El caso es un antecedente del mecanismo, anterior a nuestra muestra. Para el periodo posterior, la exposición de PEG se entiende como potencial.

Suecia ofrece dos casos más recientes. El 30 de octubre de 2003, durante las llamadas tormentas de Halloween, una parte de la red de alta tensión del sur de Suecia salió de servicio y se produjo un apagón en Malmö. Pulkkinen et al. (2005) lo explican por la combinación de un estado anormal de la red y un relevador de protección demasiado sensible a la distorsión armónica que generaron las corrientes inducidas. El 24 de abril de 2023 se disparó un transformador en la subestación de Bandsjö, sin que se interrumpiera el suministro a la población. Dimmock et al. (2024) concluyen que lo más probable es que lo causaran corrientes inducidas por una perturbación geomagnética intensa, cuyos efectos variaron mucho de un lugar a otro.

La evidencia también incluye tormentas fuertes sin daño. En mayo de 2024 el operador neozelandés Transpower desconectó circuitos de manera preventiva y los restituyó sin que se afectara el suministro (Transpower, 2024). En octubre de ese año, PJM, que coordina la red de una amplia región del este estadounidense, emitió un aviso, lo elevó a una acción operativa e informó que no hubo impactos significativos (PJM Interconnection, 2024). Exelon (EXC) participa en ese sistema porque sus filiales de transmisión son miembros de PJM (Exelon Corporation, 2025). Esto documenta una exposición por pertenencia a la red, no un daño de la empresa.

Los registros de Central Maine Power, reproducidos por un tercero en un expediente regulatorio, muestran con claridad por qué medir una corriente no equivale a observar una falla. En mayo de 1998 y abril de 2000 se registraron disparos de equipos con máximos de 74.3 y 81.7 amperes. En noviembre de 2004 y mayo de 2005 las corrientes fueron mayores, de 88.0 y 83.1 amperes, sin impacto conocido (Foundation for Resilient Societies, 2013). El 24 de noviembre de 2001, la misma fuente registra 89.9 A y disparo de los filtros del compensador estático de Chester. El episodio había sido clasificado como control sin afectación en la exploración inicial. La [fe de erratas](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/fe_erratas_CTRL-2001-11-24.md) rectifica su interpretación sin alterar el catálogo histórico ni los resultados del modelo: la etiqueta no determina la muestra continua. Algo parecido ocurre con el gasoducto finlandés de Mäntsälä: el 20 de noviembre de 2003 y el 8 de noviembre de 2004 se contaron, respectivamente, 667 y 833 lecturas de diez segundos superiores a 5 amperes (Viljanen et al., 2010). Son mediciones de una corriente, no de averías.

### 3.3 Satélites de órbita baja

El 3 de febrero de 2022 se lanzaron 49 satélites Starlink y 38 se perdieron. El estudio realizado por NOAA con participación del operador atribuye la pérdida al aumento de la densidad atmosférica asociado con una tormenta que clasifica entre menor y moderada (Fang et al., 2022). En nuestros datos el Dst mínimo de ese episodio fue de sólo −66 nT, mientras que el AE llegó a 1175 nT (Figura 4). El caso fue importante para nosotros, porque una consecuencia tecnológica severa quedó muy lejos del umbral de −200 nT con el que habíamos comenzado. Que AE supere 1000 nT no significa que mida directamente el arrastre o la densidad termosférica.

![Episodio Starlink de febrero de 2022](../resultados/reporte_final/figuras/EV-2022-02.png)

*Figura 4. Episodio de febrero de 2022. El Dst no se acerca a −200 nT, pero el AE supera 1000 nT. La línea punteada gris marca el mínimo de Dst y la naranja, la hora del lanzamiento de los satélites Starlink. Elaboración propia con datos de OMNI 2 (NASA/GSFC); índices del World Data Center for Geomagnetism, Kyoto.*

SpaceX no cotizaba en ese momento, de modo que el episodio respalda un mecanismo, no una observación bursátil. Iridium (IRDM) y Globalstar (GSAT) operan constelaciones propias de órbita baja y reconocen en sus informes anuales que los eventos solares pueden provocar fallas o interrupciones (Iridium Communications, 2026; Globalstar, 2026). La relación con Starlink es una analogía tecnológica y tiene límites claros: los satélites perdidos estaban recién lanzados, a una altitud muy baja, y no en su órbita de operación. No localizamos una pérdida de Iridium o de Globalstar atribuida a una tormenta geomagnética.

### 3.4 Navegación de precisión y operaciones en campo

La tormenta de mayo de 2024 coincidió con la temporada de siembra en Estados Unidos. La prensa especializada informó que la navegación de precisión de la maquinaria agrícola se degradó, que algunos agricultores suspendieron labores y que, entre las tecnologías de Deere (DE), las más afectadas fueron las que dependen de correcciones en tiempo real, incluidos los receptores StarFire 3000 y 6000 (Fuller y Zimmerman, 2024). En los registros revisados, es el único episodio identificado dentro de nuestra muestra con afectación documentada de un producto de las empresas seleccionadas. La afectación recayó en el servicio que recibían los clientes. El informe anual de Deere advierte que la pérdida de señales de posicionamiento podría reducir la rentabilidad de sus clientes y la demanda de sus productos (Deere & Company, 2024), pero eso describe un riesgo y no una pérdida ocurrida.

La aviación ofrece un registro más sistemático de la degradación. El sistema WAAS de la Administración Federal de Aviación (FAA) corrige la señal GPS para permitir aproximaciones con guía vertical. En noviembre de 2003 ese servicio se redujo durante partes de varios días (Federal Aviation Administration, 2004). En octubre de 2024, el detector de tormentas extremas se activó a las 20:10 UTC del día 10 y el servicio con guía vertical se perdió en Estados Unidos continental y Alaska durante unas 16 horas (Federal Aviation Administration, 2024). El propio informe aclara que el sistema actuó como estaba diseñado, protegiendo a los usuarios de una señal poco confiable, y que las aproximaciones sin guía vertical siguieron disponibles. No hablamos, por tanto, de un fallo general del GPS.

RTX (RTX) se relaciona con este sistema como contratista: en septiembre de 2022 recibió un contrato de hasta diez años para modernizarlo (Raytheon Intelligence & Space, 2022). La degradación corresponde al servicio de la FAA. Para el proveedor, el vínculo es indirecto y ni siquiera su signo es evidente, porque una tormenta podría aumentar la demanda de mejoras. Trimble (TRMB), por su parte, vendía receptores GPS desde antes del inicio de nuestra muestra, y su informe anual de 1997 ya señalaba que las condiciones ionosféricas pueden limitar la exactitud (Trimble Navigation Limited, 1998). Su exposición es potencial: no identificamos un incidente propio.

La perforación direccional completa el conjunto. Reay et al. (2005) mostraron que incorporar las variaciones del campo externo mejora la estimación de la dirección en un pozo del mar del Norte. Halliburton (HAL) publicó un caso en Athabasca, Canadá, en el que un aumento de la actividad solar desplazó el campo magnético total en más de 400 nT; la empresa corrigió la medición con datos de un observatorio y la perforación continuó (Halliburton, s. f.). Es un ejemplo de mitigación, sin fecha publicada y sin una pérdida asociada, por lo que no lo asignamos a ninguna tormenta del catálogo. En el caso de SLB (SLB), la empresa ofrece servicios de perforación direccional y de medición durante la perforación (SLB, 2026), y participa con el Servicio Geológico de Estados Unidos en el observatorio de Deadhorse, Alaska, donde la declinación varió cerca de 9 grados durante la tormenta de marzo de 2015 (Love y Rigler, 2015). La fuente documenta la perturbación y la dependencia tecnológica, no la interrupción de un pozo.

### 3.5 Lo que la evidencia financiera permite afirmar

Las consecuencias económicas están mucho menos documentadas que las físicas. En las fuentes que consultamos no encontramos una pérdida monetaria verificable, atribuida a una tormenta geomagnética, para ninguna de las nueve empresas que estudiamos.

Las cifras disponibles se refieren a otros sujetos o a otros fenómenos. Para el apagón de Malmö, Pulkkinen et al. (2005) recogen una estimación del valor de la electricidad que no se suministró; es una pérdida asociada con una tormenta geomagnética, pero corresponde al apagón en su conjunto y no a una empresa de nuestro estudio. Para mayo de 2024, NOAA difundió que los agricultores estadounidenses dejaron de obtener más de 500 millones de dólares en ganancias potenciales (NOAA NESDIS, 2025). Es una estimación para el sector agrícola, cuya metodología no aparece en la página, y no una pérdida contable de Deere.

Los costos empresariales mejor identificados provienen de fenómenos distintos del que estudiamos. La operadora canadiense Telesat reportó a su regulador 4.8 millones de dólares canadienses por capacidad satelital temporal, 1.5 millones por el traslado de tráfico y 7.0 millones por el sistema con que recuperó uno de sus satélites Anik, tras las fallas de enero de 1994 (Lam et al., 2012). El origen fueron electrones energéticos, no una tormenta geomagnética intensa. United Airlines declaró ante el Congreso de Estados Unidos que desviar un vuelo entre Chicago y Hong Kong el 24 de octubre de 2003 le costó unos 10,000 dólares, con 30 minutos y cerca de 3,000 galones de combustible adicionales, y lo atribuyó a un apagón de radio (U.S. House of Representatives, 2003). Ambos casos prueban que el clima espacial puede tener un costo empresarial medible, pero no miden el efecto de la actividad que representan Dst y AE.

Esta escasez no demuestra que los efectos sean nulos. Las empresas pueden absorber costos pequeños, mitigar a tiempo o no divulgarlos, y la documentación pública tiende a favorecer los episodios más visibles. Sí nos impide presentar el vínculo financiero como un hecho establecido. Lo que la evidencia respalda es un mecanismo físico y tecnológico plausible; si ese mecanismo se asocia con los rendimientos bursátiles es la pregunta empírica del trabajo.

### 3.6 De la evidencia al fenómeno y a las empresas

La revisión documental cambió nuestro planteamiento en dos sentidos. El primero fue acotar el fenómeno. Varios antecedentes atractivos resultaron tener otra causa. El desvío de United respondió a un apagón de radio. Las fallas de los satélites canadienses Anik en enero de 1994 se atribuyen a la carga interna producida por electrones energéticos (Lam et al., 2012), un proceso que Dst y AE no miden. Mantener esos casos habría mezclado mecanismos que nuestros índices no representan. Por eso limitamos el estudio a la actividad geomagnética y a los canales que pueden vincularse con ella de forma defendible.

El segundo fue abandonar la idea de que sólo importan las tormentas más severas. En el catálogo histórico aparecen episodios de afectación a intensidades inferiores a ese corte, entre ellos Starlink; no todos los antecedentes del clima espacial pertenecen al mecanismo geomagnético elegido. No usamos el número de esos antecedentes como validación de un umbral. Tampoco la intensidad basta para anticipar el daño, como muestran los registros de Central Maine Power. Ambas observaciones nos llevaron a emplear dos indicadores en lugar de uno y a estudiar la serie completa, no sólo una lista de tormentas famosas. El catálogo conserva su valor como evidencia de los mecanismos, pero no delimita la muestra.

Con ese marco, la búsqueda de empresas dejó de preguntar quién sufrió un daño y pasó a preguntar qué empresas tienen una exposición que pueda justificarse por su actividad. Las nueve seleccionadas representan los canales descritos: redes eléctricas (PEG y EXC), satélites de órbita baja (IRDM y GSAT), navegación por satélite (DE, TRMB y RTX) y perforación direccional (HAL y SLB). La fuerza de la evidencia no es la misma para todas. Deere cuenta con una afectación documentada de sus productos; PEG, con un antecedente anterior a la muestra; Halliburton, con un caso de mitigación sin fecha. Las demás se incluyen por exposición potencial o por una relación indirecta, sin que les atribuyamos los daños de otros operadores.

Esta diferencia debe acompañar la lectura de los resultados. Un coeficiente estimado para cualquiera de ellas describirá una asociación entre la actividad geomagnética global y sus rendimientos, no la huella de un incidente comprobado. Los criterios de selección financiera y la especificación econométrica se desarrollan en los apartados siguientes.

## 4. Delimitación de la pregunta econométrica

El marco conceptual y la evidencia anterior permitieron distinguir el fenómeno físico de la consecuencia tecnológica y de la potencial respuesta bursátil. La pregunta que finalmente nos propusimos contestar fue:

**¿Existe una asociación entre la intensidad de la actividad geomagnética y los rendimientos bursátiles de empresas potencialmente expuestas, una vez considerado el comportamiento general del mercado, durante condiciones en las que resulta plausible una transmisión económica?**

Inicialmente contemplamos un estudio de eventos mediante rendimientos anormales y acumulados. Era atractivo para investigar respuestas alrededor de fechas concretas, pero requería reglas de definición de eventos, ventanas de estimación y de evaluación, y un tratamiento de episodios simultáneos o de duración heterogénea. Las fechas de afectación, conocimiento público y máximo físico no siempre coinciden. También consideramos modelos que incorporaran las variables físicas de manera continua en todos los días, y alternativas con interacciones y dinámica de recuperación. Un modelo lineal global sin regímenes habría supuesto la misma sensibilidad ante cambios pequeños en condiciones tranquilas y ante perturbaciones intensas, aun cuando el mecanismo conceptual sugería que la exposición operativa sólo resultaba plausible a partir de ciertas intensidades.

Elegimos un modelo de regresión continua por regímenes de activación geomagnética, al que en adelante llamamos modelo por regímenes: lineal en parámetros, con dos funciones bisagra independientes y una ecuación por empresa. La especificación conserva información de toda su historia elegible, pero hace nula la contribución física de cada índice cuando no supera su umbral. No estima una respuesta para cada tormenta particular. Este diseño permite estudiar una pendiente media global en el régimen de exposición potencial sin tener que definir ventanas econométricas independientes por episodio.

La elección fue también una decisión de viabilidad. Con las restricciones de tiempo preferimos desarrollar y diagnosticar una especificación que pudiéramos entender, implementar, verificar y discutir adecuadamente, antes que combinar modelos dinámicos, controles numerosos o medidas locales para las que no contábamos con información suficientemente homogénea. La [ficha de especificación](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/ficha_especificacion.md) y la [especificación metodológica extensa](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/especificacion_metodologica_final.pdf) registran el diseño cerrado antes de la estimación y las alternativas consideradas.

## 5. Construcción de la información para el modelo

### 5.1 Selección empresarial

La investigación inicial y complementaria condujo a un inventario de 28 candidatos. Obtuvimos series para 20 empresas y ocho referencias de mercado. Para incorporar una empresa al análisis no bastaba con disponer de una serie de precios: también debía existir una justificación física y económica de su exposición, una identidad bursátil atribuible al instrumento durante el tramo utilizado y datos que pudiéramos tratar con un costo razonable.

La revisión excluyó 19 candidatos. Algunos presentaban mecanismos físicos distintos de los representados por Dst y AE; otros tenían cobertura histórica insuficiente, problemas de identidad o ajustes corporativos pendientes. También dejamos de lado instrumentos extranjeros cuya incorporación requería resolver calendarios, moneda y series adicionales. Esto no demuestra que las empresas excluidas no estén expuestas; delimita el universo sobre el que podemos hacer inferencia con la información actualmente utilizable.

Las nueve empresas seleccionadas, cotizadas en dólares estadounidenses, representan cuatro mecanismos tecnológicos. Cinco admitieron historias desde 1998 y cuatro requirieron restricciones específicas. No se seleccionaron por el signo de sus rendimientos o por la existencia de resultados estadísticamente significativos.

| Empresa | Canal principal | Primer cierre usado | Intervalos elegibles |
|---|---|---|---:|
| PEG | Transmisión eléctrica | 1998-01-02 | 7,185 |
| IRDM | Satélites LEO | 2009-09-29 | 4,234 |
| GSAT | Satélites LEO | 2006-11-02 | 4,964 |
| DE | Navegación de precisión | 1998-01-02 | 7,185 |
| HAL | Perforación direccional | 1998-01-02 | 7,185 |
| SLB | Perforación direccional | 1998-01-02 | 7,185 |
| RTX | Proveedor WAAS | 2022-09-14 | 972 |
| EXC | Transmisión eléctrica | 2022-02-03 | 1,125 |
| TRMB | Navegación de precisión | 1998-01-02 | 7,185 |
| **Total** | | | **47,220** |

*Tabla 1. Universo y muestra definitiva. El primer rendimiento requiere un cierre posterior al indicado. Todos los tramos terminan el 31 de julio de 2026. Fuente: [tabla de muestra](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/reporte_final/principal/tabla_01_muestra_empresa.csv) y [criterios de selección](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/seleccion_universo_b3.md).*

El tramo de IRDM excluye la historia anterior de GHL; GSAT conserva el ajuste corporativo corroborado, sin aplicar una segunda corrección por su split; EXC comienza después de la escisión de CEG, para no incorporar un salto cuya corrección no estuviera certificada; RTX comienza en el periodo respaldado por el contrato WAAS de septiembre de 2022, sin atribuirle automáticamente la historia de las empresas predecesoras. No recortamos las demás historias al inicio de RTX para construir un panel balanceado. Hacerlo habría descartado información valiosa para el objetivo de estimar una asociación propia por empresa.

El [inventario empresarial](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/investigacion_empresas_candidatas/empresas_candidatas.csv), el [reporte de selección](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/seleccion_universo_b3.md) y el [cruce empresa–episodio–mecanismo](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/tabla_19_empresa_episodio_b3.csv) permiten seguir cada decisión. Los 82 vínculos cubiertos entre empresas seleccionadas y episodios corresponden a 19 episodios únicos. Son respaldo documental, no 82 afectaciones propias ni observaciones independientes.

### 5.2 Rendimientos y control de mercado

Adquirimos precios diarios mediante Yahoo Finance/yfinance, conservando los 28 originales CSV y sus 28 archivos JSON de metadatos. Auditamos identidad, continuidad, calendarios, cierres, datos inválidos, factores de ajuste y acciones corporativas. El procesamiento definitivo utiliza los cierres ajustados y no rellena precios ausentes, no construye rendimientos que puenteen sesiones faltantes ni elimina valores extremos válidos por su magnitud.

La variable respuesta es el rendimiento logarítmico expresado en porcentaje:

$$
r_{i,t}=100\log\left(\frac{P^{adj}_{i,t}}{P^{adj}_{i,t-1}}\right).
$$

Esta transformación permite comparar variaciones relativas de precios entre empresas con niveles y escalas distintos, hace aditivos los log-rendimientos consecutivos y evita ajustar directamente series de niveles con tendencias. No garantiza por sí sola estacionariedad, normalidad ni homocedasticidad.

Elegimos SPY, ETF que replica el S&P 500, como único benchmark. Aplicamos la misma transformación a sus cierres ajustados. El propósito es capturar parte de las variaciones de mercado que también afectan a las empresas, manteniendo un control comparable en todas las ecuaciones. La sensibilidad a SPY se estima por separado para cada empresa. El uso de un benchmark general no controla todas las condiciones macroeconómicas, sectoriales o corporativas, y podría absorber parte de una respuesta geomagnética común al mercado. En consecuencia, el objeto estimado es una asociación **condicionada a SPY**, no el efecto financiero total de una perturbación.

### 5.3 Sincronización temporal y agregación física

Los datos físicos son horarios y los financieros diarios. Utilizar un día civil UTC como unidad común habría asociado potencialmente a un rendimiento información que ocurrió después de su cierre o dejado fuera perturbaciones durante fines de semana. Por ello utilizamos el intervalo efectivo entre el cierre previo y el cierre actual de cada sesión, ambos expresados en UTC. Se conservaron las horas reales de cierre, los cambios por horario de verano y las sesiones abreviadas.

Para una fila elegible, denotamos por $W_{i,t}$ el intervalo entre sus cierres. Cada hora OMNI se identifica por su inicio; sólo se incorpora si está completamente contenida en el intervalo, es decir, si comienza no antes del cierre anterior y termina no después del actual. Calculamos:

$$
X_{D,i,t}=-\min_{h\in W_{i,t}}Dst_h,\qquad
X_{A,i,t}=\max_{h\in W_{i,t}}AE_h.
$$

La primera transformación invierte el signo del mínimo Dst para expresar la intensidad de su perturbación negativa; la segunda conserva el máximo AE. Ambas se expresan en nT. Los extremos de los dos índices no necesariamente ocurren en la misma hora. Elegimos medidas extremas para capturar intensidad máxima en una unidad financiera, no para caracterizar toda la dinámica del episodio. Una perturbación breve e intensa y otra prolongada de igual máximo pueden producir el mismo regresor, lo que constituye una limitación explícita.

La verificación física documentó 250,560 observaciones horarias por índice, entre el 1 de enero de 1998 a las 00 UTC y el 1 de agosto de 2026 a las 23 UTC, sin horas ausentes, duplicados ni códigos de faltante. Distinguimos completitud de calidad: Dst es definitivo hasta 2020 y provisional desde 2021; AE es provisional hasta 2020 y *quick look* desde 2021. Las versiones recientes pueden revisarse.

La tabla financiera de intervalos tenía 47,230 pares potenciales. Excluimos diez enlaces correspondientes a las cinco historias largas que terminaban el 1 y el 2 de junio de 2005, por no haber podido certificar la hora efectiva de cierre de SPY/AMEX. Conservar los precios originales y excluir únicamente los enlaces afectados evita imputar una ventana física de duración incierta. La unión definitiva sobre las cuatro claves (empresa, fecha de sesión y ambos cierres UTC) fue uno a uno, sin pérdidas adicionales. Obtuvimos 47,220 filas y 7,185 intervalos únicos; en ellos no existían horas físicas faltantes o parciales. Esta sincronización establece coherencia temporal, pero no identifica el momento exacto en que el mercado recibió información, ni descarta anticipación o simultaneidad intradiaria.

La trazabilidad completa está en el [procesamiento financiero](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/codigo/financiero/PROCESAMIENTO_B3.md), la [tabla de intervalos elegibles](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/financiero/intervalos_elegibles_b3.csv), la [documentación física definitiva](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/reporte_fisico_b3_definitivo.md) y el [diagnóstico conjunto](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/diagnostico_conjunto_b3.md).

## 6. Especificación del modelo por regímenes

### 6.1 Regímenes de activación

Sean $c_D,c_A$ los umbrales de intensidad expresados en nT. Definimos:

$$
Z_{D,i,t}=\frac{\max(0,X_{D,i,t}-c_D)}{100},\qquad
Z_{A,i,t}=\frac{\max(0,X_{A,i,t}-c_A)}{100}.
$$

El valor cero representa inactividad de la bisagra, no ausencia física de actividad geomagnética ni certeza de que no ocurrió una afectación. La activación es estricta: si la intensidad coincide con el umbral, la contribución sigue siendo cero. Cada índice puede activar su propio régimen sin requerir que el otro supere su corte. Por tanto, existen cuatro combinaciones: ninguno activo, sólo Dst, sólo AE y ambos activos.

La forma funcional preserva la continuidad al atravesar un umbral y permite un cambio de pendiente sin imponer un salto artificial en la media. Por ejemplo, en la configuración principal, un mínimo Dst de −200 nT produce $Z_D=1$, y un AE máximo de 1200 nT produce $Z_A=2$. El escalamiento por 100 nT facilita interpretar las pendientes y comparar los excesos, sin alterar las predicciones ni los contrastes al efectuar una reparametrización equivalente.

### 6.2 Ecuación de media y parámetros

Estimamos por separado para cada empresa:

$$
r_{i,t}=\alpha_i+\beta_i r_{SPY,t}+\gamma_{D,i} Z_{D,i,t}+\gamma_{A,i}Z_{A,i,t}+\varepsilon_{i,t}.
$$

El intercepto $\alpha_i$ es el log-rendimiento porcentual ajustado cuando SPY y ambas bisagras valen cero. La beta $\beta_i$ mide el cambio en puntos porcentuales de log-rendimiento de la empresa por un punto porcentual adicional de log-rendimiento de SPY, manteniendo las variables físicas constantes. Las gammas $\gamma_{D,i}$ y $\gamma_{A,i}$ miden el cambio asociado con 100 nT adicionales de intensidad por encima del umbral correspondiente, manteniendo los demás regresores constantes. La representación lineal es en parámetros; la función de intensidad física es lineal a trozos.

En el régimen de inactividad, la media ajustada conserva la constante y el componente de mercado. No suponemos que el rendimiento financiero permanezca constante durante esos intervalos. La restricción es que los regresores físicos no contribuyen directamente a la predicción mientras sus bisagras son nulas. Las observaciones de inactividad siguen interviniendo indirectamente en la estimación de las gammas mediante la estimación conjunta de la constante y la beta: no estamos ajustando dos regresiones independientes con interceptos distintos.

En todos los regímenes, la beta de mercado y las gammas son constantes a lo largo de la historia de cada empresa. Se trata de una sensibilidad media global, no una estimación por ventana o tormenta. No incluimos una interacción entre Dst y AE, dinámica de activación y recuperación, anuncios, rezagos ni controles macroeconómicos adicionales. Tampoco incluimos efectos fijos diarios comunes a las empresas: al compartir las intensidades físicas en fechas comunes, dichos efectos absorberían la variación temporal de interés. El modelo por empresa no exige un panel balanceado y no supone respuestas homogéneas entre sectores.

### 6.3 Hipótesis e interpretación

Para cada empresa contrastamos de manera bilateral $H_{0,D}:\gamma_{D,i}=0$ y $H_{0,A}:\gamma_{A,i}=0$ frente a sus alternativas distintas de cero. Complementariamente, contrastamos $H_{0,DA}:\gamma_{D,i}=\gamma_{A,i}=0$ mediante un Wald conjunto. No presuponemos signos: mitigación, anticipación, exposición indirecta o demanda de soluciones pueden producir respuestas diferentes.

El modelo es una especificación de media condicional si la parte sistemática aproxima adecuadamente dicha media y se cumple una condición de esperanza condicional nula del error. No tenemos un diseño que establezca esta condición de forma causal. En particular, la exogeneidad física de la actividad solar frente a una empresa no garantiza que la ecuación financiera esté correctamente especificada, que no existan factores omitidos o que la beta sea estable. Sin esa interpretación probabilística, mínimos cuadrados conserva su significado descriptivo de proyección lineal que minimiza la suma de errores cuadrados sobre la muestra observada. Esta distinción fundamenta el alcance de nuestras conclusiones.

Como comparaciones anidadas usamos las mismas filas de cada empresa: M0 (constante y SPY), MD (M0 y bisagra Dst), MA (M0 y bisagra AE) y MDA (ambas bisagras, modelo principal). Las comparaciones no se utilizan para seleccionar retrospectivamente una especificación que produzca mayor ajuste o significancia.

## 7. Diagnósticos previos y decisión de umbrales

### 7.1 Del respaldo documental al soporte empírico

El corte −200 nT de la exploración inicial caracterizaba tormentas severas; no constituía un umbral económico. Nos interesaba evaluar qué magnitudes hacían plausible la exposición según los mecanismos investigados, sin excluir episodios documentados de menor intensidad y sin reducir excesivamente la información utilizable.

En los 19 episodios únicos cubiertos por la selección, las ventanas documentales arrojaron cobertura estricta de 19, 18 y 17 episodios para intensidades Dst superiores a 50, 100 y 200 nT; para AE superior a 500, 1000 y 1500 nT se obtuvieron 19, 19 y 14 episodios. Estos conteos se refieren a máximos de ventanas documentales, no a una clasificación de días con daño ni a una evaluación predictiva. La evidencia permitió orientar un conjunto de cortes plausibles; la disponibilidad y geometría de la serie sincronizada permitieron evaluar su viabilidad.

Se estudiaron las nueve combinaciones del producto de tres umbrales Dst y tres AE. Se examinó cuántas observaciones activaban cada índice, qué variación existía dentro de los regímenes y cuántos bloques contiguos aportaban dicha información. Contar días aislados como si fueran episodios independientes habría exagerado el soporte: una perturbación puede activar varias sesiones consecutivas.

La configuración definitiva, congelada antes de estimar, fijó umbrales de 100 nT para la intensidad Dst y de 1000 nT para AE. Las cuatro sensibilidades cambian un corte a la vez: 50 o 200 nT para Dst, con AE en 1000 nT, y 500 o 1500 nT para AE, con Dst en 100 nT. No se eligieron por el valor de las gammas, sus signos, sus valores p o el ajuste.

| Régimen principal | Intervalos únicos | Porcentaje |
|---|---:|---:|
| Ninguno activo | 6,583 | 91.62% |
| Sólo Dst | 44 | 0.61% |
| Sólo AE | 428 | 5.96% |
| Ambos | 130 | 1.81% |
| Total | 7,185 | 100.00% |

*Tabla 2. Soporte de la configuración principal sobre los intervalos temporales únicos. Fuente: [soporte de umbrales](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/reporte_final/principal/tabla_02_soporte_umbrales.csv). Los 174 intervalos activos Dst y 558 AE se agrupan en 120 y 422 bloques contiguos, respectivamente.*

![Soporte de los nueve diseños físicos](../resultados/reporte_final/principal/figuras/fig_b3d_03_regimenes_nueve_combinaciones.png)

*Figura 5. Distribución de regímenes en las configuraciones candidatas. Elaboración del proyecto.*

Esta asimetría es importante: la muestra total contiene muchos intervalos tranquilos, pero las pendientes físicas dependen en particular de la variación en un subconjunto activo. Elevar los umbrales reduce esta variación y puede concentrarla en pocos episodios extremos. Reducirlos introduce perturbaciones menos intensas, cuya relevancia económica es menos clara. La elección es un compromiso metodológico, no una estimación de un umbral de daño industrial.

### 7.2 Identificabilidad algebraica y multicolinealidad

Comprobamos el rango de las matrices de diseño, sus valores singulares y número de condición usando escalas comparables, las correlaciones entre regresores y los factores de inflación de varianza (VIF). El objetivo era distinguir una falta de identificabilidad algebraica de una pérdida de precisión debida a regresores estrechamente relacionados. Analizamos además la variación de cada bisagra que queda después de proyectarla en los otros regresores: es esta variación separable la que identifica su pendiente parcial.

Los 81 diseños (nueve empresas por nueve configuraciones) tienen rango completo y presentan multicolinealidad moderada. Esto respalda la viabilidad de contemplar Dst y AE juntos, pero no implica que cada coeficiente tenga suficiente precisión para detectar efectos económicamente pequeños. La complementariedad física no es idéntica a independencia estadística, y el rango completo no garantiza inferencia fiable con pocas perturbaciones.

### 7.3 Concentración y diferencias de cobertura

RTX y EXC presentan tramos cortos y un soporte particularmente concentrado: tienen 35 intervalos Dst activos distribuidos en 26 bloques, de los cuales 27 intervalos activan ambos índices y ocho sólo Dst. Los tres bloques más importantes concentran aproximadamente 72% de la suma de cuadrados de la bisagra Dst y alrededor de 53% y 50% de la de AE, respectivamente. Sus máximos de leverage previo rondan 0.39. Con un umbral Dst de 200 nT quedan sólo seis bloques. Además, todas sus mediciones físicas corresponden a versiones provisionales o preliminares.

![Bloques activos por empresa](../resultados/reporte_final/principal/figuras/fig_b3d_04_bloques_por_empresa.png)

*Figura 6. Soporte por bloques físicos en las historias elegibles. Elaboración del proyecto.*

Decidimos conservar estas empresas, porque sus criterios de inclusión no dependían de los resultados inferenciales, pero registrar la fragilidad y examinar la influencia de los bloques. Las restricciones de datos afectan de modo desigual la calidad de la inferencia. Los diagnósticos detallados están en la [base conjunta y sus procedimientos](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/diagnostico_conjunto_b3.md), el [reporte físico](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/reporte_fisico_b3_definitivo.md) y las tablas complementarias.

## 8. Estimación e inferencia

### 8.1 Mínimos cuadrados ordinarios

Para una empresa, sea $X$ la matriz con intercepto, SPY y las dos bisagras, y $r$ el vector de rendimientos. Buscamos

$$
\widehat\theta=\arg\min_{\theta\in\mathbb R^4}\|r-X\theta\|_2^2,
\qquad
\widehat\theta=(\widehat\alpha,\widehat\beta,\widehat\gamma_D,\widehat\gamma_A)'.
$$

Dado el rango completo verificado, la solución es única y satisface $X'\widehat\varepsilon=0$. Se utilizó factorización QR y se contrastó con SVD y una implementación estándar. La elección de MCO está ligada al objetivo de estudiar una media condicional o, más modestamente, una aproximación lineal en error cuadrático. No asumimos que los errores sean normales ni que su varianza sea constante.

### 8.2 Covarianza HAC

La naturaleza temporal de los rendimientos hace poco defendible confiar sin diagnóstico en la covarianza clásica homocedástica con errores no correlacionados. Conservamos MCO para los coeficientes y utilizamos una matriz de covarianza robusta a heterocedasticidad y autocorrelación (HAC) de Bartlett, del tipo Newey–West. Denotando por $x_j$ el vector columna de regresores y por $g_j=x_j\widehat\varepsilon_j$ el producto de regresores y residuo, para posiciones originales de sesión $s_j$:

$$
B=(X'X)^{-1},
$$

$$
S_L=\sum_j g_jg_j'
+\sum_{\ell=1}^L\left(1-\frac{\ell}{L+1}\right)
\sum_{j,k:s_j-s_k=\ell}(g_jg_k'+g_kg_j'),
$$

$$
\widehat V_L=\frac{n}{n-p}BS_LB,
$$

donde $n$ es el número de observaciones elegibles y $p$ el número de parámetros. Las distancias se calculan sobre las posiciones originales de las sesiones esperadas: una exclusión no hace artificialmente adyacentes dos sesiones. El peso decrece linealmente con la distancia, y los pares a distancias superiores al ancho de banda tienen peso cero. La covarianza no modifica los coeficientes MCO; modifica la estimación de su incertidumbre.

Fijamos $L=5$ sesiones para la especificación principal (HAC5), como una aproximación parsimoniosa a dependencia de corto plazo; no fue elegido por optimización de significancia. Contrastamos HC1 (sin términos cruzados de rezago) y anchos de banda de 10 y 20 sesiones (HAC10 y HAC20). La inferencia es asintótica: se usan contrastes z bilaterales, intervalos normales marginales al 95% y un Wald conjunto de dos restricciones con referencia chi-cuadrada de dos grados de libertad. No se atribuye a estos contrastes exactitud en muestra finita.

HAC no corrige endogeneidad, omisión de variables, cambios en la relación con SPY ni falta de soporte físico. Tampoco construye la matriz de covarianza conjunta de los estimadores entre empresas. Su validez requiere condiciones de dependencia y momentos suficientemente regulares para la aproximación asintótica. Las historias con pocos bloques activos merecen un tratamiento prudente.

### 8.3 Multiplicidad

Planteamos dos familias a priori: 18 contrastes individuales de las gammas (familia principal) y nueve contrastes Wald conjuntos (familia secundaria). Dentro de cada familia aplicamos Holm al 5%. Si los valores p marginales son válidos, el procedimiento controla la probabilidad de al menos un rechazo falso en la familia sin exigir independencia entre pruebas. No significa que exista un único control al 5% para las 27 hipótesis juntas. Los intervalos que mostramos son marginales al 95%, no intervalos simultáneos ajustados por Holm.

En total se estimaron 72 especificaciones: ocho por empresa, correspondientes a M0, MD, MA, MDA principal y las cuatro sensibilidades de umbrales con MDA. Las variaciones de covarianza mantienen el mismo estimador puntual. La [especificación y procedimiento de estimación](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/estimacion_b3.md) registra el cierre previo al cálculo de resultados.

## 9. Resultados

### 9.1 Coeficientes físicos e inferencia principal

| Empresa | Gamma Dst | IC 95% marginal Dst | Gamma AE | IC 95% marginal AE |
|---|---:|---:|---:|---:|
| DE | 0.2495 | [−0.0254, 0.5243] | −0.0170 | [−0.0559, 0.0220] |
| EXC | 0.5202 | [0.1728, 0.8676] | −0.0420 | [−0.1150, 0.0310] |
| GSAT | −0.6323 | [−2.0993, 0.8346] | 0.1112 | [−0.1133, 0.3356] |
| HAL | −0.2579 | [−0.6864, 0.1706] | 0.0132 | [−0.0564, 0.0829] |
| IRDM | 0.2139 | [−0.5966, 1.0245] | −0.0469 | [−0.1712, 0.0775] |
| PEG | −0.1068 | [−0.3764, 0.1628] | −0.0023 | [−0.0366, 0.0321] |
| RTX | −0.3076 | [−0.6822, 0.0671] | 0.0198 | [−0.0593, 0.0988] |
| SLB | −0.2790 | [−0.5840, 0.0259] | 0.0086 | [−0.0447, 0.0620] |
| TRMB | 0.0085 | [−0.6156, 0.6327] | 0.0897 | [−0.0408, 0.2201] |

*Tabla 3. Modelo principal (MDA) con umbrales de 100 nT para Dst y 1000 nT para AE, covarianza HAC5. Coeficientes e intervalos en puntos porcentuales de log-rendimiento por 100 nT adicionales de exceso sobre el umbral. Cifras redondeadas. La [tabla completa](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/reporte_final/principal/tabla_03_coeficientes_ic.csv) incluye constante, beta, errores estándar e intervalos; los [valores p originales y ajustados](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/reporte_final/principal/tabla_04_p_nominal_holm.csv) constituyen la evidencia inferencial.*

![Coeficientes físicos por empresa](../resultados/reporte_final/principal/figuras/coeficientes_principales.png)

*Figura 7. Estimaciones puntuales de las sensibilidades e intervalos marginales al 95%. Elaboración del proyecto.*

Observamos heterogeneidad de signos y precisión. Por ejemplo, la pendiente de Dst para EXC es positiva: manteniendo constante SPY y AE, 100 nT adicionales de exceso Dst se asocian con 0.5202 puntos porcentuales de log-rendimiento (IC marginal 95%: 0.1728 a 0.8676). Esto no significa que las tormentas produzcan beneficios para Exelon. El coeficiente se interpreta dentro de la forma funcional y la muestra de esa empresa.

En los 18 contrastes individuales, sólo Dst para EXC presenta p nominal inferior a 0.05 (0.00334). Sin embargo, después de Holm su p ajustado es aproximadamente 0.0601. **Ninguno de los 18 contrastes principales rechaza al 5% familiar**. El intervalo marginal de Dst para EXC excluye cero, pero no incorpora la corrección por multiplicidad; no hay contradicción entre ambos resultados.

El intervalo Dst de GSAT, por ejemplo, abarca aproximadamente −2.10 a 0.83 puntos porcentuales por 100 nT adicionales. Esto muestra que no rechazar cero no equivale a probar que su efecto sea económicamente despreciable: el intervalo admite magnitudes relevantes en ambos sentidos. No hicimos contrastes de equivalencia ni establecimos un margen de irrelevancia económica.

### 9.2 Contraste conjunto

El Wald evalúa las dos restricciones simultáneamente utilizando la covarianza entre los coeficientes. No es equivalente a exigir que ambos contrastes individuales sean significativos.

| Empresa | Wald (2 gl) | p nominal | p Holm, familia secundaria |
|---|---:|---:|---:|
| DE | 3.169 | 0.2051 | 1.0000 |
| EXC | 12.943 | 0.00155 | 0.01392 |
| GSAT | 1.043 | 0.5938 | 1.0000 |
| HAL | 1.422 | 0.4911 | 1.0000 |
| IRDM | 0.551 | 0.7591 | 1.0000 |
| PEG | 0.846 | 0.6552 | 1.0000 |
| RTX | 3.420 | 0.1809 | 1.0000 |
| SLB | 3.527 | 0.1715 | 1.0000 |
| TRMB | 1.817 | 0.4031 | 1.0000 |

*Tabla 4. Contrastes conjuntos MDA principal, Wald HAC5. Fuente: [tabla de Wald y Holm](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/reporte_final/principal/tabla_05_wald_conjunto.csv).*

EXC es la única empresa que rechaza en esta familia secundaria. La inferencia conjunta aprovecha la geometría de la matriz de covarianza de las dos gammas, cuya correlación estimada para EXC es aproximadamente −0.805. El resultado es una señal estadística bajo la especificación principal, no una demostración de significancia individual ajustada de cualquiera de los dos coeficientes. Veremos que la sensibilidad a las decisiones que definen los regímenes limita considerablemente la firmeza de su interpretación.

### 9.3 Capacidad explicativa incremental

Comparamos el ajuste de MDA con M0, manteniendo la misma muestra para cada empresa. La incorporación de las dos bisagras produce incrementos pequeños de $R^2$. El mayor corresponde a EXC: de aproximadamente 0.05342 a 0.05552, un incremento de 0.210 puntos porcentuales de $R^2$. En TRMB y RTX los incrementos son de alrededor de 0.073 y 0.068 puntos porcentuales. Como M0 está anidado en MDA, el $R^2$ ordinario no puede disminuir al añadir regresores sobre la misma muestra; por ello no interpretamos el incremento mecánico como evidencia confirmatoria. La [tabla de ajuste incremental](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/reporte_final/principal/tabla_06_ajuste_incremental.csv) incluye $R^2$ ajustado y otras medidas descriptivas.

El ajuste global, además, está dominado por observaciones en que ambas bisagras son nulas. Una asociación presente en un régimen de escasa frecuencia puede aportar poco poder explicativo global aun si fuera operativamente relevante durante ese régimen. Sería útil complementar en otro estudio estos diagnósticos con medidas de error y capacidad predictiva condicionadas al soporte activo, fuera de muestra. No hemos realizado esa evaluación aquí.

## 10. Sensibilidad, influencia y diagnóstico de residuos

### 10.1 Sensibilidad a los umbrales

El propósito de modificar un umbral a la vez era examinar hasta qué punto la inferencia depende de la definición operativa de exposición potencial. Al cambiar el umbral no sólo cambia la escala del exceso: cambian las observaciones que aportan variación a la pendiente. Las gammas no necesariamente representan el mismo segmento de la distribución física.

| Umbrales Dst / AE (nT) | Gamma Dst | Gamma AE | p nominal Wald |
|---|---:|---:|---:|
| 100 / 1000 (principal) | 0.5202 | −0.0420 | 0.00155 |
| 50 / 1000 | 0.0567 | −0.0042 | 0.94560 |
| 200 / 1000 | 0.8306 | −0.0193 | < 0.00001 |
| 100 / 500 | 0.4794 | −0.0202 | 0.00088 |
| 100 / 1500 | 0.3788 | −0.0224 | 0.00375 |

*Tabla 5. Sensibilidad de EXC a los umbrales, misma muestra y HAC5. Contrastes complementarios nominales, no una nueva familia confirmatoria. Fuentes: [tabla de sensibilidad EXC](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/reporte_final/principal/tabla_07_sensibilidad_EXC.csv) y [Wald complementarios](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/complementarios/estimacion/wald_complementarios.csv).*

![Sensibilidad de los parámetros a los umbrales](../resultados/reporte_final/principal/figuras/sensibilidad_umbrales.png)

*Figura 8. Sensibilidad de las estimaciones físicas a cambios de un umbral a la vez. En la leyenda, D y A seguidas de un número indican el umbral en nT de Dst y de AE. Elaboración del proyecto.*

El caso de EXC es revelador. Al reducir el umbral Dst de 100 a 50 nT, la pendiente estimada baja de 0.5202 a 0.0567 puntos porcentuales por 100 nT y el p nominal del Wald pasa de 0.00155 a 0.94560. Si lo elevamos hasta 200 nT, la pendiente aumenta, pero se concentra en aún menos bloques. La sensibilidad es evidencia de que la conclusión no es robusta a la definición operativa del régimen. No sustituimos el umbral principal por uno que produzca mayor significancia ni tratamos los resultados nominales complementarios como hallazgos confirmatorios. En el conjunto, siete de las 18 gammas cambian de signo en alguna de las alternativas.

### 10.2 Sensibilidad de la inferencia a la covarianza

Las estimaciones puntuales son las mismas al variar la matriz de covarianza. La sensibilidad de sus errores estándar a HC1, HAC10 y HAC20 es moderada en comparación con la sensibilidad observada a los umbrales. Para EXC, los p nominales del Wald bajo HC1, HAC5, HAC10 y HAC20 son aproximadamente 0.00341, 0.00155, 0.00121 y 0.00100. Este resultado no permite elegir un rezago como óptimo, pero indica que el hallazgo conjunto principal no depende exclusivamente del valor concreto $L=5$ dentro del rango probado.

![Sensibilidad a la covarianza](../resultados/reporte_final/principal/figuras/sensibilidad_covarianzas.png)

*Figura 9. Comparaciones de incertidumbre bajo HC1 y HAC con diferentes anchos de banda. Elaboración del proyecto.*

### 10.3 Influencia y concentración

Evaluamos leverage del diseño antes de estimar y, después, residuos studentizados, distancia de Cook, DFFITS y DFBETAS. Las escalas clásicas de estos diagnósticos tienen supuestos propios; las usamos descriptivamente y no como contrastes robustos o reglas automáticas de exclusión. Observaciones de intensidad extrema pueden ser precisamente las que aportan información sobre el mecanismo propuesto.

Preseleccionamos para cada empresa los tres bloques con mayor suma de $Z^2$ de cada bisagra, usando sólo los regresores físicos y antes de consultar la estimación. Se retiró cada bloque por separado, conservando umbrales y distancias originales de las sesiones, sin acumular exclusiones ni modificar la muestra principal. Para EXC, en estas exclusiones diagnósticas las gammas Dst se mantuvieron aproximadamente entre 0.4947 y 0.5680 y las AE entre −0.0634 y −0.0318. En otras empresas se observaron cambios de signo, entre ellas IRDM y TRMB para Dst. La influencia de observaciones y bloques y la sensibilidad a umbrales son dos problemas distintos: incluso si una pendiente conserva su signo al retirar bloques individuales, no por ello es estable frente a una especificación diferente.

Decidimos mantener EXC en la muestra final por la justificación documental y financiera preexistente. Excluirla por su fragilidad inferencial posterior habría sido una decisión dependiente de resultados. Su caso pone de manifiesto por qué es importante evaluar la disponibilidad efectiva de variación, la concentración y las decisiones metodológicas, más allá de un coeficiente y su valor p.

### 10.4 Residuos: normalidad, dependencia y volatilidad

Los diagnósticos de residuos incluyen distribución, gráficos cuantiles, evolución temporal, autocorrelación de residuos y cuadrados, y pruebas auxiliares. Al nivel nominal del 5%, Jarque–Bera rechaza normalidad en las nueve empresas; Koenker–Breusch–Pagan y Breusch–Godfrey de cinco rezagos rechazan en cuatro cada uno, y ARCH(5) rechaza en ocho. Estas pruebas, con sus supuestos y referencias asintóticas específicas, no constituyen una familia confirmatoria adicional y no demuestran por sí solas la forma exacta de la distribución o exogeneidad. Los patrones son compatibles con colas pesadas y volatilidad condicional variable; no prueban que existan momentos infinitos ni invalidan automáticamente MCO como proyección.

![Diagnóstico residual de EXC](../resultados/reporte_final/principal/figuras/residuos_EXC.png)

*Figura 10. Diagnóstico de residuos de EXC. Elaboración del proyecto. La [tabla de pruebas residuales](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/resultados/reporte_final/principal/tabla_08_diagnosticos_residuales.csv) y los complementos conservan los resultados por empresa.*

La correlación contemporánea de los residuos sobre fechas comunes varía entre parejas. Por ejemplo, HAL y SLB presentan una correlación cercana a 0.704. Esta dependencia es coherente con la posibilidad de que SPY no capture todos los factores comunes, especialmente los sectoriales. No la interpretamos como identificación de un factor concreto ni como prueba de sesgo de las pendientes físicas. Sería razonable investigar benchmarks sectoriales y modelos de factores apropiados antes de cambiar la estructura financiera.

![Dependencia contemporánea de residuos](../resultados/reporte_final/principal/figuras/dependencia_contemporanea.png)

*Figura 11. Correlaciones residuales entre empresas sobre fechas de observación comunes. Elaboración del proyecto.*

## 11. Verificación independiente y reproducibilidad

Separamos la verificación del cálculo de la validez de los supuestos estadísticos. Comprobamos la agregación física por dos implementaciones, la reconstrucción de rendimientos desde precios originales, las cardinalidades de las uniones, los recortes y las huellas de adquisición. Contrastamos la solución MCO QR con SVD y una implementación estándar, la suma de residuos y su ortogonalidad respecto al diseño. Para HAC se verificaron las covarianzas con implementación estándar en casos contiguos y referencias alternativas basadas en las distancias reales de sesiones, incluidos ejemplos sintéticos con huecos. También se contrastó Holm y se verificaron simetría y positividad semidefinida dentro de tolerancias numéricas.

El flujo definitivo completo se reconstruyó en una carpeta nueva, desde los originales financieros y sin productos financieros previos. Se aprobaron **102 pruebas**, y 96 de 97 productos comparados conservaron idéntica huella SHA-256; el único cambio correspondió a una frase documental del reporte técnico, no a una diferencia numérica. Los máximos de la verificación alternativa fueron $9.99\times10^{-15}$ al contrastar QR/SVD y $1.55\times10^{-15}$ en la covarianza HAC independiente sobre muestras reales. Estas comprobaciones sustentan la confianza en la implementación, pero no validan causalidad ni la pertinencia económica de los umbrales.

Esa reconstrucción se realizó en la misma computadora y reutilizó los paquetes instalados. La repetimos después en otra computadora, con Linux y Python 3.10.12, instalando las dependencias desde cero y partiendo de los mismos originales. Se aprobaron de nuevo las 102 pruebas. Las 67 tablas comparadas coincidieron: 36 con huella idéntica y 31 dentro de tolerancias numéricas (relativa $10^{-10}$ y absoluta $10^{-12}$), por diferencias de redondeo entre procesadores. Las 28 figuras fueron idénticas píxel por píxel. El calendario provisional de la etapa exploratoria, que exige la versión 4.13.1 de exchange_calendars, no se regeneró en ninguna de las dos pruebas: sus productos, conservados en el repositorio, sirven sólo como referencia del diagnóstico y no como datos de la estimación. El registro de la selección empresarial conserva la huella de una versión anterior de su documento de criterios; la diferencia está documentada y la selección es la misma. La repetibilidad numérica no equivale a una validación independiente de los supuestos.

La [guía de reproducción](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/reproducibilidad_entrega_final.md) detalla los comandos y el [índice técnico de evidencia](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/docs/evidencia_reporte_final.pdf) relaciona cada resultado con su origen. Las tablas y figuras se organizan en [la carpeta de resultados](https://github.com/Mata13/Proyecto_Final_Econometria_I/tree/master/resultados/reporte_final/). La reproducción depende de los originales financieros autorizados y de las [versiones exactas de los paquetes](https://github.com/Mata13/Proyecto_Final_Econometria_I/blob/master/requirements.txt).

## 12. Limitaciones y extensiones

El proyecto se diseñó como una primera aproximación empírica. Las simplificaciones no fueron escogidas porque supusiéramos que los mecanismos omitidos carecen de importancia, sino porque nos permitieron formular una pregunta contrastable con los datos y el tiempo disponibles.

| Decisión de esta versión | Qué permite | Qué limita y qué extensión sería valiosa |
|---|---|---|
| Dst y AE globales | Trabajar con dos indicadores continuos completos y físicamente complementarios | Medir exposición local, campo geoeléctrico, TEC, densidad atmosférica o dosis por infraestructura. |
| Extremos entre cierres | Alinear la intensidad con el periodo financiero | Incorporar duración, acumulación intensidad–duración, activación/recuperación, y datos intradía. |
| Bisagras con cortes fijos | Aproximar la plausibilidad de exposición sin seleccionar únicamente casos famosos | Explorar funciones no lineales y umbrales físicamente específicos, propagando su incertidumbre y evitando selección por significancia. |
| Media contemporánea | Pregunta clara y estimable vía MCO | Estudiar anticipación, efectos rezagados o acumulados, volumen, volatilidad y riesgo de cola mediante preguntas distintas. |
| SPY único y beta constante | Control general de mercado y comparación entre firmas | Incorporar benchmarks sectoriales, factores específicos y betas dependientes del tiempo; reconocer que SPY también puede absorber respuesta común. |
| Ecuaciones independientes, tramos no balanceados | Conservar datos y heterogeneidad | Evaluar sistemas o modelos jerárquicos con dependencia transversal y posibles exposiciones diferenciales, sin absorber automáticamente el regresor físico común. |
| HAC y Holm | Inferencia robusta y protección ante multiplicidad dentro de las familias | Investigar incertidumbre con pocos bloques, dependencia temporal más larga y métodos apropiados para la estructura de perturbaciones. |

Priorizaríamos enriquecer primero la especificación financiera. La sensibilidad al mercado puede variar con las condiciones económicas, y los residuos muestran estructuras que la versión actual no representa. Una beta móvil o un modelo de coeficientes dependientes del régimen de mercado, en combinación con benchmarks sectoriales, permitiría distinguir mejor los movimientos financieros comunes de los de interés. Una especificación de volatilidad condicional, potencialmente GARCH con innovaciones de colas pesadas, permitiría estudiar si la varianza responde a la actividad física o mejorar la descripción de la incertidumbre residual, según la pregunta planteada. Es importante distinguir estos propósitos: modelar la volatilidad como componente de error no equivale a investigar un efecto físico sobre la volatilidad.

También sería posible descomponer las series financieras mediante modelos temporales y utilizar innovaciones como insumo de una segunda etapa, tratando adecuadamente la incertidumbre que genera dicha estimación. Del lado físico, medidas locales, acumuladas o que distingan las fases podrían recuperar información perdida al tomar extremos. Datos intradiarios permitirían alinear de manera más rica la difusión de información y las respuestas de los precios. No consideramos estas extensiones como una búsqueda retrospectiva de significancia para la misma especificación, sino como nuevas preguntas que deben formularse con claridad, con sus propios datos, hipótesis y reglas previas de evaluación.

## 13. Conclusiones

Comenzamos con la hipótesis de que perturbaciones geomagnéticas pueden alcanzar el sistema financiero mediante afectaciones operativas o cambios en expectativas sobre tecnologías susceptibles. La revisión documental respaldó varios mecanismos físicos, pero también mostró que identificar una afectación no equivale a establecer una pérdida empresarial o una reacción bursátil. Esta distinción fue determinante para definir el universo de empresas y abandonar la selección exclusiva de tormentas severas y eventos con afectación registrada.

La pregunta que finalmente abordamos fue más estrecha: si, con los datos disponibles y una representación continua por regímenes de intensidad, existe evidencia de asociación contemporánea en media condicional una vez considerado el rendimiento general del mercado. Encontramos que la construcción y estimación del modelo eran algebraicamente viables y que las dos variables físicas aportaban variación separable, aunque el soporte activo era desigual y concentrado.

Los 18 contrastes físicos individuales de la especificación principal no rechazaron al nivel familiar del 5%. El contraste conjunto secundario de EXC produjo una señal estadísticamente significativa (p Holm 0.0139), pero fue sensible a la elección del umbral Dst. El incremento en ajuste global fue pequeño. En consecuencia, no contamos con respaldo suficiente para afirmar una asociación contemporánea robusta bajo el modelo por regímenes en las empresas seleccionadas. Tampoco establecemos que la actividad geomagnética carezca de efectos financieros: los intervalos, la información limitada de algunos tramos, las posibilidades de anticipación, dinámica y efectos sobre volatilidad, y las omisiones de la representación física y financiera impiden esa interpretación.

Consideramos que el valor del trabajo consiste tanto en el resultado empírico como en haber construido, diagnosticado y verificado una primera especificación desde un mecanismo conceptual y fuentes heterogéneas. La experiencia permitió identificar concretamente qué debemos mejorar para profundizar en la pregunta. Una conclusión negativa o incierta bajo una especificación bien delimitada constituye información para orientar el siguiente proceso de modelado, no una razón para ajustar retrospectivamente las decisiones hasta obtener una asociación significativa.

## 14. Referencias

Borovsky, J. E., y Shprits, Y. Y. (2017). Is the Dst index sufficient to define all geospace storms? *Journal of Geophysical Research: Space Physics, 122*(11), 11543–11547. https://doi.org/10.1002/2017JA024679 [Copia de acceso abierto](https://gfzpublic.gfz.de/rest/items/item_2824936_6/component/file_2875910/content)

Boteler, D. H. (2019). A 21st century view of the March 1989 magnetic storm. *Space Weather, 17*(10), 1427–1441. https://doi.org/10.1029/2019SW002278

Deere & Company. (2024). *Form 10-K, fiscal year ended October 27, 2024*. SEC EDGAR. https://www.sec.gov/Archives/edgar/data/315189/000155837024016169/de-20241027x10k.htm

Dimmock, A. P., Lanabere, V., Johlander, A., Rosenqvist, L., Yordanova, E., Buchert, S., Molenkamp, S., y Setréus, J. (2024). Investigating the trip of a transformer in Sweden during the 24 April 2023 storm. *Space Weather, 22*(11), e2024SW003948. https://doi.org/10.1029/2024SW003948

Exelon Corporation. (2025). *Form 10-K, fiscal year ended December 31, 2024*. SEC EDGAR. https://www.sec.gov/Archives/edgar/data/27879/000110935725000043/exc-20241231.htm

Fang, T.-W., Kubaryk, A., Goldstein, D., Li, Z., Fuller-Rowell, T., Millward, G., Singer, H. J., Steenburgh, R., Westerman, S., y Babcock, E. (2022). Space weather environment during the SpaceX Starlink satellite loss in February 2022. *Space Weather, 20*(11), e2022SW003193. https://doi.org/10.1029/2022SW003193 [Registro en NOAA](https://repository.library.noaa.gov/view/noaa/53091)

Federal Aviation Administration. (2004). *WAAS performance analysis report, Report #7* (octubre–diciembre de 2003). William J. Hughes Technical Center. https://www.nstb.tc.faa.gov/reports/waaspan7.pdf

Federal Aviation Administration. (2024). *DR 170: Iono activity October 10–11, 2024*. https://www.nstb.tc.faa.gov/Discrepancy%20Reports%20PDF/DR%20170%20Iono%20Activity%20October%2010-11%202024.pdf

Foundation for Resilient Societies. (2013). *Comments of the Foundation for Resilient Societies* (FERC, Docket RM12-22-000). https://www.resilientsocieties.org/uploads/5/4/0/0/54008795/20130502-5065_28365332_.pdf

Fuller, S. L., y Zimmerman, S. (2024, 15 de mayo). Geomagnetic storm scrambles tractor navigation systems. *Agriculture Dive*. https://www.agriculturedive.com/news/geomagnetic-storm-scrambles-tractor-navigation-systems/716175/

Globalstar, Inc. (2026). *Form 10-K, fiscal year ended December 31, 2025*. SEC EDGAR. https://www.sec.gov/Archives/edgar/data/1366868/000136686826000012/gsat-20251231.htm

Gonzalez, W. D., Joselyn, J. A., Kamide, Y., Kroehl, H. W., Rostoker, G., Tsurutani, B. T., y Vasyliunas, V. M. (1994). What is a geomagnetic storm? *Journal of Geophysical Research: Space Physics, 99*(A4), 5771–5792. https://doi.org/10.1029/93JA02867

Halliburton. (s. f.). *Operator eliminated NPT and maintained well plan trajectory*. https://www.halliburton.com/en/resources/operator-eliminated-npt-maintained-well-plan-trajectory

Hydro-Québec. (s. f.). *In March 1989, Québec experienced a blackout caused by a solar storm*. https://hydroquebec.com/learning/notions-de-base/tempete-mars-1989.html

Iridium Communications Inc. (2026). *Form 10-K, fiscal year ended December 31, 2025*. SEC EDGAR. https://www.sec.gov/Archives/edgar/data/1418819/000141881926000009/irdm-20251231.htm

King, J. H., y Papitashvili, N. E. (2005). Solar wind spatial scales in and comparisons of hourly Wind and ACE plasma and magnetic field data. *Journal of Geophysical Research: Space Physics, 110*(A2), A02104. https://doi.org/10.1029/2004JA010649

Lam, H.-L., Boteler, D. H., Burlton, B., y Evans, J. (2012). Anik-E1 and E2 satellite failures of January 1994 revisited. *Space Weather, 10*(10), S10003. https://doi.org/10.1029/2012SW000811

Loewe, C. A., y Prölss, G. W. (1997). Classification and mean behavior of magnetic storms. *Journal of Geophysical Research: Space Physics, 102*(A7), 14209–14213. https://doi.org/10.1029/96JA04020

Love, J., y Rigler, E. (2015). *March 17, 2015 magnetic disturbance*. U.S. Geological Survey. https://www.usgs.gov/programs/geomagnetism/science/march-17-2015-magnetic-disturbance

NASA Space Physics Data Facility. (s. f.). *OMNIWeb data documentation*. https://omniweb.gsfc.nasa.gov/html/ow_data.html

NOAA National Environmental Satellite, Data, and Information Service. (2025, 19 de febrero). *Safeguarding satellites: How NOAA monitors space weather to prevent disruptions*. https://www.nesdis.noaa.gov/news/safeguarding-satellites-how-noaa-monitors-space-weather-prevent-disruptions

NOAA Space Weather Prediction Center. (s. f.-a). *Coronal mass ejections*. https://www.spaceweather.gov/phenomena/coronal-mass-ejections

NOAA Space Weather Prediction Center. (s. f.-b). *Geomagnetic storms*. https://www.spaceweather.gov/phenomena/geomagnetic-storms

NOAA Space Weather Prediction Center. (s. f.-c). *NOAA space weather scales*. https://www.spaceweather.gov/noaa-scales-explanation

NOAA Space Weather Prediction Center. (s. f.-d). *Electric power transmission*. https://www.spaceweather.gov/impacts/electric-power-transmission

PJM Interconnection. (2024, 10 de octubre). *PJM issues geomagnetic disturbance warning* (actualizado el 11 de octubre). PJM Inside Lines. https://insidelines.pjm.com/pjm-issues-geomagnetic-disturbance-warning/

Public Service Enterprise Group. (2003). *Form 10-K, fiscal year ended December 31, 2002*. SEC EDGAR. https://www.sec.gov/Archives/edgar/data/1158659/000120677403000082/d1200010k.htm

Pulkkinen, A., Lindahl, S., Viljanen, A., y Pirjola, R. (2005). Geomagnetic storm of 29–31 October 2003: Geomagnetically induced currents and their relation to problems in the Swedish high-voltage power transmission system. *Space Weather, 3*(8). https://doi.org/10.1029/2004SW000123

Raytheon Intelligence & Space. (2022, 14 de septiembre). *FAA awards Raytheon Intelligence & Space contract to modernize WAAS*. https://raytheon.mediaroom.com/2022-09-14-FAA-awards-Raytheon-Intelligence-Space-contract-to-modernize-WAAS

Reay, S. J., Allen, W., Baillie, O., Bowe, J., Clarke, E., Lesur, V., y Macmillan, S. (2005). Space weather effects on drilling accuracy in the North Sea. *Annales Geophysicae, 23*(9), 3081–3088. https://angeo.copernicus.org/articles/23/3081/2005/

SLB. (2026). *Form 10-K, fiscal year ended December 31, 2025*. SEC EDGAR. https://www.sec.gov/Archives/edgar/data/87347/000119312526021017/slb-20251231.htm

Transpower. (2024, 13 de mayo). *Transpower restores electricity transmission circuits after solar storm subsides*. https://www.transpower.co.nz/news/transpower-restores-electricity-transmission-circuits-after-solar-storm-subsides

Trimble Navigation Limited. (1998). *Form 10-K, fiscal year 1997*. SEC EDGAR. https://www.sec.gov/Archives/edgar/data/864749/0000864749-98-000004.txt

U.S. House of Representatives. (2003, 30 de octubre). *What is space weather and who should forecast it?* (Hearing, Serial No. 108-31; testimonio de H. P. Krakowski, United Airlines). GovInfo. https://www.govinfo.gov/content/pkg/CHRG-108hhrg90161/html/CHRG-108hhrg90161.htm

U.S. Nuclear Regulatory Commission. (2012, 18 de diciembre). Long-term cooling and unattended water makeup of spent fuel pools. *Federal Register, 77*(243), 74788–74798. https://www.govinfo.gov/content/pkg/FR-2012-12-18/html/2012-30452.htm

Viljanen, A., Koistinen, A., Pajunpää, K., Pirjola, R., Posio, P., y Pulkkinen, A. (2010). Recordings of geomagnetically induced currents in the Finnish natural gas pipeline: Summary of an 11-year period. *Geophysica, 46*(1–2), 59–67. https://www.geophysica.fi/pdf/geophysica_2010_46_1-2_059_viljanen.pdf

World Data Center for Geomagnetism, Kyoto. (s. f.-a). *AE index: Description*. https://wdc.kugi.kyoto-u.ac.jp/aedir/ae2/onAEindex.html

World Data Center for Geomagnetism, Kyoto. (s. f.-b). *Dst index: Description*. https://wdc.kugi.kyoto-u.ac.jp/dstdir/dst2/onDstindex.html
