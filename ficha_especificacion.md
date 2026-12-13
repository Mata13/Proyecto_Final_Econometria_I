# Ficha de especificación

**Proyecto final · Econometría I · Facultad de Ciencias, UNAM · 2027-I**

Versión 2 · 13 de diciembre de 2026 · escrita **antes de programar y antes de estimar**.
Formato: `Clase_15_CodigoAsistidoPorIA/01_Escribir_con_especificacion/ficha_especificacion.md`
del repositorio del curso.

> **Historial.** La versión 1 (6 dic, nunca subida al repositorio) estudiaba días con
> Ap > 29 y el índice Nasdaq, replicando a Krivelyova y Robotti (2003). El equipo cambió
> de pregunta el 13 de diciembre, antes de estimar nada. Cualquier cambio posterior a
> esta versión va en «Cambios a la ficha», al final, con fecha y razón.

> **⚠ Campos pendientes.** Los campos marcados **[PENDIENTE]** dependen de decisiones
> del equipo (sección 6). La ficha no se da por cerrada, ni se programa la estimación,
> hasta que estén resueltos.

---

## 1. Pregunta empírica

¿Las acciones de aerolíneas que operan rutas polares tuvieron rendimientos anormales
negativos en los días posteriores a tormentas geomagnéticas intensas (Dst mínimo
≤ −200 nT) entre 1998 y 2026?

- **Resultado (Y):** rendimiento anormal diario de la serie de aerolíneas, en puntos
  porcentuales. Es la parte del rendimiento que no explica el mercado en su conjunto
  (sección 3).
- **Variable de interés:** estar en los días 0 a +10 (días hábiles) contados desde el
  inicio de una tormenta intensa.
- **Población:** las tormentas con Dst ≤ −200 nT de 1998 a enero de 2026 (sección 2.2) y
  la serie de aerolíneas **[PENDIENTE: D1]**.
- **Comparación:** el rendimiento observado contra el que se esperaría ese día, dado lo
  que hizo el mercado (modelo de mercado).

**Hipótesis.**
- **H1:** el rendimiento anormal acumulado CAR(0, +5) promedio es negativo.
- **H0:** CAR(0, +5) = 0.

**Mecanismo que motiva H1.** Las tormentas geomagnéticas extremas degradan las
comunicaciones HF, y las aerolíneas desvían rutas polares hacia latitudes más bajas, con
más tiempo de vuelo y más combustible. Ejemplos: IATA (2024), sobre la tormenta de mayo de
2024; Observatorio de Hong Kong (2025), sobre octubre de 2024. Este trabajo **no** mide los
desvíos: estima el efecto en el precio de las acciones (forma reducida) y no afirma el
mecanismo.

## 2. Datos

### 2.1 Tormentas (índice Dst, OMNIWeb de NASA)

| | |
|---|---|
| Fuente | NASA/GSFC, OMNIWeb (OMNI 2, resolución horaria) |
| **Serie principal** | `datos/omni_tormentas_continuo/*.lst`: 5 archivos con datos horarios continuos del 1998-01-01 00 h al 2026-08-01 23 h UT. Formato en `datos_continuo.txt`: año, día del año, hora, B, temperatura, densidad y velocidad del viento solar, **Dst (nT)** y AE (nT) |
| Selección inicial del equipo | `datos/omni_tormentas/*.lst`: 19 archivos, uno por tormenta o grupo; formato en `formato_omni.txt`. **Sólo se usa para comprobar consistencia** con la serie principal |
| Valores de relleno | 999.9 (campo), 9999999. (temperatura), 999.9 (densidad), 9999. (velocidad); se convierten en faltantes y se cuentan |

Revisión hecha el 13 de diciembre con código (sólo calidad, no el efecto):
- **Serie continua:** 250 560 horas, que son todas las horas del periodo: sin duplicadas,
  sin faltantes y en orden. **Dst y AE no tienen valores de relleno** (Dst va de −422 a
  77 nT). Hay rellenos sólo en B (528 h), temperatura (5190), densidad (5740) y velocidad
  (1058), que el modelo no usa.
- **Consistencia:** en las 2520 horas que comparten la serie continua y los 19 archivos de
  la selección inicial, el Dst es idéntico.

Discrepancias de la selección inicial que el cuaderno debe reportar:
- **`2024-08-12-203nT`:** el Dst mínimo del archivo es **−188 nT**. Con la regla de
  esta ficha, esa fecha **no** es una tormenta ≤ −200 nT.
- **El nombre no coincide con el archivo** en estas tormentas:

  | Archivo | Mínimo según el nombre | Mínimo en el archivo |
  |---|---|---|
  | `2024-05-10-11` | −351 y −412 | −339 y −406 |
  | `2025-11-12` | −238 | −217 |
  | `2026-01-20` | −218 | −236 |

  En los años recientes OMNI publica Dst provisional o «quicklook», que cambia con el
  tiempo. **Los valores se toman del archivo, nunca del nombre.** Se anotan la fecha de
  descarga y la versión.
- **`2024-10-10-10-…`:** el nombre dice día 10 dos veces; en el archivo, los mínimos son
  el 10 (−303) y el 11 (−333).

### 2.2 Regla para definir los eventos (se aplica con código)

1. **Inicio de una tormenta:** la primera hora UT con Dst ≤ −200 nT.
2. **Un evento** agrupa todas las horas con Dst ≤ −200 nT cuyo inicio cae a menos de 10
   días hábiles del inicio anterior. Las tormentas encadenadas (p. ej., 29–31 oct 2003) son
   **un solo evento**, fechado en su primer inicio. Se reportan su mínimo y el número de
   mínimos.
3. **Día 0** = el primer día hábil cuyo cierre de la bolsa de Nueva York (16:00 hora
   local, convertida a UT) ocurre después de la hora de inicio.
4. **Lista completa (D2, resuelto el 13 dic).** La regla se aplica con código a la serie
   continua. Así entran **todos** los eventos, no sólo los que tenían buenos datos de
   viento solar: el estudio sólo necesita Dst y la hora.

   Revisión exploratoria, agrupando de forma provisional con 14 días naturales (el
   cuaderno usará 10 días hábiles):
   - Hay **31 tramos** de horas seguidas con Dst ≤ −200 nT, que forman unos **21 eventos**.
   - La selección inicial **no incluía** 2001-11-06 (−292 nT), 2001-11-24 (−221 nT) ni
     2025-01-01 (−212 nT).
   - El tramo del 2001-04-11 (−271 nT) cae dentro del evento del 2001-03-31.
   - El 2024-08-12 queda fuera (−188 nT).
   - Los demás días con Ap muy alto que no estaban en la carpeta (2004-07-27, 1998-08-27,
     2000-10-05, 2005-08-24) tienen un Dst mínimo de entre −155 y −184 nT: no cumplen la
     regla.

   El número definitivo de eventos sale del cuaderno.

### 2.3 Rendimientos

| Serie | Definición | Fuente |
|---|---|---|
| `r_a,t` aerolíneas | 100 · ln(P_t / P_{t−1}), cierre diario | **[PENDIENTE: D1]** |
| `r_m,t` mercado | rendimiento diario del mercado de EE. UU. | **[PENDIENTE: D3]**. Recomendado: factor de mercado diario de la biblioteca de Kenneth French (Mkt−RF + RF), con rendimientos diarios hasta septiembre de 2026; se descarga con script y no se versiona |

- **Unidad de observación:** día hábil × evento.
- **N esperado:** número de eventos × días de ventana; se reporta tal como salga.

## 3. Modelo

### 3.1 Estudio de eventos con modelo de mercado (MCO)

Para cada evento *e*, en la ventana de estimación (días −250 a −11 respecto del día 0):

```
r_a,t = a_e + b_e · r_m,t + u_t        (MCO)
```

- Se excluyen de la ventana de estimación los días que caigan en la ventana de otro
  evento.
- **Rendimiento anormal** en la ventana del evento (días −5 a +10):
  `AR_e,t = r_a,t − (â_e + b̂_e · r_m,t)`.
- **CAR_e(t1, t2)** = suma de AR_e,t de t1 a t2. Se reportan CAR(0, +1), CAR(0, +5) y
  CAR(0, +10). **El principal es CAR(0, +5).**
- **Prueba principal:** t de la media de CAR(0, +5) entre eventos, con H0: media = 0:
  `t = media / (desv. est. / √N_eventos)`.
- **Prueba equivalente por regresión:** MCO de r_a,t sobre una constante, r_m,t y una
  dummy por cada día de la ventana del evento. Cada coeficiente de dummy es el AR de ese
  día, y CAR es una combinación lineal de coeficientes que se prueba con una prueba t/F de
  restricciones lineales. Es la misma herramienta que la prueba de homogeneidad de
  Nerlove en `Clase_01`. Errores HC0 (White, 1980), definidos en
  `Clase_01_RegresionLineal/Regresion_Lineal.ipynb`.

**Por qué este estimador.** Y es continua, así que MCO corresponde (Notas, caps. 1–2). El
modelo de mercado quita lo que se mueve con todo el mercado (crisis, noticias
macroeconómicas), que de otro modo se confundiría con la tormenta.

**Alternativa obvia y por qué no:**
- Comparar rendimientos crudos antes y después de la tormenta mezclaría el efecto con lo
  que hizo el mercado esos días.
- Un panel de varias aerolíneas (`Clase_04`) sólo vale la pena si D1 termina siendo
  varias acciones. Entonces los errores tendrían que agruparse por evento, porque todas
  las aerolíneas comparten la misma fecha.

### 3.2 Signos esperados (antes de estimar)

| Objeto | Signo | Magnitud esperada |
|---|---|---|
| CAR(0, +5) | negativo | **Pequeña.** Los reportes de prensa hablan de «un puñado» de vuelos desviados, con unos 15 minutos extra (Delta, 2012). Con pocos eventos, un resultado nulo es plausible y se reportará como tal, con su intervalo |
| CAR(−5, −1) | cero | Las tormentas se pronostican 1–3 días antes (eyecciones de masa coronal). Un valor distinto de cero indicaría anticipación o noticias previas |
| b_e | positivo, cercano a 1 o mayor | Las aerolíneas son sensibles al ciclo económico |

### 3.3 Supuesto de identificación (en nuestras variables)

**Supuesto.** El momento en que ocurre una tormenta con Dst ≤ −200 nT no está relacionado
con otras noticias que muevan las acciones de las aerolíneas de forma distinta al
mercado, en los días 0 a +5.

**Por qué es creíble.** La tormenta la causa la llegada de viento solar perturbado a la
magnetosfera. Ni las aerolíneas ni el mercado pueden provocarla o adelantarla.

**Qué lo violaría, y qué se hace:**
1. **Noticias propias de las aerolíneas** en la ventana (combustible, huelgas, quiebras,
   pandemia) → tabla de noticias por evento y sensibilidad sin cada evento a la vez
   («leave-one-out»).
2. **Anticipación por pronósticos** → se reporta CAR(−5, −1).
3. **Selección de eventos a mano** → lista completa por regla (D2, resuelto).
4. **El modelo de mercado mal especificado** (beta que cambia en el tiempo) → la beta se
   estima por evento, en la ventana previa.

**Evidencia a favor (placebo).** Se repite todo el procedimiento con 1000 fechas sin
tormenta, elegidas al azar con `np.random.default_rng(2026)` y fuera de toda ventana de
evento. Así se ve qué tan raro es el CAR promedio observado si no hubiera tormentas
(valor p empírico).

## 4. Qué se reporta

1. **Cuadro de eventos:** fecha, hora de inicio, Dst mínimo, número de mínimos, día 0 y
   CAR(0, +5) con su error.
2. **Figura:** AR promedio y CAR promedio de los días −5 a +10, con IC 95 %.
3. **Cuadro principal:** media de CAR(0, +1), (0, +5), (0, +10) y (−5, −1); t, valor p,
   IC 95 %, N de eventos; valor p del placebo.
4. **Sensibilidades:**
   - umbral −250 nT;
   - ventana de estimación −120 a −11;
   - «leave-one-out»;
   - sólo eventos en que hubo desvíos documentados (2024) — sólo descriptivo.
5. **Dos o tres afirmaciones** con magnitud (pp), margen de error y el supuesto del que
   dependen.

### 4.1 Verificación

| Vía | Qué | Tolerancia |
|---|---|---|
| 1. Número publicado | Dst mínimo de las tormentas con valores publicados por la fuente oficial del índice (por ejemplo, el World Data Center de Kyoto) contra el de nuestros archivos **[fuente a abrir antes de citar]** | Se reportan las dos cifras y la diferencia (puede haber diferencias por versión provisional) |
| 2. Dos implementaciones | AR por dos pasos (MCO en la ventana de estimación, luego residuo) = coeficiente de la dummy en la regresión de la sección 3.1 | \|diferencia\| < 1e-10 |
| 3. Identidad | Residuos de MCO en la ventana de estimación: suman cero y son ortogonales a r_m. CAR = suma de los AR | \|valor\| < 1e-8 |

## 5. Qué NO hacer

- **No** elegir eventos, ventanas ni umbral después de ver los CAR.
- **No** tomar el Dst del nombre del archivo; **no** rellenar valores de relleno.
- **No** usar lenguaje causal sobre el mecanismo (desvíos, combustible): no se mide.
- **No** versionar precios con derechos de autor: se descargan con
  `codigo/descargar_datos.py`.
- **No** usar `np.random.seed`; **no** usar rutas absolutas.
- **No** citar fuentes sin abrirlas: IATA (2024), Observatorio de Hong Kong (2025),
  MacKinlay (1997) sobre estudios de eventos, y WDC Kyoto **se abren antes de citarlas**.

## 6. Decisiones pendientes del equipo

- **D1. Serie de aerolíneas** (qué acciones o índice, de qué bolsa, de qué fuente).
  Condiciones:
  1. operan rutas polares, con una fuente que lo documente;
  2. hay precios diarios en las fechas de los eventos;
  3. se pueden descargar con un script.
- **D2. Resuelto el 13 dic:** se usa la serie continua de Dst (1998-01-01 a 2026-08-01).
- **Requisito que esto impone a D1 y D3:** el primer evento es el 4 de mayo de 1998.
  Para que tenga su ventana de estimación de 250 días hábiles, las series de aerolíneas y
  de mercado deben empezar **antes de mayo de 1997**. Si no, ese evento usa una ventana
  más corta, y se reporta.
- **D3.** Mercado de referencia: factor de mercado de Kenneth French (recomendado) contra
  el Nasdaq de FRED.
