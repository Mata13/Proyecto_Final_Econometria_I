# Criterios para el tratamiento de datos financieros

**Acuerdo posterior, 2026-12-20:** la [selección B3](seleccion_universo_b3.md) fija nueve empresas, SPY ajustado, rendimientos logarítmicos porcentuales de cierres ajustados y cierres a cierres UTC con mínimo Dst/máximo AE. Los criterios estructurales siguientes siguen aplicando; sus alternativas de benchmark/muestra/convención quedan como antecedentes. EXC se limita desde 2022-02-03 para no cruzar la distribución pendiente, y RTX desde el contrato WAAS de 2022-09-14. No se calculan todavía rendimientos ni se implementa el procesamiento.

**17 de diciembre de 2026 (UTC−6). Estado: fundamentos y propuestas para revisión.**

Este documento orienta la implementación posterior de validación y procesamiento del proyecto de Econometría I. Los resultados sobre archivos concretos, fechas y conteos están en la [auditoría empírica](../datos/bursatiles/auditoria_calidad.md); la adquisición se describe en el [README bursátil](../datos/bursatiles/README.md). Aquí se explica qué significan las transformaciones y qué condiciones deberían satisfacer. El texto original del 17 de diciembre no fijaba muestra, benchmarks ni especificación; el acuerdo B3 posterior sí cierra universo, convención y benchmark, sin construir aún la muestra sincronizada ni series procesadas. El [HTML](especificacion_metodologica_final.html) contiene la especificación extensa y la [ficha](../ficha_especificacion.md) su síntesis.

Distinguimos **criterios estructurales**, necesarios por consistencia matemática, financiera o de trazabilidad; **criterios operativos preliminares**, propuestas revisables de clasificación e implementación; y **decisiones pendientes**, que requieren investigación adicional o acuerdo de ambos integrantes. Documentar una propuesta no la convierte en acuerdo del equipo.

## 1. Identidad económica y bursátil

Una empresa operativa reúne actividades y activos productivos. El emisor es la entidad jurídica que emite valores; puede ser una matriz con diversas actividades. El instrumento es un derecho financiero específico, como una clase de acciones. Su cotización identifica además un mercado, moneda y símbolo determinados. Un tramo de continuidad histórica delimita fechas durante las cuales resulta defendible interpretar las observaciones como la exposición que se desea estudiar.

Estas unidades pueden cambiar por separado. Un negocio puede continuar mientras sus acciones se cancelan en una quiebra; una matriz puede incorporar o separar negocios sin abandonar el ticker. Una misma empresa puede cotizar en CAD y USD, mediante clases distintas o recibos de depósito que tampoco son intercambiables sin análisis. Un ticker actual identifica una consulta al proveedor, no una prueba sobre toda la historia que éste devuelve.

**Estructural:** conservar los originales y registrar explícitamente qué emisor, instrumento, cotización y tramo sustentan cada uso. No atribuir automáticamente a la empresa actual los precios de una predecesora o de un SPAC. El mapa vigente aporta límites preliminares, no certifica continuidad económica ni exposición tecnológica constante. Un límite vacío tampoco la acredita.

**Preliminar:** aplicar los tramos del mapa al evaluar disponibilidad y conservar por separado las observaciones anteriores. Las combinaciones, reorganizaciones y escisiones requieren revisar tanto el derecho financiero como los negocios que permanecen dentro del emisor. No basta recortar una fecha: también debe justificarse la exposición vigente alrededor de cada episodio.

## 2. Unidad temporal de observación

Una fecha calendario es una etiqueta civil. Una sesión es un intervalo de negociación definido por el mercado; puede ser abreviada, interrumpida o cancelada. La fecha local de esa sesión no equivale a un instante de apertura o cierre, y el sello de medianoche de una serie diaria no debe interpretarse como hora efectiva de transacción.

Los eventos físicos se registran habitualmente en UTC. Para relacionarlos con precios hará falta distinguir ese instante, la fecha local del mercado y el momento de divulgación de alertas, afectaciones o noticias. Un informe retrospectivo no demuestra que los participantes conocieran la información durante el episodio. Los cambios históricos de horario y horario de verano también afectan la conversión.

**Estructural:** conservar zona horaria y convención de fecha del proveedor; realizar conversiones explícitas y no inventar horas cuando sólo se conoce un día o mes. La auditoría de calendarios compara etiquetas diarias locales, sin decidir la alineación con eventos.

Los mercados internacionales cierran a horas diferentes. Dos rendimientos con la misma fecha pueden incorporar conjuntos de información distintos. Un episodio posterior al cierre de Helsinki pero anterior al de Nueva York plantea una correspondencia distinta en cada mercado; un cierre extraordinario puede desplazar la primera oportunidad de reacción. Toronto en septiembre de 2001 muestra además por qué una sesión parcial no debe desaparecer al aplicar una lista de días cerrados.

**Vigente B3:** intervalos efectivos cierre a cierre UTC con mínimo Dst/máximo AE; no se elige día 0 ni ventanas de evento. **Pendiente:** implementar cierres históricos con calendario, horario de verano y sesiones abreviadas, y documentar horas completas elegibles, bordes y horas parciales conforme al HTML. Otras referencias temporales se conservan como alternativa histórica, sin escogerlas por rendimientos.

## 3. Clasificación de observaciones y faltantes

| Categoría conceptual | Interpretación y comprobación necesaria |
|---|---|
| Observación de negociación utilizable | Precio apropiado para la variable analizada, identidad y sesión justificadas, valores finitos y controles pertinentes satisfechos. La utilidad puede diferir entre cierre y OHLC. |
| Fecha sin sesión | No hubo oportunidad de negociación ordinaria. La ausencia de fila no es por sí misma un faltante estadístico. |
| Sesión esperada sin información | El calendario propone una sesión, pero falta precio. Investigar excepciones, suspensión individual y cobertura del proveedor. |
| Precio arrastrado | Repetición compatible con ausencia de negociación o actualización. Requiere más evidencia que un rendimiento cero. |
| Precio inválido | Valor que incumple condiciones necesarias para su uso; por ejemplo, cierre cero para el logaritmo. No equivale a una pérdida económica de 100%. |
| Acción corporativa sin precio utilizable | Registro informativo de dividendo, split o distribución que no proporciona un precio negociado utilizable. Preservar su información por separado. |
| Caso no resuelto | Evidencia insuficiente o contradictoria; conservar la incertidumbre y la razón. |

Las categorías pueden coexistir en distintos campos de una fila. La falta de Close con un dividendo difiere de un cero explícito y de una fecha ausente. Un precio positivo tampoco basta para acreditar negociación. Por su parte, el volumen cero puede expresar falta de cobertura de volumen, ausencia de operaciones o una convención de índice; no invalida automáticamente el cierre.

**Preliminar:** combinar calendario, volumen cero y cierre idéntico al anterior para señalar posibles arrastres. En la auditoría la igualdad es exacta sobre números recuperados del CSV; una futura tolerancia deberá justificarse según escala y precisión. Mantener indicadores separados de calendario, precios, volumen y acciones, antes de asignar una clasificación final. La señal no es prueba concluyente: una sesión real puede tener el mismo cierre que la anterior.

**Estructural:** no imputar automáticamente precios, no confundir festivos con faltantes y no eliminar observaciones sólo porque contradigan una biblioteca. Repetir el último precio introduciría rendimientos nulos artificiales y trasladaría el movimiento a la siguiente observación; interpolar repartiría un cambio entre fechas sin respaldo de negociación. Ambas operaciones alterarían volatilidad y cronología, aspectos centrales para estudiar shocks. B3 ya excluye enlaces que atraviesan sesiones faltantes y no rellena precios; queda pendiente implementar y documentar máscaras de calidad y exclusiones, sin sustituir ese acuerdo por imputación.

## 4. Precios y acciones corporativas

OHLC resume apertura, máximo, mínimo y cierre bajo las convenciones del proveedor, que pueden incluir ajustes retrospectivos. En particular, `auto_adjust=False` en yfinance conserva Close y Adj Close separados, pero **no garantiza OHLC libre de ajustes por splits de Yahoo**. Los originales locales son la respuesta de la biblioteca, no una cinta original de transacciones.

Un split modifica el número de acciones y la unidad de precio; por sí solo no crea riqueza. En una consolidación 1:15, el precio por nueva acción puede multiplicarse aproximadamente por quince y la cantidad de acciones dividirse entre quince. Corregir de nuevo una historia que ya incorpora ese ajuste produciría un error. Un dividendo en efectivo transfiere valor al accionista; el cambio del precio de la acción que permanece no mide por sí solo su ganancia total.

Yahoo describe Adj Close como ajustado por splits y distribuciones de dividendos ([ayuda del proveedor](https://help.yahoo.com/kb/SLN28256.html), sin fecha; contenido recuperado mediante índice de búsqueda el 17 de diciembre de 2026, apertura íntegra no disponible). Esta descripción orienta la interpretación, pero no demuestra que cada factor de ajuste sea correcto. La [interfaz de yfinance](https://ranaroussi.github.io/yfinance/reference/yfinance.price_history.html) permite conservar campos y acciones; tampoco certifica ajustes históricos.

Un rendimiento de precios mide la variación de una unidad de precio comparable. Un rendimiento total incorpora distribuciones recibidas; bajo una convención sencilla, sin split y con dividendo en efectivo $D_t$, sería $(P_t+D_t)/P_{t-1}-1$. Una serie retrospectivamente ajustada puede aproximar una convención de reinversión, pero hay que comprobar factores, fechas y tratamiento de distribuciones, impuestos y otras fricciones antes de atribuirle una interpretación precisa.

Las distribuciones en especie y escisiones requieren identificar el valor entregado y la nueva exposición de la acción remanente. Exelon/Constellation y Fortum/Neste muestran que un campo llamado Stock Splits puede ser insuficiente o representar de forma indirecta una operación diferente. La ausencia de un evento en esa columna no prueba que no existiera. Un ajuste de precios tampoco restituye los negocios separados como exposición contemporánea del emisor.

**Estructural:** declarar la magnitud económica buscada y aplicar convenciones compatibles. No sumar dividendos otra vez a un rendimiento que ya los incorpora mediante ajustes. **Preliminar:** contrastar acciones estructurales con emisores y examinar los factores Adj Close/Close y los saltos alrededor de sus fechas, sin corregir originales ni aceptar todos los ajustes del proveedor como ciertos. **Acordado B3:** usar cierre ajustado tanto para empresa como SPY, sin duplicar distribuciones; su interpretación depende del proveedor y no certifica un retorno total exacto. El rendimiento de precios sin ajustar queda como alternativa histórica, no como sensibilidad obligatoria.

## 5. Construcción de rendimientos

Para una serie de precios comparables, el rendimiento simple entre dos observaciones es:

$$
R_t=\frac{P_t}{P_{t-1}}-1.
$$

Algebraicamente requiere denominador no nulo y valores finitos. Interpretarlo como rendimiento de una acción ordinaria exige además precios financieramente admisibles. Un precio cero registrado por error no representa una pérdida del accionista. No se deben producir infinitos cuando el precio anterior es cero.

El rendimiento logarítmico es:

$$
r_t=\log(P_t)-\log(P_{t-1})=\log(1+R_t).
$$

En números reales requiere **ambos precios estrictamente positivos**. Para cambios pequeños, $r_t\approx R_t$; la aproximación empeora con movimientos grandes. El simple expresa la ganancia relativa entre extremos; el logarítmico expresa el cambio del logaritmo de una unidad comparable. Si las convenciones de distribución y reinversión son coherentes, la acumulación cumple:

$$
1+R_{a:b}=\prod_{t=a}^{b}(1+R_t),\qquad
r_{a:b}=\sum_{t=a}^{b}r_t.
$$

Sumar rendimientos simples no da exactamente el rendimiento compuesto. La agregación de carteras tampoco se obtiene, en general, promediando rendimientos logarítmicos. La interpretación depende de la convención de precios y distribuciones establecida, no sólo de la fórmula elegida.

**Estructural:** no mezclar monedas, unidades por acción ni ajustes incompatibles entre extremos; no calcular el primer rendimiento de un tramo contra un vehículo anterior. Conservar ambas fechas usadas, no sólo la fecha final. Si se comparan acciones y benchmarks, declarar y armonizar convenciones, o justificar explícitamente las diferencias.

Observaciones consecutivas no garantizan sesiones consecutivas. Si falta el martes y hay precio el lunes y miércoles, la razón miércoles/lunes abarca dos sesiones esperadas; no debe presentarse silenciosamente como rendimiento de una sesión. Un fin de semana ordinario, en cambio, no añade sesiones faltantes, aunque el intervalo de exposición a noticias sea mayor en horas calendario. Los arrastres pueden ocultar la misma dificultad.

**Vigente B3:** se usan pares de sesiones previstas consecutivas, sin puentear faltantes ni rellenar precios. Registrar duración efectiva y exclusiones; viernes–lunes puede ser consecutivo en sesiones. La fórmula general anterior está en fracción: en B3 se multiplica el logaritmo por 100 y se emplea cierre ajustado. Conservar intervalos que atraviesan huecos o usar frecuencias menos finas son alternativas históricas; permitirían recuperar información a costa de cambiar el horizonte y requerir reglas temporales adicionales. No son requisitos actuales.

La auditoría utiliza razones entre cierres ajustados positivos únicamente como diagnóstico y documenta sus convenciones. Ese cálculo temporal no es una base definitiva de rendimientos ni una decisión sobre su uso econométrico.

## 6. Valores extremos

Detectar una observación inusual y decidir excluirla son operaciones distintas. Un salto puede reflejar noticias económicas, una acción corporativa correctamente o incorrectamente ajustada, un problema de identidad o un error de datos. Su magnitud no identifica su causa.

**Estructural:** una exclusión o corrección debe justificarse con evidencia independiente de la respuesta financiera investigada. No usar el signo o magnitud de los rendimientos alrededor de tormentas para elegir empresas, episodios, ventanas ni reglas de calidad. Eliminar los cambios grandes podría quitar precisamente los shocks de interés, truncar colas y sesgar estimaciones de respuesta y volatilidad.

**Preliminar:** emplear umbrales diagnósticos —como $|R|>25\%$ en la auditoría— para activar revisión de identidad, precios, noticias y acciones; conservar el resultado y los casos no resueltos. No es una regla de depuración, winsorización ni descarte. Cualquier robustez posterior deberá describir cómo cambia el objeto estimado.

## 7. Referencias financieras

| Objeto | Qué representa y qué debe comprobarse |
|---|---|
| Índice de precios | Evolución de una cesta con ajustes metodológicos; excluye la reinversión de dividendos ordinarios. Adj Close no lo convierte en retorno total. |
| Índice de rendimiento total | Incorpora distribuciones según su metodología; distinguir bruto y neto, moneda y supuestos de reinversión. |
| ETF ajustado por distribuciones | Precio de un fondo negociado, con gastos, desviaciones respecto al índice, distribuciones y ajustes propios del proveedor. |
| Referencia general | Aproxima un mercado amplio; no necesariamente la exposición sectorial ni geográfica del emisor. |
| Referencia sectorial | Aproxima movimientos de una actividad; su composición y concentración pueden ser decisivas. |
| Factor financiero | Variable o rendimiento de cartera que representa una fuente de riesgo bajo un modelo; un índice disponible no adquiere esa función automáticamente. |

La compatibilidad debe evaluarse por moneda y perspectiva del inversionista, horarios y sesiones, variante de rendimiento, exposición económica y cobertura de la ventana. Una acción canadiense en CAD y un mercado estadounidense en USD plantean una exposición cambiaria adicional. Convertir ambos a otra moneda modificaría el rendimiento estudiado y exigiría una convención de tipo de cambio y hora. Una referencia contemporánea de otro mercado puede cerrar antes de la información incorporada por la empresa.

Fortum tiene historia local que sus dos referencias no cubren individualmente: OMXHPI termina en 2015 y contiene un hueco largo; OMXH25 empieza en 2013 y tiene otra composición. All-Share abarca las acciones listadas; OMXH25 concentra 25 valores activos y limita pesos. Las [fichas de Nasdaq](https://indexes.nasdaqomx.com/Index/Overview/OMXHPI) y [OMXH25](https://indexes.nasdaqomx.com/Index/Overview/OMXH25), sin fecha, consultadas el 17 de diciembre de 2026, describen esas diferencias. Su pertenencia a Finlandia no permite empalmarlos sin introducir un cambio del objeto económico. La zona `Europe/Stockholm` del proveedor tampoco identifica por sí misma el mercado de los componentes.

**Acordado B3:** SPY ajustado es el único benchmark, proxy del S&P 500 para las nueve seleccionadas US/USD. Fortum está excluida; resolver sus referencias no condiciona esta etapa. SPY no controla necesariamente todos los factores sistemáticos, sectoriales o macroeconómicos y puede absorber una respuesta geomagnética común; la asociación se interpreta condicionada al benchmark. Factores sectoriales o múltiples podrían mejorar el ajuste, pero requieren series, correspondencia histórica y justificar su papel causal; son extensiones del registro del HTML.

## 8. Estructura temporal de la muestra

Un panel balanceado mantiene los mismos instrumentos y periodos. Facilita algunas comparaciones, pero exigirlo desde 1997 para las 20 identidades actuales es imposible con estos archivos; limitarlo al comienzo común eliminaría episodios antiguos. Un panel no balanceado conserva historia heterogénea, a costa de cambios de composición que pueden confundirse con cambios en la respuesta al fenómeno. Ventanas disponibles por empresa y episodio permiten aprovechar cobertura localizada, pero exigen reglas comunes de suficiencia y atención a selección y dependencia.

El universo disponible se amplía a través de IPO, reorganizaciones, límites de identidad y cobertura desigual del proveedor. No es una selección aleatoria. Las empresas actuales, supervivientes y de fácil acceso están sobrerrepresentadas; los históricos sin series no deben interpretarse como inexistentes. Aun las nueve empresas con extremos de cobertura desde 1997 necesitarían validar exposición y calidad por fecha.

**Estructural:** distinguir falta de exposición tecnológica, inexistencia histórica del instrumento y ausencia de información de un instrumento que sí existía. Ninguna equivale a un rendimiento cero. Diferenciar cobertura de la empresa de cobertura de su referencia y del fenómeno físico. **Acordado B3:** nueve empresas y toda su serie continua elegible por separado, con los recortes documentados, sin exigir panel balanceado ni restringirse a ventanas por episodio. La alternativa balanceada facilitaría algunas comparaciones, pero eliminaría historia y requeriría redefinir el objeto; no se adopta. El sesgo de disponibilidad/supervivencia sigue siendo una limitación.

Estas alternativas deben preservar la posibilidad de estudiar una empresa en episodios distintos de sus afectaciones documentadas. Se requerirá justificar exposición tecnológica y económica vigente, mecanismo físico, información contemporánea, anticipación, aprendizaje y mitigación, además de identidad y cobertura bursátil. La disponibilidad no basta para justificar exposición, y la ausencia de incidentes conocidos no basta para descartarla.

## 9. Reproducibilidad y trazabilidad

**Estructural:** originales inmutables con huellas; transformaciones separadas; razones explícitas para cada exclusión, corrección o clasificación; y posibilidad de reconstruir exactamente los insumos usados. Una corrección debe indicar valor/campo afectado, fuente, criterio y versión aplicada, sin alterar el archivo adquirido. Un cambio de interpretación de identidad o calendario tampoco reescribe retrospectivamente su metadato original.

**Preliminar:** funciones importables que reciban originales verificados y devuelvan diagnósticos y máscaras con motivos, antes de construir datos procesados. Registrar versiones de bibliotecas, calendario, intervalo consultado y tolerancias; distinguir deduplicación de ejecuciones de una adquisición de duplicados de fechas en la serie. El registro existente y los dos documentos bastan para esta etapa; no se propone infraestructura adicional de gestión.

Los notebooks posteriores podrán mostrar y explicar diagnósticos, reutilizando funciones. No deberán contener correcciones silenciosas que impidan reconstruir un resultado desde los originales. La auditoría aporta casos de referencia para su futura verificación, sin implementar todavía `validar_datos.py` ni el notebook.

## 10. Estado de los criterios y siguiente implementación

| Estado | Determinaciones |
|---|---|
| Estructural | Inmutabilidad y trazabilidad; identidad y fechas explícitas; valores finitos y positividad para logaritmos; no confundir cierre no nulo con precio utilizable; no imputar, empalmar ni corregir automáticamente; distinguir duración de rendimientos; justificar decisiones sin seleccionar por respuesta a tormentas. |
| Operativo preliminar | Tramos del mapa como filtro diagnóstico; calendarios versionados con excepciones investigadas; señales combinadas de arrastre; tolerancia OHLC declarada; umbral de extremos como alerta; diagnósticos y motivos separados antes de procesar. |
| Acuerdos B3 posteriores | Nueve empresas US/USD y recortes vigentes, SPY ajustado único, log-rendimientos porcentuales ajustados, pares consecutivos sin relleno, series continuas sin panel balanceado; MCO por empresa y dos bisagras Dst/AE. |
| Pendiente de implementación o acuerdo conjunto | Validación de precios/acciones y casos no resueltos dentro de tramos seleccionados; cierres UTC efectivos y bordes horarios; muestra sincronizada, soporte de regímenes, umbrales definitivos y configuración de inferencia. No son pendientes vigentes de selección empresarial o benchmark. |

La implementación siguiente debería comenzar por reproducir los casos empíricos de la auditoría y separar lectura/integridad, identidad, calendario, precios, acciones y duración de intervalos. Después de revisar sus resultados se podrán construir series procesadas, rendimientos y exploración. La integración física está pendiente en el [itinerario](itinerario.md); B3 y la selección empresarial ya están acordados. Principales propuestos Dst −100 nT y AE 1,000 nT; sensibilidad Dst −50/−200 y AE 500/1,500, un umbral a la vez y sin selección por significancia. La tabla 16 acredita completitud, no calidad homogénea (Dst provisional y AE quick look desde 2021). Los 47,230 pares potenciales por fechas civiles y los 19 episodios documentales no certifican sincronización ni independencia. RTX/EXC pueden tener poco soporte y precisión por su corta duración.
