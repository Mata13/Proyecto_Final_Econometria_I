# `datos/omni_tormentas/` — Datos del viento solar y del campo magnético de la Tierra durante 19 tormentas geomagnéticas

**Uso vigente (20 dic 2026):** esta carpeta conserva la selección exploratoria de 19 archivos, sus variables y comprobaciones físicas. El modelo actual es [B3](../../docs/especificacion_metodologica_final.html), con [nueve empresas](../../docs/seleccion_universo_b3.md), SPY ajustado y bisagras independientes Dst/AE sobre toda la serie continua elegible por cierre a cierre UTC. Las reglas Dst ≤ −200 nT del catálogo no son umbrales definitivos B3. El estudio de eventos, aerolíneas y ventanas descritos como motivación original en §9 son antecedentes, no el diseño financiero vigente.

> **En una frase:** cada archivo de esta carpeta es una tabla, hora por hora, de lo que
> llegaba del Sol a la Tierra (viento solar y su campo magnético) y de qué tan fuerte
> reaccionó el campo magnético de la Tierra, en los días alrededor de una tormenta
> geomagnética grande (1998–2026).

Este README explica, sin suponer que sabes física espacial: qué son los datos, de dónde
salen, cómo se bajaron, cómo se leen, qué significa cada columna, en qué unidades está,
por qué se eligió cada variable y qué cuidados hay que tener.

---

## 1. La historia en 5 pasos (para no especialistas)

1. **El Sol sopla.** El Sol lanza todo el tiempo un gas muy caliente y muy poco denso de
   partículas con carga eléctrica (sobre todo protones y electrones). A eso se le llama
   **viento solar**. Ese gas lleva "pegado" un campo magnético, el **campo magnético
   interplanetario (IMF)**.
2. **A veces el Sol estornuda.** De vez en cuando el Sol expulsa una nube enorme de ese
   gas (una *eyección de masa coronal*). Llega a la Tierra más rápida, más densa y con un
   campo magnético más fuerte que lo normal.
3. **La Tierra tiene un escudo.** El campo magnético de la Tierra (la *magnetosfera*)
   desvía casi todo el viento solar. Pero si el campo que trae la nube apunta **hacia el
   sur** (en la columna `BZ` eso se ve como un número **negativo**), el escudo "se abre" y
   entra mucha energía.
4. **Eso es una tormenta geomagnética.** Con esa energía se forma alrededor de la Tierra
   una corriente eléctrica en forma de anillo que **debilita** el campo magnético medido en
   el suelo, sobre todo cerca del ecuador. Se ven auroras más al sur de lo normal, hay interferencias en radio y GPS y,
   en latitudes altas (cerca de los polos), más radiación y problemas de comunicación —
   por eso algunas aerolíneas desvían vuelos que pasan por el Polo.
5. **El Dst es el "termómetro" de la tormenta.** El índice **Dst** mide, en promedio, cuánto
   bajó el campo magnético en observatorios cerca del ecuador por culpa de ese anillo de corriente. **Más
   negativo = tormenta más fuerte.** En un día tranquilo anda cerca de 0; en las
   tormentas de esta carpeta baja de −200 nT.

Para tener una escala con *nuestros propios datos* (serie continua 1998–2026, carpeta
hermana `datos/omni_tormentas_continuo/`): la mediana del Dst es −9 nT, y sólo
**183 de 250 560 horas (0.07 %)** tienen Dst ≤ −200 nT. Las tormentas de esta carpeta son
eventos raros.

Referencia para la clasificación por Dst: Gonzalez et al. (1994) llaman *intensas* a las
tormentas con Dst por debajo de −100 nT (ver §9).

---

## 2. Qué hay en la carpeta

| Archivo | Qué es |
|---|---|
| `formato_omni.txt` | La "llave" del formato: el orden de las 12 columnas, su nombre, sus unidades y su ancho. Lo genera OMNIWeb junto con los datos. |
| `*.lst` (19 archivos) | Una tormenta (o un grupo de tormentas seguidas) por archivo. Texto plano, una fila por hora, columnas separadas por espacios, **sin encabezado**. |
| `README.md` | Este archivo. |

**Nombre de cada archivo:** `AAAA-MM-DD-<Dst mínimo>nT.lst`. Si la tormenta duró varios
días o tuvo varios mínimos, se ponen todos los días y todos los mínimos, por ejemplo
`2003-10-29-30-31-350nT-383nT-307nT.lst` = tormentas del 29, 30 y 31 de octubre de 2003
con mínimos de −350, −383 y −307 nT. El signo menos del Dst se omite en el nombre.
⚠️ El número del nombre se anotó al elegir la tormenta y **no siempre coincide** con el
mínimo que trae el archivo (ver §7).

---

## 3. Origen de los datos (la fuente)

| | |
|---|---|
| Institución | NASA, Goddard Space Flight Center (GSFC), Space Physics Data Facility (SPDF) |
| Producto | **OMNI 2, promedios horarios** ("OMNI" junta mediciones de varias naves espaciales en una sola serie) |
| Página de descarga | <https://omniweb.gsfc.nasa.gov/form/dx1.html> |
| Documentación oficial | <https://omniweb.gsfc.nasa.gov/omniweb/html/ow_data.html> |
| De dónde vienen las mediciones | Campo magnético y plasma (B, BX, BY, BZ, T, N, V): naves espaciales cerca de la Tierra o en el punto L1, a 1.5 millones de km hacia el Sol (Wind, ACE, etc.). Para las naves en L1, OMNI **recorre los datos en el tiempo** a la hora en que ese viento solar llega a la magnetosfera, y luego promedia por hora. Índices Dst y AE: los calcula el **World Data Center for Geomagnetism de la Universidad de Kioto** con magnetómetros en tierra; OMNI sólo los copia. |
| Licencia / uso | Datos públicos. OMNIWeb pide reconocer: *"The OMNI data were obtained from the GSFC/SPDF OMNIWeb interface at https://omniweb.gsfc.nasa.gov"*. |
| Fecha de descarga | 13 de diciembre de 2026 (fecha de modificación de los archivos en la laptop del equipo). |

---

## 4. Cómo se bajaron (para repetirlo)

En <https://omniweb.gsfc.nasa.gov/form/dx1.html>, para **cada** tormenta:

1. Marcar **Create file** (crea un archivo de texto en lugar de una gráfica).
2. **Select resolution:** *Hourly averaged* (promedio por hora).
3. **Start / Stop:** fecha de inicio y fin en formato `aaaammdd` (los rangos exactos de
   cada archivo están en la tabla de §7; en general, unos 2–3 días antes del mínimo de Dst
   y 2–3 días después).
4. Marcar exactamente estas 9 casillas (las 3 primeras columnas —año, día, hora— salen
   solas):
   - *Magnetic field:* `IMF Magnitude Avg, nT`, `Bx, GSE/GSM, nT`, `By, GSE, nT`, `Bz, GSE, nT`
   - *Plasma:* `Proton Temperature, K`, `Proton Density, n/cc`, `Flow Speed, km/sec`
   - *Indices:* `Dst Index, nT`, `AE Index, nT`
5. **Submit.** OMNIWeb da dos ligas: el archivo de datos (se guardó como `.lst` con el nombre
   de §2) y el archivo de formato (se guardó una vez como `formato_omni.txt`).

> La carpeta hermana `datos/omni_tormentas_continuo/` se bajó igual pero con 6 casillas
> (sin BX, BY, BZ) y para todo 1998–2026. Su llave es `datos_continuo.txt`.

---

## 5. Cómo leer un archivo

### 5.1 A ojo

Primera fila de `1998-05-04-205nT.lst`:

```
1998 122  0  19.1 -14.7   8.5   4.1  326185.  11.5  558.    12  141
```

| Columna | Valor | Se lee |
|---|---|---|
| 1 Año | 1998 | año 1998 |
| 2 Día del año | 122 | día 122 del año = **2 de mayo** (1 = 1 de enero; 1998 no es bisiesto) |
| 3 Hora | 0 | hora que **empieza** a las 00:00 **UT** (promedio de 00:00 a 00:59) |
| 4 B | 19.1 | el campo magnético del viento solar mide 19.1 nT |
| 5 BX | −14.7 | componente que apunta Tierra→Sol: −14.7 nT |
| 6 BY | 8.5 | componente "hacia el atardecer": 8.5 nT |
| 7 BZ | 4.1 | componente norte–sur: +4.1 nT (apunta al norte, todavía no "abre" el escudo) |
| 8 T | 326185. | el viento solar está a 326 185 K |
| 9 N | 11.5 | hay 11.5 protones por centímetro cúbico |
| 10 V | 558. | el viento solar viaja a 558 km/s |
| 11 Dst | 12 | +12 nT: todavía no hay tormenta |
| 12 AE | 141 | 141 nT de actividad en la zona de auroras: tranquila |

**UT** = tiempo universal (hora de Greenwich). Hora de Ciudad de México = UT − 6 h.

### 5.2 Con Python (lo que usa el proyecto)

El módulo `codigo/omni.py` ya trae todo:

```python
from pathlib import Path
from omni import leer_tormenta, marcar_rellenos, RELLENOS_TORMENTA, version_dst

datos = leer_tormenta(Path("../datos/omni_tormentas/1998-05-04-205nT.lst"))
datos = marcar_rellenos(datos, RELLENOS_TORMENTA)   # códigos de dato faltante -> NaN
datos["version_dst"] = version_dst(datos.index).values
```

`leer_tormenta` nombra las columnas (`anio, dia_del_anio, hora, B, BX, BY, BZ,
temperatura, densidad, velocidad, Dst, AE`) y crea un índice de fecha-hora UT
(`tiempo_ut`) a partir de año + día del año + hora.

Sin el módulo, con pandas solo:

```python
import pandas as pd
cols = ["anio", "dia_del_anio", "hora", "B", "BX", "BY", "BZ",
        "temperatura", "densidad", "velocidad", "Dst", "AE"]
d = pd.read_csv("1998-05-04-205nT.lst", sep=r"\s+", header=None, names=cols)
d.index = (pd.to_datetime(d["anio"].astype(str), format="%Y")
           + pd.to_timedelta(d["dia_del_anio"] - 1, unit="D")
           + pd.to_timedelta(d["hora"], unit="h"))
```

### 5.3 Con Excel

*Datos → Obtener datos → Desde texto/CSV*, elegir el `.lst`, delimitador **espacio**
(marcar "tratar delimitadores consecutivos como uno") y escribir los nombres de columna de
§6 a mano. Antes de promediar, borrar o filtrar los códigos de relleno (§6.2).

---

## 6. Diccionario de variables

### 6.1 Las 12 columnas

Los rangos "en un día normal" salen de la serie continua 1998–2026 del propio proyecto
(percentiles 5 y 95, sin rellenos). Los rangos "en estas tormentas" son mínimo y máximo de
los 19 archivos, sin rellenos.

| # | Nombre en OMNI | Nombre en `omni.py` | Unidades | Qué significa (en simple) | Día normal (p5 – mediana – p95) | En estas tormentas (mín – máx) |
|---|---|---|---|---|---|---|
| 1 | YEAR | `anio` | año | Año | — | 1998 – 2026 |
| 2 | DOY | `dia_del_anio` | día | Día del año (1 = 1 ene, 365 o 366 = 31 dic) | — | — |
| 3 | Hour | `hora` | hora UT | Hora en que **empieza** el promedio (0–23) | — | — |
| 4 | Scalar B | `B` | nT | **Qué tan fuerte** es el campo magnético que trae el viento solar (siempre positivo) | 2.6 – 5.2 – 11.5 | 1.6 – 68.9 |
| 5 | BX (GSE, GSM) | `BX` | nT | Parte del campo que apunta **de la Tierra hacia el Sol** | — | −40.8 – 34.8 |
| 6 | BY (GSE) | `BY` | nT | Parte del campo que apunta **de lado** (hacia el atardecer) | — | −32.6 – 63.4 |
| 7 | BZ (GSE) | `BZ` | nT | Parte del campo que apunta **al norte (+) o al sur (−)**. **Sur fuerte y sostenido = la puerta de entrada de la tormenta** | — | −46.5 – 60.3 |
| 8 | SW Plasma Temperature | `temperatura` | K (kelvin) | Temperatura de los protones del viento solar | 15 903 – 69 199 – 259 877 | 3 827 – 4 668 469 |
| 9 | SW Proton Density | `densidad` | protones / cm³ | **Cuántos** protones hay en cada cm³ | 1.7 – 4.7 – 14.8 | 0.2 – 84.9 |
| 10 | SW Plasma Speed | `velocidad` | km/s | **Qué tan rápido** viaja el viento solar | 305 – 408 – 631 | 298 – 1 189 |
| 11 | Dst-index | `Dst` | nT | **Termómetro de la tormenta**: cuánto se debilitó el campo magnético de la Tierra en el ecuador. Más negativo = más fuerte. Puede ser positivo (justo antes de la tormenta, cuando llega el golpe del viento) | −45 – −9 – 10 | −422 – 71 |
| 12 | AE-index | `AE` | nT | **Actividad en la zona de auroras** (latitudes altas, cerca de los polos): qué tan fuertes son las corrientes eléctricas en el cielo de esas regiones. Siempre positivo; más grande = más actividad | 21 – 100 – 598 | 11 – 2 597 |

**Unidades, explicadas:**

- **nT (nanotesla)**: unidad de campo magnético; 1 nT = 0.000000001 tesla. El campo
  magnético de la Tierra en el suelo es de decenas de miles de nT, así que una tormenta de
  −400 nT es un cambio pequeño en proporción, pero suficiente para causar efectos.
- **K (kelvin)**: temperatura absoluta; K − 273.15 = °C. A estas temperaturas da igual: el
  viento solar está a cientos de miles de grados.
- **protones/cm³** (en el formulario de OMNI aparece como *n/cc*): cuántas partículas hay
  en un cubito de 1 cm de lado. El aire que respiramos tiene alrededor de 10¹⁹ moléculas; el viento
  solar, unas 5. Es casi vacío.
- **km/s**: 400 km/s = 1.44 millones de km/h.

**GSE (sistema de coordenadas).** Las flechas BX, BY, BZ se miden en *Geocentric Solar
Ecliptic*: el eje X apunta de la Tierra al Sol y el eje Z es perpendicular al plano de la
órbita de la Tierra. BX es igual en GSE y en GSM, por eso OMNI lo etiqueta "GSE, GSM".

### 6.2 Códigos de dato faltante ("rellenos")

Cuando una nave no midió, OMNI **no deja el hueco vacío**: escribe un número imposible,
hecho de nueves. Hay que convertirlo en "faltante" (NaN) antes de calcular cualquier cosa;
si no, un promedio de velocidad saldría de miles de km/s.

| Variable | Código de relleno |
|---|---|
| B, BX, BY, BZ | `999.9` |
| Temperatura | `9999999.` |
| Densidad | `999.9` |
| Velocidad | `9999.` |
| Dst | `99999` |
| AE | `9999` |

Fuente: documentación OMNI 2 (`ow_data.html`); los mismos valores están en
`RELLENOS_TORMENTA` de `codigo/omni.py`.

**Ojo:** el relleno es el número **exacto** de la tabla. Valores que se le parecen pero no
son iguales son datos reales: en la serie continua hay un AE = 999 (2026-01-20, 17 h) y una
temperatura = 9999. K (2007-05-13, 20 h), y ninguno es relleno.

---

## 7. Inventario de los 19 archivos (verificado con código)

Todos los archivos tienen horas **consecutivas sin huecos** (cada fila es la hora siguiente
a la anterior). "Rellenos" = número de horas con código de dato faltante, por variable.

| Archivo | Desde (UT) | Hasta (UT) | Horas | Dst mínimo en el archivo (nT) | Hora del mínimo (UT) | Rellenos |
|---|---|---|---|---|---|---|
| `1998-05-04-205nT.lst` | 1998-05-02 00 h | 1998-05-06 23 h | 120 | −205 | 1998-05-04 05 h | ninguno |
| `1998-09-25-207nT.lst` | 1998-09-23 00 h | 1998-09-27 23 h | 120 | −207 | 1998-09-25 09 h | ninguno |
| `1999-10-22-237nT.lst` | 1999-10-20 00 h | 1999-10-24 23 h | 120 | −237 | 1999-10-22 06 h | T 20, N 20 |
| `2000-04-06-291nT.lst` | 2000-04-04 00 h | 2000-04-08 23 h | 120 | −292 | 2000-04-07 00 h | ninguno |
| `2000-07-15-16--289nT-300nT.lst` | 2000-07-12 00 h | 2000-07-19 23 h | 192 | −300 | 2000-07-16 00 h | ninguno |
| `2000-08-12-234nT.lst` | 2000-08-10 00 h | 2000-08-14 23 h | 120 | −234 | 2000-08-12 09 h | ninguno |
| `2000-09-17-201nT.lst` | 2000-09-15 00 h | 2000-09-19 23 h | 120 | −201 | 2000-09-17 23 h | T 5, N 5 |
| `2001-03-31-387nT.lst` | 2001-03-29 00 h | 2001-04-02 23 h | 120 | −387 | 2001-03-31 08 h | ninguno |
| `2003-10-29-30-31-350nT-383nT-307nT.lst` | 2003-10-27 00 h | 2003-11-03 23 h | 192 | −383 | 2003-10-30 22 h | T 70, N 80, V 70 |
| `2003-11-20-21-422nT-309nT.lst` | 2003-11-18 00 h | 2003-11-23 23 h | 144 | −422 | 2003-11-20 20 h | T 1, N 1, V 1 |
| `2004-11-08-374nT.lst` | 2004-11-06 00 h | 2004-11-10 23 h | 120 | −374 | 2004-11-08 06 h | ninguno |
| `2005-05-15-247nT.lst` | 2005-05-13 00 h | 2005-05-17 23 h | 120 | −247 | 2005-05-15 08 h | ninguno |
| `2015-03-17-234nT.lst` | 2015-03-15 00 h | 2015-03-19 23 h | 120 | −234 | 2015-03-17 22 h | ninguno |
| `2023-04-24-213nT.lst` | 2023-04-22 00 h | 2023-04-26 23 h | 120 | −213 | 2023-04-24 05 h | ninguno |
| `2024-05-10-11-351nT-412nT.lst` | 2024-05-08 00 h | 2024-05-13 23 h | 144 | −406 | 2024-05-11 02 h | T 1, N 1, V 1 |
| `2024-08-12-203nT.lst` | 2024-08-10 00 h | 2024-08-14 23 h | 120 | **−188** | 2024-08-12 16 h | B, BX, BY, BZ, T, N, V: 6 c/u |
| `2024-10-10-10-299nT-335nT.lst` | 2024-10-07 00 h | 2024-10-13 23 h | 168 | −333 | 2024-10-11 01 h | T 2 |
| `2025-11-12-238nT.lst` | 2025-11-10 00 h | 2025-11-14 23 h | 120 | −217 | 2025-11-12 04 h | ninguno |
| `2026-01-20-218nT.lst` | 2026-01-18 00 h | 2026-01-22 23 h | 120 | −236 | 2026-01-20 16 h | ninguno |
| **Total** | | | **2 520** | | | |

Dst y AE no tienen ningún relleno en los 19 archivos.

**Diferencias entre el nombre del archivo y el archivo:**

- En 6 archivos el mínimo del nombre no es el mínimo de los datos: 2000-04-06 (−291 vs
  −292), 2024-05 (−412 vs −406), **2024-08-12 (−203 vs −188)**, 2024-10 (−335 vs −333),
  2025-11-12 (−238 vs −217) y 2026-01-20 (−218 vs −236). Casi todas son de 2021 en adelante,
  donde el Dst todavía no es "final" (§8): Kioto lo sigue corrigiendo y otras fuentes pueden
  mostrar un valor distinto al de OMNI.
- **2024-08-12 no llega a −200 nT en estos datos (−188)**, así que **no cumple la regla de
  evento del proyecto** (Dst ≤ −200 nT) y queda fuera.
- `2024-10-10-10-...`: el día 10 aparece dos veces en el nombre; el archivo cubre del 7 al
  13 de octubre y el mínimo cae el 11 a la 01 h UT (noche del 10 en América).
- Se dejaron los nombres como se bajaron para no romper los cuadernos que los leen.

---

## 8. Cuidados al usar estos datos

1. **El Dst tiene tres versiones.** *Final* (definitivo), *provisional* y *quick look*
   (preliminar, sale casi en tiempo real). Entre más reciente el dato, menos definitivo:
   puede cambiar algunos nT cuando Kioto lo revise. Según `ow_data.html`, el final llega
   hasta 2020-12-31; los cortes entre provisional y quick look se mueven con cada
   actualización de OMNI, así que hay que revisar la página antes de citarlos
   (`codigo/omni.py → version_dst` etiqueta cada hora con los cortes consultados el
   13 dic 2026). Aquí, las tormentas de 2023 a 2026 no tienen Dst final.
   **El AE tiene otras versiones:** provisional de 1990 a 2020 y *quick look* desde 2021
   (`ow_data.html`, sección 2, consultado el 18 dic 2026; `codigo/omni.py → version_ae`).
   Que un dato no sea definitivo no lo vuelve faltante: en 1998–2026 Dst y AE no tienen
   ninguna hora faltante (cuaderno 03, sección 13).
2. **BZ está en GSE, no en GSM.** Para estudiar qué tan "abierta" está la puerta de la
   magnetosfera, la física suele usar BZ en GSM (un sistema que sigue la inclinación del
   eje magnético de la Tierra). Las dos coinciden a grandes rasgos, pero no son iguales.
   Si se quisiera BZ en GSM, en el mismo formulario hay casillas `By, GSM, nT` y
   `Bz, GSM, nT`.
3. **Halloween 2003 tiene 70–80 horas sin plasma** (T, N, V): OMNI no tiene medición de
   ninguna nave en esas horas. Los máximos de velocidad y densidad de esa tormenta están **subestimados**.
4. **Todo está en UT.** Para cruzarlo con una bolsa hay que convertir a su zona horaria y
   asignar cada hora a una sesión (la hora `HR` es el promedio de `HR:00` a `HR+1:00`).
   La propuesta inicial era tomar como día 0 el primer cierre de Nueva York después del
   inicio de la tormenta. Esa regla sigue **en discusión**: ver
   [`docs/marco_conceptual.md`](../../docs/marco_conceptual.md), §8.2.
5. **Promedios horarios.** Picos de minutos quedan suavizados dentro de la hora.

---

## 9. Por qué se eligieron estas variables — motivación histórica

El proyecto es un **estudio de eventos** de econometría: ¿los precios de acciones expuestas
(por ejemplo, aerolíneas con rutas polares) se mueven de forma anormal después de una
tormenta geomagnética fuerte? Para eso, de la parte física se necesita (a) **definir con
una regla objetiva cuándo hubo tormenta** y (b) **mostrar que la tormenta viene del Sol y no
del mercado** (exogeneidad). Cada variable cumple un papel:

| Variable | Papel en el proyecto | Por qué ésta |
|---|---|---|
| **Dst** | **Define el evento.** Regla: hay evento si el Dst baja a −200 nT o menos. | Es el índice estándar para medir la intensidad de una tormenta geomagnética (Gonzalez et al., 1994), OMNI lo trae cada hora y tiene una versión verificada (final) hasta 2020. Una regla numérica evita elegir tormentas a mano después de ver los precios. |
| **AE** | Describe el efecto **en latitudes altas** (zona de auroras). | El mecanismo que se propone para las aerolíneas (desvío de rutas polares, fallas de radio en el Ártico) ocurre en latitudes altas, que es justo lo que mide AE. El Dst mide el ecuador. |
| **B** y **BZ** | Muestran la **causa** de la tormenta. | Un BZ negativo (hacia el sur), fuerte y largo es lo que deja entrar la energía del viento solar. Ver BZ hacerse muy negativo horas antes de que baje el Dst confirma que la tormenta viene del Sol. |
| **BX, BY** | Completan la flecha del campo magnético. | Con BX, BY y BZ se tiene el vector completo; BX y BY sirven para revisar que B (la magnitud) sea coherente. |
| **V, N, T** (velocidad, densidad y temperatura) | Muestran **la nube solar llegando**. | Una eyección de masa coronal se ve como un salto de velocidad y densidad. Son la "firma" del viento solar que causa la tormenta y permiten ver cuántas horas pasan entre la llegada de la nube y el mínimo del Dst. |

Variables del formulario que **no** se eligieron y por qué (resumen):

- **Kp / ap:** índices de actividad cada 3 horas; un diseño anterior (Ap > 29) se
  descartó el 13 dic 2026. El Dst es horario y mide directamente la intensidad de la
  tormenta.
- **Flujos de protones (> 1 … > 60 MeV):** miden tormentas de **radiación** solar, que son
  otro fenómeno (escala S de NOAA, distinta de la escala G de tormentas geomagnéticas).
- **Sigmas, Bartels, IDs de naves, parámetros derivados:** detalles técnicos que no se
  necesitan para la pregunta.

**Uso vigente dentro del proyecto:** la [ficha B3](../../ficha_especificacion.md) utiliza Dst/AE de toda la serie continua elegible, sin seleccionar sólo eventos. Esta carpeta sigue siendo la selección inicial para explorar tormentas (cuaderno `codigo/02_exploracion_tormentas.ipynb`) y comprobar consistencia física; sus otras variables no son regresores adicionales de la especificación principal.

---

## 10. Referencias

- King, J. H. y Papitashvili, N. E. (2005). Solar wind spatial scales in and comparisons
  of hourly Wind and ACE plasma and magnetic field data. *Journal of Geophysical
  Research*, 110, A02104. doi:10.1029/2004JA010649 — referencia que pide OMNIWeb.
- Gonzalez, W. D., Joselyn, J. A., Kamide, Y., Kroehl, H. W., Rostoker, G., Tsurutani,
  B. T. y Vasyliunas, V. M. (1994). What is a geomagnetic storm? *Journal of Geophysical
  Research: Space Physics*, 99(A4), 5771–5792. doi:10.1029/93JA02867
- NASA GSFC/SPDF. OMNIWeb, formulario de datos horarios:
  <https://omniweb.gsfc.nasa.gov/form/dx1.html>
- NASA GSFC/SPDF. Documentación OMNI 2 (formato, rellenos, versiones del Dst):
  <https://omniweb.gsfc.nasa.gov/omniweb/html/ow_data.html>
- Índices Dst y AE: World Data Center for Geomagnetism, Kyoto University
  (<https://wdc.kugi.kyoto-u.ac.jp/>).

---

*Las cifras de §1, §6.1 y §7 se calcularon con pandas sobre los archivos de este
repositorio (15 dic 2026). Este README se redactó con ayuda de IA (Claude) y fue revisado
por el equipo; ver la declaración de uso de IA en el README principal.*
