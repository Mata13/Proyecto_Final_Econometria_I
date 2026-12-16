# Eventos identificados en la investigación documental

El objetivo de este documento es cruzar los eventos identificados en la investigación documental empresarial con los eventos considerados durante la adquisición de datos físicos.

Este ejercicio permitirá complementar ambas líneas de investigación: adquirir información física de eventos no contemplados previamente y buscar evidencia de afectaciones empresariales durante los episodios identificados a partir de los datos científicos.

## Inventario de eventos

| ID | Evento | Fecha o referencia temporal | Fenómenos físicos registrados | Variables físicas candidatas |
|---|---|---|---|---|
| EV-1989-03 | Québec y Salem | 12–14 marzo 1989 | Tormenta geomagnética extrema, corrientes geomagnéticamente inducidas (GIC) | Dst, Kp, AE, dB/dt, campo geoeléctrico |
| EV-1994-01 | Satélites Anik E1/E2 | 20–21 enero 1994 | Electrones energéticos y actividad geomagnética asociada a viento solar de alta velocidad | Flujo de electrones energéticos, velocidad del viento solar, Dst, Kp |
| EV-2000-07 | Bastille Day | 14–16 julio 2000 | Eyección de masa coronal (CME), tormenta geomagnética, radiación solar e incremento del arrastre orbital | Dst, Kp, Bz, velocidad del viento solar, flujo de protones, densidad termosférica |
| EV-2003-HAL | Halloween Storms | 19 octubre–7 noviembre 2003; picos geomagnéticos el 29–30 octubre | Fulguraciones, CME, tormentas geomagnéticas y de radiación solar | Dst, Kp, AE, Bz, flujo de protones, flujo de rayos X |
| EV-2003-UA24 | United Airlines, vuelo 895 | 24 octubre 2003 | Evento solar R3 y degradación de comunicaciones HF | Flujo de rayos X, flujo de protones, absorción ionosférica |
| EV-2003-HF | Comunicaciones y aviación polar | 24–30 octubre 2003 | Perturbaciones geomagnéticas y degradación de comunicaciones HF durante un episodio de clima espacial mixto | Dst, Kp, flujo de protones, flujo de rayos X, absorción ionosférica |
| EV-2003-SE | Red eléctrica de Suecia | 30 octubre 2003 | Tormenta geomagnética severa y GIC | Dst, Kp, AE, dB/dt, campo geoeléctrico |
| EV-2005-01 | United Airlines, rutas polares | 17–22 enero 2005 | Tormenta de radiación solar y absorción en regiones polares | Flujo de protones energéticos, absorción ionosférica, Kp, Dst |
| EV-2012-01/03 | Delta Air Lines, rutas polares | Enero y marzo 2012; referencia inicial: 23–31 enero | Eventos de protones solares y CME | Flujo de protones energéticos, flujo de rayos X, Dst, Kp, Bz |
| EV-2022-02 | Starlink | 3–4 febrero 2022 | Tormentas geomagnéticas, calentamiento termosférico e incremento del arrastre orbital | Dst, Kp, ap, densidad termosférica, F10.7 |
| EV-2023-04 | Transformador de Bandsjö, Suecia | 24 abril 2023; afectación a las 03:56 UTC | Perturbación geomagnética asociada a corrientes inducidas | Dst, Kp, AE, dB/dt, campo geoeléctrico |
| EV-2024-GAN | Tormenta Gannon | 10–13 mayo 2024; alerta G4 el 9 mayo a las 20:38 UTC | Tormenta geomagnética G5, perturbaciones ionosféricas y fenómenos solares concurrentes | Dst, Kp, Hp60, AE, Bz, flujo de protones, rayos X, TEC, dB/dt |
| EV-2024-DE | Deere, agricultura de precisión | 10–11 mayo 2024 | Perturbaciones ionosféricas y degradación GNSS durante Gannon | TEC, ROTI, centelleo ionosférico, Kp, Dst |
| EV-2024-NZ | Transpower, Nueva Zelanda | 11–13 mayo 2024 | Tormenta geomagnética G5 y GIC | Dst, Kp, AE, dB/dt, campo geoeléctrico |

Adicionalmente, se identificó un caso de Halliburton relacionado con perturbaciones del campo magnético durante operaciones de perforación direccional, pero no se dispone de una fecha precisa que permita localizarlo en las series físicas.

## Orden de adquisición de datos físicos

No es necesario descargar desde ahora todas las variables físicas propuestas en el inventario de eventos. Comenzaremos por aquellas que sean más fáciles de obtener y que puedan aportar mayor información para la investigación.

La siguiente tabla establece un orden de prioridad para la adquisición. Un mismo evento puede aparecer en distintos grupos, dependiendo de las variables que nos interese estudiar.

| Prioridad | Fuente | Variables o información | Eventos para los que interesa obtenerlas |
|---:|---|---|---|
| 1 | NASA OMNIWeb | Dst, AE, Kp, ap, B, Bz, velocidad, densidad, temperatura y presión dinámica del viento solar | Todos los eventos del inventario |
| 1 | NASA OMNIWeb | Flujo de protones energéticos | Bastille Day 2000, Halloween 2003, aviación polar 2005 y 2012, Gannon 2024 |
| 1 | NASA OMNIWeb | F10.7 | Bastille Day 2000, Starlink 2022 |
| 2 | NOAA GOES | Flujo de rayos X y protones energéticos | Bastille Day 2000, Halloween 2003, United Airlines 2003, aviación polar 2005 y 2012, Gannon 2024 |
| 2 | NOAA GOES | Flujo de electrones energéticos | Anik 1994 y eventos con afectaciones electrónicas satelitales |
| 2 | NOAA SWPC | Alertas, pronósticos y registros históricos de actividad solar | Principalmente Halloween 2003, Starlink 2022 y Gannon 2024 |
| 3 | GFZ | Hp60 y Hp30 | Eventos geomagnéticos, especialmente aquellos relacionados con infraestructura eléctrica, satélites y GNSS |
| 3 | Kyoto | SYM-H, ASY-H | Eventos geomagnéticos para los cuales interese una mayor resolución temporal |
| 4 | INTERMAGNET | Mediciones locales del campo magnético y dB/dt | Québec y Salem 1989, Suecia 2003 y 2023, Transpower 2024 |
| 4 | International GNSS Service (IGS) | TEC, ROTI e indicadores de perturbación ionosférica | Halloween 2003 y Deere durante Gannon 2024 |
| 4 | TU Delft | Densidad termosférica | Principalmente Starlink 2022 y otros eventos de arrastre orbital, según cobertura disponible |

### Cómo proceder

**Prioridad 1 — Complementar los datos OMNI**

Comenzar por identificar cuáles de los eventos del inventario ya están cubiertos por los datos descargados, ya sea en los archivos individuales o en la serie continua.

Posteriormente, complementar las variables y periodos faltantes utilizando OMNIWeb. No es necesario volver a descargar información que ya tenemos.

**Prioridad 2 — Incorporar otros fenómenos del clima espacial**

Buscar información en NOAA para caracterizar fenómenos que no quedan suficientemente representados mediante los indicadores geomagnéticos, como las fulguraciones solares, las tormentas de radiación y las poblaciones de electrones energéticos.

Priorizar los eventos para los cuales estos fenómenos están relacionados con las afectaciones tecnológicas documentadas. Si los datos de protones obtenidos de OMNI son suficientes, no será necesario duplicarlos.

**Prioridad 3 — Complementar la caracterización geomagnética**

Explorar indicadores adicionales de GFZ y Kyoto que permitan caracterizar las perturbaciones geomagnéticas con mayor resolución temporal o desde otras perspectivas.

**Prioridad 4 — Datos especializados**

Por ahora, únicamente considerar estas fuentes como posibilidades. Su adquisición dependerá de las empresas y mecanismos que resulten más interesantes después del cruce de información física y financiera.

### Fuentes de datos

- [NASA OMNIWeb](https://omniweb.gsfc.nasa.gov/)
- [NOAA NCEI — Datos históricos de clima espacial](https://www.ncei.noaa.gov/products/space-weather)
- [NOAA SWPC — Acceso a datos](https://www.spaceweather.gov/content/data-access)
- [GFZ — Índices geomagnéticos Hp30 y Hp60](https://kp.gfz.de/en/hp30-hp60/data)
- [World Data Center for Geomagnetism, Kyoto](https://wdc.kugi.kyoto-u.ac.jp/)
- [INTERMAGNET](https://intermagnet.org/)
- [International GNSS Service (IGS)](https://igs.org/products/)
- [TU Delft — Thermosphere Data](https://thermosphere.tudelft.nl/)

### Consideraciones

- Los nuevos datos descargados deberán documentarse siguiendo las mismas instrucciones utilizadas para los datos existentes.
- Si alguna variable no está disponible para determinado evento o su adquisición resulta complicada, basta con dejarlo registrado.
- Los eventos de 1989 y 1994 son antecedentes importantes, pero, al encontrarse fuera del periodo actualmente cubierto por nuestros datos continuos, no es indispensable adquirirlos en esta primera etapa.
- No es necesario completar todos los niveles de prioridad antes de realizar el cruce con los datos financieros.
- Este orden establece prioridades de adquisición, no de selección definitiva de eventos para la investigación.