# Ficha de especificación

Proyecto final de Econometría I (Facultad de Ciencias, UNAM, 2027-I). Sigue el formato de
`Clase_15_CodigoAsistidoPorIA/01_Escribir_con_especificacion/ficha_especificacion.md`.

> **Estado al 20 dic 2026.** Las decisiones tomadas por el equipo el 18 de diciembre se
> marcan **[decidido]**. Lo que sigue en discusión se marca **[por confirmar]**, con la
> propuesta actual. La ficha se fija **antes** de calcular rendimientos anormales: ninguna
> de sus decisiones se elige mirando resultados.

---

## 1. Pregunta empírica

¿Tienen las acciones de empresas expuestas al clima espacial **rendimientos anormales** en
los días de bolsa alrededor de los episodios con afectación tecnológica documentada
(1998–2026), y cambia esa respuesta con la intensidad física del episodio, medida con los
índices Dst y AE?

## 2. Datos

### 2.1 Físicos [decidido: Dst y AE]

| | |
|---|---|
| Fuente | NASA/GSFC SPDF, OMNIWeb, OMNI 2 horario (King y Papitashvili, 2005) |
| Archivos | `datos/omni_tormentas_continuo/` (serie continua) y `datos/omni_eventos/` (28 ventanas) |
| Unidad | Hora UT |
| N | 250 560 horas (1998-01-01 00 UT a 2026-08-01 23 UT); 5 928 horas en las ventanas |
| Faltantes | 0 horas faltantes y 0 códigos de faltante en Dst y AE (cuaderno 03, secciones 3 y 13) |
| Versiones | Dst final hasta 2020 y provisional desde 2021; AE provisional de 1990 a 2020 y *quick look* desde 2021 (`ow_data.html`) |

| Variable | Significado | Unidades |
|---|---|---|
| `Dst` | Intensidad global de la tormenta (corriente de anillo); más negativo = más intensa | nT |
| `AE` | Intensidad de los electrochorros aurorales (latitudes altas); siempre ≥ 0 | nT |

### 2.2 Episodios [decidido: los 25 de las listas de Luis]

| | |
|---|---|
| Archivo | `resultados/tabla_18_catalogo_episodios.csv` (lo genera `codigo/construir_catalogo.py`) |
| Unidad | Episodio físico (una tormenta o perturbación con su ventana de datos) |
| N | 25 episodios de las listas de Luis (E01–E15 y 10 ventanas EV); **23 con precios**, porque EV-1989-03 y EV-1994-01 son anteriores al 1997-01-02 |
| Fuera de la muestra | EV-2001-11-06 y las tormentas de control CTRL-2001-11-24 y CTRL-2025-01-01: solo contraste físico |

### 2.3 Financieros [por confirmar: empresas e índice de referencia]

| | |
|---|---|
| Fuente | Yahoo Finance mediante `codigo/financiero/descargar_datos.py` (rama `feat/add_financial_data`, PR #1) |
| Periodo | 1997-01-01 a 2026-08-01, diario |
| Unidad | Empresa × sesión de bolsa |
| N | 20 empresas y 8 referencias de mercado adquiridas; **muestra final por confirmar** |
| Nota | Los precios no se versionan (licencia del proveedor); el README explica cómo descargarlos |

## 3. Modelo

**Estudio de eventos con el modelo de mercado** (MacKinlay, 1997; Brown y Warner, 1985).
Para la empresa *i* y la sesión *t*:

```
R_it = α_i + β_i · R_mt + ε_it        (ventana de estimación)
AR_it = R_it − (α̂_i + β̂_i · R_mt)     (ventana del evento)
CAR_i(τ1, τ2) = Σ_{t=τ1..τ2} AR_it
```

- **Rendimientos:** logarítmicos, con el precio de cierre ajustado: `R_it = ln(P_it / P_i,t−1)`.
  Los precios deben ser positivos. [por confirmar con los criterios de Luis]
- **Índice de mercado `R_mt`:** el de la bolsa donde cotiza cada empresa, tomado de las 8
  referencias adquiridas. [por confirmar]
- **Estimador:** MCO por empresa y episodio. El modelo es lineal en los parámetros.
- **Día 0:** primera sesión de bolsa cuyo cierre ocurre **después** del mínimo de Dst del
  episodio (`dst_min_ut` de la tabla 18), convirtiendo la hora UT al horario de cada bolsa.
  En los episodios que no son tormentas magnéticas (EV-2005-01, EV-2012-01, EV-2012-03 por
  radiación; EV-1994-01 por electrones), el día 0 es la fecha documentada (`fecha_documentada`).
  [por confirmar: alternativa física de Luis «inicio» o «alerta»]
- **Ventana de estimación:** sesiones −250 a −11 respecto del día 0. [por confirmar]
- **Ventana del evento:** sesiones −3 a +3. Medida principal: **CAR(0, +3)**; complementaria:
  CAR(−3, −1), para detectar anticipación por alertas. [por confirmar]
- **Unidad de inferencia: el episodio, no la empresa.** Varias empresas de una misma
  tormenta comparten la fecha y no son choques independientes. En cada episodio se
  promedian los AR de sus empresas en un solo CAR del episodio, y la inferencia se hace
  entre episodios.
- **Errores estándar e inferencia** [por confirmar]:
  - prueba t del CAR promedio entre episodios, con la desviación estándar entre episodios;
  - **prueba de signo** (proporción de episodios con CAR < 0), robusta con pocos episodios;
  - **placebo**: el mismo cálculo en 1000 fechas sin tormenta (Dst > −50 nT en ±10 días),
    con `np.random.default_rng(2026)`. El valor p es la proporción de placebos con un
    CAR tan negativo como el observado o más.
- **Heterogeneidad (descriptiva):** correlación de Spearman entre el CAR de cada episodio
  y su Dst mínimo y AE máximo. No se usa para definir la muestra.

## 4. Qué se debe reportar

1. Tabla por episodio: fecha del evento, día 0 de cada bolsa, empresas, CAR(0, +3) y
   CAR(−3, −1).
2. CAR promedio entre episodios, con su error estándar, estadístico t, valor p e
   intervalo de confianza al 95 %, en puntos porcentuales.
3. Prueba de signo y valor p del placebo.
4. `N` de episodios y de empresas-episodio que realmente entraron, y cuáles se
   excluyeron y por qué (precios faltantes, ventana de estimación incompleta).
5. Relación descriptiva del CAR con Dst y AE.
6. **Verificación** (al menos una, documentada):
   - **Física, ya hecha:** Dst de OMNI contra la cifra publicada de Kioto (cuaderno 01,
     tabla 2; cuaderno 03, tabla 13: 0 nT de diferencia con el Dst final).
   - **Financiera, por hacer:** AR calculados por dos vías (`statsmodels` y
     `numpy.linalg.lstsq`), que deben coincidir; e identidad de MCO: los residuales de
     la ventana de estimación suman cero y son ortogonales a `R_mt`.

## 5. Qué NO hay que hacer

- No elegir empresas, episodios ni ventanas **después** de ver los rendimientos.
- No contar cada empresa de una tormenta como un evento independiente.
- No usar EV-1989-03 ni EV-1994-01 en la estimación: no hay precios.
- No usar lenguaje causal más allá de lo que permite el diseño (sección 7).
- No eliminar observaciones sin reportarlo: contar faltantes y exclusiones.
- No interpretar como pérdida de una empresa el CAR de un **comparable**; la relación de
  cada empresa con el episodio viene de `empresas_candidatas.csv` y puede ser directa,
  de matriz histórica o de comparable.

## 6. Signos esperados (antes de estimar) [por confirmar]

| Objeto | Signo esperado | Por qué |
|---|---|---|
| CAR(0, +3) de empresas con afectación **directa** | Negativo | Costos de reparación, interrupción del servicio o expectativa de riesgo |
| CAR(0, +3) de **comparables** | Cerca de cero | No sufrieron la afectación; a lo más, ajuste de riesgo sectorial |
| CAR(−3, −1) | Cerca de cero | Solo sería negativo si el mercado reaccionó a alertas previas |
| ρ(CAR, Dst mínimo) | Positivo | Un Dst más negativo (tormenta más intensa) acompañaría a un CAR más negativo |

## 7. Identificación

- **Supuesto:** el **momento** de una tormenta lo determina el viento solar, que no
  depende del mercado. Con el modelo de mercado se quitan los movimientos comunes, así que
  el AR en la ventana del evento se atribuye al episodio.
- **Qué lo pondría en duda:**
  - **Selección por resultado:** la muestra se armó con episodios que **sí** tuvieron
    afectación documentada. El contraste físico son las tormentas de control: la del
    24-11-2001 tiene un AE máximo de 2 006 nT, mayor que el de 21 de los 26 episodios con
    afectación (tabla 18), y no se documentó ningún daño.
  - **Otras noticias** de la empresa dentro de la ventana del evento.
  - **Divulgación tardía:** en varios episodios la afectación se publicó mucho después
    (columna `divulgacion` de la tabla 18): por ejemplo, 44 días en E11, 71 en E08, 100 en
    E15, 141 en E12, y años en E01–E07. En esos casos, el mercado de esa semana no conocía
    la afectación.
  - **Pocos episodios** y empresas que se repiten, así que la potencia estadística es baja.
- **Alcance de la afirmación:** si no se rechaza CAR = 0, se reporta como «no se detecta»,
  no como «no hay efecto». Si la estimación no llega a hacerse, el trabajo se entrega
  como **descriptivo** y se declara así en el README.

## Referencias

- Brown, S. J., & Warner, J. B. (1985). Using daily stock returns: The case of event
  studies. *Journal of Financial Economics, 14*(1), 3–31.
  https://doi.org/10.1016/0304-405X(85)90042-X
- King, J. H., & Papitashvili, N. E. (2005). Solar wind spatial scales in and comparisons
  of hourly Wind and ACE plasma and magnetic field data. *Journal of Geophysical Research,
  110*, A02104. https://doi.org/10.1029/2004JA010649
- MacKinlay, A. C. (1997). Event studies in economics and finance. *Journal of Economic
  Literature, 35*(1), 13–39.
