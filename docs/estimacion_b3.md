# Estimación e inferencia B3

**Cierre previo a estimar: 21 de diciembre de 2026 (UTC−6), master `dbb1b5f`.**
Esta etapa está autorizada por la solicitud de implementación. Los diagnósticos
anteriores se conservan como antecedentes, con sus estados de decisión históricos.
La ficha y el HTML incorporan este cierre como especificación vigente.

## Configuración congelada

Una ecuación por empresa, parámetros constantes, intercepto y SPY ajustado único.
MDA/B3 principal: `r = alpha + beta*r_SPY + gamma_D*Z_D + gamma_A*Z_A + e`,
con `Z_D=max(0,X_D-100)/100`, `Z_A=max(0,X_A-1000)/100`.
Intensidades y umbrales positivos en nT; igualdad es inactividad. Rendimientos
logarítmicos porcentuales; pendientes físicas en puntos porcentuales por 100 nT
adicionales de exceso. Se preservan las nueve empresas, recortes y 47,220 filas
sin balanceo. M0, MD, MA y MDA usan exactamente las mismas filas por empresa.
Sensibilidades MDA: D50/A1000, D200/A1000, D100/A500 y D100/A1500.
Sin interacción, rezagos en la media, recuperación ni controles adicionales.

D100/A1000 se elige por plausibilidad documental y soporte previamente auditado,
sin consultar estimaciones: representa 18/19 episodios en Dst y 19/19 en AE;
en intervalos únicos tiene 174/558 activaciones, 120/422 bloques contiguos y
44/428 activaciones aisladas. Todas las configuraciones tienen rango completo,
variación física separable y multicolinealidad moderada con SPY (reporte local).
D50 y A500 amplían actividad de menor intensidad; D200 y A1500 pierden soporte
y concentran excesos. Estos motivos respaldan una especificación parsimoniosa,
sin convertir el diagnóstico en garantía de precisión o de exogeneidad.

RTX y EXC comparten sólo 35 intervalos Dst activos en 26 bloques, 27 activaciones
conjuntas y ocho Dst aisladas. AE tiene 99/114 activaciones; los tres bloques
principales concentran aproximadamente 72% de Z_D² y 53%/50% de Z_A².
Su leverage máximo previo ronda 0.39. D200 descansa en seis bloques y A1500 en
siete; toda su física es provisional/quick look. Se mantienen umbrales y muestra,
reconociendo concentración, pocos episodios independientes y calidad reciente.

## Covarianza y contrastes

MCO se resuelve por QR y se contrasta con mínimos cuadrados SVD (SciPy GELSD).
Para posiciones originales enteras `s_i`, diseño fila `x_i`, residuo `e_i` y
`g_i=x_i*e_i`, la implementación usa:

```text
B = (X'X)^(-1)
S_L = sum_i g_i g_i' + sum_{l=1}^L (1-l/(L+1)) *
      sum_{i,j: s_i-s_j=l} (g_i g_j' + g_j g_i')
V_L = n/(n-p) * B S_L B
```

Principal: Bartlett, L=5 sesiones previstas; sensibilidades L=10/20 y HC1
(el término l=0 con la misma corrección). No se comprimen huecos, se imputan
filas ni se utiliza distancia civil. Pares a ambos lados de un hueco pueden
contribuir si su distancia real es <=L, con ese peso. En exclusiones diagnósticas
se preservan también las posiciones originales. Bartlett es un kernel positivo
semidefinido sobre la retícula de sesiones; su restricción a filas observadas
mantiene esa propiedad. Se comprueban simetría y autovalores con tolerancia
`1e-10*max(1,||V||_2)`; no se reparan matrices recortando autovalores.

Errores estándar raíz de la diagonal; z=b/SE, p=2*Phi(-|z|), IC marginal
`b +/- 1.95996398454*SE`. Wald conjunto `b_f' V_f^(-1) b_f`, referencia
asintótica chi-cuadrado(2). No se usan t/F exactas en muestra finita.
Holm al 5% para 18 contrastes físicos MDA principal; familia secundaria separada
de nueve Wald conjuntos. Holm admite dependencia entre pruebas si sus p
marginales son válidos; no subsana una aproximación HAC insuficiente.
Los IC son marginales, sin cobertura simultánea ajustada por Holm.
MD, MA, umbrales y otras covarianzas son complementarios sin selección posterior.

## Diagnóstico preespecificado

Residuos MDA: distribución, QQ, evolución temporal y volatilidad anual; ACF
de residuos y cuadrados a distancias reales 1–20 con conteos de pares.
Jarque–Bera, Koenker–Breusch–Pagan, BG(5) y ARCH(5) son diagnósticos auxiliares
con referencias chi-cuadrado asintóticas y supuestos propios; no acreditan
exogeneidad ni ordenan cambiar la ecuación. BG/ARCH sólo usan filas que tienen
los cinco rezagos observados, sin puentes. Sus valores p no son una nueva
familia confirmatoria ni se interpretan como robustos a toda dependencia.
Correlaciones contemporáneas por pares de empresas sobre fechas comunes y N
por pareja; sin rellenar ni balancear. Leverage, residuos studentizados,
Cook, DFFITS y DFBETAS se informan con umbrales descriptivos clásicos;
sus escalas de varianza homocedástica no constituyen contrastes robustos.

Antes de estimar se seleccionan por empresa los tres bloques de mayor suma Z²
para cada bisagra principal, tolerancia cero, desde el archivo conjunto previo.
Desempates: inicio UTC y número de bloque. Se excluye individualmente cada
bloque único (unión de filas incluidas si coincide entre índices); se vuelve a
estimar MDA con HAC5, conservando distancias y umbrales. Nunca se acumulan
exclusiones ni se modifica la muestra principal. Se guardan selección previa,
coeficientes, cambios e incertidumbre como diagnóstico de influencia.

## Alcance y alternativas

Cada gamma es asociación marginal condicionada a SPY, a la otra bisagra y a
la especificación. Distinguir magnitud económica, precisión y significancia.
No significancia no demuestra ausencia; significancia no demuestra causalidad.
HAC no corrige endogeneidad, omisión, cambios estructurales, la dependencia
transversal de todos los estimadores ni pocos episodios físicos independientes.
SPY puede absorber respuesta común; los extremos pierden dosis/duración y los
tramos largos suponen estabilidad. El registro del HTML conserva motivación,
supuesto, límite y costo de alternativas: exposición local, dosis, dinámica,
factores sectoriales, cambios temporales y sistemas/paneles con identificación
y covarianza apropiadas. Ninguna se incorpora retrospectivamente.

## Productos y reproducción

Productos exclusivamente locales en
`datos/bursatiles/procesados_locales/estimacion_b3/`: cierre JSON, selección de
bloques, tablas, covarianzas, residuos/influencia, figuras, reporte, cuaderno
ejecutado, manifiestos y pruebas. Código y cuaderno sin salidas son versionables.
No se reconstruyen preprocesamientos ni se descargan datos o paquetes.
Los manifiestos registran Git, entorno, fuentes/productos y conservación de todos
los archivos preexistentes de datos/resultados. Las huellas históricas se
verifican sin reescribir manifiestos anteriores.
