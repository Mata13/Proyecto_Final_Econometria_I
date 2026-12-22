# Diagnóstico físico B3 sobre intervalos definitivos

> **Nota documental de cierre:** [fe de erratas de CTRL-2001-11-24](fe_erratas_CTRL-2001-11-24.md). CMP/S02 documenta afectación operativa; las etiquetas históricas del catálogo no deben interpretarse como ausencia de afectación. Agregados, cobertura y resultados B3 permanecen intactos. Para el reporte usar las [figuras editoriales](preparacion_reporte_final.pdf).

**21 de diciembre de 2026 (UTC−6).** Contrato financiero leído directamente de
`resultados/financiero/intervalos_elegibles_b3.csv`, sin reconstruir calendarios.
SHA-256: `0f61e9bdaaaf77f7500c1b42ca4f466b78344c0b8b31fe0c87a44c5c7fe83dab`.
La configuración D100/A1000 sigue siendo propuesta; este diagnóstico no fija umbrales.

## Cobertura, calidad y verificación

Se conservan **47,220 empresa–intervalos y 7,185 intervalos temporales únicos**.
Las cinco historias largas tienen 7,185 filas cada una; GSAT 4,964; IRDM 4,234;
EXC 1,125 y RTX 972. La unión posterior conserva exactamente las cuatro columnas
del contrato y sus cierres UTC. No se balancea la muestra.

No hay horas parciales, horas completas ausentes, faltantes Dst/AE ni problemas
de cobertura. En los intervalos únicos se utilizan 250,439 horas completas por
índice. Las dos implementaciones coinciden exactamente en los 7,185 intervalos,
incluidas horas válidas, extremos y primeras horas de los empates. También
coinciden los extremos y la hora del mínimo Dst en las 26 ventanas documentales
contenidas en la serie continua. Evidencia:
[tabla 02](../resultados/fisica_b3/definitivo/tabla_b3d_02_verificacion_independiente.csv).

Se mantiene la convención OMNI documentada: etiqueta HR = inicio de [HR,HR+1h).
Sólo se incluye una hora si empieza como mínimo en el cierre anterior y termina
como máximo en el cierre actual. No se incorpora información posterior al cierre.
La regla de horas parciales se conserva; en esta muestra no se necesita resolver
su posible aprovechamiento. No se extrapola completitud a otra versión de datos.

Dst final/AE provisional hasta 2020 y Dst provisional/AE *quick look* desde 2021.
En las historias largas hay 1,400 extremos con calidad reciente y un intervalo
que cruza versiones; RTX y EXC dependen enteramente de las versiones recientes.
Se conservan las etiquetas de `omni.py`, sin cambiarlas ni recortar filas.

## Reconciliación con el provisional

El antecedente tenía 47,230 filas y 7,187 intervalos únicos. Se retiran únicamente
los enlaces terminados el **2005-06-01 y 2005-06-02** en PEG, DE, HAL, SLB y TRMB:
la hora del precio SPY/AMEX del 1 de junio no está certificada. No se inventa un
cierre ni se puentea el hueco. El rendimiento terminado el 3 usa el precio del 2;
su intervalo corta la secuencia de bloques respecto del último elegible previo.
Hay cinco huecos empresariales explicados y ninguno adicional.

En los 7,185 intervalos comunes no cambian duración, cobertura, extremos, horas
de los extremos ni sus versiones. Se pierden 48 horas únicas, sin que OMNI tenga
un faltante. Uno de los dos intervalos retirados activaba AE >500; ninguno
activaba Dst >50 ni AE >1000. Por eso sólo cambia un conteo de actividad AE500
y los denominadores/estadísticos descriptivos correspondientes. Los totales de
bloques AE500 se mantienen en 1,236 (tolerancia 0) y 848 (tolerancia 1);
aumenta en uno el número de bloques de un solo intervalo activo.
Las demás pequeñas diferencias en cuantiles/correlaciones responden a esa muestra.
Los productos provisionales permanecen intactos.

Se guardan diferencias de claves, comparación de los campos físicos comunes y
deltas de las tablas 03/04/06/11 en
[la carpeta definitiva](../resultados/fisica_b3/definitivo/).

## Regímenes y variación

Intensidades únicas: mediana X_D=21 nT y X_A=458 nT; máximos 422 y 2,597 nT.
Activaciones estrictas Dst 50/100/200: 892/174/27; AE 500/1000/1500:
3,252/558/58. Igualdad exacta es inactividad; hay seis X_D=100 y cuatro X_A=1000.

| Dst / AE | Ninguno | Sólo Dst | Sólo AE | Ambos |
|---|---:|---:|---:|---:|
| 50 / 500 | 3,903 | 30 | 2,390 | 862 |
| 50 / 1000 | 6,144 | 483 | 149 | 409 |
| 50 / 1500 | 6,288 | 839 | 5 | 53 |
| 100 / 500 | 3,930 | 3 | 3,081 | 171 |
| **100 / 1000, propuesta** | **6,583** | **44** | **428** | **130** |
| 100 / 1500 | 6,993 | 134 | 18 | 40 |
| 200 / 500 | 3,933 | 0 | 3,225 | 27 |
| 200 / 1000 | 6,625 | 2 | 533 | 25 |
| 200 / 1500 | 7,117 | 10 | 41 | 17 |

Las tablas 05 y 09 desglosan excesos, concentración y variabilidad por régimen y
empresa. Los regímenes no son categorías con pendientes propias en B3.

## Bloques, concentración y episodios

Con D100/A1000, Dst forma 120 bloques (79 de un intervalo) y AE 422 (319 de uno),
con tolerancia 0. Tolerancia 1 produce 118 y 373. Los cinco intervalos mayores
concentran 16.6% de suma Z_D y 5.5% de suma Z_A; los tres bloques mayores,
20.4% y 5.9%. Con D200 sólo hay 23 bloques y los tres mayores concentran 46.9%
de suma Z_D. Bloques no son tormentas independientes; los huecos siempre los cortan.

RTX/EXC conservan, en la propuesta, 35 intervalos Dst activos en 26 bloques;
RTX tiene 99 AE activos y EXC 114. Ambos tienen 27 activaciones conjuntas y sólo
ocho de Dst aislado. D200 se apoya en seis bloques en cada una; con AE500 o
AE1000 no queda ningún intervalo de Dst aislado. Es una advertencia sobre soporte,
sin concluir por ello dependencia algebraica exacta ni suficiencia de inferencia.

Pearson X_D–X_A=0.7018 y Spearman=0.7417. En la propuesta, Pearson Z_D–Z_A=0.5025;
el VIF de dos bisagras sin SPY es 1.3378 y sólo es un diagnóstico físico parcial.
Los resultados completos con SPY se mantienen exclusivamente locales.

Los 19 episodios documentados conservan representación Dst 19/18/17 y AE
19/19/14. Sus extremos bursátiles siguen coincidiendo con los documentales.
EV-2022-02 sólo activa AE en la propuesta (X_D=66 y X_A=1,175 nT). No significa
daño empresarial, predicción ni selección de muestra por episodios.

## Duración y decisiones abiertas

Hay 5,602 intervalos de 24 h, 1,559 más largos y 24 de 21 h; máximo 168 h.
En 24 h se activa D100 en 2.03% y A1000 en 5.91%; en 72 h (1,201 intervalos),
3.91% y 15.24%. Esto describe mayor oportunidad de contener extremos y composición
temporal distinta; no identifica un efecto causal de la duración. Las nueve
configuraciones se tabulan por duración exacta, globalmente y por empresa en
[la tabla de duración](../resultados/fisica_b3/definitivo/distribucion_activacion_por_duracion.csv)
y [la figura correspondiente](../resultados/fisica_b3/definitivo/fig_b3d_06_duracion_y_activacion.png).

Se recomienda revisar la concentración y soporte de RTX/EXC antes de confirmar
umbrales. D100/A1000 permanece como propuesta; no se optimizan umbrales.
Siguen pendientes HAC, huecos, dependencia transversal, familia de pruebas y
multiplicidad. Ni rango completo ni muchos intervalos activos garantizan precisión.
El [procedimiento conjunto](diagnostico_conjunto_b3.md) documenta simplificaciones,
alternativas, pruebas y productos restringidos. Asistencia: Codex; cifras calculadas.
