# Base sincronizada y diagnóstico conjunto B3

**21 de diciembre de 2026 (UTC−6).** Partida: `master` limpio, `55bd84be`.
Se construye la base sincronizada definitiva respecto del contrato vigente;
**no se estima B3, M0, MD ni MA**. La especificación y los nueve tramos permanecen.
Umbrales, HAC y multiplicidad siguen pendientes de decisión conjunta.

## Reproducción sin red

Se reutiliza Python 3.10.12 y el entorno financiero instalado: NumPy 1.26.0,
pandas 2.1.1, SciPy 1.11.4 y Matplotlib 3.8.3. Véase
[requirements-conjunta-b3.txt](../entornos/requirements-conjunta-b3.txt). No se instaló,
actualizó ni descargó ningún paquete o dato. El modo físico definitivo no
construye calendarios: recibe directamente el contrato original, por lo que
no requiere exchange_calendars 4.13.1 del modo provisional. El entorno conserva
4.5.3, usado por la línea financiera auditada. No combinar indiscriminadamente
los dos archivos de requisitos físicos/financieros.

Desde la raíz, con los originales autorizados y productos financieros existentes:

```bash
OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg python3 codigo/ejecutar_diagnosticos_b3.py fisico
OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg python3 codigo/ejecutar_diagnosticos_b3.py conjunto
OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg python3 codigo/ejecutar_diagnosticos_b3.py financiero
python3 -m unittest discover -s codigo -p 'test_fisica_b3.py' -v
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s codigo -p 'test_conjunta_b3.py' -v
python3 -m unittest discover -s codigo/financiero -p 'test_*.py' -v
```

El tercer cuaderno revalida la línea financiera existente y redirige las salidas
a una carpeta nueva con enlaces de lectura a sus insumos, preservando el
diagnóstico financiero anterior. No vuelve a procesar finanzas ni contratos.
Jupyter necesita sockets locales para su kernel; en este entorno se ejecutó con
autorización de la herramienta para superar esa limitación del aislamiento.

Las plantillas versionables quedan sin salidas. La repetición compara huellas
de CSV, figuras y reportes deterministas; los ejecutados incluyen tiempos/IDs
del kernel y no se exige igualdad binaria de sus metadatos.

## Contrato, unión y validaciones

El SHA-256 del contrato es
`0f61e9bdaaaf77f7500c1b42ca4f466b78344c0b8b31fe0c87a44c5c7fe83dab`.
Se contrasta con el manifiesto financiero y al terminar. La base conserva sus
**47,220 filas y 7,185 intervalos únicos**, en muestra no balanceada. Se usan
las cuatro claves: `id_candidato`, `fecha_sesion`, `cierre_anterior_utc`, `cierre_utc`.
Se normaliza sólo la representación de marcas UTC; sus instantes se conservan.
El contrato exige segundos enteros: se rechazan explícitamente los instantes
con fracción de segundo, tanto en texto como en columnas ya parseadas. La
comprobación textual precede al parser y cubre incluso fracciones menores que
un nanosegundo; no se redondean ni truncan para obtener coincidencias. Las
representaciones equivalentes de un segundo entero (`Z`, `+00:00`, fracción
nula) conservan la misma clave.
La unión exterior exige correspondencia en ambos sentidos y cardinalidad uno a uno.
Duplicados, filas perdidas/adicionales o cierres distintos detienen la ejecución.

Se comprueban: precios finitos/positivos y fórmula logarítmica porcentual;
duración física/financiera; ambos extremos dentro del tramo del inventario;
orden y posiciones de sesiones; huecos sin puentes; moneda USD; consistencia
transversal de SPY, precios de sus extremos y física en intervalos idénticos.
Las pruebas financieras reconstruyen además todos los rendimientos desde
los originales. Se vuelven a contrastar las 56 huellas de adquisición.

La base añade cobertura completa/esperada/válida/parcial, extremos y primeras
horas de empate, versiones OMNI, duración, secuencia y las alertas existentes
de ambos extremos de empresa/SPY, incluida la señal GSAT 2018-06-26 conservada.
Se heredan las adquisiciones, huellas, calendario, moneda y límites de tramo.
No se imputa, winsoriza, duplica un split ni recorta ninguna fila adicional.
No se guardan bisagras como configuración definitiva en la base: se construyen
por parámetros y se preserva la inactividad en igualdad exacta.

La cobertura física es completa. Si una reproducción futura contiene un NaN,
la base lo conserva y la geometría se detiene: no se elimina silenciosamente
ni se transforma en inactividad. La política econométrica para esa eventualidad
seguiría requiriendo revisión. La exclusión de junio de 2005 deja cinco huecos
explicados que cortan bloques; no hay discrepancias adicionales frente al conteo
de referencia. El [reporte físico](reporte_fisico_b3_definitivo.md) detalla las
diferencias frente al provisional.

## Productos y restricciones

| Ubicación | Producto y tratamiento |
|---|---|
| `codigo/04_diagnostico_fisico_b3.ipynb` | Plantilla adaptada al contrato original y modo definitivo; se retiran salidas provisionales antiguas de la plantilla. |
| `resultados/fisica_b3/definitivo/` | Agregado físico con cuatro claves; once tablas de Marco, seis figuras, comparación provisional, duración y manifiesto físico. Sólo datos físicos/temporales; versionable. |
| `codigo/05_diagnostico_conjunto_b3.ipynb` | Plantilla reproducible sin salidas financieras. |
| `codigo/conjunta_b3.py` | Integración, validación y geometría de X; sin rutinas de estimación. |
| `datos/bursatiles/procesados_locales/conjunta_b3/base_econometrica_b3.csv` | Base conjunta local; conserva precios, rendimientos y metadatos originales. |
| Misma carpeta: `diseno.csv`, `variacion_vif.csv`, `correlaciones.csv` | Rango, certificado racional, SVD/condición, variación ortogonal, VIF y correlaciones incluyendo SPY. |
| Misma carpeta: `observaciones.csv`, `concentracion.csv`, `bloques.csv`, `leverage_top5_principal.csv` | Leverage y concentración en intervalos/bloques para las nueve configuraciones, sin usar la dependiente. |
| Misma carpeta: `figuras/`, `reporte_conjunto_b3.md` | Dos figuras conjuntas y reporte consolidado con cifras que dependen de SPY, resultados y recomendaciones. |
| Misma carpeta: notebooks ejecutados, `manifiesto_validacion.json`, `validacion_final.json`, `ejecuciones_notebooks.json` | Ejecución, procedencia, huellas, pruebas, integridad histórica y reproducibilidad. |
| Misma carpeta: `revalidacion_financiera/` | Reejecución separada de las siete tablas y siete figuras financieras existentes. |

Toda la carpeta conjunta está cubierta por la exclusión Git existente de
`datos/bursatiles/procesados_locales/`. Las cifras de rango/condición/VIF/leverage
que dependen de SPY se consultan en el reporte local, sin copiarlas aquí ni a
tablas físicas. Los manifiestos públicos contienen sólo procedencia/huellas y
datos físicos. Los resultados provisionales, catálogos y originales se preservan.

## Validación original y corrección de auditoría

Aprobaron **78 pruebas**: 23 físicas, 38 financieras y 17 de integración.
Los tres cuadernos se ejecutaron dos veces completos, sin errores y con celdas
consecutivas. Las dos corridas reprodujeron por SHA-256 **51 productos** (CSV,
PNG y reporte local); permanecieron íntegros **256 archivos protegidos**, incluidos
originales, catálogos, resultados provisionales y productos financieros anteriores.
Las plantillas quedan sin salidas. En la ejecución sin interfaz con `Agg`, las
figuras se entregan como PNG independientes en sus carpetas correspondientes.

**Corrección técnica posterior al commit, 21 dic 2026:** se eliminó la exigencia
de que HEAD comenzara con `55bd84be`. Ese commit identifica la base histórica
de la intervención y no condiciona reproducciones tras un commit o *squash and merge*.
El manifiesto conjunto (esquema 2) distingue `commit_base_intervencion` de
`commit_reproduccion`. La validación final conserva además
`commit_generacion_productos`, para distinguir el commit que produjo los
archivos del usado para validarlos posteriormente. Los manifiestos del esquema 1
siguen admitidos: su antiguo `commit_base` se interpreta como commit de generación;
la referencia histórica de la intervención se conserva por separado. Las huellas
de código y fuentes describen el contenido efectivo, incluidos cambios sin commit.

La corrección se comprobó desde `a9de2fa77fffedaeb6982f785f985bc50ad4ae5e`,
posterior a la base histórica. Se reejecutó el notebook conjunto, se actualizaron
los manifiestos afectados y aprobaron **80 pruebas**: 23 físicas, 38 financieras
y 19 de integración. Las dos pruebas nuevas cubren instantes subsegundo sin
coincidencias artificiales y referencias Git posteriores/compatibilidad histórica.
Los **51 productos** existentes (CSV, PNG y reporte local) conservan exactamente
sus SHA-256; no cambian los resultados numéricos ni las decisiones metodológicas.
Los originales y antecedentes protegidos siguen íntegros. Los notebooks físico
y financiero mantienen sus ejecuciones previas; esta corrección no las repitió.

Las pruebas nuevas rechazan uniones sólo por fecha, cierres distintos, duplicados,
filas ausentes/adicionales, husos inválidos y columnas financieras dentro de la API
geométrica. Contrastan leverage/proyecciones con una pseudoinversa independiente,
escalas, rango exacto, igualdad de umbrales y NaN; comprueban los productos locales,
las exclusiones/huecos, la cobertura, certificados y huellas de fuentes/productos.

Para repetir la comprobación entre dos corridas, ejecutar
`python3 codigo/validar_entrega_b3.py capturar` antes de repetir los cuadernos.
Guardar los tres logs de unittest como `pruebas_fisicas.log`,
`pruebas_financieras.log` y `pruebas_integracion.log` dentro de la carpeta conjunta;
después ejecutar `python3 codigo/validar_entrega_b3.py comprobar`.
La comprobación histórica usa `integridad_previa.json`, conservado desde el inicio
de esta intervención. Los manifiestos finales y logs completos permanecen locales.

## Qué significa cada diagnóstico

Se evalúan nueve combinaciones para nueve empresas. X contiene constante, SPY,
bisagra Dst y bisagra AE. No se consulta el rendimiento empresarial para
comparar configuraciones. La función geométrica rechaza columnas adicionales.

- **Identificabilidad algebraica:** menor 4×4 racional exacto de X original;
  se guardan filas y determinante. Si no certifica rango completo, se usa
  eliminación racional. Describe la matriz observada, no causalidad ni exogeneidad.
- **Estabilidad numérica:** centrar cada regresor y dividir por RMS centrada
  (ddof=0); la constante vale 1 y las cuatro normas son √n. SVD con tolerancia
  `max(n,p)*eps*s1`. Se guardan los cuatro singulares y condición comparable;
  la condición original de unidades heterogéneas se distingue explícitamente.
- **Variación separable:** proyección ortogonal por SVD de cada columna sobre
  las otras, incluida constante/SPY. Se guardan suma de cuadrados, desviación
  ddof=1 y fracción de variación remanente. VIF es su inversa. Son proyecciones
  de regresores; no coeficientes ni residuos de un modelo empresarial.
- **Soporte empírico:** activaciones, cuatro regímenes, variación por régimen,
  bloques con tolerancias 0/1, concentración de Z, Z² y variación ortogonal,
  y leverage `diag(U_r U_rᵀ)`. `h>2p/n` es una marca descriptiva. Se conservan
  fechas/bloques dominantes y variación ortogonal fuera de intervalos activos.
- **Inferencia:** queda abierta. Rango, condición y soporte no acreditan
  errores independientes, exogeneidad, potencia o precisión; no se estimaron
  errores estándar ni residuos. Empresas comparten tormentas y benchmark.

## Simplificaciones y decisiones que requieren revisión

Se conserva D100/A1000 como principal propuesta. Las nueve combinaciones son
diagnóstico de soporte; las sensibilidades econométricas siguen modificando
un umbral a la vez. No se optimiza por condición, VIF, signos, ajuste o significancia.

Duración se diagnostica por horas exactas sin normalizar extremos: mantiene
B3 y hace visible el distinto tiempo disponible para picos. Una sensibilidad
futura con duración/dosis requeriría especificación previa. Los bloques de
activación son reproducibles, pero pueden dividir/unir tormentas; una delimitación
física independiente sería alternativa futura. La calidad reciente de OMNI se
conserva para no cambiar la muestra; una revisión con datos consolidados o proxies
locales requeriría nuevos insumos y una auditoría diferente.

Revisar conjuntamente umbrales, soporte especialmente RTX/EXC, interpretación
de bloques, dependencia transversal, HAC (ancho de banda y tratamiento de huecos),
familia de pruebas y multiplicidad. Ni el presente diagnóstico ni sus umbrales
descriptivos fijan reglas automáticas de suficiencia inferencial. El catálogo
no se transforma en muestra de estimación ni en prueba de daño empresarial.

Asistencia: Codex. No se hicieron descargas, estimaciones, commits ni push.
