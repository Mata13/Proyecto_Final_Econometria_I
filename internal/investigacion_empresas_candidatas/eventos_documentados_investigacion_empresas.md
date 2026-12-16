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

## Posibles fuentes de datos físicos

- [NASA OMNIWeb](https://omniweb.gsfc.nasa.gov/): Dst, AE, Kp, ap, campo magnético interplanetario, Bz, velocidad, densidad y temperatura del viento solar, flujo de protones y F10.7.

- [World Data Center for Geomagnetism, Kyoto](https://wdc.kugi.kyoto-u.ac.jp/): índices Dst, AE, SYM-H y ASY-H.

- [GFZ Helmholtz Centre for Geosciences](https://kp.gfz.de/en/data): índices Kp, ap, Hp30, Hp60, ap30 y ap60.

- [NOAA NCEI — GOES 1–15](https://www.ncei.noaa.gov/products/goes-1-15/space-weather-instruments) y [GOES-R](https://www.ncei.noaa.gov/products/satellite/goes-r): flujo de protones, electrones energéticos y rayos X solares.

- [NOAA SWPC — Archivo de productos](https://www.ncei.noaa.gov/products/space-weather/partners/swpc-products-and-data): registros históricos de eventos solares, alertas, tormentas geomagnéticas y de radiación.

- [NASA DONKI](https://ccmc.gsfc.nasa.gov/tools/DONKI/): catálogo de CME, fulguraciones, tormentas geomagnéticas, partículas energéticas y otros eventos de clima espacial.

- [INTERMAGNET](https://intermagnet.org/data_download): mediciones del campo magnético terrestre en observatorios, a partir de las cuales puede calcularse dB/dt.

- [International GNSS Service (IGS)](https://igs.org/products/): productos ionosféricos, mapas de TEC y observaciones GNSS que permiten derivar indicadores como ROTI.

- [TU Delft — Thermosphere Data](https://thermosphere.tudelft.nl/): estimaciones de densidad termosférica obtenidas mediante observaciones satelitales.

## Consideraciones

- Las variables propuestas deberán evaluarse según su disponibilidad, cobertura histórica y pertinencia física.
- Algunos registros corresponden a distintas afectaciones de un mismo episodio físico, particularmente Halloween 2003 y Gannon 2024.
- Los eventos de 1989 y 1994 quedan fuera de la cobertura de los datos continuos actualmente descargados.
- Las horas y fechas de afectaciones operativas no necesariamente coinciden con el inicio del fenómeno físico.
- Este inventario tiene fines exploratorios y no constituye el catálogo definitivo de eventos para la estimación econométrica.

## Referencias

- [Investigación documental original](deep-research-report-referenced.md).
- [Cronología del evento Bastille Day — NASA](https://ntrs.nasa.gov/citations/20010114496).
- [Eventos de protones solares y aviación polar](https://doi.org/10.1002/swe.20066).
- [Investigación del incidente de Bandsjö](https://doi.org/10.1029/2024SW003948).
- [Alerta G4 de mayo de 2024 — NOAA](https://www.spaceweather.gov/news/swpc-issues-its-first-g4-watch-2005).