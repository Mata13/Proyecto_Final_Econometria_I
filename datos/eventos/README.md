# `datos/eventos/`: información documental de los eventos

Dos tablas capturadas a mano a partir de fuentes externas. Junto con los datos OMNI de
`datos/omni_eventos/` y los registros de Luis, alimentan la tabla maestra
`resultados/tabla_08_eventos_maestro.csv`, que genera `codigo/construir_eventos.py`.

| Archivo | Qué contiene | Fuente |
|---|---|---|
| `protones_noaa.csv` | Nivel S de NOAA y pico de protones > 10 MeV (pfu) dentro de la ventana de cada evento, con hora de inicio y de pico (UT) | Lista oficial de NOAA SWPC, *Solar proton events affecting the Earth environment*: <https://www.ngdc.noaa.gov/stp/space-weather/denig-files/IncomingData_11aug13/SolarProtonEvents/noaa-solar-proton-events-affecting-earth.txt>, consultada el 17 dic 2026 |
| `afectaciones_ev.csv` | Afectación, entidades, fecha y hora UTC de la afectación y fecha de divulgación de los eventos `EV-…` y de las tormentas de control `CTRL-…` | Investigación inicial de Luis e investigación documental del 17 dic 2026 (URL o DOI en la columna `fuentes`) |

Los eventos `E01`–`E15` no se capturan aquí: `construir_eventos.py` los resume
directamente de
`docs/investigacion_empresas_candidatas/investigacion_complementaria/afectaciones_geomagneticas.csv`.

## Reglas de captura

- **Fecha del fenómeno ≠ fecha de la afectación ≠ fecha de divulgación.** Se guardan por
  separado, porque cualquiera de ellas podría servir como fecha de referencia (día 0) y
  no siempre coinciden ([`docs/marco_conceptual.md`](../../docs/marco_conceptual.md), §8.1
  y §8.2).
- **Una hora no verificada se deja vacía.** Nunca se asigna una hora por aproximación.
- **Escala S de NOAA** (protones ≥ 10 MeV): S1 ≥ 10 pfu, S2 ≥ 100, S3 ≥ 1000,
  S4 ≥ 10 000, S5 ≥ 100 000. `S0` = sin evento en la lista dentro de la ventana.
- **La lista consultada termina en febrero de 2014.** Los eventos posteriores quedan
  como `no verificado`. Para ellos no se usan los protones de OMNI, porque faltan en
  los picos (ver `datos/omni_eventos/README.md`, §6).
- El **nivel G** no se captura: lo calcula `construir_eventos.py` a partir del Kp de
  OMNI (G1 = Kp 5, G2 = 6, G3 = 7, G4 = 8 incluido 9−, G5 = 9o).

## Limitaciones

- Las cifras de desvíos de vuelos vienen de prensa fechada o de presentaciones que
  citan a voceros, no de registros operativos auditados.
- Varias entidades afectadas no cotizan en bolsa: Hydro-Québec, Transpower NZ,
  Svenska kraftnät (estatales) y SpaceX (privada).
