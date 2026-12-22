# Investigación documental complementaria: afectaciones durante 15 episodios de clima espacial

> **Adición documental de cierre:** [fe de erratas de CTRL-2001-11-24](../../fe_erratas_CTRL-2001-11-24.md). La fuente S02 de este inventario también registra para el 24 de noviembre de 2001 una GIC máxima de 89.9 A y disparo de filtros del compensador estático de Chester. No se regeneran las tablas históricas de esta investigación ni el catálogo; el episodio no debe presentarse como ausencia de afectación.

**Proyecto:** Econometría I — actividad geomagnética y consecuencias financieras.  
**Fecha de corte y consulta:** 2026-12-16.  
**Alcance:** investigación documental y preevaluación de datos; no constituye selección de muestra ni análisis de rendimientos.

## 1. Resumen de hallazgos

Se localizaron 46 registros documentales correspondientes a los 15 episodios físicos, que incluyen mediciones de infraestructura, incidentes operativos, degradaciones de servicios, avisos, mitigaciones y casos de atribución incierta. No son 46 tormentas ni 46 pérdidas económicas independientes. Los registros se vincularon mediante 31 relaciones entidad–evento(s)–candidato y 37 combinaciones candidato–evento; 16 identificadores de posibles emisores o sucesores (incluido CGN, expresamente no elegible para 2004 y distintas identidades históricas de compañías relacionadas). La evidencia técnica existe para los 15 eventos, pero no permite identificar a una empresa con un incidente bursátil propio para todos ellos.

Los hallazgos de mayor interés para delimitar el proyecto son:

- **Red eléctrica:** Central Maine Power (CMP) registró el disparo de capacitores en mayo de 1998 y problemas en filtros de un compensador estático en abril de 2000. Los registros de CMP incluyen también tormentas con GIC elevada pero sin impacto conocido. Esto sustenta una hipótesis física y aporta contrastes útiles, sin demostrar pérdida financiera. La sociedad pertinente cambia antes y después de las reorganizaciones de 1998 y 2000. [S02](#s02) [S43](#s43) [S44](#s44)
- **Gasoductos:** Gasum, en Finlandia, cuenta con medidas repetidas de corrientes inducidas en una misma instalación para septiembre de 2000, marzo de 2001, noviembre de 2003 y noviembre de 2004. Sus accionistas históricos Fortum y Gazprom son vínculos de propiedad minoritaria, no matrices ni equivalentes al activo afectado. Enbridge es un comparable potencial, no una empresa afectada por estos sucesos. [S11](#s11) [S12](#s12) [S46](#s46) [S47](#s47) [S48](#s48) [S89](#s89)
- **Ferrocarriles:** documentación de falsas ocupaciones de vía en Rusia durante varios eventos de 2000–2005. La infraestructura aporta un mecanismo adicional; no se identificó un equity histórico directamente utilizable ni un comparable regional suficientemente sustentado. [S06](#s06) [S08](#s08) [S09](#s09) [S50](#s50)
- **Navegación y aviación:** en noviembre de 2003, marzo de 2015, agosto y octubre de 2024, noviembre de 2025 y enero de 2026 existen reportes de WAAS de reducción de disponibilidad de determinados servicios de aproximación. Esto es distinto de un fallo general de GPS. Raytheon (RTN histórico) y RTX son proveedores documentados; no se demuestran pérdidas empresariales ni cancelaciones de aerolíneas. [S15](#s15) [S19](#s19) [S23](#s23) [S26](#s26) [S33](#s33) [S36](#s36) [S54](#s54) [S55](#s55) [S56](#s56)
- **Lanzamientos y satélites:** en octubre de 2024 se estudió una reentrada Starlink con atribución tentativa. En noviembre de 2025 un lanzamiento de Blue Origin se aplazó un día por clima espacial; Rocket Lab fabricó las sondas de esa misma misión. Es una relación contractual mucho más concreta que un índice sectorial, aunque no se ha documentado un perjuicio propio de Rocket Lab. [S28](#s28) [S29](#s29) [S30](#s30) [S31](#s31) [S82](#s82)
- **Nuevos candidatos técnicos:** Trimble ya vendía productos GPS en 1998; su documentación histórica permite motivar un estudio de dependencia tecnológica sin afirmar que sus equipos concretos fallaron en esos eventos. Schlumberger (SLB) tiene un vínculo con la medición de declinación magnética para perforación direccional en Alaska, no un incidente de pozo documentado. [S100](#s100) [S101](#s101) [S102](#s102) [S21](#s21)

No se localizó en las fuentes consultadas una pérdida monetaria específica y verificable atribuida a los eventos para alguno de los candidatos; tampoco se estableció el signo de un retorno esperado. Los únicos ejemplos de precios bursátiles puntualmente comprobados corresponden a filas indexadas de RKLB (12 y 13 de noviembre de 2025) y un cierre de RTX (12 de noviembre de 2025). Ninguna ventana completa de estimación o evento ha sido comprobada. [S68](#s68) [S90](#s90)

## 2. Enfoque, definiciones y límites

Se efectuaron búsquedas dirigidas por fecha, nombres o cronología de tormentas, mecanismo, operador, archivos gubernamentales y corporativos y proveedores de datos. Se retuvieron hallazgos con soporte identificable y casos de ausencia de fallo o incertidumbre. La investigación no es una revisión sistemática exhaustiva: parte de los documentos se consultó a través de resúmenes, extractos indexados o referencias secundarias, lo que se identifica en la bibliografía. Las afirmaciones más granulares de esas fuentes requieren comprobación contra el original antes de publicación académica. No se descargaron las series físicas, operativas ni financieras completas.

El identificador de evento se toma de los 15 registros OMNI proporcionados, no se recalculó Dst. E04 y E13 abarcan dos días y se usa la fecha del mínimo como clave. Los valores publicados en distintas fuentes pueden diferir por procedencia, versión preliminar o definitiva, definición de mínimo, zona horaria y resolución; no se armonizan aquí. Por ejemplo, la cronología preliminar de NASA para septiembre de 1998 y el registro USGS para agosto de 2024 no deben sustituir automáticamente el Dst de OMNI. La serie compleja de noviembre de 2004 contiene varias intensificaciones; no se asignan todos los registros al mínimo del día 8. La tormenta Halloween de octubre de 2003 no es el evento de noviembre de 2003. [S81](#s81) [S76](#s76) [S16](#s16) [S94](#s94)

### 2.1 Clasificación y criterio de atribución

- **A**: experiencia operativa, medición en la propia infraestructura, mitigación o afectación documentada de la entidad. Una categoría A puede representar una intervención preventiva sin daño (PJM) o una medición con ausencia de impacto reportado (CMP). No equivale a una pérdida.
- **B**: evidencia científico-técnica de susceptibilidad, observación de tecnología o mecanismo.
- **C**: reconocimiento corporativo de dependencia o riesgo; se distingue la fecha de ese reconocimiento del evento.
- **D**: exposición inferida o relación con un activo, operador, mercado o tecnología. Cuando se conoce un vínculo contractual o accionarial se explicita, sin inferir que haya habido una pérdida.

La calidad de fuente (primaria, científica, corporativa, secundaria, extracto) está en la bibliografía; la confianza de atribución física es independiente de A–D. Alta significa soporte directo de la medición, acción o mecanismo, no identificación causal de impacto económico. Media implica inferencia, detalle insuficiente o concurrencia de fenómenos. Las observaciones con causa alternativa se preservan sin imputar la tormenta.

G, R y S no son intercambiables: las tormentas geomagnéticas inducen campos eléctricos y corrientes, y perturban la ionosfera o densidad termosférica; las fulguraciones pueden causar interrupciones radioeléctricas y las tormentas de partículas energéticas afectan electrónica y operaciones espaciales. Dst caracteriza la perturbación del campo a gran escala, no el GIC, dB/dt local, la conductividad terrestre, el centelleo ni el arrastre que experimenta un activo individual. [S72](#s72) [S99](#s99) [S16](#s16) [S20](#s20)

### 2.2 Implicación estructural para econometría

El canal que interesa es **perturbación física → susceptibilidad localizada → degradación/mitigación de proceso → exposición económica del emisor → información disponible → posible revisión de valor/riesgo**. Los eslabones no son equivalentes. Una empresa con tecnología susceptible puede no verse afectada, mitigar el impacto o beneficiarse por demanda de equipos. Una pérdida operativa puede ser irrelevante para el valor de una matriz diversificada. Un evento físico retrospectivamente medido no implica información pública contemporánea: separar tiempo físico, tiempo operativo y tiempo de divulgación evita utilizar datos futuros como señal.

## 3. Registro de episodios físicos suministrado

| ID | Fecha del mínimo (UTC) | Dst (nT) | Hora del mínimo UTC | Ventana física disponible | Registros documentales |
| --- | --- | --- | --- | --- | --- |
| E01 | 1998-05-04 | -205 | 1998-05-04 05:00 | 1998-05-02 a 1998-05-06 | 2 |
| E02 | 1998-09-25 | -207 | 1998-09-25 09:00 | 1998-09-23 a 1998-09-27 | 1 |
| E03 | 1999-10-22 | -237 | 1999-10-22 06:00 | 1999-10-20 a 1999-10-24 | 3 |
| E04 | 2000-04-07 | -292 | 2000-04-07 00:00 | 2000-04-04 a 2000-04-08 | 5 |
| E05 | 2000-08-12 | -234 | 2000-08-12 09:00 | 2000-08-10 a 2000-08-14 | 1 |
| E06 | 2000-09-17 | -201 | 2000-09-17 23:00 | 2000-09-15 a 2000-09-19 | 2 |
| E07 | 2001-03-31 | -387 | 2001-03-31 08:00 | 2001-03-29 a 2001-04-02 | 5 |
| E08 | 2003-11-20 | -422 | 2003-11-20 20:00 | 2003-11-18 a 2003-11-23 | 4 |
| E09 | 2004-11-08 | -374 | 2004-11-08 06:00 | 2004-11-06 a 2004-11-10 | 7 |
| E10 | 2005-05-15 | -247 | 2005-05-15 08:00 | 2005-05-13 a 2005-05-17 | 3 |
| E11 | 2015-03-17 | -234 | 2015-03-17 22:00 | 2015-03-15 a 2015-03-19 | 3 |
| E12 | 2024-08-12 | -188 | 2024-08-12 16:00 | 2024-08-10 a 2024-08-14 | 1 |
| E13 | 2024-10-11 | -333 | 2024-10-11 01:00 | 2024-10-07 a 2024-10-13 | 4 |
| E14 | 2025-11-12 | -217 | 2025-11-12 04:00 | 2025-11-10 a 2025-11-14 | 4 |
| E15 | 2026-01-20 | -236 | 2026-01-20 16:00 | 2026-01-18 a 2026-01-22 | 1 |

## 4. Inventario de afectaciones y observaciones

Una fila corresponde a un registro documental de impacto, degradación, medición, mitigación o control negativo; algunos agrupan intervalos disjuntos del mismo fenómeno. No son conteos de fallos independientes. Las fechas de divulgación son las de la fuente conocida o la primera noticia localizada; cuando la publicación original no se identificó, no deben usarse como momento inicial de información de mercado. El CSV incluye identificación, fechas de inicio/fin y URL.

| Registro / evento | Intervalo UTC | Divulgación conocida | Entidad / sector / ubicación | Fenómeno y tipo de registro | Hallazgo | Consecuencia económica | Clase / confianza / limitación / fuentes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| I01 / E01 | 1998-05-04 — 1998-05-04 | 2013 | CMP; Electricidad; Orrington, Maine, EE. UU. | Geomagnética; GIC; incidente operativo | Disparo de dos bancos de capacitores; el máximo GIC registrado por CMP en el episodio fue 74.3 A. | Costos no publicados; potencial reducción de soporte reactivo. | A; Alta; Datos empresariales retrospectivos reproducidos por tercero; no confundir medición de Chester con sitio del disparo. [S02](#s02) [S03](#s03) |
| I02 / E01 | 1998-05-04 — 1998-05-04 | 2021 | NSPI; Electricidad; Nueva Escocia, Canadá | Geomagnética; GIC; medición sin fallo acreditado | GIC cercano a 70 A medido en la red; informe no encontró efectos operativos reportados. | No hay pérdida reportada. | A; Alta; No implica interrupción ni daño; divulgación original desconocida. [S01](#s01) |
| I03 / E02 | 1998-09-25 — 1998-09-25 | sin fecha verificada | GPSNET; GNSS; Redes de observación | Geomagnética; perturbación plasma/ionosfera; medición técnica | Descenso de densidad plasmasférica y de TEC deducido de mediciones GPS. | No cuantificada. | B; Alta para perturbación física; No se demuestra pérdida de servicio ni empresa afectada; cronología NASA preliminar. [S04](#s04) [S81](#s81) |
| I04 / E03 | 1999-10-21 — 1999-10-22 | 2021 | NSPI; Electricidad; Hopewell, Onslow, Woodbine, Nueva Escocia | Geomagnética; GIC; medición sin fallo acreditado | Corrientes medidas en tres sitios de Nova Scotia Power, inferiores a 50 A en el informe. | No reportada. | A; Alta; No constituye daño operativo; GIC y campo local dependen de geología. [S01](#s01) |
| I05 / E03 | 1999-10-21 — 1999-10-22 | 2021 | HQ; Electricidad; Québec, Canadá | Geomagnética; armónicos/asimetría; medición técnica | Variación de asimetría/armónicos medida en Hydro-Québec durante el episodio. | No reportada. | A; Alta; No se encontró corte o daño; gráfico agregado. [S01](#s01) |
| I06 / E03 | 1999-10-22 01:20 (UTC) — 1999-10-22 04:40 (segundo inicio) | 2001-12-01 | GPSNET; GNSS y comunicaciones; Hanscom, Massachusetts; redes GPS | Geomagnética; ionosfera; medición técnica | Se observaron centelleos a 250 MHz y descenso rápido de TEC; análisis de retrasos ionosféricos y GIVE. | No reportada. | B; Alta; No equivale a pérdida operacional de WAAS (no estaba operativo como servicio inicial en 1999). [S05](#s05) |
| I07 / E04 | 2000-04-06 — 2000-04-06 | 2013 | CMP; Electricidad; Maine, EE. UU. | Geomagnética; GIC; incidente operativo | Disparo de filtros del compensador estático; reportes de UPS de clientes con mal funcionamiento en zonas costeras; máximo GIC 81.7 A. | Costos no informados; posible deterioro de calidad de suministro. | A; Alta; Registro CMP reproducido retrospectivamente; sin duración de interrupción. [S02](#s02) |
| I08 / E04 | 2000-04-06 — 2000-04-07 | 2014 | HQ; Electricidad; Québec, Canadá | Geomagnética; GIC; incidente no especificado | Presentación FERC registra problemas múltiples en Hydro-Québec. | No reportada. | A; Media; Sin parte original o identificación de activo; no tratar como blackout. [S07](#s07) |
| I09 / E04 | 2000-04-06 — 2000-04-07 | 2014 | BPA; Electricidad; Noroeste EE. UU. | Geomagnética; GIC; incidente no especificado | Presentación FERC registra problemas múltiples en Bonneville. | No reportada. | A; Media; No identifica tipo de problema; necesita registros operativos. [S07](#s07) |
| I10 / E04 | 2000-04-06 17:47 — 2000-04-07 01:30 | 2010 | RAILPRE; Ferrocarril; Ferrocarril del norte, Rusia | Geomagnética; GIC; incidente operativo | Señales anómalas de bloqueo/ocupación por sistema de señalización. | Posible retraso; no se documenta costo ni pérdida de servicio final. | A; Media-alta; Horas de tabla secundaria, confirmar original; operator histórico no individualizado. [S06](#s06) [S08](#s08) [S09](#s09) [S10](#s10) |
| I11 / E04 | 2000-04-07 — 2000-04-07 | 2020 | GPSNET; GNSS; Red internacional de receptores | Geomagnética; ionosfera; medición técnica | Estudio de pérdida de seguimiento GPS registra GLGS máximo L2 de 0.86%. | No reportada. | B; Alta; Métrica estadística de receptores, no satélites averiados ni pérdidas comerciales. [S13](#s13) |
| I12 / E05 | 2000-08-12 — 2000-08-12 | 2020 | GPSNET; GNSS; Red internacional de receptores | Geomagnética; ionosfera; medición técnica | GLGS máximo L2 de 0.48% en 444 sitios de observación considerados. | No reportada. | B; Alta; No se identificó incidente operativo empresarial; excluir fallos con otras fechas. [S13](#s13) |
| I13 / E06 | 2000-09-17 — 2000-09-18 | 2010 | GASUM; Gasoductos; Mäntsälä, Finlandia | Geomagnética; GIC; medición técnica | 168 y 164 muestras de 10 s respectivamente con GIC absoluto superior a 5 A. | No hay pérdida reportada; potencial interferencia en protección catódica. | A; Alta; No representan incidentes independientes ni corrosión confirmada. [S11](#s11) [S12](#s12) |
| I14 / E06 | 2000-09-17 20:45 — 2000-09-18 01:00 | 2010 | RAILPRE; Ferrocarril; Ferrocarril del norte, Rusia | Geomagnética; GIC; incidente operativo | Señales de ocupación falsas durante el evento de septiembre. | No reportada. | A; Media-alta; Horas respaldadas por tabla secundaria; no atribuir retrasos concretos. [S08](#s08) [S09](#s09) [S10](#s10) |
| I15 / E07 | 2001-03-31 — 2001-03-31 | sin fecha verificada | NYGRID; Electricidad; Sureste del estado de Nueva York | Geomagnética; GIC; incidente operativo | Disparo temprano de un banco de capacitores en red regional. | No reportada. | A; Media-alta; Operador no confirmado; no adjudicar a Central Hudson por localización solamente. [S06](#s06) |
| I16 / E07 | 2001-03-31 03:05 — 2001-03-31 16:06 | 2010 | RAILPRE; Ferrocarril; Ferrocarril del norte, Rusia | Geomagnética; GIC; incidente operativo | Dos intervalos de falsas ocupaciones (03:05–06:30 y 15:05–16:06 UTC). | No reportada. | A; Media-alta; Intervalos disjuntos, horas según tabla secundaria. [S06](#s06) [S08](#s08) [S10](#s10) |
| I17 / E07 | 2001-03-31 — 2001-03-31 | 2010 | GASUM; Gasoductos; Mäntsälä, Finlandia | Geomagnética; GIC; medición técnica | 399 muestras de 10 s por encima de 5 A en valor absoluto. | No reportada. | A; Alta; Muestras de corriente, no fallos ni daños. [S11](#s11) [S12](#s12) |
| I18 / E07 | 2001-03-31 — 2001-03-31 | 2020 | GPSNET; GNSS; Red internacional | Geomagnética; ionosfera; medición técnica | Pérdida estadística GPS L2, máximo 1.46%. | No reportada. | B; Alta; No identifica usuarios comerciales. [S13](#s13) |
| I19 / E07 | 2001-03-30 — 2001-03-30 | 2013 | CMP; Electricidad; Maine, EE. UU. | Coincidencia temporal; causa alternativa; medición; fallo no atribuido | CMP registró 76.2 A; disparo de generador atribuido tentativamente a tarjeta de control defectuosa. | No reportada. | A; Baja para atribuir disparo; Conservar como control negativo de atribución, no como fallo geomagnético. [S02](#s02) |
| I20 / E08 | 2003-11-20 — 2003-11-22 | 2004-01-30 | FAA; Aviación/GNSS; EE. UU., red WAAS | Geomagnética; ionosfera; degradación de servicio | Indisponibilidad de aproximaciones LNAV/VNAV y LPV durante partes de los días. | No se documentan vuelos afectados ni costos. | A; Alta; Diferenciar servicio de aumento WAAS y GPS básico; no trasladar al Halloween de octubre. [S15](#s15) |
| I21 / E08 | 2003-11-20 — 2003-11-20 | 2010 | GASUM; Gasoductos; Mäntsälä, Finlandia | Geomagnética; GIC; medición técnica | 667 muestras de 10 s con GIC absoluto superior a 5 A. | No reportada. | A; Alta; No confundir con máximo de octubre de Halloween. [S11](#s11) [S12](#s12) |
| I22 / E08 | 2003-11-20 15:37 — 2003-11-20 22:40 | 2010 | RAILPOST; Ferrocarril; Ferrocarril del norte, Rusia | Geomagnética; GIC; incidente operativo | Señales de ocupación falsas en infraestructura ferroviaria. | No reportada. | A; Media-alta; Horas según tabla secundaria; instalaciones concretas no identificadas. [S08](#s08) [S09](#s09) [S10](#s10) |
| I23 / E08 | 2003-11-20 — 2003-11-20 | 2014 | GPSNET; GNSS; Red internacional | Geomagnética; ionosfera; medición técnica | Pérdida de seguimiento L1/L2 y perturbación de TEC; estudio muestra máximo LoL L1 cerca de 20 UTC. | No reportada. | B; Alta; Métricas de estudios distintos no deben sumarse ni compararse sin definiciones. [S13](#s13) [S14](#s14) |
| I24 / E09 | 2004-11-07 — 2004-11-10 | 2007 | GRIDANON; Electricidad; Europa, África, Norteamérica | Geomagnética; GIC; medición sin fallo acreditado | GIC en redes de distintas regiones sin magnitud suficiente para problemas reportados en el estudio. | No reportada. | B; Alta; Identidades y sitios anonimizados; no atribuir a operadores individuales. [S16](#s16) |
| I25 / E09 | 2004-11-07 — 2004-11-12 | 2007 | AUSPIPE; Gasoductos; Este de Australia | Geomagnética; GIC / potencial tubería-suelo; medición técnica | Potenciales anómalos en gasoducto durante serie de tormentas. | Sin costo reportado; posible distorsión de lecturas de corrosión e inspección adicional. | A; Alta; Operador no identificado; parte del período excede la ventana original. [S16](#s16) |
| I26 / E09 | 2004-11-07 — 2004-11-08 | 2008 | LINGAO; Nuclear/transmisión; Guangdong, China | Geomagnética; GIC; medición técnica | GIC del orden de 47 A en neutro de transformador de la central Ling'ao. | No reportada. | A; Alta; No se acredita indisponibilidad de unidad ni daño; segundo pico 9–10 noviembre distinto. [S17](#s17) [S18](#s18) |
| I27 / E09 | 2004-11-07 — 2004-11-10 | 2010 | GASUM; Gasoductos; Mäntsälä, Finlandia | Geomagnética; GIC; medición técnica | El 8 noviembre se registraron 833 muestras de 10 s mayores a 5 A en valor absoluto; actividad también 7, 9 y 10. | No reportada. | A; Alta; Serie compleja, no atribuir todo al Dst mínimo del 8. [S11](#s11) [S12](#s12) |
| I28 / E09 | 2004-11-08 — 2004-11-10 | 2010 | RAILPOST; Ferrocarril; Norte de Rusia | Geomagnética; GIC; incidente operativo | Múltiples intervalos de falsa ocupación de vía. | No reportada. | A; Alta; No se confirmó horario exacto en fuente primaria recuperada. [S06](#s06) [S08](#s08) [S09](#s09) |
| I29 / E09 | 2004-11-07 — 2004-11-10 | 2013 | CMP; Electricidad; Maine, EE. UU. | Geomagnética; GIC; medición sin fallo acreditado | CMP reportó máximo 88 A durante la serie, sin impacto conocido (nota 9 noviembre). | No reportada. | A; Alta; No asignar el máximo al 8 sin datos horarios. [S02](#s02) |
| I30 / E09 | 2004-11-08 — 2004-11-08 | 2020 | GPSNET; GNSS; Red internacional | Geomagnética; ionosfera; medición técnica | GLGS máximo L2 1.02% en el estudio. | No reportada. | B; Alta; No indica daño a satélites. [S13](#s13) |
| I31 / E10 | 2005-05-15 — 2005-05-15 | 2013 | CMP; Electricidad; Maine, EE. UU. | Geomagnética; GIC; medición sin fallo acreditado | GIC máximo 83.1 A, sin impacto conocido según CMP. | No reportada. | A; Alta; No implica interrupción. [S02](#s02) |
| I32 / E10 | 2005-05-15 — 2005-05-15 | 2010 | RAILPOST; Ferrocarril; Norte de Rusia | Geomagnética; GIC; incidente operativo | Evento incluido en tabla técnica de tormentas con anomalías de operación ferroviaria. | No reportada. | A; Media-alta; No se verificó hora ni tramo específico. [S08](#s08) [S09](#s09) |
| I33 / E10 | 2005-05-15 — 2005-05-15 | 2014 | GPSNET; GNSS; Red internacional | Geomagnética; ionosfera; medición técnica | Alteraciones de seguimiento GPS documentadas; GLGS máximo L2 0.44% en estudio de 2020. | No reportada. | B; Alta; Sin operador comercial individualizado. [S13](#s13) [S14](#s14) |
| I34 / E11 | 2015-03-17 — 2015-03-18 | 2015-04 | FAA; Aviación/GNSS; Alaska, Canadá y red WAAS | Geomagnética; ionosfera; degradación de servicio | Aumento de error ionosférico y reducción leve de disponibilidad LPV/LPV200, informe FAA. | No reportada. | A; Alta; No se acreditan desvíos ni cancelaciones de aerolíneas. [S19](#s19) [S92](#s92) |
| I35 / E11 | 2015-03-17 — 2015-03-17 | 2020 | TRANSPOWER; Electricidad; Isla Sur, Nueva Zelanda | Geomagnética; GIC; medición técnica | Medidas de corrientes en 23 transformadores de Transpower utilizadas para validar modelos. | No reportada. | A; Alta; No se documentó daño por este episodio; no confundir con noviembre 2001. [S20](#s20) |
| I36 / E11 | 2015-03-17 — 2015-03-17 | 2015-06-25 (actualización) | SLB; Perforación direccional; Deadhorse, Alaska | Geomagnética; declinación magnética; medición y dependencia | Declinación local varió unos 9 grados; observatorio cogestionado con Schlumberger, cuyos datos se usan para perforación. | No reportada. | B;D; Media; No se acredita interrupción de un pozo ni efecto en ventas de SLB; dependencia señalada por USGS, no reconocimiento corporativo directo. [S21](#s21) |
| I37 / E12 | 2024-08-12 00:55 — 2024-08-12 23:00 | 2024 | FAA; Aviación/GNSS; CONUS, Alaska, Canadá | Geomagnética; ionosfera; degradación de servicio | WAAS registró reducciones de cobertura LPV y LPV200 en intervalos disjuntos; por ejemplo CONUS LPV 00:55–09:00 y 17:00–19:35 UTC. | No reportada. | A; Alta; Rango resume intervalos; SPS básico cumplió requisitos. [S23](#s23) [S24](#s24) [S75](#s75) |
| I38 / E13 | 2024-10-10 15:41 — 2024-10-11 18:00 (fin previsto) | 2024-10-10 | PJM; Electricidad; Centro-este EE. UU. | Geomagnética; GIC; mitigación sin fallo | Aviso de GMD, escalado a acción a 23:39 UTC del jueves; aviso extendido al viernes. No reportó efectos significativos. | No reportada; costos preventivos posibles no cuantificados. | A; Alta; No atribuir daños a miembros; horas convertidas de EDT. [S25](#s25) |
| I39 / E13 | 2024-10-10 20:10 — 2024-10-11 (sin hora confirmada FAA) | 2024 | FAA; Aviación/GNSS; CONUS y Alaska | Geomagnética; ionosfera; degradación de servicio | Detector de tormenta extremo activado; pérdida prolongada de servicio con guía vertical WAAS y LPV200. | No reportada. | A; Alta; Estudio STCE describe aproximadamente 16 h sin disponibilidad LPV200; no GPS general ni aerolínea afectada individualmente. [S26](#s26) [S27](#s27) [S74](#s74) |
| I40 / E13 | 2024-10-10 — 2024-10-11 | 2024-10 | EGNOS; Aviación/GNSS; Europa | Geomagnética; ionosfera; degradación de servicio | Menor disponibilidad de aplicaciones GNSS de aproximación; avisos PECASUS. | No reportada. | A; Media-alta; Documentación STCE; falta consultar operador EGNOS y desglose horario. [S27](#s27) |
| I41 / E13 | 2024-10-10 — 2024-10-12 | 2024-11-03 | SPACEX; Satélites; Órbita terrestre muy baja | Geomagnética; arrastre orbital; anomalía con atribución tentativa | Reentrada Starlink-1089 12 octubre frente a predicción 22 octubre; descenso coincidente con fase principal. | No reportada; no se acredita pérdida de un satélite operativo. | A;B; Media; Estudio cualitativo de órbita y predicción, no comunicado de pérdida ni identificación causal concluyente. [S28](#s28) |
| I42 / E14 | 2025-11-12 — 2025-11-13 | 2025-11-12 | BLUE; Lanzamiento espacial; Florida, EE. UU. | Clima espacial elevado; geomagnética y actividad solar concurrente; mitigación/retraso | Se pospuso un día el lanzamiento New Glenn de ESCAPADE; se completó el 13 noviembre. | Un día de aplazamiento; ningún monto de costo ni penalidad divulgado. | A; Alta para aplazamiento; NASA atribuye al clima espacial que evolucionó en tormenta; no aislar Dst como causa única. Rocket Lab fabricó las sondas, sin pérdida propia documentada. [S29](#s29) [S30](#s30) [S31](#s31) [S82](#s82) |
| I43 / E14 | 2025-11-12 — 2025-11-12 | 2026-01 | FAA; Aviación/GNSS; CONUS, Alaska, Canadá | Geomagnética; ionosfera; degradación de servicio | Informe 95 registra degradación significativa de cobertura LPV y LPV200; gráfica de cobertura confirma caída. | No reportada. | A; Alta; SPS básico cumplió estándares; no extrapolar a cancelaciones de vuelos. [S33](#s33) [S34](#s34) [S98](#s98) |
| I44 / E14 | 2025-11-12 — 2025-11-12 | 2025-11-12 | BESAFE; Monitoreo de trabajadores aislados; Canadá | Riesgo de GNSS y comunicaciones; aviso preventivo | Empresa advirtió posibles errores de ubicación y mensajería satelital; dijo que app seguiría funcionando. | No reportada. | A;C; Alta para aviso; no afectación; No demuestra fallo propio; no se identifica emisor cotizado. [S35](#s35) |
| I45 / E14 | 2025-11-11 — 2025-11-11 | 2025-12-10 | HFANON; Radio HF; Europa, África, Asia | Fulguración solar R; coincidencia de clima espacial; degradación de servicio | USGS relata interrupción HF de unos 30 minutos; ESA atribuye riesgo radioeléctrico a fuerte fulguración. | No reportada. | B; Media; No imputar a Dst ni a empresas; hora y operadores no identificados en extracto. [S32](#s32) [S73](#s73) |
| I46 / E15 | 2026-01-19 19:40 — 2026-01-21 02:25 | 2026-04 | FAA; Aviación/GNSS; CONUS, Alaska, Canadá | Geomagnética; ionosfera; degradación de servicio | Informe 96 registra pérdida parcial de cobertura de aproximaciones LPV y LPV200 varias horas, p. ej. CONUS LPV 20:25 del 19 a 02:15 del 20 y 15:30 del 20 a 02:20 del 21 UTC. | No reportada. | A; Alta; Intervalos no continuos; tormenta de radiación S4 concurrente pero distinta. [S36](#s36) [S37](#s37) [S38](#s38) [S88](#s88) |

## 5. Empresas, entidades y alternativas

Las relaciones se agrupan cuando comparten identidad histórica y naturaleza de exposición. NONE significa que no se identificó un candidato defendible; no se descartó el mecanismo. No se agregan ETF o índices sectoriales sin verificación de existencia, composición histórica y adecuación tecnológica. Los candidatos anteriores IRDM, SLB y ENB reaparecen con evidencia de vínculo/comparabilidad, no como nuevos incidentes corporativos. Para PEG, H, FTS, GSAT, VSAT, TSAT, DE, HAL, UAL, DAL y ALK no se localizó evidencia suficientemente específica para introducir una atribución nueva en estos 15 episodios. No significa ausencia de exposición.

| Entidad | Eventos | Sector / mecanismo | Situación histórica | Candidato | Relación / evidencia | Limitaciones y referencias |
| --- | --- | --- | --- | --- | --- | --- |
| CMP — Central Maine Power Company | E01 | Transmisión y distribución; GIC; soporte reactivo | Acciones propias antes de septiembre 1998 | CMP98 — Central Maine Power Company | Directa; A | Identidad pre-holding; ticker exacto no confirmado; no sustituir por AVANGRID [S02](#s02) [S43](#s43) [S95](#s95) |
| NSPI — Nova Scotia Power Inc. | E01 | Electricidad; GIC | Cotizada privatizada 1992 | NSI98 — Nova Scotia Power Inc. | Directa, medición; A | Ticker NSI de hemeroteca; verificar en TMX [S01](#s01) [S39](#s39) [S41](#s41) |
| GPSNET — Redes de receptores GPS y magnetómetros | E02 | GNSS; TEC/plasma | Infraestructura de observación | NONE — Sin candidato directo | Mecanismo; B | No extrapolar a fabricante o usuario [S04](#s04) [S81](#s81) |
| NSPI — Nova Scotia Power Inc. | E03 | Electricidad; GIC | Subsidiaria NS Power Holdings desde reorganización 1998–99 | NSH99 — NS Power Holdings Incorporated | Matriz histórica; A | Canje 1:1; no usar ticker EMA retrospectivo sin enlace [S01](#s01) [S40](#s40) [S42](#s42) |
| HQ — Hydro-Québec | E03;E04 | Electricidad; GIC y calidad de potencia | Operador público provincial sin acciones bursátiles propias | NONE — Sin candidato directo | Mecanismo; A | No asignar a otra eléctrica por sector; comparar emisiones/activos sólo si se justifica [S01](#s01) [S07](#s07) |
| GPSNET — Redes de receptores GPS / científica | E03;E04;E05;E07;E08;E09;E10 | GNSS; Centelleo/TEC/pérdida de seguimiento | Infraestructura de observación | NONE — Sin candidato directo | Mecanismo; B | Métrica tecnológica no exposición económica concreta [S05](#s05) [S13](#s13) [S14](#s14) |
| CMP — Central Maine Power Company | E04 | Electricidad; SVC y UPS | Principal filial de CMP Group | CTP00 — CMP Group Inc. | Matriz histórica; A | Fusión con Energy East en septiembre de 2000; no usar sociedad adquirente antes [S02](#s02) [S43](#s43) [S44](#s44) [S45](#s45) |
| BPA — Bonneville Power Administration | E04 | Transmisión; GIC | Agencia federal | NONE — Sin candidato directo | Mecanismo; A | Detalle operativo insuficiente [S07](#s07) |
| RAILPRE — Ferrocarriles del Norte, Ministerio de Ferrocarriles ruso (estructura histórica) | E04;E06;E07 | Ferrocarril; Falsa ocupación de vías | Infraestructura estatal anterior a RZD | NONE — Sin candidato comparable sustentado | Mecanismo; A | RZD aún no existía en 2000–01; infraestructura y latitud críticas [S06](#s06) [S08](#s08) [S10](#s10) [S50](#s50) |
| GASUM — Gasum Oy | E06;E07;E08 | Gasoductos; GIC en gasoducto | No cotizada; Fortum participación minoritaria 25% respaldada 2000 y 2003 | FORTUM — Fortum Oyj | Participación accionaria histórica (no matriz); A | Exposición diluida; cotejar registro en cada fecha [S11](#s11) [S46](#s46) [S47](#s47) [S49](#s49) [S83](#s83) |
| GASUM — Gasum Oy | E06;E07;E08;E09 | Gasoductos; GIC en gasoducto | No cotizada | ENB — Enbridge Inc. | Comparable técnico regional diferente; B;D | Red extensa de conductos en Canadá; no prueba exposición simultánea ni misma protección catódica; sólo control comparativo potencial [S11](#s11) [S12](#s12) [S89](#s89) |
| GASUM — Gasum Oy | E06;E07;E08 | Gasoductos; GIC | Accionista minoritario 25% en informes 2000 y 2003; acciones/ADS ya negociados en la época | GAZP — OAO Gazprom | Participación accionaria histórica; A | Verificar clase, mercado, ADR y restricciones de acceso históricas; no asumir equivalencia No se verificó la continuidad ni las observaciones diarias. [S46](#s46) [S47](#s47) [S103](#s103) [S104](#s104) [S105](#s105) |
| GASUM — Gasum Oy | E09 | Gasoductos; GIC en gasoducto | No cotizada; 31% Fortum al cierre 2004 | FORTUM — Fortum Oyj | Participación histórica, porcentaje exacto al evento pendiente; A | No aplicar 31% automáticamente a 8 de noviembre [S11](#s11) [S48](#s48) [S49](#s49) |
| NYGRID — Red del sureste de Nueva York (operador no confirmado) | E07 | Electricidad; Capacitores | No identificada | NONE — Sin candidato directo | Mecanismo; A | No inferir Central Hudson o un operador por ubicación [S06](#s06) |
| CMP — Central Maine Power Company | E07;E09;E10 | Electricidad; GIC | Subsidiaria de CMP Group/Energy East | EAS — Energy East Corporation | Matriz histórica; A | E07 disparo con causa alternativa; E09/E10 sin impacto conocido; no tratarlos como pérdidas [S02](#s02) [S44](#s44) [S84](#s84) [S85](#s85) |
| RAILPOST — Ferrocarriles del Norte / red Russian Railways (RZD) | E08;E09;E10 | Ferrocarril; Señales falsas | RZD estatal desde 2003 | NONE — Sin candidato comparable sustentado | Mecanismo; A | Verificar división concreta; ningún equity histórico de RZD [S08](#s08) [S09](#s09) [S50](#s50) |
| FAA — FAA / WAAS | E08 | Navegación aérea; Pérdida LPV/LNAV-VNAV | Agencia pública | RTN — Raytheon Company | Proveedor contractual; A (FAA); D proveedor; vínculo contractual documentado | No daño ni costo del proveedor demostrado [S15](#s15) [S54](#s54) [S71](#s71) |
| GRIDANON — Operadores de redes anonimizados | E09 | Electricidad; GIC | Identidad desconocida | NONE — Sin candidato directo | Mecanismo; B | No extrapolar a empresas concretas [S16](#s16) |
| AUSPIPE — Gasoducto este australiano (sin operador publicado) | E09 | Gasoductos; Potenciales tubería-suelo | Identidad desconocida | NONE — Sin candidato directo | Mecanismo; A | No identificar gasoducto a partir de región únicamente [S16](#s16) |
| LINGAO — Ling'ao Nuclear Power Co./central Ling'ao | E09 | Nuclear/transmisión; GIC transformadores | Operador de grupo CGNPC; CGN Power no era emisor cotizado en 2004 | CGN — CGN Power Co. Ltd. | Sucesor/reestructuración posterior, no utilizable; A | Prospecto 2014 documenta transferencia del 70%; no usar ticker posterior al evento [S17](#s17) [S18](#s18) [S51](#s51) |
| FAA — FAA / WAAS | E11 | Navegación aérea; Reducción LPV | Agencia pública | RTN — Raytheon Company | Proveedor contractual; A (FAA); D proveedor; vínculo contractual documentado | Contrato contemporáneo; no pérdidas del proveedor [S19](#s19) [S55](#s55) [S96](#s96) |
| TRANSPOWER — Transpower New Zealand Ltd. | E11 | Transmisión; GIC en 23 transformadores | Empresa estatal, sin equity libre; deuda eventualmente listada | NONE — Sin candidato directo | Mecanismo; A | Monopolio de transmisión; no tratar bonos TRP como acciones; empresas generadoras no son sustituto directo [S20](#s20) [S52](#s52) [S53](#s53) [S78](#s78) |
| SLB — Schlumberger (actual SLB) | E11 | Servicios petroleros; Declinación para perforación | Cotizada | SLB — Schlumberger Limited | Dependencia técnica, no incidente propio; B;D | Observatorio asociado, actividad concreta no afectada de forma probada [S21](#s21) |
| FAA — FAA / WAAS | E12;E13;E14;E15 | Navegación aérea; LPV/LPV200 | Agencia pública | RTX — RTX Corporation | Proveedor contractual; A (FAA); D proveedor; vínculo contractual documentado | Contrato de modernización 2022 por 10 años; potencial demanda de mitigación, sin dirección de efecto demostrada [S23](#s23) [S26](#s26) [S33](#s33) [S36](#s36) [S56](#s56) |
| PJM — PJM Interconnection LLC | E13 | Operador mayorista/red regional; Alerta y acción GMD | RTO independiente; no acción cotizada | EXC — Exelon Corporation | Miembro vía utilities transmisoras; A (PJM); D Exelon | Vínculo operativo/regional comprobado; no se documenta acción o daño individual [S25](#s25) [S57](#s57) [S87](#s87) |
| EGNOS — EGNOS (servicio europeo de aumento GNSS) | E13 | Navegación aérea; Degradación servicio | Servicio institucional | NONE — Sin candidato directo | Mecanismo; A | Identificar operador y contratos de 2024 antes de usar proveedor [S27](#s27) |
| SPACEX — SpaceX / Starlink | E13 | Satélites; Arrastre y reentrada | Privada durante 2024 | IRDM — Iridium Communications Inc. | Comparable tecnológico; B;D | LEO comparable, pero altitud y fase orbital distintas; no evidencia de reentrada Iridium [S28](#s28) [S58](#s58) [S60](#s60) |
| BLUE — Blue Origin LLC | E14 | Lanzamiento espacial; Retraso de misión ESCAPADE | Privada, no cotizada | RKLB — Rocket Lab Corporation | Contraparte de la misma misión (fabricante); A (Blue/NASA); D Rocket Lab; vínculo contractual documentado | No es matriz; vínculo contractual, no costo atribuido a Rocket Lab; revisar 10-Q del 10 nov [S29](#s29) [S30](#s30) [S31](#s31) [S61](#s61) [S82](#s82) |
| BESAFE — Be Safe – Work Alone Monitoring | E14 | Seguridad laboral; Advertencia GNSS y satcom | No se halló equity público | NONE — Sin candidato directo | Mecanismo; A;C | Aviso a usuarios, no fallo [S35](#s35) |
| HFANON — Usuarios de HF no identificados | E14 | Comunicaciones; Interrupción asociada a fulguración | Sin identificar | NONE — Sin candidato directo | Mecanismo; B | No asignar efecto a Dst ni aerolínea individual [S32](#s32) [S73](#s73) |
| GPSNET — Redes de receptores GPS / científicas | E02;E03;E04;E05;E07;E08;E09;E10 | GNSS y agricultura de precisión; Perturbación ionosférica, pérdida de seguimiento | Infraestructura de observación; el proveedor Trimble ya cotizaba en 1998 | TRMB — Trimble Navigation Limited | Proveedor tecnológico / comparable; no proveedor de las redes identificadas; B;C (documentación corporativa posterior); D | No hay incidente o pérdida propia documentada; verificar productos concretos y presencia regional para cada fecha; declaración 2003 no prueba conocimiento previo en 1998 [S04](#s04) [S05](#s05) [S13](#s13) [S14](#s14) [S100](#s100) [S101](#s101) [S102](#s102) |

## 6. Disponibilidad financiera por combinación candidato–evento

Se distingue muestra puntual comprobada, potencial basada en documentación general de proveedor, no confirmada, y no disponible. **Potencial no significa que el valor existiera en esa base ni que se haya verificado un archivo de la fecha.** CRSP proporciona historia de EUA y datos de deslistado; TAQ ofrece datos de negociación estadounidense desde 1993; IvyDB incluye opciones EOD desde 1996, sólo para contratos disponibles. TMX Daily Record tiene archivos canadienses desde 1998 (PDF, posible reconstrucción); su acceso y el de QuoteMedia pueden ser comerciales. Nasdaq Nordic ofrece archivo Histórico, pero no se validó su cobertura específica de FORTUM en 2000–2004. Verificar suscripciones institucionales, licencias y redistribución. [S62](#s62) [S63](#s63) [S64](#s64) [S65](#s65) [S66](#s66) [S67](#s67)

| Evento | Empresa / ticker / mercado / moneda | Diario y ajuste | Intradía | Volumen | Opciones / IV | Cobertura / estado | Acceso, limitaciones y fuentes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E01 | CMP98; no confirmado; EE. UU.; bolsa exacta pendiente; USD | Potencial CRSP, sujeto a maestro de valores; Potencial CRSP con distribuciones y retornos | Potencial TAQ si se confirma listing | Potencial CRSP | No confirmado; IvyDB desde 1996 si optionable | Debe recuperar 1998 y estimación previa; no se verificaron filas; potencial | CRSP/TAQ/IvyDB académico/comercial con licencia; No confundir ticker CMP moderno, CTP posterior ni Avangrid; confirmar PERMNO y fecha de canje [S43](#s43) [S95](#s95) [S62](#s62) [S63](#s63) [S64](#s64) |
| E01 | NSI98; NSI (secundaria; verificar); Toronto y Montreal; CAD | Potencial TMX Daily Record desde 1998 y QuoteMedia; Potencial QuoteMedia; continuidad NSPI/NSH | No confirmado para 1998 | Potencial TMX registro diario | No confirmado; no prioritario | TMX desde 1998; meses 1998 visibles en serie retrospectiva EMA; potencial | TMX/comercial; Digrin público; No confirmar diario con serie mensual; no usar NYSE EMA en 1998 [S39](#s39) [S41](#s41) [S42](#s42) [S65](#s65) [S66](#s66) [S69](#s69) |
| E03 | NSH99; no confirmado; sucesor EMA.TO; Toronto y Montreal; CAD | Potencial TMX y QuoteMedia; Potencial QuoteMedia | No confirmado | Potencial TMX | No confirmado | TMX desde 1998; meses 1999 visibles retrospectivamente; potencial | TMX/comercial; Digrin público; Verificar código histórico y canje de acciones [S40](#s40) [S42](#s42) [S65](#s65) [S66](#s66) [S69](#s69) |
| E04 | CTP00; CTP (secundaria); NYSE; USD | Potencial CRSP; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado | 1998-09 a 2000-09; ventana 2000-04 antes de fusión; potencial | Licencia académica/comercial; Recuperar CUSIP/PERMNO de emisor; no mezclar con sucesor [S43](#s43) [S44](#s44) [S45](#s45) [S62](#s62) [S63](#s63) [S64](#s64) |
| E06 | FORTUM; FORTUM; Helsinki; EUR (confirmar convención histórica fuente) | Potencial Nasdaq Nordic/Datastream; anuales confirmados; No confirmado diario | No confirmado para 2000–04 | Potencial proveedor; no comprobado diario | No confirmado | Años 2000–04 verificables en informe; frecuencia diaria pendiente; potencial | Bolsa/licencia o académico; Ajustar distribución de Neste 2005; participación Gasum minoritaria; no verificar con precios actuales [S49](#s49) [S67](#s67) [S70](#s70) |
| E07 | FORTUM; FORTUM; Helsinki; EUR (confirmar convención histórica fuente) | Potencial Nasdaq Nordic/Datastream; anuales confirmados; No confirmado diario | No confirmado para 2000–04 | Potencial proveedor; no comprobado diario | No confirmado | Años 2000–04 verificables en informe; frecuencia diaria pendiente; potencial | Bolsa/licencia o académico; Ajustar distribución de Neste 2005; participación Gasum minoritaria; no verificar con precios actuales [S49](#s49) [S67](#s67) [S70](#s70) |
| E08 | FORTUM; FORTUM; Helsinki; EUR (confirmar convención histórica fuente) | Potencial Nasdaq Nordic/Datastream; anuales confirmados; No confirmado diario | No confirmado para 2000–04 | Potencial proveedor; no comprobado diario | No confirmado | Años 2000–04 verificables en informe; frecuencia diaria pendiente; potencial | Bolsa/licencia o académico; Ajustar distribución de Neste 2005; participación Gasum minoritaria; no verificar con precios actuales [S49](#s49) [S67](#s67) [S70](#s70) |
| E06 | ENB; ENB (TSX); ENBR (NASDAQ en 2001); Toronto; preferir TSX; CAD | Potencial TMX desde 1998; Potencial QuoteMedia | No confirmado para mercado canadiense en años antiguos | Potencial TMX | No confirmado | 2000–04 potencial; continuidad no verificada; potencial | Licencia TMX; posible acceso académico; Comparable, no miembro del episodio finlandés; reconstruir cambios de ticker [S89](#s89) [S65](#s65) [S66](#s66) |
| E07 | ENB; ENB (TSX); ENBR (NASDAQ en 2001); Toronto; preferir TSX; CAD | Potencial TMX desde 1998; Potencial QuoteMedia | No confirmado para mercado canadiense en años antiguos | Potencial TMX | No confirmado | 2000–04 potencial; continuidad no verificada; potencial | Licencia TMX; posible acceso académico; Comparable, no miembro del episodio finlandés; reconstruir cambios de ticker [S89](#s89) [S65](#s65) [S66](#s66) |
| E08 | ENB; ENB (TSX); ENBR (NASDAQ en 2001); Toronto; preferir TSX; CAD | Potencial TMX desde 1998; Potencial QuoteMedia | No confirmado para mercado canadiense en años antiguos | Potencial TMX | No confirmado | 2000–04 potencial; continuidad no verificada; potencial | Licencia TMX; posible acceso académico; Comparable, no miembro del episodio finlandés; reconstruir cambios de ticker [S89](#s89) [S65](#s65) [S66](#s66) |
| E09 | ENB; ENB (TSX); ENBR (NASDAQ en 2001); Toronto; preferir TSX; CAD | Potencial TMX desde 1998; Potencial QuoteMedia | No confirmado para mercado canadiense en años antiguos | Potencial TMX | No confirmado | 2000–04 potencial; continuidad no verificada; potencial | Licencia TMX; posible acceso académico; Comparable, no miembro del episodio finlandés; reconstruir cambios de ticker [S89](#s89) [S65](#s65) [S66](#s66) |
| E06 | GAZP; No confirmado por clase y fecha; RTS y ADS Londres; segmentos históricos separados; Confirmar moneda por instrumento; ADS USD | No confirmado; No confirmado | No confirmado | No confirmado | No confirmado | Informes 2002/2004 respaldan negociación histórica; filas diarias no verificadas; no confirmada | Requiere archivo de bolsa/proveedor con licencia; No confundir GAZP local y ADR; restricciones de acceso; no utilizar hasta aclarar [S46](#s46) [S47](#s47) [S103](#s103) [S104](#s104) [S105](#s105) |
| E07 | GAZP; No confirmado por clase y fecha; RTS y ADS Londres; segmentos históricos separados; Confirmar moneda por instrumento; ADS USD | No confirmado; No confirmado | No confirmado | No confirmado | No confirmado | Informes 2002/2004 respaldan negociación histórica; filas diarias no verificadas; no confirmada | Requiere archivo de bolsa/proveedor con licencia; No confundir GAZP local y ADR; restricciones de acceso; no utilizar hasta aclarar [S46](#s46) [S47](#s47) [S103](#s103) [S104](#s104) [S105](#s105) |
| E08 | GAZP; No confirmado por clase y fecha; RTS y ADS Londres; segmentos históricos separados; Confirmar moneda por instrumento; ADS USD | No confirmado; No confirmado | No confirmado | No confirmado | No confirmado | Informes 2002/2004 respaldan negociación histórica; filas diarias no verificadas; no confirmada | Requiere archivo de bolsa/proveedor con licencia; No confundir GAZP local y ADR; restricciones de acceso; no utilizar hasta aclarar [S46](#s46) [S47](#s47) [S103](#s103) [S104](#s104) [S105](#s105) |
| E09 | FORTUM; FORTUM; Helsinki; EUR (confirmar convención histórica fuente) | Potencial Nasdaq Nordic/Datastream; anuales confirmados; No confirmado diario | No confirmado para 2000–04 | Potencial proveedor; no comprobado diario | No confirmado | Años 2000–04 verificables en informe; frecuencia diaria pendiente; potencial | Bolsa/licencia o académico; Ajustar distribución de Neste 2005; participación Gasum minoritaria; no verificar con precios actuales [S49](#s49) [S67](#s67) [S70](#s70) |
| E07 | EAS; EAS (fuente secundaria); NYSE; USD | Potencial CRSP; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado | 2001/2004/2005 dentro de historial probable; delisting posterior requiere maestro; potencial | Licencia académica/comercial; No imputar daño a matriz en ausencia de daño; verificar fechas de salida [S44](#s44) [S84](#s84) [S85](#s85) [S62](#s62) [S63](#s63) [S64](#s64) |
| E09 | EAS; EAS (fuente secundaria); NYSE; USD | Potencial CRSP; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado | 2001/2004/2005 dentro de historial probable; delisting posterior requiere maestro; potencial | Licencia académica/comercial; No imputar daño a matriz en ausencia de daño; verificar fechas de salida [S44](#s44) [S84](#s84) [S85](#s85) [S62](#s62) [S63](#s63) [S64](#s64) |
| E10 | EAS; EAS (fuente secundaria); NYSE; USD | Potencial CRSP; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado | 2001/2004/2005 dentro de historial probable; delisting posterior requiere maestro; potencial | Licencia académica/comercial; No imputar daño a matriz en ausencia de daño; verificar fechas de salida [S44](#s44) [S84](#s84) [S85](#s85) [S62](#s62) [S63](#s63) [S64](#s64) |
| E08 | RTN; RTN; NYSE; USD | Potencial CRSP; Potencial CRSP | Potencial TAQ | Potencial CRSP | Potencial IvyDB si clases disponibles | 2003/2015 dentro de historia del emisor; potencial | Licencia académica/comercial; Reconstruir identidad pre-fusión de 2020; RTN no equivale automáticamente a histórico RTX [S54](#s54) [S55](#s55) [S71](#s71) [S62](#s62) [S63](#s63) [S64](#s64) |
| E09 | CGN; 1816 HK (posterior; verificar maestro); Hong Kong; HKD | No disponible para evento 2004; No disponible | No procede | No procede | No procede | No existía como emisor de esa acción en 2004; no disponible | No procede; No retrotraer ticker ni precios de sucesor [S51](#s51) |
| E11 | RTN; RTN; NYSE; USD | Potencial CRSP; Potencial CRSP | Potencial TAQ | Potencial CRSP | Potencial IvyDB si clases disponibles | 2003/2015 dentro de historia del emisor; potencial | Licencia académica/comercial; Reconstruir identidad pre-fusión de 2020; RTN no equivale automáticamente a histórico RTX [S54](#s54) [S55](#s55) [S71](#s71) [S62](#s62) [S63](#s63) [S64](#s64) |
| E11 | SLB; SLB; NYSE; USD | Potencial CRSP; Potencial CRSP | Potencial TAQ | Potencial CRSP | Potencial IvyDB | 2015 dentro de cobertura general; no se constató fila; potencial | Licencia académica/comercial; No hay evidencia de pérdida específica; verificar ticker y mercado con 10-K contemporáneo [S21](#s21) [S62](#s62) [S63](#s63) [S64](#s64) |
| E12 | RTX; RTX; NYSE; USD | Potencial CRSP; exacta ventana no comprobada; Potencial CRSP; ajustes no verificados por fecha | Potencial TAQ | Potencial CRSP | Potencial IvyDB | 2024–26; verificar ventanas exactas y ajustes; muestras enero 2026 cercanas; potencial | Licencia; agregador público con condiciones; Proveedor WAAS, no afectación propia; no mezclar RTN pre-2020 [S56](#s56) [S62](#s62) [S63](#s63) [S64](#s64) [S90](#s90) [S91](#s91) |
| E13 | RTX; RTX; NYSE; USD | Potencial CRSP; exacta ventana no comprobada; Potencial CRSP; ajustes no verificados por fecha | Potencial TAQ | Potencial CRSP | Potencial IvyDB | 2024–26; verificar ventanas exactas y ajustes; muestras enero 2026 cercanas; potencial | Licencia; agregador público con condiciones; Proveedor WAAS, no afectación propia; no mezclar RTN pre-2020 [S56](#s56) [S62](#s62) [S63](#s63) [S64](#s64) [S90](#s90) [S91](#s91) |
| E14 | RTX; RTX; NYSE; USD | Comprobado cierre del 2025-11-12 en agregador; OHLC/ajustes no verificados; CRSP potencial; No confirmado para fecha | Potencial TAQ | Potencial CRSP | Potencial IvyDB | 2024–26; verificar ventanas exactas y ajustes; muestras enero 2026 cercanas; comprobada muestra | Licencia; agregador público con condiciones; Proveedor WAAS, no afectación propia; no mezclar RTN pre-2020 [S56](#s56) [S62](#s62) [S63](#s63) [S64](#s64) [S90](#s90) [S91](#s91) |
| E15 | RTX; RTX; NYSE; USD | Potencial CRSP; exacta ventana no comprobada; Potencial CRSP; ajustes no verificados por fecha | Potencial TAQ | Potencial CRSP | Potencial IvyDB | 2024–26; verificar ventanas exactas y ajustes; muestras enero 2026 cercanas; potencial | Licencia; agregador público con condiciones; Proveedor WAAS, no afectación propia; no mezclar RTN pre-2020 [S56](#s56) [S62](#s62) [S63](#s63) [S64](#s64) [S90](#s90) [S91](#s91) |
| E13 | EXC; EXC; Nasdaq; USD | Potencial CRSP; Potencial CRSP | Potencial TAQ | Potencial CRSP | Potencial IvyDB | 2024; no se comprobó extracción de ventana; potencial | Licencia académica/comercial; Control regional expuesto a acción PJM; no daño propio [S57](#s57) [S62](#s62) [S63](#s63) [S64](#s64) |
| E13 | IRDM; IRDM; Nasdaq; USD | Potencial CRSP; Potencial CRSP | Potencial TAQ | Potencial CRSP | Potencial IvyDB | 2024; no se comprobó fila concreta; potencial | Licencia académica/comercial; Constelación distinta a Starlink; control comparable, no afectado [S58](#s58) [S62](#s62) [S63](#s63) [S64](#s64) |
| E14 | RKLB; RKLB; Nasdaq; USD | Comprobada muestra 2025-11-12 y 13 (OHLC); Comprobada columna ajustada en ambas fechas | Potencial TAQ desde listing | Comprobado para ambas fechas en fuente pública | Potencial IvyDB si cadenas de opción existen | Desde 2021 listado; dos filas exactas, no toda ventana; comprobada muestra | Yahoo público visual, descarga/licencia por verificar; alternativas licenciadas; No se descargaron series; 10-Q 2025-11-10 y éxito del lanzamiento son potenciales confusores [S31](#s31) [S59](#s59) [S62](#s62) [S63](#s63) [S64](#s64) [S68](#s68) [S77](#s77) |
| E02 | TRMB; TRMB (verificar símbolo por año); Nasdaq; USD | Potencial CRSP; sin filas extraídas; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado; IvyDB si optionable | 1998–2005 potencial; 10-K histórico y productos GPS documentados; potencial | Académico/comercial con licencia; No se acredita afectación propia. No usar retorno de Trimble como pérdida de la red de observación; comprobar fecha, ticker, mercado y antigüedad de la serie [S100](#s100) [S101](#s101) [S102](#s102) [S62](#s62) [S63](#s63) [S64](#s64) |
| E03 | TRMB; TRMB (verificar símbolo por año); Nasdaq; USD | Potencial CRSP; sin filas extraídas; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado; IvyDB si optionable | 1998–2005 potencial; 10-K histórico y productos GPS documentados; potencial | Académico/comercial con licencia; No se acredita afectación propia. No usar retorno de Trimble como pérdida de la red de observación; comprobar fecha, ticker, mercado y antigüedad de la serie [S100](#s100) [S101](#s101) [S102](#s102) [S62](#s62) [S63](#s63) [S64](#s64) |
| E04 | TRMB; TRMB (verificar símbolo por año); Nasdaq; USD | Potencial CRSP; sin filas extraídas; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado; IvyDB si optionable | 1998–2005 potencial; 10-K histórico y productos GPS documentados; potencial | Académico/comercial con licencia; No se acredita afectación propia. No usar retorno de Trimble como pérdida de la red de observación; comprobar fecha, ticker, mercado y antigüedad de la serie [S100](#s100) [S101](#s101) [S102](#s102) [S62](#s62) [S63](#s63) [S64](#s64) |
| E05 | TRMB; TRMB (verificar símbolo por año); Nasdaq; USD | Potencial CRSP; sin filas extraídas; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado; IvyDB si optionable | 1998–2005 potencial; 10-K histórico y productos GPS documentados; potencial | Académico/comercial con licencia; No se acredita afectación propia. No usar retorno de Trimble como pérdida de la red de observación; comprobar fecha, ticker, mercado y antigüedad de la serie [S100](#s100) [S101](#s101) [S102](#s102) [S62](#s62) [S63](#s63) [S64](#s64) |
| E07 | TRMB; TRMB (verificar símbolo por año); Nasdaq; USD | Potencial CRSP; sin filas extraídas; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado; IvyDB si optionable | 1998–2005 potencial; 10-K histórico y productos GPS documentados; potencial | Académico/comercial con licencia; No se acredita afectación propia. No usar retorno de Trimble como pérdida de la red de observación; comprobar fecha, ticker, mercado y antigüedad de la serie [S100](#s100) [S101](#s101) [S102](#s102) [S62](#s62) [S63](#s63) [S64](#s64) |
| E08 | TRMB; TRMB (verificar símbolo por año); Nasdaq; USD | Potencial CRSP; sin filas extraídas; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado; IvyDB si optionable | 1998–2005 potencial; 10-K histórico y productos GPS documentados; potencial | Académico/comercial con licencia; No se acredita afectación propia. No usar retorno de Trimble como pérdida de la red de observación; comprobar fecha, ticker, mercado y antigüedad de la serie [S100](#s100) [S101](#s101) [S102](#s102) [S62](#s62) [S63](#s63) [S64](#s64) |
| E09 | TRMB; TRMB (verificar símbolo por año); Nasdaq; USD | Potencial CRSP; sin filas extraídas; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado; IvyDB si optionable | 1998–2005 potencial; 10-K histórico y productos GPS documentados; potencial | Académico/comercial con licencia; No se acredita afectación propia. No usar retorno de Trimble como pérdida de la red de observación; comprobar fecha, ticker, mercado y antigüedad de la serie [S100](#s100) [S101](#s101) [S102](#s102) [S62](#s62) [S63](#s63) [S64](#s64) |
| E10 | TRMB; TRMB (verificar símbolo por año); Nasdaq; USD | Potencial CRSP; sin filas extraídas; Potencial CRSP | Potencial TAQ | Potencial CRSP | No confirmado; IvyDB si optionable | 1998–2005 potencial; 10-K histórico y productos GPS documentados; potencial | Académico/comercial con licencia; No se acredita afectación propia. No usar retorno de Trimble como pérdida de la red de observación; comprobar fecha, ticker, mercado y antigüedad de la serie [S100](#s100) [S101](#s101) [S102](#s102) [S62](#s62) [S63](#s63) [S64](#s64) |

## 7. Balance de investigación: los 15 episodios

Los vínculos de propiedad y de contrato se presentan aparte de comparables técnicos. El requisito de verificar una ventana completa afecta a todos los candidatos. El estado describe la investigación documental actual, no la decisión sobre inclusión.

| Evento | Afectaciones/observaciones | Entidades | Cotizadas vinculadas (no necesariamente afectadas) | Comparables / no elegibles | Disponibilidad preliminar | Limitaciones |
| --- | --- | --- | --- | --- | --- | --- |
| E01 / 1998-05-04 | Dos bancos de capacitores CMP; GIC en Nova Scotia Power sin fallo reportado. (I01, I02) | CMP, NSPI | CMP98; NSI98 (acciones propias, histórico) | — | Potencial CRSP/TMX; símbolo histórico pendiente. | Identidad anterior a reorganizaciones; partes operativos retrospectivos. |
| E02 / 1998-09-25 | Perturbación del plasma/TEC, sin pérdida operativa comercial identificada. (I03) | GPSNET | Ninguna | TRMB (tecnología GPS) | Sólo potencial para proxy. | Sin empresa afectada; evidencia instrumental, no comercial. |
| E03 / 1999-10-22 | GIC y asimetría en redes canadienses; centelleo y TEC. (I04, I05, I06) | GPSNET, HQ, NSPI | NSH99 (matriz histórica de NSPI) | TRMB | Potencial TMX/CRSP; ticker histórico de holding pendiente. | Medición, no pérdida; Hydro-Québec estatal. |
| E04 / 2000-04-07 | Filtros SVC y UPS; problemas no detallados HQ/BPA; señalización rusa; GPS. (I07, I08, I09, I10, I11) | BPA, CMP, GPSNET, HQ, RAILPRE | CTP00 (matriz CMP) | TRMB | Potencial CRSP, sin filas verificadas. | No atribuir daño a BPA/HQ sin partes; red ferroviaria estatal. |
| E05 / 2000-08-12 | Pérdida estadística de seguimiento GPS, sin incidente comercial localizado. (I12) | GPSNET | Ninguna | TRMB | Sólo potencial para proxy. | No se identificó empresa afectada. |
| E06 / 2000-09-17 | GIC Gasum y señales falsas ferrocarril. (I13, I14) | GASUM, RAILPRE | FORTUM; GAZP (accionistas minoritarios) | ENB | Fortum/Enbridge potencial; Gazprom clase y datos no confirmados. | No se cuantificó efecto de GIC ni retrasos; proxy regional distinto. |
| E07 / 2001-03-31 | Capacitores NY, señalización rusa, Gasum, GPS; CMP causa alternativa. (I15, I16, I17, I18, I19) | CMP, GASUM, GPSNET, NYGRID, RAILPRE | FORTUM; GAZP (accionistas); EAS (matriz CMP, disparo no atribuible) | ENB; TRMB | Potencial salvo Gazprom no confirmado. | Operador NY no identificado; no usar disparo CMP como consecuencia geomagnética. |
| E08 / 2003-11-20 | WAAS degradado, Gasum, ferrocarril ruso, GPS. (I20, I21, I22, I23) | FAA, GASUM, GPSNET, RAILPOST | FORTUM; GAZP (accionistas); RTN (contratista WAAS) | ENB; TRMB | Potencial Fortum, RTN, ENB, TRMB; Gazprom no confirmado. | No confundir Halloween; sin pérdida confirmada de los accionistas o proveedor. |
| E09 / 2004-11-08 | GIC en redes, gasoducto Australia, Ling’ao, Gasum, señalización, GPS; CMP sin impacto conocido. (I24, I25, I26, I27, I28, I29, I30) | AUSPIPE, CMP, GASUM, GPSNET, GRIDANON, LINGAO, RAILPOST | FORTUM (accionista); EAS (matriz CMP sin fallo conocido) | ENB; TRMB; CGN no elegible | Potencial salvo CGN no disponible en 2004. | Operadores anónimos; serie multipico; accionariado Fortum por fechar. |
| E10 / 2005-05-15 | GIC CMP sin impacto conocido; anomalías ferroviarias; GPS. (I31, I32, I33) | CMP, GPSNET, RAILPOST | EAS (matriz histórica CMP, sin fallo) | TRMB | Potencial; ningún incidente empresarial cotizado acreditado. | Caso de contraste; información de ferrocarriles incompleta. |
| E11 / 2015-03-17 | WAAS, 23 transformadores Transpower, declinación local para perforación. (I34, I35, I36) | FAA, SLB, TRANSPOWER | RTN (contratista WAAS); SLB (vínculo técnico, no fallo) | — | Potencial CRSP; Transpower sin equity propio. | Descartar inferencia de pérdida de SLB o aerolínea. |
| E12 / 2024-08-12 | WAAS perdió parte de cobertura LPV/LPV200. (I37) | FAA | RTX (proveedor WAAS) | — | Potencial CRSP; sin fila comprobada de ventana. | Servicio de aumento, no fallo general GPS ni aerolínea. |
| E13 / 2024-10-11 | Mitigación PJM, WAAS/EGNOS, reentrada Starlink posible. (I38, I39, I40, I41) | EGNOS, FAA, PJM, SPACEX | RTX (proveedor WAAS); EXC (miembro vía filiales PJM) | IRDM | Potencial CRSP. | Starlink privada en 2024; reentrada no implica pérdida operativa; PJM sin impacto significativo. |
| E14 / 2025-11-12 | Aplazamiento ESCAPADE, WAAS, aviso Be Safe y radio HF. (I42, I43, I44, I45) | BESAFE, BLUE, FAA, HFANON | RKLB (fabricante misma misión); RTX (proveedor WAAS) | — | Muestras puntuales RKLB y RTX; ninguna ventana completa. | No costo de aplazamiento divulgado; fulguración concurrente; 10-Q RKLB cercano. |
| E15 / 2026-01-20 | Degradación WAAS con tormenta de radiación concurrente. (I46) | FAA | RTX (proveedor) | — | Potencial CRSP, sin fila exacta confirmada. | Separar fenómeno S4 y efecto ionosférico; sin daño empresarial. |

## 8. Conclusiones y próximos pasos

El valor principal de estos hallazgos es ampliar el soporte del mecanismo y distinguir qué variables económicas tendría sentido observar, no producir una lista de acciones que necesariamente reaccionan a Dst.

Tres líneas merecen contrastarse con el inventario físico y financiero anterior, sin priorización de muestra definitiva:

1. **Contraste dentro de una misma infraestructura:** CMP proporciona observaciones de incidentes y observaciones sin impacto conocido, bajo distintos niveles de GIC; Gasum tiene medidas repetidas y archivos FMI para reconstrucción de intensidad local. La continuidad empresarial de CMP es delicada; Gasum no tiene una acción propia y el peso económico dentro de sus accionistas puede ser pequeño. Los datos técnicos pueden ser útiles aunque el contraste bursátil no lo sea.
2. **Contraste entre servicios susceptibles y alternativas operativas:** WAAS permite observar una definición repetible de disponibilidad de modalidades de aproximación. Sería necesario documentar aeropuertos, rutas, operadores, sustitutos navegación, costos y materialidad. RTN/RTX proporciona un canal de oferta de mitigación con signo potencialmente ambiguo; no debe confundirse con el canal de costos de una aerolínea.
3. **Exposición contractual concreta y cronología pública:** ESCAPADE demuestra que el riesgo de clima espacial puede modificar una decisión de lanzamiento identificable, y que una empresa cotizada de la cadena de valor estaba vinculada al activo. El 12 de noviembre se comunicó el aplazamiento; el 13 se completó el lanzamiento y Rocket Lab publicó su comunicado. Hay un 10-Q cercano (10 de noviembre) y noticias de éxito de misión, potenciales factores de confusión. Una desviación de calendario no implica pérdida permanente ni caída de valuación. La reentrada Starlink de 2024 es un caso de atribución más débil y un comparable LEO exigiría controles de altitud, órbita y fase de misión.

### Itinerario de verificación antes de modelar

- Incorporar este inventario a la ficha común sin recategorizar episodios ni modificar la serie OMNI. Contrastar fechas, resoluciones, definición y vintage Dst con la fuente física; obtener Kp, medidas locales, solar wind, dB/dt, TEC u otra variable pertinente al mecanismo donde proceda.
- Revisar documentos completos, especialmente registros de CMP, tabla de ferrocarriles y reportes FAA; obtener fuente operativa original cuando sólo se dispone de síntesis. Validar UTC, duración, fecha de publicación y campos dudosos (marcados en CSV).
- Establecer una **unidad emisor–episodio**, pero conservar entidades y relaciones separadas. Para activos de una filial, identificar matriz, porcentaje, momento del control y posible materialidad; distinguir proveedor del operador. No multiplicar el tamaño muestral por el número de observaciones del mismo evento.
- Reconstruir maestros de valores históricos (PERMNO/CUSIP/ISIN/ticker–mercado, fechas de fusiones/deslistados), clases y moneda. CMP, NSPI/NSH y Gazprom requieren trabajo específico. Consultar bibliotecas/licencias universitarias para CRSP, TAQ, OptionMetrics, TMX y proveedores nórdicos. No usar retrospectivamente el ticker del actual sucesor sin enlace.
- Antes de analizar retornos, verificar cobertura de OHLC, precios ajustados, volumen, observaciones faltantes y liquidez en ventana del evento y un tramo preevento suficiente; por ejemplo, evaluar si hay 120–250 sesiones previas cuando se considere un modelo de mercado diario, sin fijar aún ese requisito como filtro. Conservar fallos de acceso y motivos de exclusión; no confundir una serie mensual con diario.
- Definir los tiempos del choque físico y de la información pública según el objetivo. E05, E06, E07 y E10 tienen el mínimo en fin de semana; no forzar un retorno del propio día calendario. Comprobar horario de cada bolsa, feriados, sesión siguiente y posibles anuncios anticipados. Si el evento fue conocido retrospectivamente, su fecha de publicación posterior no es el tiempo del choque físico.
- Establecer criterios de exposición geográfica y tecnológica **ex ante**, comparables no afectados o menos expuestos, factores de mercado/sector y controles, y reglas de tratamiento de eventos concurrentes. No escoger emisores después de observar el rendimiento realizado. Mecanismos diferentes pueden exigir tratamientos distintos.
- Documentar las decisiones de exclusión por evidencia, indisponibilidad o materialidad, manteniendo los 15 episodios en el registro inicial. Un no hallazgo documental no implica ausencia de afectaciones.

## 9. Archivos y convenciones

- [afectaciones_geomagneticas.csv](afectaciones_geomagneticas.csv): clave única `impact_id`, referencia `event_id`, `entity_id`, Dst original y fechas, clasificación, atribución, consecuencia, limitación, identificadores y URLs.
- [entidades_y_proxies.csv](entidades_y_proxies.csv): relaciones entre `entity_id`, `event_ids` y `candidate_id`; puede haber varias filas por entidad. `NONE` indica que aún no hay candidato cotizado defendible. Las listas de eventos y fuentes se separan por punto y coma.
- [disponibilidad_financiera.csv](disponibilidad_financiera.csv): clave compuesta `event_id` + `candidate_id`, con situación histórica, mercado, moneda, estado de cada dimensión, fuente, acceso, limitaciones y verificación de ventana.
- Todos los CSV son UTF-8, delimitados por coma, con encabezados y referencias URL. Fechas conocidas en formato ISO; fechas parciales/horas inciertas se preservan como texto para evitar precisión espuria. Horas UTC, a menos que se indique explícitamente incertidumbre. `source_ids` permite cruzar con la bibliografía siguiente.
- Los identificadores son locales a este inventario y deben mapearse antes de integrarse con IDs existentes del repositorio. La fecha de consulta corresponde al corte de investigación, no a un nuevo dato de mercado.

## 10. Referencias portables

Las fuentes se ordenan por identificador estable. El título o autoría se identifica según la información recuperada; cuando no pudo comprobarse un campo se indica. Los enlaces llevan al original, archivo, DOI, proveedor o reproducción indicada. Una referencia a un resumen o extracto indexado no implica lectura integral ni descarga.

<a id="s01"></a>
- **S01.** L. Trichtchenko, Geological Survey of Canada. *Review of space weather events in solar cycle 23 (1998–2005), Open File 8765*. Publicación: 2021. [URL directa](https://publications.gc.ca/collections/collection_2025/rncan-nrcan/m183-2/M183-2-8765-eng.pdf). Localizador: Partes 1 y 2; resumen 1998 (p. 2), figura 2.9 y texto p. 21; PDF pp. 4, 22–23. Método de consulta: Extractos indexados del documento primario. Consultado: 2026-12-16.

<a id="s02"></a>
- **S02.** Foundation for Resilient Societies, con datos de Central Maine Power. *Comments on GMD operating procedures; Top 10 GMD Events for Central Maine Power*. Publicación: 2013. [URL directa](https://www.resilientsocieties.org/uploads/5/4/0/0/54008795/20130502-5065_28365332_.pdf#page=6). Localizador: Tabla p. 6 y comentario p. 5. Método de consulta: Extracto de documento secundario que reproduce registro empresarial. Consultado: 2026-12-16.

<a id="s03"></a>
- **S03.** John Kappenman, Metatech / FERC. *Geomagnetic Storms and Their Impacts on the U.S. Power Grid, Meta-R-319*. Publicación: 2010. [URL directa](https://www.ferc.gov/sites/default/files/2020-05/ferc_meta-r-319.pdf#page=24). Localizador: Comparación GIC medido y simulado, Chester, 4 mayo 1998. Método de consulta: Extracto indexado primario. Consultado: 2026-12-16.

<a id="s04"></a>
- **S04.** P. J. Chi et al.. *Plasmaspheric depletion and refilling associated with the September 25, 1998 magnetic storm observed by ground magnetometers at L = 2*. Publicación: sin fecha verificada. [URL directa](https://nweb.ngs.noaa.gov/PUBS_LIB/Plasmaspheric.pdf). Localizador: Resumen y p. 3. Método de consulta: Extracto indexado de artículo. Consultado: 2026-12-16.

<a id="s05"></a>
- **S05.** S. Basu et al.. *Ionospheric effects of major magnetic storms during the International Space Weather Period of September and October 1999*. Publicación: 2001-12-01. [URL directa](https://doi.org/10.1029/2001JA001116). DOI: 10.1029/2001JA001116. Localizador: Tabla 1b p. 30411, Plate 2 p. 30401. Método de consulta: Extractos indexados de artículo original. Consultado: 2026-12-16.

<a id="s06"></a>
- **S06.** Geological Survey of Canada / Space Weather Canada. *Chronology of effects*. Publicación: sin fecha verificada. [URL directa](https://spaceweather.gc.ca/tech/se-chr-en.php). Localizador: Secciones 2000, 2001 y 2004. Método de consulta: Texto recuperado; síntesis institucional, cita estudios originales. Consultado: 2026-12-16.

<a id="s07"></a>
- **S07.** Richard Waggel, FERC. *Addressing Space Weather Impacts on the US Electric Grid*. Publicación: 2014. [URL directa](https://www.spaceweather.gov/sites/default/files/images/u33/AddressingSpaceWeatherImpactsontheUSElectricGrid_RichardWaggel_FERC.pdf#page=7). Localizador: Diapositiva de incidentes históricos. Método de consulta: Extracto indexado; síntesis regulatoria, sin detalle de incidentes. Consultado: 2026-12-16.

<a id="s08"></a>
- **S08.** E. A. Eroshenko et al.. *Effects of strong geomagnetic storms on Northern railways in Russia*. Publicación: 2010-11-01. [URL directa](https://doi.org/10.1016/j.asr.2010.05.017). DOI: 10.1016/j.asr.2010.05.017. Localizador: Resumen, Advances in Space Research 46(9), 1102–1110. Método de consulta: Resumen de artículo original. Consultado: 2026-12-16.

<a id="s09"></a>
- **S09.** Equipo de investigación de ferrocarriles rusos, European Space Weather Week II. *Railways: list of geomagnetic storms with anomaly effects in railway operating*. Publicación: 2005. [URL directa](https://swe.ssa.esa.int/TECEES/spweather/workshops/eswwII/proc/Session5/Rail-ESWW2.pdf#page=16). Localizador: Tabla de eventos, diapositiva 16. Método de consulta: Extracto indexado de presentación técnica. Consultado: 2026-12-16.

<a id="s10"></a>
- **S10.** Autores de Geomagnetic Disturbances Impacts on Power Systems: Risk Analysis and Mitigation Strategies. *Pipelines — Table 2.4, List of severe magnetic storms when failures have occurred in the automatic system of Northern railway*. Publicación: sin fecha verificada. [URL directa](https://ebrary.net/180828/engineering/pipelines). Localizador: Tabla 2.4. Método de consulta: Texto recuperado, reproducción secundaria. Consultado: 2026-12-16.

<a id="s11"></a>
- **S11.** A. Viljanen et al.. *Recordings of Geomagnetically Induced Currents in the Finnish Natural Gas Pipeline*. Publicación: 2010. [URL directa](https://www.geophysica.fi/pdf/geophysica_2010_46_1-2_059_viljanen.pdf#page=7). Localizador: Tabla 3, p. 65; recuento de muestras de 10 s con valor absoluto superior a 5 A. Método de consulta: Extracto indexado original. Consultado: 2026-12-16.

<a id="s12"></a>
- **S12.** Finnish Meteorological Institute. *GIC recordings in the Finnish natural gas pipeline — ASCII files*. Publicación: sin fecha verificada. [URL directa](https://space.fmi.fi/gic/man_ascii/). Localizador: Archivo anual y ubicación de estación. Método de consulta: Texto recuperado; fuente de datos propia, no descargada. Consultado: 2026-12-16.

<a id="s13"></a>
- **S13.** Shixuan Zhang et al.. *Statistical Study of Loss of GPS Signals Caused by Severe and Great Geomagnetic Storms*. Publicación: 2020. [URL directa](https://doi.org/10.1029/2019JA027749). DOI: 10.1029/2019JA027749. Localizador: Tabla 1, GLGS máximo L2; 2000-04-07, 2000-08-12, 2001-03-31, 2003-11-20, 2004-11-08 y 2005-05-15. Método de consulta: Resumen original y tabla recuperada de versión indexada. Consultado: 2026-12-16.

<a id="s14"></a>
- **S14.** E. Astafyeva et al. (autoría según artículo). *Geomagnetic storms, super-storms, and their impacts on GPS-based navigation systems*. Publicación: 2014. [URL directa](https://doi.org/10.1002/2014SW001072). DOI: 10.1002/2014SW001072. Localizador: Tabla de eventos, sección 3.2 y caso 15 mayo 2005. Método de consulta: Texto original recuperado. Consultado: 2026-12-16.

<a id="s15"></a>
- **S15.** FAA, William J. Hughes Technical Center. *WAAS Performance Analysis Report, octubre–diciembre 2003*. Publicación: 2004-01-30. [URL directa](https://www.nstb.tc.faa.gov/reports/waaspan7.pdf#page=2). Localizador: Resumen ejecutivo; episodios 20–22 noviembre y 29–31 octubre diferenciados. Método de consulta: Extracto indexado primario. Consultado: 2026-12-16.

<a id="s16"></a>
- **S16.** L. Trichtchenko et al.. *November 2004 space weather events: Real-time observations and forecasts*. Publicación: 2007. [URL directa](https://doi.org/10.1029/2006SW000281). DOI: 10.1029/2006SW000281. Localizador: Párrafos 34–37; figuras 6–7; https://nora.nerc.ac.uk/id/eprint/1094/1/2006SW000281.pdf#page=11. Método de consulta: Texto y extracto original. Consultado: 2026-12-16.

<a id="s17"></a>
- **S17.** Autores del estudio en Journal of Space Weather and Space Climate. *Observations and modeling of GIC in the Chinese large-scale high-voltage power networks*. Publicación: 2014. [URL directa](https://www.swsc-journal.org/articles/swsc/pdf/2014/01/swsc130009.pdf). Localizador: Figura 1, Ling'ao, 7–8 y 9–10 noviembre 2004. Método de consulta: Extracto indexado original. Consultado: 2026-12-16.

<a id="s18"></a>
- **S18.** Autores de Chinese Journal of Geophysics. *Strong Magnetic Storm's Influence on China's Guangdong Power Grid*. Publicación: 2008 (publicación electrónica posterior). [URL directa](https://doi.org/10.1002/cjg2.1261). DOI: 10.1002/cjg2.1261. Localizador: Resumen, 47 A y 55.8 A en Ling'ao. Método de consulta: Resumen original. Consultado: 2026-12-16.

<a id="s19"></a>
- **S19.** FAA. *WAAS Performance Analysis Report 52*. Publicación: 2015-04. [URL directa](https://www.nstb.tc.faa.gov/reports/waaspan52.pdf#page=42). Localizador: Resumen de disponibilidad Alaska; enlace a DR 127 en https://www.nstb.tc.faa.gov/DisplayDiscrepancyReport.htm. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s20"></a>
- **S20.** T. Divett et al.. *Geomagnetically Induced Current Model Validation From New Zealand's South Island*. Publicación: 2020. [URL directa](https://doi.org/10.1029/2020SW002494). DOI: 10.1029/2020SW002494. Localizador: Resumen y datos GIC en 23 transformadores Transpower. Método de consulta: Resumen original. Consultado: 2026-12-16.

<a id="s21"></a>
- **S21.** USGS, J. Love y E. Rigler. *March 17, 2015 Magnetic Disturbance*. Publicación: 2019-02-19 (texto actualizado en 2015). [URL directa](https://www.usgs.gov/programs/geomagnetism/science/march-17-2015-magnetic-disturbance). Localizador: Nota 1: observatorio Deadhorse y Schlumberger. Método de consulta: Texto institucional recuperado. Consultado: 2026-12-16.

<a id="s23"></a>
- **S23.** FAA. *WAAS Performance Analysis Report 90 v1.0*. Publicación: 2024. [URL directa](https://www.nstb.tc.faa.gov/reports/FAA_WAAS_PAN_Report_90_v1.0.pdf#page=15). Localizador: Fila 12 agosto 2024, LPV/LPV200. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s24"></a>
- **S24.** FAA. *GPS SPS Performance Analysis Report 127*. Publicación: 2024. [URL directa](https://www.nstb.tc.faa.gov/reports/FAA_SPS_PAN_Report_127_v1.0.pdf#page=46). Localizador: Tabla 6-1 y cumplimiento SPS. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s25"></a>
- **S25.** PJM Interconnection. *Oct. 11 Update: Geomagnetic Disturbance Warning Extended to 2 p.m. Friday*. Publicación: 2024-10-10 (actualización 2024-10-11). [URL directa](https://insidelines.pjm.com/pjm-issues-geomagnetic-disturbance-warning/). Localizador: Aviso y escalada a acción GMD; sin impacto significativo. Método de consulta: Texto del operador recuperado. Consultado: 2026-12-16.

<a id="s26"></a>
- **S26.** FAA. *DR 170 Iono Activity October 10–11 2024*. Publicación: 2024. [URL directa](https://www.nstb.tc.faa.gov/Discrepancy%20Reports%20PDF/DR%20170%20Iono%20Activity%20October%2010-11%202024.pdf#page=2). Localizador: P. 2; pérdida LP, LPV y LPV-200 por detector ESD. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s27"></a>
- **S27.** Solar-Terrestrial Centre of Excellence (STCE). *Impacts from a severe geomagnetic storm*. Publicación: 2024-10. [URL directa](https://stce.be/news/729/welcome.html). Localizador: WAAS, EGNOS, avisos PECASUS y ausencia de reportes de agricultores. Método de consulta: Texto técnico recuperado. Consultado: 2026-12-16.

<a id="s28"></a>
- **S28.** D. M. Oliveira, E. Zesta y D. Nandy. *The 10 October 2024 geomagnetic storm may have caused the premature reentry of a Starlink satellite*. Publicación: 2025-01-06. [URL directa](https://doi.org/10.3389/fspas.2024.1522139). DOI: 10.3389/fspas.2024.1522139. Localizador: Resumen, SL-1089; preprint 2024-11-03 https://arxiv.org/abs/2411.01654. Método de consulta: Texto/resumen original; inferencia cualitativa. Consultado: 2026-12-16.

<a id="s29"></a>
- **S29.** NASA, Desiree Apodaca. *NASA’s ESCAPADE Launch Shifted by Solar Storms, Now Targeting Nov. 13*. Publicación: 2025-11-13. [URL directa](https://science.nasa.gov/blogs/escapade/2025/11/13/nasas-escapade-launch-shifted-by-solar-storms-now-targeting-nov-13/). Localizador: Párrafo inicial y explicación de clima espacial. Método de consulta: Texto original recuperado. Consultado: 2026-12-16.

<a id="s30"></a>
- **S30.** Blue Origin. *New Glenn Launches NASA’s ESCAPADE, Lands Fully Reusable Booster*. Publicación: 2025-11-13. [URL directa](https://www.blueorigin.com/news/new-glenn-launches-nasa-escapade-lands-fully-reusable-booster). Localizador: Éxito del lanzamiento el 13 noviembre. Método de consulta: Texto del operador recuperado. Consultado: 2026-12-16.

<a id="s31"></a>
- **S31.** Rocket Lab. *Rocket Lab-Built Twin Spacecraft Begin Mars Journey for NASA and UC Berkeley’s ESCAPADE Mission*. Publicación: 2025-11-13. [URL directa](https://investors.rocketlabcorp.com/news-releases/news-release-details/rocket-lab-built-twin-spacecraft-begin-mars-journey-nasa-and-uc). Localizador: Primer párrafo; titular de Nasdaq y fabricante. Método de consulta: Texto corporativo recuperado. Consultado: 2026-12-16.

<a id="s32"></a>
- **S32.** ESA. *ESA monitoring November 2025 space weather event*. Publicación: 2025-11-12, act. 2025-11-14. [URL directa](https://www.esa.int/articles/esa-monitoring-november-2025-space-weather-event). Localizador: Cronología y estimated impact; distinguir fulguraciones y CME. Método de consulta: Texto institucional. Consultado: 2026-12-16.

<a id="s33"></a>
- **S33.** FAA. *WAAS Performance Analysis Report 95*. Publicación: 2026-01. [URL directa](https://www.nstb.tc.faa.gov/reports/FAA_WAAS_PAN_Report_95_v1.0.pdf#page=30). Localizador: Tabla de eventos 12 noviembre, pp. 23–24 impresas. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s34"></a>
- **S34.** FAA. *GPS SPS Performance Analysis Report 132*. Publicación: 2026-01. [URL directa](https://www.nstb.tc.faa.gov/reports/FAA_SPS_PAN_Report_132_v1.0.pdf#page=49). Localizador: Tabla 6-1, 12 noviembre; SPS dentro de requisitos. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s35"></a>
- **S35.** Be Safe – Work Alone Monitoring. *Important Notice: Potential GPS and Communication Impacts (Nov 11–13)*. Publicación: 2025-11-12. [URL directa](https://be-safe.ca/important-notice-potential-gps-and-communication-impacts-nov-11-13/). Localizador: Aviso a clientes; no declara incidente propio. Método de consulta: Texto corporativo. Consultado: 2026-12-16.

<a id="s36"></a>
- **S36.** FAA. *WAAS Performance Analysis Report 96*. Publicación: 2026-04. [URL directa](https://www.nstb.tc.faa.gov/reports/FAA_WAAS_PAN_Report_96_v1.0.pdf#page=16). Localizador: P. 8 impresa; filas 19 y 20 enero 2026. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s37"></a>
- **S37.** ESA. *ESA monitoring January 2026 space weather event*. Publicación: 2026-01-20. [URL directa](https://www.esa.int/articles/esa-monitoring-january-2026-space-weather-event). Localizador: Pico de radiación S4 del 19 enero; mitigación potencial. Método de consulta: Texto institucional. Consultado: 2026-12-16.

<a id="s38"></a>
- **S38.** NOAA SWPC. *G4 (Severe) Geomagnetic Storm Watch for 20 January UTC-Day*. Publicación: 2026-01-19. [URL directa](https://www.spaceweather.gov/news/g4-severe-geomagnetic-storm-watch-20-january-utc-day). Localizador: Alerta antes del episodio. Método de consulta: Texto primario. Consultado: 2026-12-16.

<a id="s39"></a>
- **S39.** Province of Nova Scotia. *Form 18-K 2013, Certain Crown Corporations and Agencies*. Publicación: 2013. [URL directa](https://novascotia.ca/finance/site-finance/media/finance/Form_18-K_2013.pdf#page=67). Localizador: Privatización NSPI, agosto 1992. Método de consulta: Extracto oficial. Consultado: 2026-12-16.

<a id="s40"></a>
- **S40.** Province of Nova Scotia. *Nova Scotia Power Finance Corporation, Crown Corporation Business Plans*. Publicación: 2001. [URL directa](https://www.novascotia.ca/sites/default/files/documents/budget-archive/Budget-2001-Crown-Corp-Business-Plans.pdf#page=175). Localizador: Reorganización y nombre Emera en julio 2000. Método de consulta: Extracto oficial. Consultado: 2026-12-16.

<a id="s41"></a>
- **S41.** History of Nova Scotia, compilación histórica. *History of Nova Scotia with special attention given to Communications and Transportation (1998 August)*. Publicación: sin fecha verificada. [URL directa](https://newscotland1398.ca/history-of-nova-scotia-3/). Localizador: Reproducción Halifax Chronicle-Herald 8 agosto 1998, símbolo NSI. Método de consulta: Fuente secundaria; confirmar ticker en bolsa. Consultado: 2026-12-16.

<a id="s42"></a>
- **S42.** Library and Archives Canada, archivo de sitio histórico. *NS Electric Power Companies*. Publicación: sin fecha verificada. [URL directa](https://epe.lac-bac.gc.ca/100/205/300/nova_scotias_electronic_attic/07-04-09/www.littletechshoppe.com/ns1625/electric.html?nodisclaimer=1). Localizador: Canje 1:1 1 enero 1999; negociación 6 enero; cita informes anuales. Método de consulta: Texto secundario recuperado. Consultado: 2026-12-16.

<a id="s43"></a>
- **S43.** Central Maine Power, SEC. *Form 10-K, 2001*. Publicación: 2002. [URL directa](https://www.sec.gov/Archives/edgar/data/18675/000104686102000012/ektxt01.htm). Localizador: Historia de CMP, reorganización septiembre 1998 y conversión de acciones. Método de consulta: Texto oficial. Consultado: 2026-12-16.

<a id="s44"></a>
- **S44.** CMP Group, SEC. *Form 8-K, merger with Energy East*. Publicación: 2000-09-01. [URL directa](https://www.sec.gov/Archives/edgar/data/1059259/000104686100000034/0001.htm). Localizador: Fusión y conversión. Método de consulta: Texto oficial. Consultado: 2026-12-16.

<a id="s45"></a>
- **S45.** Informe de inversiones (autor no confirmado en extracto). *Annual Report 1999*. Publicación: 1999. [URL directa](https://getz-associates.com/uploads/3/6/4/8/36487544/1999_annual_report_-_complete.pdf#page=8). Localizador: CMP Group, NYSE CTP. Método de consulta: Extracto secundario; verificar en maestro de valores. Consultado: 2026-12-16.

<a id="s46"></a>
- **S46.** OECD/IEA. *Natural Gas Information 2000*. Publicación: 2000. [URL directa](https://www.oecd.org/content/dam/oecd/en/publications/reports/2000/08/natural-gas-information-2000_g1gh1a48/nat_gas-2000-en.pdf#page=497). Localizador: Finland: propiedad y operación Gasum. Método de consulta: Extracto institucional. Consultado: 2026-12-16.

<a id="s47"></a>
- **S47.** Gasum. *Annual Report 2003*. Publicación: 2003. [URL directa](https://web.lib.aalto.fi/fi/old/yrityspalvelin/pdf/2003/Egasum2003.pdf#page=3). Localizador: Accionistas: Fortum 25%. Método de consulta: Extracto corporativo. Consultado: 2026-12-16.

<a id="s48"></a>
- **S48.** Fortum. *Annual Report 2005*. Publicación: 2005. [URL directa](https://web.lib.aalto.fi/fi/old/yrityspalvelin/pdf/2005/Ffortum2005.pdf#page=116). Localizador: Participaciones Gasum 31% en 2004 y 2005; fecha exacta de adquisición por verificar. Método de consulta: Extracto corporativo. Consultado: 2026-12-16.

<a id="s49"></a>
- **S49.** Fortum. *Share information*. Publicación: sin fecha verificada. [URL directa](https://www.fortum.com/investors/share-information). Localizador: Listado desde 1998-12-18 y ticker FORTUM. Método de consulta: Texto corporativo. Consultado: 2026-12-16.

<a id="s50"></a>
- **S50.** UNECE. *Rail reform and private sector participation, ECE/TRANS/SC.2/2017/2*. Publicación: 2017. [URL directa](https://unece.org/DAM/trans/doc/2017/sc2/ECE-TRANS-SC.2-2017-02e.pdf#page=14). Localizador: RZD creado en 2003, propiedad estatal. Método de consulta: Extracto oficial. Consultado: 2026-12-16.

<a id="s51"></a>
- **S51.** CGN Power, HKEX. *Global Offering — Prospectus*. Publicación: 2014-11-27. [URL directa](https://www.hkexnews.hk/listedco/listconews/sehk/2014/1127/ltn20141127047.pdf#page=111). Localizador: Reorganización 2014, participación CGNPC en Ling'ao. Método de consulta: Extracto oficial. Consultado: 2026-12-16.

<a id="s52"></a>
- **S52.** Transpower New Zealand. *Annual Report 2014–15*. Publicación: 2015. [URL directa](https://static.transpower.co.nz/public/uncontrolled_docs/Transpower%202014-15%20Annual%20Report.pdf?VersionId=1oHX85WY1GU8M55Ck_aigbVujYx410Es). Localizador: Directors' report; red nacional. Método de consulta: Extracto corporativo. Consultado: 2026-12-16.

<a id="s53"></a>
- **S53.** New Zealand Treasury. *Transpower New Zealand Limited*. Publicación: sin fecha verificada. [URL directa](https://www.treasury.govt.nz/information-and-services/commercial-portfolio-and-advice/commercial-portfolio/transpower-new-zealand-limited). Localizador: State-owned enterprise. Método de consulta: Texto institucional. Consultado: 2026-12-16.

<a id="s54"></a>
- **S54.** US DOT Office of Inspector General. *Status of FAA's Major Acquisitions as of May 2003*. Publicación: 2003. [URL directa](https://www.oig.dot.gov/sites/default/files/av2003045.pdf#page=19). Localizador: Exhibit D: Raytheon contratista WAAS. Método de consulta: Extracto oficial. Consultado: 2026-12-16.

<a id="s55"></a>
- **S55.** Raytheon. *New satellite payload ensures safe and efficient air travel*. Publicación: 2015-04-21. [URL directa](https://raytheon.mediaroom.com/2015-04-21-New-satellite-payload-ensures-safe-and-efficient-air-travel). Localizador: RTN NYSE y contrato WAAS. Método de consulta: Texto corporativo. Consultado: 2026-12-16.

<a id="s56"></a>
- **S56.** Raytheon. *FAA awards Raytheon Intelligence & Space contract to modernize WAAS*. Publicación: 2022-09-14. [URL directa](https://raytheon.mediaroom.com/2022-09-14-FAA-awards-Raytheon-Intelligence-Space-contract-to-modernize-WAAS). Localizador: RTX NYSE, contrato de actualización 10 años. Método de consulta: Texto corporativo. Consultado: 2026-12-16.

<a id="s57"></a>
- **S57.** Exelon, SEC. *Form 10-K 2024*. Publicación: 2025. [URL directa](https://www.sec.gov/Archives/edgar/data/27879/000110935725000043/exc-20241231.htm). Localizador: Utility Registrants, members of PJM, transmisión. Método de consulta: Texto oficial. Consultado: 2026-12-16.

<a id="s58"></a>
- **S58.** Iridium Communications, SEC. *Form 10-K 2024*. Publicación: 2025. [URL directa](https://www.sec.gov/Archives/edgar/data/1418819/000162828025005302/irdm-20241231.htm). Localizador: Portada e Item 1, red LEO. Método de consulta: Texto oficial. Consultado: 2026-12-16.

<a id="s59"></a>
- **S59.** Rocket Lab. *Rocket Lab Completes Merger with Vector Acquisition Corporation to Become Publicly Traded End-to-End Space Company*. Publicación: 2021-08-25. [URL directa](https://rocketlabcorp.com/updates/rocket-lab-completes-merger-with-vector-acquisition-corporation-to-become-publicly-traded-end-to-end-space-company/). Localizador: Inicio de cotización RKLB. Método de consulta: Texto corporativo. Consultado: 2026-12-16.

<a id="s60"></a>
- **S60.** Reuters. *SpaceX's business and finances: rockets, satellite communications and budding AI*. Publicación: 2026-04-01. [URL directa](https://www.reuters.com/business/aerospace-defense/spacexs-business-finances-rockets-satellite-communications-budding-ai-2026-04-01/). Localizador: Carácter privado y proceso de IPO posterior a 2024. Método de consulta: Extracto periodístico. Consultado: 2026-12-16.

<a id="s61"></a>
- **S61.** Reuters. *Blue Origin's New Glenn rocket deploys Mars satellites, sticks booster landing*. Publicación: 2025-11-13. [URL directa](https://www.reuters.com/science/blue-origin-launches-new-glenn-rocket-companys-first-nasa-scale-science-mission-2025-11-13/). Localizador: Propiedad Jeff Bezos; operador del lanzamiento. Método de consulta: Extracto periodístico. Consultado: 2026-12-16.

<a id="s62"></a>
- **S62.** CRSP / Aalto Datahub. *CRSP Center for Research in Security Prices*. Publicación: sin fecha verificada. [URL directa](https://datahub.aalto.fi/en/data-sources/crsp-center-for-research-in-security-prices). Localizador: Precios, retornos, volumen, PERMNO y delistings. Método de consulta: Descripción institucional del proveedor. Consultado: 2026-12-16.

<a id="s63"></a>
- **S63.** NYSE. *Daily TAQ*. Publicación: sin fecha verificada. [URL directa](https://www.nyse.com/data-products/catalog/daily-taq). Localizador: Historial estadounidense desde 1993. Método de consulta: Texto de proveedor. Consultado: 2026-12-16.

<a id="s64"></a>
- **S64.** OptionMetrics. *IvyDB US*. Publicación: sin fecha verificada. [URL directa](https://optionmetrics.com/united-states/). Localizador: Opciones EOD e IV desde enero 1996. Método de consulta: Texto de proveedor. Consultado: 2026-12-16.

<a id="s65"></a>
- **S65.** TMX Datalinx. *Daily Record*. Publicación: sin fecha verificada. [URL directa](https://www.tmxwebstore.com/products/daily-record). Localizador: Acciones TSX; archivos PDF desde 1998; requiere autenticación. Método de consulta: Texto de proveedor. Consultado: 2026-12-16.

<a id="s66"></a>
- **S66.** QuoteMedia / TMX PowerStream. *Historical Data Coverage*. Publicación: sin fecha verificada. [URL directa](https://tmxpowerstream.quotemedia.com/pdfs/QuoteMediaDataCoverage.pdf#page=12). Localizador: Valores canadienses desde 1990, ajustes corporativos. Método de consulta: Extracto de proveedor. Consultado: 2026-12-16.

<a id="s67"></a>
- **S67.** Nasdaq. *Nordic and Baltic HistoricalView*. Publicación: sin fecha verificada. [URL directa](https://www.nasdaq.com/products/data/nordic-baltic/historicalview). Localizador: Datos de mercados nordicos; fecha inicial específica sin confirmar. Método de consulta: Texto de proveedor. Consultado: 2026-12-16.

<a id="s68"></a>
- **S68.** Yahoo Finance. *Rocket Lab Corporation (RKLB) Historical Prices*. Publicación: consulta 2026-12-16. [URL directa](https://ca.finance.yahoo.com/quote/RKLB/history/). Localizador: Filas 12 y 13 noviembre 2025, OHLC, ajustado, volumen. Método de consulta: Filas indexadas del agregador. Consultado: 2026-12-16.

<a id="s69"></a>
- **S69.** Digrin. *Emera Incorporated price history*. Publicación: consulta 2026-12-16. [URL directa](https://www.digrin.com/stocks/detail/EMA.TO/price). Localizador: Precios mensuales 1998–1999; no prueba frecuencia diaria. Método de consulta: Texto de agregador. Consultado: 2026-12-16.

<a id="s70"></a>
- **S70.** Fortum. *Annual Report 2009*. Publicación: 2010-03-03. [URL directa](https://www.globenewswire.com/news-release/2010/03/03/156895/0/en/files/90640/0/fortum_ar09_en.pdf#page=178). Localizador: Share key figures, 1998–2009. Método de consulta: Extracto corporativo. Consultado: 2026-12-16.

<a id="s71"></a>
- **S71.** Raytheon, SEC. *Investor Information 2002 annual report*. Publicación: 2003. [URL directa](https://www.sec.gov/Archives/edgar/vprr/0301/03019412.pdf#page=18). Localizador: Símbolo RTN NYSE. Método de consulta: Extracto oficial. Consultado: 2026-12-16.

<a id="s72"></a>
- **S72.** NOAA SWPC. *Space Weather Impacts*. Publicación: sin fecha verificada. [URL directa](https://www.spaceweather.gov/impacts). Localizador: Distinción mecanismos G/R/S. Método de consulta: Texto institucional. Consultado: 2026-12-16.

<a id="s73"></a>
- **S73.** USGS. *What a Solar Superstorm Could Mean for the US*. Publicación: 2025-12-10. [URL directa](https://www.usgs.gov/news/featured-story/what-a-solar-superstorm-could-mean-us). Localizador: Informe de apagón HF y aplazamiento; la atribución R/G requiere ESA. Método de consulta: Texto institucional. Consultado: 2026-12-16.

<a id="s74"></a>
- **S74.** FAA. *GPS SPS Performance Analysis Report 128*. Publicación: 2025. [URL directa](https://www.nstb.tc.faa.gov/reports/FAA_SPS_PAN_Report_128_v1.0.pdf#page=47). Localizador: Tabla 6-1 y cumplimiento de SPS 10 octubre 2024. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s75"></a>
- **S75.** NOAA SWPC. *Severe (G4) Geomagnetic Storms Observed – 12 Aug 2024*. Publicación: 2024-08-12. [URL directa](https://www.spaceweather.gov/news/severe-g4-geomagnetic-storms-observed-12-aug-2024). Localizador: G4 observado; alerta. Método de consulta: Texto primario. Consultado: 2026-12-16.

<a id="s76"></a>
- **S76.** USGS, J. Love y G. Hayes. *August 12, 2024 Magnetic Disturbance*. Publicación: 2024-08-12. [URL directa](https://www.usgs.gov/programs/geomagnetism/science/august-12-2024-magnetic-disturbance). Localizador: Informe preliminar Dst y riesgo. Método de consulta: Texto primario. Consultado: 2026-12-16.

<a id="s77"></a>
- **S77.** SEC, Rocket Lab. *Form 10-Q period ended September 30 2025*. Publicación: 2025-11-10. [URL directa](https://investors.rocketlabcorp.com/static-files/59b44d1b-ac9d-4c2a-b1b3-2af29fe076b5). Localizador: Fecha de filing cercana al evento; estructura corporativa. Método de consulta: Extracto oficial. Consultado: 2026-12-16.

<a id="s78"></a>
- **S78.** New Zealand Exchange. *Transpower New Zealand Limited (TRP)*. Publicación: consulta 2026-12-16. [URL directa](https://www.nzx.com/companies/TRP/analysis). Localizador: Instrumentos de deuda; no confundir con acciones. Método de consulta: Texto de bolsa. Consultado: 2026-12-16.

<a id="s81"></a>
- **S81.** NASA ISTP. *Sun-Earth Connections Events: September 1998*. Publicación: 1998. [URL directa](https://pwg.gsfc.nasa.gov/istp/events/1998sept23/). Localizador: Cronología física y Dst preliminar. Método de consulta: Texto institucional. Consultado: 2026-12-16.

<a id="s82"></a>
- **S82.** AP. *Solar storms delay the launch of Blue Origin's big new rocket with Mars orbiters for NASA*. Publicación: 2025-11-12. [URL directa](https://apnews.com/article/87946ca6bb47601055642740e80b7dd4). Localizador: Noticia contemporánea del retraso (16:05 UTC según metadato de búsqueda). Método de consulta: Extracto contemporáneo. Consultado: 2026-12-16.

<a id="s83"></a>
- **S83.** Fortum / Annual Report 1999. *Annual Report 1999, discontinued operations*. Publicación: 1999. [URL directa](https://web.lib.aalto.fi/fi/old/yrityspalvelin/pdf/1999/Efortum1999.pdf#page=33). Localizador: Venta participación mayoritaria en Gasum a 25% en mayo 1999. Método de consulta: Extracto corporativo. Consultado: 2026-12-16.

<a id="s84"></a>
- **S84.** Energy East, SEC. *Form 10-K 2002*. Publicación: 2003. [URL directa](https://www.sec.gov/Archives/edgar/data/1046861/000104686103000010/cmbktxt02.htm). Localizador: CMP Group subsidiaria desde 2000. Método de consulta: Texto oficial. Consultado: 2026-12-16.

<a id="s85"></a>
- **S85.** New York Department of Public Service, análisis de empresa. *Energy East Corp. (NYSE-EAS)*. Publicación: 2010 (fecha exacta no verificada). [URL directa](https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7B27395F35-EEB9-4C3A-82D3-4B2A2BD33AAA%7D#page=2). Localizador: Ticker histórico y estructura. Método de consulta: Extracto documental. Consultado: 2026-12-16.

<a id="s87"></a>
- **S87.** PJM Interconnection. *2024 Annual Financial Report*. Publicación: 2025. [URL directa](https://www.pjm.com/-/media/DotCom/committees-groups/committees/fc/postings/2024/2024-annual-financial-report.pdf#page=13). Localizador: RTO independiente de miembros. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s88"></a>
- **S88.** NOAA SWPC. *Space Weather Highlights, 19–25 January 2026*. Publicación: 2026-01-26. [URL directa](https://www.ngdc.noaa.gov/stp/space-weather/swpc-products/weekly_reports/PRFs_of_SGD/2026/01/prf2630.pdf#page=1). Localizador: G4 19–20 enero, S4 19 enero. Método de consulta: Extracto primario. Consultado: 2026-12-16.

<a id="s89"></a>
- **S89.** Enbridge. *2001 EHS Report*. Publicación: 2001. [URL directa](https://www.enbridge.com/~/media/Enb/Documents/CSR/Reports/2001_EHS_Report.pdf#page=4). Localizador: Red y cotización TSX ENB / NASDAQ ENBR. Método de consulta: Extracto corporativo. Consultado: 2026-12-16.

<a id="s90"></a>
- **S90.** Stock Analysis on Net. *RTX stock price trends*. Publicación: consulta 2026-12-16. [URL directa](https://www.stock-analysis-on.net/NYSE/Company/RTX-Corp/Stock-Price-Trends). Localizador: Fila 12 noviembre 2025, no demuestra volumen. Método de consulta: Texto agregador. Consultado: 2026-12-16.

<a id="s91"></a>
- **S91.** Yahoo Finance. *RTX Corporation historical prices*. Publicación: consulta 2026-12-16. [URL directa](https://finance.yahoo.com/quote/RTX/history/). Localizador: Filas enero 2026 próximas al evento, no se constató fila día 20 en extracto. Método de consulta: Extracto de agregador. Consultado: 2026-12-16.

<a id="s92"></a>
- **S92.** FAA. *WAAS technical reports index*. Publicación: consulta 2026-12-16. [URL directa](https://www.nstb.tc.faa.gov/DisplayDiscrepancyReport.htm). Localizador: DR 127 marzo 2015. Método de consulta: Texto oficial. Consultado: 2026-12-16.

<a id="s94"></a>
- **S94.** A. Pulkkinen et al. / USGS. *Geomagnetic storm of 29–31 October 2003: Geomagnetically induced currents and their relation to problems in the Swedish high-voltage power transmission system*. Publicación: 2005. [URL directa](https://doi.org/10.1029/2004SW000123). DOI: 10.1029/2004SW000123. Localizador: Fecha Halloween, excluir de noviembre 20. Método de consulta: Texto original. Consultado: 2026-12-16.

<a id="s95"></a>
- **S95.** Central Maine Power / SEC. *SEC News Digest, August 11 1998*. Publicación: 1998-08-11. [URL directa](https://www.sec.gov/news/digest/1998/dig081198.pdf#page=7). Localizador: Autorización reorganización accionaria. Método de consulta: Extracto oficial. Consultado: 2026-12-16.

<a id="s96"></a>
- **S96.** Raytheon. *FAA awards Raytheon two-year contract extension on Wide Area Augmentation System navigation aid*. Publicación: 2012-04-24. [URL directa](https://www.prnewswire.com/news-releases/faa-awards-raytheon-two-year-contract-extension-on-wide-area-augmentation-system-navigation-aid-148652915.html). Localizador: Contratista principal y extensión, relación previa a 2015. Método de consulta: Comunicado corporativo. Consultado: 2026-12-16.

<a id="s98"></a>
- **S98.** FAA. *WAAS Report Card on GPS, November 2025*. Publicación: 2025-11. [URL directa](https://www.nstb.tc.faa.gov/reports/ReportCards/2025%2011.pdf#page=3). Localizador: Gráfica de cobertura CONUS. Método de consulta: Extracto gráfico primario. Consultado: 2026-12-16.

<a id="s99"></a>
- **S99.** USGS / NOAA. *Electric Power Transmission*. Publicación: sin fecha verificada. [URL directa](https://www.spaceweather.gov/impacts/electric-power-transmission). Localizador: Mecanismo GIC, no incidente específico. Método de consulta: Texto institucional. Consultado: 2026-12-16.

<a id="s100"></a>
- **S100.** Trimble Navigation Limited, SEC. *1997 Form 10-K*. Publicación: 1998. [URL directa](https://www.sec.gov/Archives/edgar/data/864749/0000864749-98-000004.txt). Localizador: Portada y descripción de productos GPS. Método de consulta: Texto original recuperado. Consultado: 2026-12-16.

<a id="s101"></a>
- **S101.** Trimble. *Annual Report 2000*. Publicación: 2001. [URL directa](https://www.annualreports.com/HostedData/AnnualReportArchive/t/NASDAQ_TRMB_2000.pdf#page=2). Localizador: Aplicaciones de GPS, agricultura y guiado. Método de consulta: Extracto de informe corporativo. Consultado: 2026-12-16.

<a id="s102"></a>
- **S102.** Trimble. *2003 Form 10-K*. Publicación: 2004. [URL directa](https://stocklight.com/stocks/us/nasdaq-trmb/trimble/annual-reports/nasdaq-trmb-2003-10K-03596535.pdf#page=3). Localizador: Descripción de distorsión ionosférica de GPS. Método de consulta: Extracto de copia de informe corporativo. Consultado: 2026-12-16.

<a id="s103"></a>
- **S103.** Gazprom, SEC archive. *Gazprom annual report 2004 (archivo SEC)*. Publicación: 2005. [URL directa](https://www.sec.gov/Archives/edgar/vprr/0500/05007078.pdf#page=21). Localizador: Negociación local y ADS; verificar clase e identificador. Método de consulta: Extracto de informe corporativo. Consultado: 2026-12-16.

<a id="s104"></a>
- **S104.** Gazprom, SEC archive. *Gazprom Annual Report (archivo SEC)*. Publicación: 2002. [URL directa](https://www.sec.gov/Archives/edgar/vprr/0206/02069090.pdf#page=18). Localizador: Mercado local RTS y ADS Londres. Método de consulta: Extracto de informe corporativo. Consultado: 2026-12-16.

<a id="s105"></a>
- **S105.** Gazprom. *Annual Report 2018*. Publicación: 2019. [URL directa](https://fs.moex.com/f/11717/gazprom-annual-report-2018-en.pdf#page=205). Localizador: Historial de cotización desde 1996. Método de consulta: Extracto corporativo retrospectivo. Consultado: 2026-12-16.

