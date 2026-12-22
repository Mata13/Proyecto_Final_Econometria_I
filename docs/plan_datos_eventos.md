# Plan: datos físicos para los eventos con afectaciones documentadas

> **Rectificación posterior a este plan histórico:** [fe de erratas de CTRL-2001-11-24](fe_erratas_CTRL-2001-11-24.md). S02 documenta 89.9 A y disparo de filtros en Chester. Las menciones siguientes a control o ausencia de afectación para este episodio registran la clasificación anterior, ya rectificada para interpretación. No cambian el catálogo original ni B3.

**Antecedente histórico del 17 de diciembre; no es el itinerario vigente.** Se conserva íntegro el plan y sus propuestas, incluidas ampliaciones físicas y selección de métodos entonces pendientes. El [HTML B3](especificacion_metodologica_final.html), la [selección definitiva](seleccion_universo_b3.md) y el [itinerario actual](itinerario.md) los actualizan: nueve empresas, SPY ajustado, Dst/AE exclusivamente, toda la serie continua elegible y bisagras por cierre a cierre UTC. Descargas ampliadas, otros índices, día 0, AR/CAR y ventanas del estudio de eventos no son requisitos de B3. Su conservación no autoriza ejecutarlos.

> **Qué es esto.** Bitácora de pasos para cumplir lo que pidió Luis: tener los datos
> físicos (incluido el índice AE) de **todos** los eventos de su investigación de
> afectaciones, para después decidir juntos los métodos. Escrito el 17 de diciembre de
> 2026 (Claude, a partir de la revisión del repositorio en el commit `2b84a4f`).
> Entrega: domingo 20 de diciembre, 23:59.

---

## 1. Resumen en cinco puntos

1. **No hace falta bajar los datos evento por evento.** La serie continua que ya tenemos
   (`datos/omni_tormentas_continuo/`, 1998-01-01 a 2026-08-01) **ya contiene Dst y AE**
   para todos los eventos de 1998 en adelante. Lo que falta son **variables** (BZ en GSM,
   Kp, ap, presión, flujo de protones, F10.7) y **dos eventos anteriores a 1998** (marzo
   de 1989 y enero de 1994).
2. **Propuesta:** hacer **una sola descarga continua ampliada** (1988–2026, más
   variables) y recortar las ventanas de cada evento **con código** a partir de una tabla
   maestra de eventos. Es más reproducible que bajar 30 archivos a mano.
3. **Hallazgo importante para elegir el método:** varios eventos con afectación
   documentada **no son tormentas con Dst ≤ −200 nT**. Starlink 2022 tuvo Dst mínimo de
   −66 nT; Delta, enero de 2012, de −75 nT; United, enero de 2005, de −103 nT (tabla de
   §3). Fueron tormentas moderadas o eventos de **radiación** (escala S) o de **radio**
   (escala R). Con la regla actual, solo el Dst, se quedan fuera.
4. **El AE sí ordena distinto que el Dst** y ya lo tenemos: sirve como segunda medida
   de intensidad (ver `docs/marco_conceptual.md`, §6.1).
5. Hay **tres eventos de la regla** que nadie ha investigado documentalmente:
   2001-11-06, 2001-11-24 y 2025-01-01.

---

## 2. Revisión del repositorio (17 dic)

| Tema | Estado | Qué hacer |
|---|---|---|
| Datos OMNI | Dos carpetas: continua (9 variables) y 19 tormentas (12 variables) | Mantenerlas; agregar la descarga ampliada en una carpeta nueva |
| Lista de eventos de Luis | `afectaciones_geomagneticas.csv`: 46 registros, eventos E01–E15. `eventos_documentados_investigacion_empresas.md`: eventos EV-… | Unir ambas en una tabla maestra (§5, paso 3) |
| Regla de eventos | Dst ≤ −200 nT, tramos a menos de 14 días se juntan → 21 eventos. **No está en el repositorio como código** | Pasarla a `codigo/eventos.py` |
| `codigo/omni.py` | La fecha de corte del Dst provisional (`FIN_DST_PROVISIONAL = 2025-06-30`) quedó vieja: OMNI ya publica provisional hasta 2026-09-30 | Actualizarla al descargar (paso 2) |
| `codigo/omni.py` | Los nombres de columnas y los rellenos están escritos a mano para 9 y 12 columnas | Leer el `.fmt` de OMNI para nombrar columnas y rellenos automáticamente (paso 3) |
| `codigo/descargar_datos.py` | Script viejo de Nasdaq, sin subir | Borrarlo de tu carpeta o dejarlo fuera de git |
| E12 = 2024-08-12 | Dst −188 nT: **no cumple** la regla | Conservarlo como caso documentado fuera de la regla, no como evento |
| Datos bursátiles (Luis) | Diagnóstico de 28 candidatos hasta 2026-07-31; código con 8 pruebas | Sin cambios: coincide con el fin de la serie OMNI |
| `README.md` raíz | Sigue siendo la plantilla | Pendiente para el sábado (plantilla del profesor) |
| Cuadernos 01–02 | Correcciones pendientes (erratas, conclusiones, nota GSE) | Pendiente tuyo |

---

## 3. Cruce de listas: qué eventos hay y qué datos tenemos

Valores calculados el 17 de diciembre sobre la serie continua del proyecto. Dst mínimo y
AE máximo **dentro del rango de fechas documentado** (sin horas inventadas).

### 3.1 Eventos documentados que **no** cumplen Dst ≤ −200 nT

| ID de Luis | Qué pasó | Fechas documentadas | Dst mínimo (nT) | AE máximo (nT) | Fenómeno dominante | ¿Datos? |
|---|---|---|---|---|---|---|
| EV-1989-03 | Apagón de Québec y Salem | 12–14 mar 1989 | — | — | Geomagnético extremo | **Falta descargar** |
| EV-1994-01 | Satélites Anik E1/E2 | 20–21 ene 1994 | — | — | Electrones energéticos | **Falta descargar**; OMNI no trae electrones |
| EV-2003-UA24 | United, vuelo 895 | 24 oct 2003 | −44 | 1205 | **R** (fulguración, radio HF) | Dst/AE sí; rayos X no (GOES) |
| EV-2005-01 | United, rutas polares | 17–22 ene 2005 | −103 | 2136 | **S** (radiación) | Dst/AE sí; protones: descarga ampliada |
| EV-2012-01 | Delta, rutas polares | 23–31 ene 2012 | −75 | 1148 | **S** (radiación) | Ídem |
| EV-2012-03 | Delta | mar 2012 (fecha exacta pendiente) | −145 | 1785 | S y G | Ídem |
| EV-2022-02 | Pérdida de satélites Starlink | 3–4 feb 2022 | −66 | 1175 | G moderado + arrastre | Ídem; F10.7 en la descarga ampliada |
| E12 | WAAS (FAA) | 12 ago 2024 | −188 | — | G | Sí (fuera de la regla) |

### 3.2 Eventos de la regla (Dst ≤ −200 nT) y su documentación

| Evento (mínimo Dst) | Dst (nT) | ID de Luis | Afectación documentada |
|---|---|---|---|
| 1998-05-04 | −205 | E01 | Sí (CMP, Nova Scotia Power) |
| 1998-09-25 | −207 | E02 | Medición técnica |
| 1999-10-22 | −237 | E03 | Sí (mediciones de GIC) |
| 2000-04-07 | −292 | E04 | Sí (CMP, Hydro-Québec, BPA) |
| 2000-07-16 | −300 | EV-2000-07 | Sí (Bastille Day) |
| 2000-08-12 | −234 | E05 | Medición técnica |
| 2000-09-17 | −201 | E06 | Sí (Gasum) |
| 2001-03-31 | −387 | E07 | Sí |
| 2001-11-06 | −292 | — | **Sin investigar** |
| 2001-11-24 | −221 | — | **Sin investigar** |
| 2003-10-30 | −383 | EV-2003-HAL, EV-2003-SE | Sí (Malmö, Halloween) |
| 2003-11-20 | −422 | E08 | Sí |
| 2004-11-08 | −374 | E09 | Sí |
| 2005-05-15 | −247 | E10 | Sí |
| 2015-03-17 | −234 | E11 | Sí |
| 2023-04-24 | −213 | EV-2023-04 | Sí (Bandsjö) |
| 2024-05-11 | −406 | EV-2024-GAN, -DE, -NZ | Sí (Gannon) |
| 2024-10-11 | −333 | E13 | Sí |
| 2025-01-01 | −212 | — | **Sin investigar** |
| 2025-11-12 | −217 | E14 | Sí |
| 2026-01-20 | −236 | E15 | Sí (y tormenta S4 el 19) |

---

## 4. Qué descargar: opción continua (reemplazada por §8)

> **17 dic, 21:40:** se eligió descargar **por evento** (§8). Esta sección queda como
> alternativa.

**Fuente:** NASA OMNIWeb, el mismo formulario de siempre:
<https://omniweb.gsfc.nasa.gov/form/dx1.html>. Opciones: **Create file**, **Hourly
averaged**.

**Variables:** marca estas casillas (las 9 actuales más las nuevas):

| Grupo | Casillas | ¿Nueva? | Para qué |
|---|---|---|---|
| Magnetic field | IMF Magnitude Avg; Bx GSE/GSM; By GSE; Bz GSE; **By GSM; Bz GSM** | GSM sí | BZ en GSM es la que usa la literatura |
| Plasma | Proton Temperature; Proton Density; Flow Speed | no | Viento solar |
| Derived | **Flow Pressure; Ey – Electric Field** | sí | Compresión y acoplamiento |
| Indices | **Kp\*10**; Dst; **ap**; **F10.7**; AE; **AL; AU** | varias | Escala G (Kp); arrastre de satélites (ap, F10.7); AE |
| Particles | **Proton Flux > 10 MeV; > 60 MeV**; **Magnetospheric Flux Flag** | sí | Escala S: ≥ 10 MeV en pfu |

**Periodo, en cuatro bloques** (como la vez pasada, para no topar el límite del
formulario):

| Archivo | Start | Stop |
|---|---|---|
| `1988-1997.lst` | 19880101 | 19971231 |
| `1998-2008.lst` | 19980101 | 20081231 |
| `2009-2019.lst` | 20090101 | 20191231 |
| `2020-2026.lst` | 20200101 | 20260801 |

Guarda los cuatro `.lst` y **un** `.fmt` (es igual para los cuatro bloques) en una
carpeta nueva: `datos/omni_horario_ampliado/`. No toques las carpetas viejas: los
cuadernos 01 y 02 las usan.

**Lo que OMNI no tiene:** rayos X (escala R) y electrones energéticos (Anik 1994). Están
en NOAA GOES (NCEI). Propongo dejarlos como **extensión opcional** y declararlo como
limitación.

---

## 5. Bitácora de pasos

Marca cada casilla al terminar. **Q** = quién: T = tú, L = Luis, C = Claude, A = ambos.

| # | Paso | Q | Cuándo |
|---|---|---|---|
| 0 | `git pull` (con `git stash` antes y `git stash pop` después si hace falta) y leer este plan con Luis | A | jue 17 |
| 1 | **Decidir con Luis las preguntas de §6** (mínimo D1 y D2) | A | jue 17 / vie 18 temprano |
| 2 | Descargar los 4 bloques de §4 y guardar `.lst` + `.fmt` en `datos/omni_horario_ampliado/`. Anotar fecha de descarga | T | vie 18 |
| 3 | Código: (a) lector genérico que lee el `.fmt` y pone nombres y rellenos; (b) `codigo/eventos.py` con la regla Dst ≤ −200 nT; (c) `datos/eventos/eventos_maestro.csv` uniendo regla + lista de Luis, con IDs de ambos y fecha del fenómeno ≠ fecha de afectación ≠ fecha de noticia; (d) actualizar las versiones del Dst en `omni.py` | C (tú revisas) | vie 18 |
| 4 | Verificar (3 vías del curso): Dst de la serie nueva = Dst de la vieja en 1998–2026; conteo de rellenos por variable; los 21 eventos se reproducen | C + T | vie 18 |
| 5 | README de `datos/omni_horario_ampliado/` (mismo formato que el de `omni_tormentas`) | C | vie 18 |
| 6 | Tabla por evento: Dst mín, AE máx, Kp máx, flujo de protones máx, BZ (GSM) mín, horas con AE ≥ 1000 nT, nivel G/S | C | sáb 19 |
| 7 | Cruce con la disponibilidad bursátil de Luis: qué eventos tienen empresas con datos | L + C | sáb 19 |
| 8 | **Elegir métodos** con esa tabla (§6, D3) y anotarlo en `docs/bitacora_investigacion.md` | A | sáb 19 |
| 9 | Estimación, verificación, README raíz, declaración de IA, contribuciones | A | sáb 19 – dom 20 |
| 10 | Clonar en carpeta limpia, correr todo, enviar correo | T | dom 20 |

**Comandos para subir cada paso:** solo los archivos de ese paso, con rutas explícitas:

```
git add "ruta/del/archivo1" "ruta/del/archivo2"
git commit -m "Paso N: qué se hizo"
git pull --rebase
git push
```

---

## 6. Decisiones que necesitamos de Luis

| # | Pregunta | Opciones | Recomendación |
|---|---|---|---|
| D1 | ¿Qué define un **evento**? | (a) solo Dst ≤ −200 nT (21 eventos); (b) familias separadas: **G** por Dst (o Kp ≥ 8), **S** por protones ≥ 10 MeV ≥ 10 pfu; (c) eventos documentados con afectación | **(b)**, con las reglas fijadas **antes** de ver rendimientos. Las afectaciones documentadas (c) sirven para **validar** el mecanismo, no para elegir la muestra, porque elegir eventos por su efecto sesga el resultado |
| D2 | ¿Qué papel tiene el **AE**? | (a) solo descriptivo; (b) medida de intensidad para heterogeneidad (AE máx, horas ≥ 1000 nT); (c) regla de evento | **(b)**. Usarlo como regla (c) cambiaría la muestra después de haberla definido |
| D3 | ¿Qué hacer con los eventos **antes de 1998** (1989, 1994)? | Incluir o excluir | Bajarlos (paso 2), pero casi no hay series bursátiles para esas fechas según el diagnóstico de Luis: probablemente queden solo como contexto |
| D4 | ¿Rayos X y electrones (GOES)? | Bajar o declarar limitación | Declarar limitación; no da tiempo |
| D5 | ¿Investigar 2001-11-06, 2001-11-24 y 2025-01-01? | Sí / registrar "sin afectación encontrada" | Que Luis registre lo que encuentre o "sin afectación encontrada": las ausencias también informan |

---

## 7. Riesgos

- **Tiempo:** quedan 3 días. Si el viernes en la noche no está la descarga ampliada, se
  trabaja solo con Dst y AE de la serie continua (ya disponibles) y se declara la
  limitación.
- **Pocos eventos independientes:** muchas afectaciones son de los mismos episodios
  (Halloween 2003, Gannon 2024). Contar episodios, no registros.
- **Versiones de los datos:** Dst y AE de 2021 en adelante no son definitivos. Anotar
  la fecha de descarga.

---

## 8. Descarga por evento (opción elegida el 17 dic)

Se analizan **casos puntuales con afectación documentada**. Para cada evento se baja
un archivo con la **misma ventana**: **3 días antes** de la primera fecha documentada y
**3 días después** de la última, como se acordó en la bitácora de Luis. Las fechas
documentadas salen de `afectaciones_geomagneticas.csv` (E01–E15) y de
`eventos_documentados_investigacion_empresas.md` (EV-…). EV-2001-11-06 se agregó por la
investigación del 17 dic (falla del transformador T4 de Halfway Bush, Transpower NZ,
01:52 UT; Rodger et al., 2017, doi:10.1002/2017SW001691).

Guardar en `datos/omni_eventos/` con el nombre de la tabla, más un solo `.fmt`.

| ID | Afectación documentada | Fechas documentadas | Start | Stop | Archivo | Origen |
|---|---|---|---|---|---|---|
| EV-1989-03 | Québec / Salem (PSE&G) | 1989-03-12 a 1989-03-14 | 19890309 | 19890317 | `EV-1989-03_19890309_19890317.lst` | Luis (inicial) |
| EV-1994-01 | Anik E1/E2 (Telesat) | 1994-01-20 a 1994-01-21 | 19940117 | 19940124 | `EV-1994-01_19940117_19940124.lst` | Luis (inicial) |
| E01 | CMP / Nova Scotia Power | 1998-05-04 a 1998-05-04 | 19980501 | 19980507 | `E01_19980501_19980507.lst` | Luis (complementaria) |
| E02 | Redes GPS | 1998-09-25 a 1998-09-25 | 19980922 | 19980928 | `E02_19980922_19980928.lst` | Luis (complementaria) |
| E03 | Nova Scotia Power / Hydro-Québec / GPS | 1999-10-21 a 1999-10-22 | 19991018 | 19991025 | `E03_19991018_19991025.lst` | Luis (complementaria) |
| E04 | CMP / Hydro-Québec / BPA | 2000-04-06 a 2000-04-07 | 20000403 | 20000410 | `E04_20000403_20000410.lst` | Luis (complementaria) |
| EV-2000-07 | Bastille Day | 2000-07-14 a 2000-07-16 | 20000711 | 20000719 | `EV-2000-07_20000711_20000719.lst` | Luis (inicial) |
| E05 | Redes GPS | 2000-08-12 a 2000-08-12 | 20000809 | 20000815 | `E05_20000809_20000815.lst` | Luis (complementaria) |
| E06 | Gasum / ferrocarril | 2000-09-17 a 2000-09-17 | 20000914 | 20000920 | `E06_20000914_20000920.lst` | Luis (complementaria) |
| E07 | CMP / Gasum / NY grid | 2001-03-31 a 2001-03-31 | 20010328 | 20010403 | `E07_20010328_20010403.lst` | Luis (complementaria) |
| EV-2001-11-06 | Transpower NZ (transformador Halfway Bush) | 2001-11-06 a 2001-11-06 | 20011103 | 20011109 | `EV-2001-11-06_20011103_20011109.lst` | Investigación 17 dic |
| EV-2003-HAL | Halloween: United 895, desvíos polares, Malmö | 2003-10-19 a 2003-11-07 | 20031016 | 20031110 | `EV-2003-HAL_20031016_20031110.lst` | Luis (inicial) |
| E08 | FAA WAAS / Gasum | 2003-11-20 a 2003-11-20 | 20031117 | 20031123 | `E08_20031117_20031123.lst` | Luis (complementaria) |
| E09 | CMP / Gasum / ductos | 2004-11-07 a 2004-11-10 | 20041104 | 20041113 | `E09_20041104_20041113.lst` | Luis (complementaria) |
| EV-2005-01 | United: 26 vuelos polares | 2005-01-16 a 2005-01-24 | 20050113 | 20050127 | `EV-2005-01_20050113_20050127.lst` | Luis (inicial) |
| E10 | CMP / GPS | 2005-05-15 a 2005-05-15 | 20050512 | 20050518 | `E10_20050512_20050518.lst` | Luis (complementaria) |
| EV-2012-01 | Delta / United: rutas polares | 2012-01-23 a 2012-01-24 | 20120120 | 20120127 | `EV-2012-01_20120120_20120127.lst` | Luis (inicial) |
| EV-2012-03 | Delta / United / American | 2012-03-07 a 2012-03-08 | 20120304 | 20120311 | `EV-2012-03_20120304_20120311.lst` | Luis (inicial) |
| E11 | Transpower / SLB / FAA | 2015-03-17 a 2015-03-17 | 20150314 | 20150320 | `E11_20150314_20150320.lst` | Luis (complementaria) |
| EV-2022-02 | Starlink (SpaceX), anuncio 8 feb | 2022-02-03 a 2022-02-08 | 20220131 | 20220211 | `EV-2022-02_20220131_20220211.lst` | Luis (inicial) |
| EV-2023-04 | Bandsjö (Suecia) | 2023-04-23 a 2023-04-24 | 20230420 | 20230427 | `EV-2023-04_20230420_20230427.lst` | Luis (inicial) |
| EV-2024-GAN | Gannon: Deere, Transpower, Suecia | 2024-05-10 a 2024-05-13 | 20240507 | 20240516 | `EV-2024-GAN_20240507_20240516.lst` | Luis (inicial) |
| E12 | FAA WAAS | 2024-08-12 a 2024-08-12 | 20240809 | 20240815 | `E12_20240809_20240815.lst` | Luis (complementaria) |
| E13 | PJM / SpaceX / EGNOS / FAA | 2024-10-10 a 2024-10-11 | 20241007 | 20241014 | `E13_20241007_20241014.lst` | Luis (complementaria) |
| E14 | Blue Origin / FAA | 2025-11-12 a 2025-11-12 | 20251109 | 20251115 | `E14_20251109_20251115.lst` | Luis (complementaria) |
| E15 | FAA WAAS; tormenta S4 el 19 | 2026-01-19 a 2026-01-20 | 20260116 | 20260123 | `E15_20260116_20260123.lst` | Luis (complementaria) |

**Controles (tormenta intensa sin afectación encontrada):** 2001-11-24 (Start
20011121, Stop 20011127) y 2025-01-01 (Start 20241228, Stop 20250104). Sirven para
separar "hubo tormenta" de "hubo afectación".

### 8.1 Variables (casillas del formulario, resolución horaria)

| Grupo | Casilla | Ya la teníamos | Para qué |
|---|---|---|---|
| Magnetic field | IMF Magnitude Avg, nT | sí | Intensidad de la nube |
| Magnetic field | Bx, GSE/GSM, nT | sí (19 tormentas) | Vector completo |
| Magnetic field | By, GSE, nT; Bz, GSE, nT | sí (19 tormentas) | Comparar con los archivos viejos |
| Magnetic field | **By, GSM, nT; Bz, GSM, nT** | no | Bz sur en GSM: acoplamiento (Dungey, 1961) |
| Plasma | Proton Temperature, K; Proton Density, n/cc; Flow Speed, km/sec | sí | Firma de la CME |
| Plasma | **Alpha/Proton Density Ratio** | no | Firma de ICME (opcional) |
| Derived | **Flow Pressure, nPa** | no | Compresión de la magnetosfera (SSC) |
| Derived | **Ey – Electric Field, mV/m** | no | Campo eléctrico convectivo (V·Bs) |
| Derived | **Plasma Beta** | no | Nube magnética: beta baja (opcional) |
| Indices | **Kp\*10 Index** | no | Escala G de NOAA |
| Indices | Dst Index, nT | sí | Intensidad global |
| Indices | **ap index, nT** | no | Arrastre de satélites (Starlink) |
| Indices | **Solar index F10.7** | no | Arrastre / ciclo solar |
| Indices | AE Index, nT | sí | Zona auroral |
| Indices | **AL Index, nT; AU Index, nT** | no | Separar electrochorros (AE = AU − AL) |
| Indices | **Polar Cap (PCN) index from Thule** | no | Casquete polar: rutas polares (opcional) |
| Particles | **Proton Flux > 10 MeV** | no | Escala S de NOAA (≥10 MeV, pfu) |
| Particles | **Proton Flux > 60 MeV** | no | Eventos de alta energía (aviación) |
| Particles | **Proton Flux > 1 MeV** | no | Llegada de partículas (opcional) |
| Particles | **Magnetospheric Flux Flag** | no | Contaminación magnetosférica de los flujos |

OMNI horario **no** trae SYM-H (solo en OMNI de 1 minuto), rayos X (escala R) ni
electrones (Anik 1994): se declaran como limitación o se bajan de GOES si sobra tiempo.

### 8.2 Pasos adaptados a lo que pide el profesor

| # | Paso | Rúbrica que cubre |
|---|---|---|
| 1 | Con Luis: fijar la **pregunta** (una sola) y la **unidad de evento**: ¿día 0 = fenómeno físico o divulgación? Recomendación de la investigación: divulgación como día 0 y fenómeno como placebo. Anotar en `docs/bitacora_investigacion.md` **antes** de ver rendimientos | Pregunta e identificación (30) |
| 2 | Descargar los 26 archivos + 2 controles (§8) en `datos/omni_eventos/` | Ejecución (25) |
| 3 | `datos/eventos/eventos_maestro.csv`: ID, fecha y hora UTC del fenómeno, de la afectación y de la divulgación (vacías si no están verificadas), nivel G/S/R, fuentes | Reproducibilidad (15) |
| 4 | Código: lector que use el `.fmt`; tabla por evento con Dst mín, AE máx, Kp máx, Bz GSM mín, protones ≥10 MeV máx; nivel G y S calculado de los datos | Ejecución / reproducibilidad |
| 5 | Verificación por 3 vías (`Clase_15/04`): Dst nuevo = Dst de la serie continua en las mismas horas; niveles S contra la lista oficial de NOAA; niveles G contra Kp de GFZ | Verificación (20) |
| 6 | Cruce con empresas (Luis): cada evento con la empresa cuyo mecanismo coincide y que tenga datos bursátiles | Identificación |
| 7 | Estimación con métodos del curso: modelo de mercado por MCO → AR/CAR; con pocos eventos, prueba de placebo por fechas aleatorias y pruebas no paramétricas (signo) como robustez | Ejecución |
| 8 | Ficha de especificación, lista de verificación marcada, README raíz, declaración de IA, contribuciones, referencias reales | −5 por cada faltante |
| 9 | Clonar en carpeta limpia y correr todo; correo a los 3 profesores | Reproducibilidad |

**Advertencia de identificación:** elegir eventos **porque hubo afectación** es elegir por
un resultado intermedio. Es defendible si la afectación es operativa, no bursátil, pero
hay que declararlo y usar los controles (tormentas sin afectación) para contrastar.

---

## 9. Avance al 18 de diciembre (pasos de §8.2)

| # | Estado | Dónde quedó |
|---|---|---|
| 1 | **Pendiente (en equipo)** | Fecha de referencia (día 0), episodios que entran y papel del AE (D1, D2). Conceptos en `docs/marco_conceptual.md` §8; datos en la sección 10 del cuaderno 03 |
| 2 | ✅ Hecho | `datos/omni_eventos/` (26 episodios + 2 tormentas de control) y su `README.md` |
| 3 | ✅ Hecho | `resultados/tabla_08_eventos_maestro.csv`, generada por `codigo/construir_eventos.py` desde `datos/eventos/` (no se creó `eventos_maestro.csv`: la tabla es un resultado del código) |
| 4 | ✅ Hecho | `codigo/omni.py` (`leer_evento`), `codigo/resumen_eventos.py` (`tabla_07`) |
| 5 | ✅ Parcial | `codigo/verificar_omni_eventos.py` (archivos iguales a la serie continua y a los 19 archivos de tormentas) y sección 12 del cuaderno 03 (Dst contra Kioto: 12 días con Dst final, diferencia 0 nT; 4 días provisionales de 2024, de −4 a +12 nT; Spearman por dos vías, diferencia 1e-16). Nivel S tomado de la lista oficial de NOAA (termina en 2014). **Falta:** comparar el nivel G con el Kp de GFZ |
| 5b | ✅ Hecho | **`codigo/03_exploracion_eventos.ipynb`**: inventario, faltantes, indicadores (`tabla_09`), estadísticos (`tabla_10`), Spearman con permutaciones e IC bootstrap (`tabla_11`), época superpuesta, cronología (`tabla_12`), verificación (`tabla_13`), cantidad y porcentaje de horas faltantes por variable (`tabla_14`) y por episodio (`tabla_15`), serie continua de Dst y AE 1998–2026 sin horas faltantes ni códigos de faltante, con su versión (`tabla_16`, `fig_12`), posición de cada episodio en esa serie (`tabla_17`) y una figura por episodio (`resultados/eventos/`) |
| 5c | ✅ Hecho | **Catálogo central** `resultados/tabla_18_catalogo_episodios.csv` (`codigo/construir_catalogo.py`): 28 episodios = 21 por umbral físico (Dst ≤ −200 nT, 1998–2026) ∪ 25 de las listas de Luis (+ EV-2001-11-06 y 2 tormentas de control), con criterio, fechas, Dst y AE (mín y máx), afectaciones, entidades, empresas candidatas y variables físicas asociadas. Diccionario en `datos/eventos/README.md` |
| 6–9 | Pendiente | Cruce con empresas, estimación, ficha y entrega |

**Hallazgos del cuaderno 03 que pesan en las decisiones de §6:**
- 6 de los 26 episodios tienen Dst > −200 nT (EV-1994-01, EV-2005-01, EV-2012-01,
  EV-2012-03, EV-2022-02, E12): con la regla de solo Dst se quedarían fuera (D1). Varios son
  eventos de radiación (escala S), no tormentas severas.
- Dst y AE ordenan distinto a los episodios: ρ = −0.47 (IC 95 % bootstrap −0.72 a −0.09,
  p = 0.012), que **no** pasa Bonferroni (p < 0.05/21 ≈ 0.0024). Dst y Kp coinciden más
  (ρ = −0.79). De los 21 pares, 3 quedan en la frontera de Bonferroni y su resultado depende
  de la semilla (columna `cerca_del_umbral` de la tabla 11): no se reportan como hallazgos.
- La tormenta de control CTRL-2001-11-24 tiene un AE mayor que el 81 % de los episodios con
  afectación: la intensidad física sola no explica la afectación documentada.
- Solo 9 episodios tienen divulgación a 30 días o menos del mínimo de Dst (EV-1989-03,
  EV-1994-01, EV-2003-HAL, EV-2012-01, EV-2012-03, EV-2022-02, EV-2024-GAN, E13, E14).
  En 12 fue posterior: E11, E08, E15 y E12 entre 44 y 141 días; E03 y E01, E04–E07, E09,
  E10 años después. 5 no tienen fecha. Para los posteriores, la divulgación no sirve como
  día 0 de una ventana corta.

### 9.1 Alineación con los modelos candidatos (`docs/modelos_candidatos_econometria.html`)

La ficha de Luis (18 dic) plantea cuatro modelos, todos dentro del temario del curso
(MCO, datos panel, logit/probit). Qué aporta la línea física a cada uno:

| Modelo | Qué necesita de la parte física | Qué ya existe | Qué falta |
|---|---|---|---|
| **A · Estudio de eventos** | Catálogo de episodios con cronología verificada y fecha de referencia | `tabla_08` (catálogo), `tabla_12` (cronología), §8 del marco conceptual | Elegir la fecha de referencia; mapear cada fecha UT a una sesión de cada bolsa |
| **B · Regresión por regímenes** | Intensidad continua (Dst, AE) y una regla de activación fijada antes de ver rendimientos | Serie continua 1998–2026 con Dst y AE (`datos/omni_tormentas_continuo/`); correlaciones entre medidas (`tabla_11`) | Resumir la intensidad por intervalo cierre a cierre de cada bolsa; contar sesiones en el régimen activo |
| **C · Panel con exposición** | La misma intensidad por sesión, común a todas las empresas | Lo mismo que B | La clasificación de exposición es de la línea financiera |
| **D · Logit/probit** | Régimen e intensidad por sesión | Lo mismo que B | El umbral de pérdida es de la línea financiera |

**Cambios de vocabulario para alinear:** las ventanas de `datos/omni_eventos/` son ventanas
de **adquisición**, no econométricas; «control» se usa solo como **tormenta de control**
en la parte física; la fecha de referencia puede ser alerta, inicio, intensidad máxima o
divulgación (marco conceptual, §8).

**Siguiente tarea física que comparten B, C y D:** una tabla diaria por sesión de bolsa
con Dst mínimo, AE máximo y horas sobre umbral en el intervalo cierre a cierre. Se hace
después de que el equipo elija bolsas y horarios.
