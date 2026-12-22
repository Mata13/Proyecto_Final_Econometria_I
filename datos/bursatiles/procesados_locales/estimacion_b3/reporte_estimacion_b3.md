# Estimación B3 · reporte consolidado local

21 de diciembre de 2026 (UTC−6). Base existente: 47,220 filas, nueve empresas,
7,185 intervalos únicos, muestra no balanceada. SPY ajustado único, rendimientos
logarítmicos porcentuales. Sin nuevas descargas ni reconstrucción de insumos.
Configuración congelada antes de estimar en cierre_previo.json y en el
procedimiento versionable docs/estimacion_b3.md; bloques elegidos sólo por Z².

## Resultado principal

MDA D100/A1000, MCO y HAC Bartlett L=5, corrección n/(n-p), distancias reales
de sesiones. Gamma en puntos porcentuales por 100 nT adicionales de exceso.
Son asociaciones condicionadas a SPY y a la otra bisagra. Los IC son marginales
95%, no intervalos simultáneos ajustados por Holm. Referencias asintóticas,
sin t/F ni normalidad exactas en muestras finitas.

| id_candidato | parametro | estimacion | error_estandar | ic95_inferior_marginal | ic95_superior_marginal | p_original | p_holm |
|---|---|---|---|---|---|---|---|
| DE | gamma_D | 0.24945 | 0.14023 | -0.025393 | 0.5243 | 0.075259 | 1 |
| DE | gamma_A | -0.016955 | 0.019859 | -0.055878 | 0.021968 | 0.39324 | 1 |
| EXC | gamma_D | 0.5202 | 0.17727 | 0.17277 | 0.86764 | 0.00334 | 0.06012 |
| EXC | gamma_A | -0.042035 | 0.037252 | -0.11505 | 0.030977 | 0.25915 | 1 |
| GSAT | gamma_D | -0.63233 | 0.74847 | -2.0993 | 0.83464 | 0.3982 | 1 |
| GSAT | gamma_A | 0.11117 | 0.1145 | -0.11325 | 0.33559 | 0.33161 | 1 |
| HAL | gamma_D | -0.2579 | 0.21862 | -0.68639 | 0.17058 | 0.23812 | 1 |
| HAL | gamma_A | 0.013235 | 0.035549 | -0.05644 | 0.08291 | 0.70967 | 1 |
| IRDM | gamma_D | 0.21392 | 0.41354 | -0.59661 | 1.0245 | 0.60496 | 1 |
| IRDM | gamma_A | -0.046857 | 0.063438 | -0.17119 | 0.07748 | 0.46014 | 1 |
| PEG | gamma_D | -0.10676 | 0.13755 | -0.37636 | 0.16284 | 0.43766 | 1 |
| PEG | gamma_A | -0.0022667 | 0.017536 | -0.036638 | 0.032104 | 0.89716 | 1 |
| RTX | gamma_D | -0.30759 | 0.19115 | -0.68223 | 0.067058 | 0.10758 | 1 |
| RTX | gamma_A | 0.019783 | 0.040335 | -0.059272 | 0.098838 | 0.6238 | 1 |
| SLB | gamma_D | -0.27902 | 0.1556 | -0.58399 | 0.025946 | 0.072939 | 1 |
| SLB | gamma_A | 0.0086345 | 0.027222 | -0.044721 | 0.06199 | 0.7511 | 1 |
| TRMB | gamma_D | 0.0085309 | 0.31845 | -0.61562 | 0.63269 | 0.97863 | 1 |
| TRMB | gamma_A | 0.089682 | 0.06656 | -0.040774 | 0.22014 | 0.17786 | 1 |

De los 18 contrastes físicos, 1 tienen p original <0.05
y 0 rechazan tras Holm familiar 5%.

| id_candidato | wald | gl | p_original | p_holm |
|---|---|---|---|---|
| DE | 3.1689 | 2 | 0.20507 | 1 |
| EXC | 12.943 | 2 | 0.001547 | 0.013923 |
| GSAT | 1.0425 | 2 | 0.59377 | 1 |
| HAL | 1.4224 | 2 | 0.49106 | 1 |
| IRDM | 0.55122 | 2 | 0.75911 | 1 |
| PEG | 0.8457 | 2 | 0.65518 | 1 |
| RTX | 3.42 | 2 | 0.18086 | 1 |
| SLB | 3.5268 | 2 | 0.17146 | 1 |
| TRMB | 1.8171 | 2 | 0.40311 | 1 |

La familia secundaria contiene nueve Wald conjuntos; 1
rechazan tras su ajuste Holm separado. No se cuentan empresas como tormentas
independientes. Holm permite dependencia entre pruebas bajo validez de cada p;
la aproximación HAC sigue dependiendo del soporte temporal efectivo.

La señal secundaria corresponde a EXC. EXC/gamma_D estima
0.5202 pp por 100 nT, SE 0.1773, IC marginal
[0.1728, 0.8676], p original
0.00334 y p Holm individual 0.06012. Un rechazo conjunto con
dos parámetros puede coexistir con la ausencia de rechazos individuales bajo
una corrección de 18 pruebas: son hipótesis y familias diferentes. No permite
declarar retrospectivamente una de las pendientes como hallazgo confirmatorio.

Los coeficientes alpha/beta y físicos completos están en coeficientes_principales.csv.
Para una intensidad de 100 nT adicionales por encima del umbral, la diferencia
condicional estimada en pp es exactamente gamma (no exp(gamma)-1). Los valores,
su incertidumbre y la escala de residuos se presentan separadamente; no se fija
retrospectivamente un margen de equivalencia o relevancia económica.

## Muestra y ajuste descriptivo

| id_candidato | modelo | n | p | r2 | r2_ajustado | rmse_descriptivo |
|---|---|---|---|---|---|---|
| DE | M0 | 7185 | 2 | 0.33503 | 0.33494 | 1.7069 |
| DE | MD | 7185 | 3 | 0.33518 | 0.33499 | 1.7068 |
| DE | MA | 7185 | 3 | 0.33503 | 0.33485 | 1.7069 |
| DE | MDA | 7185 | 4 | 0.33522 | 0.33494 | 1.7067 |
| EXC | M0 | 1125 | 2 | 0.05342 | 0.052577 | 1.3034 |
| EXC | MD | 1125 | 3 | 0.054871 | 0.053186 | 1.3024 |
| EXC | MA | 1125 | 3 | 0.053431 | 0.051744 | 1.3033 |
| EXC | MDA | 1125 | 4 | 0.055523 | 0.052995 | 1.3019 |
| GSAT | M0 | 4964 | 2 | 0.076483 | 0.076297 | 5.5875 |
| GSAT | MD | 4964 | 3 | 0.076487 | 0.076115 | 5.5875 |
| GSAT | MA | 4964 | 3 | 0.076561 | 0.076189 | 5.5872 |
| GSAT | MDA | 4964 | 4 | 0.076616 | 0.076058 | 5.5871 |
| HAL | M0 | 7185 | 2 | 0.25654 | 0.25644 | 2.5366 |
| HAL | MD | 7185 | 3 | 0.25664 | 0.25643 | 2.5364 |
| HAL | MA | 7185 | 3 | 0.25655 | 0.25634 | 2.5366 |
| HAL | MDA | 7185 | 4 | 0.25665 | 0.25634 | 2.5364 |
| IRDM | M0 | 4234 | 2 | 0.1839 | 0.18371 | 2.5206 |
| IRDM | MD | 4234 | 3 | 0.1839 | 0.18351 | 2.5206 |
| IRDM | MA | 4234 | 3 | 0.18398 | 0.18359 | 2.5204 |
| IRDM | MDA | 4234 | 4 | 0.18401 | 0.18343 | 2.5204 |
| PEG | M0 | 7185 | 2 | 0.23961 | 0.2395 | 1.3204 |
| PEG | MD | 7185 | 3 | 0.23971 | 0.23949 | 1.3203 |
| PEG | MA | 7185 | 3 | 0.23964 | 0.23943 | 1.3204 |
| PEG | MDA | 7185 | 4 | 0.23971 | 0.23939 | 1.3203 |
| RTX | M0 | 972 | 2 | 0.10252 | 0.1016 | 1.4373 |
| RTX | MD | 972 | 3 | 0.10308 | 0.10123 | 1.4369 |
| RTX | MA | 972 | 3 | 0.10256 | 0.10071 | 1.4373 |
| RTX | MDA | 972 | 4 | 0.1032 | 0.10042 | 1.4368 |
| SLB | M0 | 7185 | 2 | 0.29169 | 0.29159 | 2.065 |
| SLB | MD | 7185 | 3 | 0.29187 | 0.29167 | 2.0647 |
| SLB | MA | 7185 | 3 | 0.29171 | 0.29151 | 2.065 |
| SLB | MDA | 7185 | 4 | 0.29187 | 0.29158 | 2.0647 |
| TRMB | M0 | 7185 | 2 | 0.24878 | 0.24867 | 2.5077 |
| TRMB | MD | 7185 | 3 | 0.24897 | 0.24876 | 2.5074 |
| TRMB | MA | 7185 | 3 | 0.24951 | 0.2493 | 2.5065 |
| TRMB | MDA | 7185 | 4 | 0.24951 | 0.2492 | 2.5065 |

Cada modelo y sensibilidad conserva las mismas claves por empresa; muestra_modelos.csv
guarda N, fechas y huella de claves. R², RMSE y criterios gaussianos AIC/BIC son
descriptivos: su pseudoverosimilitud no modela la dependencia/heterocedasticidad.
No se selecciona un modelo por estos indicadores. MD/MA son complementarios.

## Estabilidad preespecificada

| id_candidato | parametro | estimacion_principal | umbral_min | umbral_max | cambios_signo_umbral | se_hac5 | razon_se_hac10 | razon_se_hac20 | razon_se_hc1 |
|---|---|---|---|---|---|---|---|---|---|
| DE | gamma_D | 0.24945 | 0.18945 | 0.24594 | 0 | 0.14023 | 1.0021 | 0.9805 | 0.98663 |
| DE | gamma_A | -0.016955 | -0.024159 | -0.00052659 | 0 | 0.019859 | 0.99994 | 1.0092 | 1.0897 |
| EXC | gamma_D | 0.5202 | 0.056739 | 0.83056 | 0 | 0.17727 | 0.98048 | 0.96387 | 0.98247 |
| EXC | gamma_A | -0.042035 | -0.022396 | -0.0041935 | 0 | 0.037252 | 0.98991 | 0.97716 | 0.96389 |
| GSAT | gamma_D | -0.63233 | -1.8831 | -0.026518 | 0 | 0.74847 | 0.99721 | 0.99185 | 0.99064 |
| GSAT | gamma_A | 0.11117 | -0.013129 | 0.11739 | 1 | 0.1145 | 1.0146 | 1.0358 | 0.98677 |
| HAL | gamma_D | -0.2579 | -0.59203 | -0.18985 | 0 | 0.21862 | 0.99779 | 1.0155 | 1.0665 |
| HAL | gamma_A | 0.013235 | -0.021469 | 0.030136 | 1 | 0.035549 | 0.99819 | 0.9802 | 0.98279 |
| IRDM | gamma_D | 0.21392 | 0.039921 | 0.88347 | 0 | 0.41354 | 1.0005 | 1.0037 | 0.98846 |
| IRDM | gamma_A | -0.046857 | -0.06757 | -0.015964 | 0 | 0.063438 | 0.99298 | 0.99572 | 0.99646 |
| PEG | gamma_D | -0.10676 | -0.14753 | -0.032202 | 0 | 0.13755 | 0.96734 | 0.95925 | 1.0361 |
| PEG | gamma_A | -0.0022667 | -0.066011 | 0.0055731 | 1 | 0.017536 | 0.99124 | 1.0067 | 1.0388 |
| RTX | gamma_D | -0.30759 | -0.37612 | -0.050752 | 0 | 0.19115 | 0.9457 | 0.90288 | 1.0424 |
| RTX | gamma_A | 0.019783 | -0.10254 | 0.022301 | 2 | 0.040335 | 0.91911 | 0.84733 | 1.0509 |
| SLB | gamma_D | -0.27902 | -0.39121 | -0.25345 | 0 | 0.1556 | 0.96422 | 0.96448 | 1.0967 |
| SLB | gamma_A | 0.0086345 | -0.0030453 | 0.033686 | 1 | 0.027222 | 0.98406 | 0.96808 | 0.99994 |
| TRMB | gamma_D | 0.0085309 | -0.18585 | 0.32595 | 3 | 0.31845 | 0.9834 | 0.9781 | 1.074 |
| TRMB | gamma_A | 0.089682 | -0.0034177 | 0.43558 | 1 | 0.06656 | 0.97779 | 0.94601 | 1.0291 |

La tabla de umbrales incluye coeficientes, SE, IC y p para los cuatro cambios de
un umbral, HAC5. sensibilidad_inferencia.csv contiene HC1/HAC5/HAC10/HAC20 para
MDA principal. Razones de SE no implican estabilidad sustantiva: deben leerse
junto con cambios de magnitud e intervalos. Todos son complementarios;
no se convierten los mejores resultados en hipótesis confirmatorias.

Cambian de signo frente al principal, en al menos un umbral: GSAT/gamma_A, HAL/gamma_A, PEG/gamma_A, RTX/gamma_A, SLB/gamma_A, TRMB/gamma_D, TRMB/gamma_A.
La magnitud y precisión varían aun donde se conserva el signo.
Las razones SE(HAC10)/SE(HAC5) abarcan
0.919–1.015; HAC20/HAC5,
0.847–1.036; HC1/HAC5,
0.964–1.097. El ancho de banda
cambia SE/IC/p, sin cambiar los coeficientes MCO.

## Residuos e influencia

| id_candidato | n | de_ddof1 | asimetria | exceso_curtosis | q01 | q99 |
|---|---|---|---|---|---|---|
| DE | 7185 | 1.7068 | 0.16809 | 6.8449 | -4.698 | 4.9088 |
| EXC | 1125 | 1.3025 | -0.30454 | 3.0366 | -3.3819 | 3.1772 |
| GSAT | 4964 | 5.5876 | 0.073778 | 26.158 | -14.977 | 16.142 |
| HAL | 7185 | 2.5366 | -1.6576 | 39.711 | -6.6135 | 6.6348 |
| IRDM | 4234 | 2.5207 | -0.094039 | 11.387 | -6.7579 | 6.919 |
| PEG | 7185 | 1.3204 | -0.18743 | 4.9817 | -3.501 | 3.4711 |
| RTX | 972 | 1.4375 | -0.70019 | 12.504 | -3.7544 | 3.7443 |
| SLB | 7185 | 2.0649 | -0.075672 | 5.5529 | -5.6045 | 5.6563 |
| TRMB | 7185 | 2.5066 | 0.37084 | 21.511 | -6.8481 | 8.3296 |

pruebas_residuos.csv informa Jarque–Bera, Koenker–BP, BG5 y ARCH5, con N auxiliar.
Las referencias chi² son aproximaciones diagnósticas con supuestos propios,
no pruebas robustas frente a toda dependencia. BG/ARCH exigen los cinco rezagos
observados. acf_residuos.csv guarda correlaciones de residuos y cuadrados a
distancia real 1–20 y conteos de pares. residuos_anuales.csv y las nueve figuras
presentan evolución/distribución, QQ, volatilidad y leverage-residuos.
residuos_influencia.csv conserva las 47,220 filas, ajustes, Cook, DFFITS y DFBETAS;
top_influencia.csv reúne diez observaciones por firma según Cook.
Los umbrales de influencia son marcas descriptivas con escalas clásicas,
sin justificar descartes. No se cambió ninguna observación principal.

Como señales auxiliares sin corrección múltiple, a 5%: Jarque–Bera marca
9/9 empresas, Koenker–BP
4/9, BG5 4/9 y ARCH5
8/9. Las colas pesadas son generalizadas; el agrupamiento
de volatilidad y la dependencia temporal varían por empresa. Los gráficos anuales
y ACF complementan estas señales, sin convertirlas en hipótesis confirmatorias.

Correlaciones residuales contemporáneas entre empresas: rango
-0.0882–0.7039, con
972–7185 fechas por pareja. La tabla y el mapa usan
fechas comunes por pareja, sin balancear. Esta dependencia limita cualquier
lectura de resultados como réplicas independientes; HAC por ecuación no estima
la covarianza transversal de todos los coeficientes.

Se hicieron 41
exclusiones individuales de bloques previamente seleccionados (54 selecciones,
unificadas cuando ambos índices identifican el mismo intervalo). La muestra
principal permanece completa. exclusiones_bloques.csv conserva coeficientes,
SE, IC, cambios y N; nunca se acumulan exclusiones.

| id_candidato | bloque_diagnostico | parametro | filas_excluidas | estimacion | delta_coef | error_estandar |
|---|---|---|---|---|---|---|
| EXC | 0 | gamma_D | 2 | 0.49956 | -0.020637 | 0.24349 |
| EXC | 0 | gamma_A | 2 | -0.036204 | 0.0058315 | 0.039732 |
| EXC | 1 | gamma_D | 2 | 0.49471 | -0.025494 | 0.2234 |
| EXC | 1 | gamma_A | 2 | -0.031844 | 0.010191 | 0.042507 |
| EXC | 2 | gamma_D | 3 | 0.56797 | 0.047771 | 0.17755 |
| EXC | 2 | gamma_A | 3 | -0.063359 | -0.021324 | 0.038116 |
| EXC | 3 | gamma_D | 2 | 0.55759 | 0.037384 | 0.17763 |
| EXC | 3 | gamma_A | 2 | -0.060838 | -0.018803 | 0.038121 |
| RTX | 0 | gamma_D | 2 | -0.3395 | -0.031917 | 0.28204 |
| RTX | 0 | gamma_A | 2 | 0.017695 | -0.002088 | 0.043067 |
| RTX | 1 | gamma_D | 2 | -0.50681 | -0.19922 | 0.21817 |
| RTX | 1 | gamma_A | 2 | 0.043518 | 0.023735 | 0.046071 |
| RTX | 2 | gamma_D | 3 | -0.32868 | -0.021096 | 0.19408 |
| RTX | 2 | gamma_A | 3 | 0.051311 | 0.031528 | 0.041599 |
| RTX | 3 | gamma_D | 2 | -0.33652 | -0.028935 | 0.19533 |
| RTX | 3 | gamma_A | 2 | 0.053205 | 0.033421 | 0.041904 |

Rangos de coeficientes al excluir un bloque individual:

| id_candidato | parametro | min | max |
|---|---|---|---|
| DE | gamma_A | -0.024594 | -0.018823 |
| DE | gamma_D | 0.21822 | 0.3264 |
| EXC | gamma_A | -0.063359 | -0.031844 |
| EXC | gamma_D | 0.49471 | 0.56797 |
| GSAT | gamma_A | 0.094371 | 0.12079 |
| GSAT | gamma_D | -0.69631 | -0.00071536 |
| HAL | gamma_A | 0.010298 | 0.024255 |
| HAL | gamma_D | -0.33396 | -0.27384 |
| IRDM | gamma_A | -0.065502 | -0.038722 |
| IRDM | gamma_D | -0.025996 | 0.27993 |
| PEG | gamma_A | -0.0062981 | -0.0013839 |
| PEG | gamma_D | -0.14562 | -0.10683 |
| RTX | gamma_A | 0.017695 | 0.053205 |
| RTX | gamma_D | -0.50681 | -0.32868 |
| SLB | gamma_A | 0.003664 | 0.016675 |
| SLB | gamma_D | -0.34749 | -0.28107 |
| TRMB | gamma_A | 0.03967 | 0.10614 |
| TRMB | gamma_D | -0.12814 | 0.037947 |

RTX/EXC: 35 activaciones Dst, 26 bloques y sólo ocho Dst aisladas cada una;
AE 99/114 activaciones. Tres bloques acumulan ~72% de Z_D² y ~53%/~50% de
Z_A²; leverage previo máximo ~0.39. Con D200 sólo seis bloques y A1500 siete.
Todas sus observaciones físicas son recientes/provisionales/quick look. Mucho
rango algebraico y muchas sesiones inactivas no aportan más episodios físicos
independientes. Leer con especial cuidado signos, amplitud de IC y exclusiones.

## Interpretación, simplificaciones y alternativas

Ausencia de significancia no demuestra ausencia de efecto ni equivalencia.
Significancia no prueba causalidad, daño operativo o exogeneidad. HAC no corrige
endogeneidad, variables omitidas, quiebres, dependencia transversal de todos los
estimadores ni escasez de episodios independientes. Los residuos tampoco
validan exogeneidad ni imponen una especificación alternativa.

Se mantiene una proyección global con parámetros constantes por economía de
parámetros; puede ocultar cambios tecnológicos y financieros. SPY controla
parte del mercado y puede absorber respuesta geomagnética común. Dst/AE globales
y sus extremos omiten exposición local, secuencia y dosis; los intervalos largos
ofrecen más oportunidad de picos. Se conservan ajustes del proveedor y reservas
de calidad, recortes y selección documental; no se generaliza a empresas excluidas.
El registro de decisiones del HTML explica motivación, supuesto, alcance y costo
de futuras alternativas: índices locales/exposición, dosis/duración, dinámica,
factores sectoriales, subperiodos o modelos de cambio, sistemas/paneles e
identificación causal. Requerirían nuevos datos, soporte y reglas previas.

## Auditoría y reproducción

verificacion_numerica.csv documenta QR vs SVD, ortogonalidad de residuos,
simetría/PSD de cada covarianza y huellas de muestra. validacion_estandar.json
contrasta statsmodels sobre segmentos contiguos y HC1 sobre las muestras completas.
Las pruebas sintéticas independientes comparan HAC con suma doble de pares
irregulares y verifican que comprimir huecos cambia los pesos/resultados.
manifiesto_estimacion.json registra entorno, Git efectivo, fuentes y productos.
Permanecen íntegros 350 archivos preexistentes
y se contrastan 102 huellas de manifiestos anteriores.
Las 56 huellas de adquisición también son verificadas por las pruebas existentes.
La ejecución/validación final está en validacion_final.json y el notebook local.

Código: codigo/estimacion_b3.py, diagnosticos_estimacion_b3.py,
ejecutar_estimacion_b3.py y validar_estimacion_b3.py; plantilla:
codigo/06_estimacion_b3.ipynb. Véase docs/estimacion_b3.md para fórmulas completas.
El cierre previo y bloques se preservan entre reproducciones. No hay commits ni push.
