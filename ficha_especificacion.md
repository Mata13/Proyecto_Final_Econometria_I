# Ficha de especificación

> **Estado documental, 22 de diciembre de 2026:** [reporte](docs/reporte_final.md) y README integrados para revisión estudiantil. La especificación y sus decisiones previas se conservan; [cierre y comprobaciones vigentes](docs/cierre_entrega_estudiantes.md). No se reestima B3.

Proyecto final de Econometría I (Facultad de Ciencias, UNAM, 2027-I). Conserva los siete apartados del formato de `Clase_15_CodigoAsistidoPorIA/01_Escribir_con_especificacion/ficha_especificacion.md`.

**Actualización: 21 de diciembre de 2026 (UTC−6).** Síntesis formal del [HTML vigente](docs/especificacion_metodologica_final.html), que conserva la especificación extensa y el registro de decisiones. Sustituye la ficha anterior de eventos. **Cierre previo a estimar:** D100/A1000, HAC5 y dos familias Holm; [procedimiento](docs/estimacion_b3.md). B3 reutiliza la base y diagnósticos auditados; resultados financieros exclusivamente locales.

## 1. Pregunta empírica

¿Existe una asociación entre la intensidad de la actividad geomagnética y los rendimientos bursátiles de empresas potencialmente expuestas, una vez considerado el comportamiento general del mercado, durante condiciones en las que resulta plausible una transmisión económica?

Se estudia la media condicional del rendimiento por empresa a lo largo de toda su serie continua elegible, incluidas sesiones fuera del catálogo. No se requiere afectación propia documentada para cada episodio ni un panel balanceado.

## 2. Datos

### 2.1 Físicos — acordado: Dst y AE exclusivamente

| Aspecto | Fuente, evidencia o restricción |
|---|---|
| Fuente | NASA/GSFC SPDF, OMNI 2 horario; originales en `datos/omni_tormentas_continuo/`. |
| Cobertura comprobada | [Tabla 16](resultados/tabla_16_serie_continua_dst_ae.csv): 1998-01-01 00 UTC–2026-08-01 23 UTC; **250,560 observaciones horarias por índice**, sin horas faltantes, duplicados ni códigos de faltante. |
| Calidad temporal | Dst final hasta 2020 y provisional desde 2021; AE provisional hasta 2020 y *quick look* desde 2021, según la documentación física. Completitud no implica homogeneidad de calidad. |
| Dst | Intensidad global de la perturbación magnética, en nT; más negativo representa mayor intensidad. No mide GIC ni dosis local. |
| AE | Actividad de electrochorros aurorales, en nT; no mide directamente perturbación GNSS, arrastre ni daño empresarial. |
| Agregación acordada | Mínimo de Dst y máximo de AE por intervalo efectivo cierre a cierre en UTC; pueden ocurrir en horas distintas. |

### 2.2 Episodios — evidencia documental, sin delimitar la muestra B3

El [catálogo, tabla 18](resultados/tabla_18_catalogo_episodios.csv) contiene 28 episodios/ventanas. El [cruce, tabla 19](resultados/tabla_19_empresa_episodio_b3.csv) identifica 82 vínculos cubiertos de las seleccionadas, correspondientes a **19 episodios únicos**. La revisión previa de 23 episodios se conserva como antecedente en el HTML. Sus extremos y conteos son de ventanas documentales y fechas civiles; no describen aún intensidades por intervalos bursátiles sincronizados, capacidad predictiva ni umbrales validados.

### 2.3 Financieros — selección cerrada, sincronización validada

Precios diarios locales de Yahoo Finance adquiridos mediante yfinance; originales excluidos de Git. Se conservan 20 empresas y ocho referencias adquiridas como insumos históricos; B3 usa **nueve empresas y SPY ajustado como único benchmark**, proxy del S&P 500. Véanse [selección y restricciones](docs/seleccion_universo_b3.md), [tabla central](docs/investigacion_empresas_candidatas/empresas_candidatas.csv) y [auditoría financiera](datos/bursatiles/auditoria_calidad.md).

| Empresas | Primer cierre elegible | Primer par potencial termina | Último cierre |
|---|---|---|---|
| PEG, DE, HAL, SLB, TRMB | 1998-01-02 | 1998-01-05 | 2026-07-31 |
| IRDM | 2009-09-29 | 2009-09-30 | 2026-07-31 |
| GSAT | 2006-11-02 | 2006-11-03 | 2026-07-31 |
| EXC | 2022-02-03 | 2022-02-04 | 2026-07-31 |
| RTX | 2022-09-14 | 2022-09-15 | 2026-07-31 |

IRDM excluye GHL; GSAT conserva el ajuste del proveedor sin duplicar su split; EXC no cruza la distribución CEG pendiente de certificación; RTX comienza en el respaldo contractual WAAS y excluye UTX/RTN y el tramo anterior. Los **47,230 pares potenciales empresa–sesión** históricos se reducen a **47,220 sincronizados** (7,185 intervalos únicos) por diez exclusiones financieras de junio de 2005. No son exposiciones estadísticamente independientes. Los tramos cortos de RTX y EXC pueden limitar soporte de regímenes y precisión.

La muestra validada exige ambos precios de empresa y SPY finitos y positivos, sesiones previstas consecutivas, identidad/recortes válidos y cobertura física del intervalo. Se conservaron sin rellenos ni puentes los cierres UTC del contrato financiero auditado, horario de verano y abreviadas. OMNI etiqueta el inicio de cada hora: sólo entra si empieza como mínimo en el cierre anterior y termina como máximo en el actual. No hubo horas parciales, ausentes ni faltantes Dst/AE. Se conservaron duración, horas, calidad, exclusiones y trazabilidad. El [reporte físico definitivo](docs/reporte_fisico_b3_definitivo.md) y el reporte conjunto local aportan soporte de las nueve configuraciones; el cierre previo de umbrales e inferencia está documentado en el procedimiento de estimación.

## 3. Modelo

**B3: regresión global continua por regímenes de activación física con funciones bisagra aditivas. Una ecuación MCO por empresa**, con parámetros constantes durante su tramo elegible:

```text
r_i,t = α_i + β_i r_SPY,t + γ_D,i Z_D,i,t + γ_A,i Z_A,i,t + ε_i,t
r_i,t = 100 ln(P_adj,i,t / P_adj,i,t−1)       (misma convención para SPY)
X_D,i,t = −min_{h ∈ W_i,t} Dst_h
X_A,i,t =  max_{h ∈ W_i,t} AE_h
Z_D,i,t = max(0, X_D,i,t − c_D) / 100
Z_A,i,t = max(0, X_A,i,t − c_A) / 100
```

`W_i,t` es el intervalo efectivo cierre a cierre UTC; `h` son sus horas completas elegibles. `X_D`, `X_A`, `c_D` y `c_A` se expresan en nT; los umbrales `c` son positivos en la escala de intensidad. Los rendimientos son **logarítmicos porcentuales** y los regresores físicos se escalan por **100 nT de exceso**.

| Parámetro | Interpretación, manteniendo los demás regresores constantes |
|---|---|
| α_i | Intercepto en puntos porcentuales de log-rendimiento con SPY en cero y ambos regresores físicos nulos; no es la media incondicional. |
| β_i | Cambio en puntos porcentuales de log-rendimiento de la empresa por un punto porcentual adicional de log-rendimiento SPY. |
| γ_D,i | Cambio en puntos porcentuales de log-rendimiento por 100 nT adicionales de intensidad Dst **por encima de su umbral**. |
| γ_A,i | Cambio en puntos porcentuales de log-rendimiento por 100 nT adicionales de AE **por encima de su umbral**. |

La activación de cada índice es independiente: ambos inactivos, sólo Dst, sólo AE o ambos activos. La contribución física de cada bisagra es cero hasta su umbral y continua al cruzarlo. No se incluyen interacción Dst–AE, rezagos, términos de agravamiento/recuperación ni controles macroeconómicos adicionales. La beta y las sensibilidades no cambian por episodio o régimen. No se estima un parámetro por tormenta.

**Umbrales definitivos congelados antes de estimar:** `c_D=100`, `c_A=1000`, positivos en nT. Sensibilidades MDA: D50/A1000, D200/A1000, D100/A500 y D100/A1500, misma muestra. Igualdad exacta es inactividad. El cierre conserva la propuesta por plausibilidad documental, activaciones/bloques, variación separable y multicolinealidad auditadas; los umbrales altos reducen soporte y concentran excesos. No se elige por signo, significancia o ajuste.

**Comparaciones previstas en el HTML:** M0 (SPY), MD (SPY + Z_D), MA (SPY + Z_A) y MDA/B3 (SPY + Z_D + Z_A), con constante y la misma muestra elegible por empresa. MD/MA diagnostican contribución marginal y colinealidad; MDA es principal.

**Inferencia predefinida:** MCO con HAC Newey–West Bartlett, cinco sesiones previstas y corrección `n/(n-p)`. Pesos `1-l/(L+1)` por distancia real en posiciones originales, sin comprimir huecos ni imputar. Sensibilidades HAC10/20 y HC1. Contrastes bilaterales z e IC marginales 95%; Wald conjunto con referencia chi²(2), todos asintóticos. Holm familiar 5% sobre los 18 contrastes físicos MDA principal; nueve Wald conjuntos en familia secundaria separada. Los IC no son simultáneos. MD, MA y sensibilidades son complementarios. HAC no resuelve endogeneidad, omisiones, cambios estructurales, covarianza transversal de todos los estimadores ni escasez de episodios independientes.

## 4. Qué se debe reportar

1. Por empresa: tramo y muestra realmente usada, sesiones e intervalos excluidos con motivos, cobertura horaria, duración, estados de calidad física y reglas de ajuste financiero.
2. Soporte por índice y cuatro cuadrantes, distribución de excesos, número/separación de bloques activos; distinguir sesiones, vínculos documentales y perturbaciones independientes.
3. α, β, γ_D y γ_A, SE, IC marginales 95%, valores p originales y ajustados; configuración predefinida. Productos y reporte en `datos/bursatiles/procesados_locales/estimacion_b3/`, excluidos de Git.
4. Contrastes bilaterales individuales y Wald conjunto con covarianza robusta: `H0,D: γ_D,i=0`, `H0,A: γ_A,i=0`, `H0,DA: γ_D,i=γ_A,i=0`.
5. Diagnóstico de rango, correlaciones, VIF y condición numérica; variación de excesos residual a los otros regresores; residuos/ACF y heterocedasticidad; estabilidad, leverage y concentración en extremos. Subperiodos o retirar episodios completos son diagnósticos de viabilidad, no requisitos nuevos universales.
6. Principal y cuatro sensibilidades previstas, sobre la misma muestra por firma, sin seleccionar por significancia; limitaciones de precisión y soporte.
7. Verificación independiente: MCO QR frente a SVD y statsmodels, ortogonalidad/suma de residuos; HAC contiguo frente a statsmodels, casos sintéticos con huecos por kernel denso/suma doble independientes; simetría/PSD dentro de tolerancia sin reparar matrices. Se conservan los contrastes físicos históricos.

## 5. Qué NO hay que hacer

- Elegir empresas, recortes, umbrales o exclusiones por rendimientos, signos o valores p.
- Restringir la estimación a las ventanas del catálogo ni exigir un panel balanceado.
- Aplicar AR/CAR, día 0, ventanas de estimación/evento, benchmarks por mercado o placebos del diseño anterior como requisitos de B3.
- Contar empresas expuestas a una misma tormenta como réplicas independientes o atribuir daños ajenos a un comparable.
- Confundir completitud física con calidad uniforme, pares potenciales con muestra sincronizada o extremos documentales con exposiciones bursátiles.
- Modificar originales ni hacer correcciones, imputaciones o descartes silenciosos. Las alternativas futuras del HTML no amplían por sí solas el alcance actual.

## 6. Signos esperados e interpretación

No se impone signo negativo a γ_D ni γ_A: costos, expectativas, adaptación y oportunidades de mitigación pueden generar asociaciones distintas. Las hipótesis son bilaterales. Por ejemplo, `γ_D=−0.20` supondría −0.20 puntos porcentuales de log-rendimiento esperado por 100 nT adicionales de exceso, manteniendo AE y SPY constantes; es hipotético. La contribución física puede acumularse si persiste la actividad; el precio no tiene que regresar a su nivel previo.

Se interpreta una asociación condicionada a SPY. No corresponde aplicar automáticamente `exp(b)−1` a estas pendientes: la dependiente ya es el log-rendimiento porcentual. No distinguir un coeficiente de cero significa evidencia insuficiente para esta relación, no ausencia de efecto o equivalencia económica; se requieren precisión y márgenes adecuados para afirmar esto último.

## 7. Identificación y limitaciones

Identificar pendientes separables requiere rango y variación suficiente de los regresores, en particular en activaciones separadas. La constancia de α, β y γ durante cada tramo es un supuesto, no un resultado de auditoría ni prueba de tecnología uniforme. Una proyección global puede describir asociaciones promedio aunque no represente establemente el mecanismo.

La actividad física no responde a decisiones bursátiles, pero ello no demuestra `E[ε | regresores]=0` ni identifica causalidad. SPY controla parte del comportamiento común, no necesariamente todos los factores sistemáticos, sectoriales o macroeconómicos; además puede absorber parte de una respuesta geomagnética común al mercado. Quedan noticias empresariales, cambios de negocio y otros shocks. No se atribuye causalmente el residuo al fenómeno físico.

Dst/AE son proxies agregadas: no observan dosis local, todos los eslabones tecnológicos ni daño. Los extremos pierden duración y secuencia; fines de semana y otros intervalos largos tienen más oportunidades de contener picos. La calidad provisional/*quick look*, el sesgo de disponibilidad/supervivencia y la selección documental hacia tormentas severas restringen alcance y potencia. RTX y EXC tienen sólo 35 activaciones Dst en 26 bloques y ocho Dst aisladas; AE 99/114 activaciones. Tres bloques concentran ~72% de Z_D² y ~53%/~50% de Z_A². Su leverage previo máximo ronda 0.39 y toda su física es reciente/provisional/quick look. Esto restringe soporte independiente y precisión. Las exclusiones individuales de los tres bloques dominantes por bisagra, preseleccionados por Z², son sólo diagnósticos; no sustituyen la muestra principal.

El [registro de decisiones del HTML](docs/especificacion_metodologica_final.html#decisiones) conserva, para las simplificaciones, decisión, motivación, supuesto, alcance, alternativa y su valor/costo. Paneles, factores sectoriales, índices locales, dinámica, datos intradía o diseños causales son extensiones de investigación, no requisitos de la implementación presente. La estimación describe asociaciones condicionales; no identifica causalidad.

## Referencias y trazabilidad

- [HTML metodológico](docs/especificacion_metodologica_final.html): ecuación, unidades, hipótesis, diagnóstico y alternativas vigentes.
- [Selección B3](docs/seleccion_universo_b3.md), [criterios financieros](docs/criterios_tratamiento_datos_financieros.md), [itinerario](docs/itinerario.md) y [lista de verificación](lista_de_verificacion.md): evidencia especializada, secuencia y estados.
- King, J. H., & Papitashvili, N. E. (2005). Solar wind spatial scales in and comparisons of hourly Wind and ACE plasma and magnetic field data. *Journal of Geophysical Research, 110*, A02104. https://doi.org/10.1029/2004JA010649
- Brown y Warner (1985) y MacKinlay (1997) se conservan en el [marco conceptual](docs/marco_conceptual.md#11-referencias) como referencias del diseño histórico de eventos; no fundamentan una especificación AR/CAR vigente.
