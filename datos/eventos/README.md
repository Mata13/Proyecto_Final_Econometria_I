# `datos/eventos/`: información documental de los eventos

> **Lectura obligatoria del catálogo histórico:** [fe de erratas de CTRL-2001-11-24](../../docs/fe_erratas_CTRL-2001-11-24.md). Aunque las tablas conservan tipo/control y sus campos históricos, CMP/S02 documenta afectación operativa (89.9 A y disparo de filtros en Chester). No usar esa fila como evidencia de ausencia de afectación; B3 no cambia.

**Alcance vigente B3 (20 dic 2026):** estas tablas conservan evidencia y cronología del catálogo. Las referencias posteriores a posibles días 0 son antecedentes del estudio de eventos. El [modelo B3](../../docs/especificacion_metodologica_final.html) utiliza toda la serie continua elegible, mínimo Dst/máximo AE por intervalo cierre a cierre UTC y SPY ajustado; los protones u otras variables aquí documentadas no son regresores adicionales de su especificación principal. La cobertura documental no acredita daño empresarial, sincronización ni capacidad predictiva.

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

## Catálogo de episodios (`resultados/tabla_18_catalogo_episodios.csv`)

Tabla central del proyecto: **una fila por episodio físico**, venga del umbral físico, de la
documentación de afectaciones o de los dos. La genera `codigo/construir_catalogo.py` (correr
después de `construir_eventos.py`); `tabla_18_catalogo_episodios.md` es una vista resumida
para leer en GitHub. No se editan a mano.

**Cómo se arma.** (1) Con la serie continua 1998–2026 se buscan las horas con Dst ≤ −200 nT
y se agrupan en un evento cuando entre una y otra pasan 14 días o menos: salen 21 eventos
por umbral (`R-AAAA-MM-DD`, fecha del mínimo de Dst). (2) Cada evento por umbral se asigna
a la ventana documentada que contiene su mínimo de Dst. Los 21 caen en alguna de las 28
ventanas de `datos/omni_eventos/`, así que no hay episodios repetidos. (3) Se agregan las
afectaciones, entidades y empresas de las listas de Luis.

| Columna | Qué es |
|---|---|
| `id_episodio` | ID de la ventana física (`E..`, `EV-..`, `CTRL-..`) |
| `fecha_evento_ut` | **Fecha del evento**: día (UT) del Dst mínimo dentro de la ventana. Mismo criterio físico para los 28 episodios |
| `fecha_documentada` | Fecha o rango tal como lo anotó la fuente: `event_date` de Luis en E01–E15; «Fecha o referencia temporal» de su inventario en los EV (separadas por « \| » si la ventana junta varios IDs); la fecha de la afectación en EV-2001-11-06; vacía en las tormentas de control |
| `ids_luis` | IDs de las listas de Luis que comparten esa ventana (vacío si no viene de sus listas) |
| `id_regla` | Evento por umbral físico asignado (vacío si no cumple o es anterior a 1998) |
| `criterio` | Por qué está en el catálogo: umbral físico, afectación documentada, ambos, o tormenta de control |
| `tipo` | `evento` (con afectación documentada) o `control` |
| `en_lista_luis` | Verdadero para los 25 episodios de las listas de Luis |
| `dentro_periodo_precios` | El mínimo de Dst es posterior al primer día con precios (1997-01-02, `datos/bursatiles/README.md`) |
| `origen` | Fuente documental |
| `ventana_inicio_ut`, `ventana_fin_ut` | Ventana de **adquisición** (fechas documentadas ±3 días); no es ventana econométrica |
| `regla_inicio_ut`, `regla_fin_ut` | Primera y última hora con Dst ≤ −200 nT del evento por umbral |
| `dst_min_nT`, `dst_min_ut`, `dst_max_nT` | Dst mínimo (con su hora) y máximo dentro de la ventana |
| `ae_max_nT`, `ae_max_ut`, `ae_min_nT` | AE máximo (con su hora) y mínimo dentro de la ventana |
| `horas_dst_le_200`, `horas_ae_ge_1000` | Horas de la ventana con Dst ≤ −200 nT y con AE ≥ 1000 nT |
| `afectacion_inicio_utc`, `divulgacion` | Fecha de la afectación y de la divulgación más temprana conocida |
| `entidades_afectadas` | Quién sufrió la afectación (red, satélite, aerolínea…); los códigos de Luis se traducen con `entidades_y_proxies.csv` |
| `afectaciones_documentadas` | Descripción de cada afectación (en E01–E15, «entidad: afectación», separadas por « | » en el CSV y por « / » en la vista .md) |
| `empresas_candidatas_luis` | Empresas de `empresas_candidatas.csv` que Luis relaciona con el episodio. La relación puede ser directa, de matriz histórica o de comparable: ver ese archivo antes de usarla |
| `fenomeno_documentado` | Fenómeno o mecanismo que anotó la fuente (GIC, ionosfera, arrastre orbital…) |
| `variables_fisicas_asociadas` | Variables físicas que describen ese mecanismo |
| `origen_variables` | De dónde salen las variables: el inventario EV de Luis, o la **regla del proyecto** (mecanismo → variables) para E01–E15 y EV-2001-11-06, cuyos registros traen el mecanismo pero no las variables |
| `usa_dst_o_ae` | Las variables asociadas incluyen Dst o AE, las dos que usa el proyecto |

**Regla del proyecto (mecanismo → variables)**, definida en `construir_catalogo.py`
(`VARIABLES_POR_MECANISMO`): GIC, potencial tubería-suelo o armónicos → Dst, AE, dB/dt y
campo geoeléctrico; ionosfera, plasma o GNSS → Dst, Kp y TEC; arrastre orbital → Dst, Kp,
ap, F10.7 y densidad termosférica; declinación magnética → AE, Kp y dB/dt; fulguración →
flujo de rayos X. Es una decisión del equipo y se puede cambiar en ese único lugar. De esas
variables, el proyecto solo tiene descargadas **Dst y AE** en la serie continua (y además
Kp, ap y F10.7 en las ventanas); dB/dt, TEC, campo geoeléctrico y densidad termosférica no
se descargaron.
