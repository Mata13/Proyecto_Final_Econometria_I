# `datos/omni_eventos/`: datos OMNI horarios de los eventos con afectación documentada

> **Rectificación documental:** [CTRL-2001-11-24](../../docs/fe_erratas_CTRL-2001-11-24.md) tiene afectación documentada por CMP/S02 (89.9 A y disparo de filtros en Chester). La denominación CTRL y los conteos de controles que siguen son históricos. Se conservan los originales OMNI y su interpretación física; B3 no cambia.

> **En una frase:** un archivo por evento documentado (afectaciones de la investigación
> de Luis), con 25 variables del viento solar, de índices geomagnéticos y de partículas,
> hora por hora, desde 3 días antes de la primera fecha documentada hasta 3 días
> después de la última.

Para entender qué es cada fenómeno, ver [`docs/marco_conceptual.md`](../../docs/marco_conceptual.md).

**Dos aclaraciones** (definiciones en el marco conceptual, §8.3 y §8.4):
- Los archivos `CTRL-…` son **tormentas de control**: tormentas igual de intensas
  (Dst ≤ −200 nT) en las que la investigación **no encontró** afectación documentada. Se
  bajaron igual que los eventos para poder compararlas en la parte física. No son un grupo
  de control econométrico.
- La ventana de cada archivo (±3 días) es una **ventana de adquisición**: asegura tener los
  datos alrededor de las fechas documentadas. No delimita la muestra temporal B3, que utiliza toda la serie continua elegible.
  Ventanas de estimación/evento y día 0 pertenecen al diseño histórico; véase el
  [HTML vigente](../../docs/especificacion_metodologica_final.html).
Para el plan y las fechas, ver [`docs/plan_datos_eventos.md`](../../docs/plan_datos_eventos.md) (§8).

## 1. Fuente y adquisición

| | |
|---|---|
| Fuente | NASA/GSFC Space Physics Data Facility, **OMNIWeb**, producto OMNI 2 horario (King y Papitashvili, 2005, doi:10.1029/2004JA010649) |
| Formulario | <https://omniweb.gsfc.nasa.gov/form/dx1.html> → *Create file*, *Hourly averaged* |
| Método | Descarga manual, un archivo por evento, con las 25 casillas de §3 |
| Fecha de descarga | 17 de diciembre de 2026 |
| Archivos | 28 `.lst` (26 eventos + 2 tormentas de control) y `formato_omni.txt` (el `.fmt` que entrega OMNIWeb, igual para todos) |
| Procesamiento | Ninguno: los archivos son los originales de OMNIWeb. Solo se cambiaron los **nombres** (carpeta, controles y `.fmt`) |

## 2. Características

- **Frecuencia:** horaria. Cada fila es el promedio de la hora que **empieza** en su
  marca de tiempo.
- **Zona horaria:** UT (tiempo universal).
- **Formato:** texto plano, columnas separadas por espacios, sin encabezado. El ancho
  de cada columna está en `formato_omni.txt`.
- **Lectura:** `codigo/omni.py` → `leer_evento(archivo)` y luego
  `marcar_rellenos(datos, RELLENOS_EVENTO)`.

## 3. Columnas

| # | Columna (`omni.py`) | Variable en OMNI | Unidades | Formato | Relleno |
|---|---|---|---|---|---|
| 1–3 | `anio`, `dia_del_anio`, `hora` | YEAR, DOY, Hour | — | I4, I4, I3 | — |
| 4 | `B` | Scalar B (magnitud del campo del viento solar) | nT | F6.1 | 999.9 |
| 5 | `BX` | BX (GSE = GSM) | nT | F6.1 | 999.9 |
| 6–7 | `BY_GSE`, `BZ_GSE` | BY, BZ en GSE | nT | F6.1 | 999.9 |
| 8–9 | `BY_GSM`, `BZ_GSM` | BY, BZ en GSM | nT | F6.1 | 999.9 |
| 10 | `temperatura` | Temperatura de protones | K | F9.0 | 9999999. |
| 11 | `densidad` | Densidad de protones | cm⁻³ | F6.1 | 999.9 |
| 12 | `velocidad` | Velocidad del viento solar | km/s | F6.0 | 9999. |
| 13 | `alfa_protones` | Cociente alfa/protón | — | F6.3 | 9.999 |
| 14 | `presion` | Presión dinámica | nPa | F6.2 | 99.99 |
| 15 | `Ey` | Campo eléctrico | mV/m | F7.2 | 999.99 |
| 16 | `beta` | Beta del plasma | — | F7.2 | 999.99 |
| 17 | `Kp10` | Kp × 10 (13 = 1+, 17 = 2−, 20 = 2o) | — | I3 | 99 |
| 18 | `Dst` | Índice Dst | nT | I6 | 99999 |
| 19 | `ap` | Índice ap | nT | I4 | 999 |
| 20 | `F107` | Flujo solar F10.7 | sfu | F6.1 | 999.9 |
| 21–23 | `AE`, `AL`, `AU` | Índices aurorales | nT | I5, I6, I6 | 9999, 99999, 99999 |
| 24 | `PCN` | Índice de casquete polar (Thule) | — | F6.1 | 999.9 |
| 25 | `protones_1MeV` | Flujo de protones > 1 MeV | cm⁻² s⁻¹ sr⁻¹ | F10.2 | 999999.99 |
| 26–27 | `protones_10MeV`, `protones_60MeV` | Flujo de protones > 10 y > 60 MeV | cm⁻² s⁻¹ sr⁻¹ (= pfu) | F9.2 | 99999.99 |
| 28 | `bandera_flujo` | Bandera de contaminación magnetosférica (−1 o 0 en estos datos) | — | I3 | — |

**Rellenos:** OMNI marca un dato faltante llenando de nueves el ancho del campo. Se
comprobó que en los 28 archivos los únicos valores fuera de rango son exactamente esos
códigos. Conteo por archivo y variable: `resultados/tabla_06_rellenos_omni_eventos.csv`.

## 4. Inventario

Generado con `codigo/resumen_eventos.py` → `resultados/tabla_07_resumen_omni_eventos.csv`
(Dst mínimo, AE máximo, Kp máximo, BZ GSM mínimo, velocidad y presión máximas,
protones > 10 MeV). Los IDs `E01`–`E15` vienen de
`docs/investigacion_empresas_candidatas/investigacion_complementaria/afectaciones_geomagneticas.csv`;
los `EV-…`, de `.../investigacion_inicial/eventos_documentados_investigacion_empresas.md`.
`EV-2001-11-06` y los `CTRL-…` se agregaron el 17 de diciembre (ver el plan, §8).

| Archivo | Desde (UT) | Hasta (UT) | Horas | Dst mín (nT) |
|---|---|---|---|---|
| `EV-1989-03_19890309_19890317.lst` | 1989-03-09 00 | 1989-03-17 23 | 216 | −589 |
| `EV-1994-01_19940117_19940124.lst` | 1994-01-17 00 | 1994-01-24 23 | 192 | −40 |
| `E01_19980501_19980507.lst` | 1998-05-01 00 | 1998-05-07 23 | 168 | −205 |
| `E02_19980922_19980928.lst` | 1998-09-22 00 | 1998-09-28 23 | 168 | −207 |
| `E03_19991018_19991025.lst` | 1999-10-18 00 | 1999-10-25 23 | 192 | −237 |
| `E04_20000403_20000410.lst` | 2000-04-03 00 | 2000-04-10 23 | 192 | −292 |
| `EV-2000-07_20000711_20000719.lst` | 2000-07-11 00 | 2000-07-19 23 | 216 | −300 |
| `E05_20000809_20000815.lst` | 2000-08-09 00 | 2000-08-15 23 | 168 | −234 |
| `E06_20000914_20000920.lst` | 2000-09-14 00 | 2000-09-20 23 | 168 | −201 |
| `E07_20010328_20010403.lst` | 2001-03-28 00 | 2001-04-03 23 | 168 | −387 |
| `EV-2001-11-06_20011103_20011109.lst` | 2001-11-03 00 | 2001-11-09 23 | 168 | −292 |
| `CTRL-2001-11-24_20011121_20011127.lst` | 2001-11-21 00 | 2001-11-27 23 | 168 | −221 |
| `EV-2003-HAL_20031016_20031110.lst` | 2003-10-16 00 | 2003-11-10 23 | 624 | −383 |
| `E08_20031117_20031123.lst` | 2003-11-17 00 | 2003-11-23 23 | 168 | −422 |
| `E09_20041104_20041113.lst` | 2004-11-04 00 | 2004-11-13 23 | 240 | −374 |
| `EV-2005-01_20050113_20050127.lst` | 2005-01-13 00 | 2005-01-27 23 | 360 | −103 |
| `E10_20050512_20050518.lst` | 2005-05-12 00 | 2005-05-18 23 | 168 | −247 |
| `EV-2012-01_20120120_20120127.lst` | 2012-01-20 00 | 2012-01-27 23 | 192 | −75 |
| `EV-2012-03_20120304_20120311.lst` | 2012-03-04 00 | 2012-03-11 23 | 192 | −145 |
| `E11_20150314_20150320.lst` | 2015-03-14 00 | 2015-03-20 23 | 168 | −234 |
| `EV-2022-02_20220131_20220211.lst` | 2022-01-31 00 | 2022-02-11 23 | 288 | −66 |
| `EV-2023-04_20230420_20230427.lst` | 2023-04-20 00 | 2023-04-27 23 | 192 | −213 |
| `EV-2024-GAN_20240507_20240516.lst` | 2024-05-07 00 | 2024-05-16 23 | 240 | −406 |
| `E12_20240809_20240815.lst` | 2024-08-09 00 | 2024-08-15 23 | 168 | −188 |
| `E13_20241007_20241014.lst` | 2024-10-07 00 | 2024-10-14 23 | 192 | −333 |
| `CTRL-2025-01-01_20241228_20250104.lst` | 2024-12-28 00 | 2025-01-04 23 | 192 | −212 |
| `E14_20251109_20251115.lst` | 2025-11-09 00 | 2025-11-15 23 | 168 | −217 |
| `E15_20260116_20260123.lst` | 2026-01-16 00 | 2026-01-23 23 | 192 | −236 |
| **Total** | | | **5928** | |

Las ventanas no se traslapan entre sí (comprobado con código): ninguna hora aparece en
dos archivos.

## 5. Verificación (17 dic 2026, `codigo/verificar_omni_eventos.py`)

1. Los 28 archivos cubren exactamente las fechas de su nombre, hora por hora, sin
   huecos ni duplicados, y todas sus filas tienen 28 columnas.
2. Las **5520 horas** que también están en `omni_tormentas_continuo/` tienen
   **exactamente** los mismos B, temperatura, densidad, velocidad, Dst y AE.
3. Las **2520 horas** que también están en `omni_tormentas/` tienen exactamente los
   mismos BX, BY, BZ (GSE) y Dst.
4. Concordancia con fuentes externas: el Dst mínimo de marzo de 1989 (−589 nT, hora
   01 UT del 14) coincide con el Dst final de Kioto; enero de 1994 (Dst −40 nT, Kp 5o)
   coincide con Lam et al. (2012, doi:10.1029/2012SW000811).

## 6. Limitaciones (leer antes de usar)

- **Protones (columnas 25–27): no sirven para clasificar la escala S de NOAA.** Faltan
  justo en los picos: en enero de 2005 faltan de 04 a 15 UT del 17; en Halloween 2003
  el máximo de OMNI es 9650 pfu, mientras que NOAA registró 29 500 pfu el 29 de octubre.
  Además vienen **vacíos** en noviembre de 2001 y en todos los eventos de 2022 en
  adelante. Para el nivel S, usar la lista oficial de NOAA SWPC de eventos de protones.
- **Viento solar de 1989 y 1994:** B, BX, BY, BZ, velocidad, densidad, temperatura,
  presión, Ey y beta faltan en el 79–88 % de las horas (no había monitor continuo del
viento solar).
  Dst, AE, Kp, ap y F10.7 sí están.
- **PCN:** vacío desde el 1 de enero de 2025 (mitad del control de 2025, E14 y E15).
- **Versiones:** Dst es provisional a partir de 2021 y AE es *quick look* a partir de 2021;
  los dos pueden cambiar. Según la documentación de OMNI consultada el 17 de diciembre,
  el Dst es final hasta 2020-12-31 y provisional hasta 2026-09-30.
- **Rayos X (escala R), electrones y SYM-H** no vienen en OMNI horario.

## 7. Referencias

King, J. H., & Papitashvili, N. E. (2005). Solar wind spatial scales in and comparisons
of hourly Wind and ACE plasma and magnetic field data. *Journal of Geophysical Research,
110*, A02104. https://doi.org/10.1029/2004JA010649

Lam, H.-L., Boteler, D. H., Burlton, B., & Evans, J. (2012). Anik-E1 and E2 satellite
failures of January 1994 revisited. *Space Weather, 10*, S10003.
https://doi.org/10.1029/2012SW000811

NASA GSFC SPDF. (s. f.). *OMNI 2 data documentation*.
https://omniweb.gsfc.nasa.gov/omniweb/html/ow_data.html

NOAA Space Weather Prediction Center. (s. f.). *Solar proton events affecting the Earth
environment, 1976–present*.
https://www.ngdc.noaa.gov/stp/space-weather/denig-files/IncomingData_11aug13/SolarProtonEvents/noaa-solar-proton-events-affecting-earth.txt

*Uso de IA: README y scripts de verificación redactados con ayuda de Claude (Anthropic);
cifras calculadas con el código del repositorio.*
