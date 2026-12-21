# Lista de verificación antes de entregar — B3

Adaptación de `Clase_15_CodigoAsistidoPorIA/05_Reproducibilidad/lista_de_verificacion.md`, actualizada el **21 de diciembre de 2026 (UTC−6)** sobre `master` `55bd84be`. Referencias vigentes: [ficha](ficha_especificacion.md) y [HTML](docs/especificacion_metodologica_final.html). Conserva los siete apartados de la materia.

- `[x]` = comprobado; se identifica la evidencia y, si corresponde, su ejecución histórica.
- `[ ]` = pendiente; incluye comprobaciones posteriores a sincronización/estimación, aún no ejecutadas.
- **No aplica a B3** = requisito de otro diseño, sin presentarlo como prueba realizada.

Esta revisión ejecutó los cuadernos físico definitivo, conjunto y financiero (este último en salida separada). Se validaron base y diagnósticos; no se ejecutó adquisición, regresiones ni inferencia. Los cuadernos físicos 01–03 conservan sus comprobaciones históricas.

## 1. El cuaderno corre

- [x] **Ejecución física histórica:** cuadernos 01, 02 y 03 con *Restart & Run All* el 20 dic, celdas en orden y 0 errores, según el registro incorporado de master (`82508fa`). No es una nueva ejecución de esta intervención ni un modelo financiero.
- [x] La corrida física completa registrada acredita que ninguna celda dependió de variables borradas en aquella versión.
- [x] Rutas físicas relativas documentadas: cuadernos con `RAIZ`, scripts con `Path(__file__)` (comprobación previa incorporada de master).
- [x] Insumos físicos en `datos/`; adquisición financiera y registro disponibles en esta rama. El [manifiesto de selección](resultados/seleccion_b3_validacion.json) registra 28 adquisiciones/56 originales verificados; los precios locales no se versionan. Esto no acredita reproducción financiera desde una copia pública limpia.
- [ ] Reproducción completa en un entorno limpio con originales financieros autorizados. Anexar el documento de permiso anunciado, conservando la confirmación previa.
- [x] Base sincronizada ejecutada y validada, junto con cuadernos físico definitivo y conjunto; resultados/procedencia en [procedimiento](docs/diagnostico_conjunto_b3.md). Las plantillas quedan sin salidas y los derivados financieros, locales.
- [ ] Estimación y ejecución del análisis B3: fuera del alcance de esta intervención.

## 2. El ambiente está declarado

- [x] `requirements.txt` registra versiones exactas, incluida `yfinance==0.2.64`; no se modificó en esta intervención.
- [x] Python 3.11.9 es el entorno físico documentado en el README. La selección B3 registra Python 3.10.12, pandas 2.1.1 y NumPy 1.26.0 en su manifiesto: son ejecuciones distintas, no un único entorno ya certificado.
- [x] Semillas físicas históricas: `default_rng(2026)` para permutaciones y `default_rng(2027)` para bootstrap del cuaderno 03. B3 no adopta el placebo ni su semilla del diseño anterior.
- [x] Entorno efectivo de sincronización registrado en manifiestos y `requirements-conjunta-b3.txt`: Python 3.10.12, pandas 2.1.1 y NumPy 1.26.0, sin cambios de dependencias. El calendario no se reconstruye; se usa el contrato financiero certificado.
- [ ] Comprobar el entorno de la futura estimación/inferencia; no se certifica aún esa etapa.

## 3. Los datos son los que se cree

- [x] [Tabla 16](resultados/tabla_16_serie_continua_dst_ae.csv): **250,560 horas por índice**, 0 horas faltantes, 0 duplicados y 0 códigos de faltante en Dst/AE; cobertura 1998-01-01–2026-08-01 23 UTC. Códigos: Dst 99999, AE 9999. Completitud no implica calidad uniforme: Dst provisional y AE *quick look* desde 2021.
- [x] Faltantes físicos documentados en cuadernos 01–03, tablas 1, 3, 14 y 15. El AE 999 nT revisado es real, no el código 9999.
- [x] Universo cerrado: PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB, con recortes de la [selección](docs/seleccion_universo_b3.md), sin panel balanceado y SPY ajustado único.
- [x] Revisión documental independiente de tablas [18](resultados/tabla_18_catalogo_episodios.csv) y [19](resultados/tabla_19_empresa_episodio_b3.csv): filtrar `episodio_relevante_cubierto_b3=si`, deduplicar `id_episodio` y unir extremos del catálogo da 82 vínculos y 19 episodios únicos. Percentiles lineales 10/25/50: −Dst 201.6/215/237 nT y AE 1182.2/1503/1664 nT. Cobertura estricta Dst −50/−100/−200: 19/18/17 de 19; AE 500/1000/1500: 19/19/14 de 19. Son extremos de ventanas documentales, sin validación predictiva ni definitiva de umbrales.
- [x] Suma independiente de pares en el inventario de seleccionadas: **47,230 potenciales**. Fechas civiles y disponibilidad cercana no certifican observaciones sincronizadas ni independencia estadística.
- [x] Precios, fórmula de rendimientos y extremos/tramos revalidados; pruebas financieras reconstruyen desde originales, sin duplicar split GSAT ni cruzar CEG. No se rellenan precios ni puentean huecos; la señal GSAT de posible arrastre se conserva.
- [x] Cierres UTC del contrato auditado conservados; duración y cobertura completa contrastadas por dos agregaciones físicas. 47,220 filas, 7,185 intervalos únicos, sin horas parciales/faltantes; diez exclusiones financieras conocidas, sin pérdidas nuevas.
- [ ] Comprobar que el N reportado coincide con el usado por cada modelo y que M0/MD/MA/MDA y sensibilidades usan la misma muestra por empresa.
- [x] Soporte, cuatro regímenes, variación ortogonal de regresores, bloques, concentración, duración y RTX/EXC diagnosticados en nueve configuraciones, sin usar la dependiente.
- [ ] Acordar y congelar umbrales antes de estimar; D100/A1000 permanece propuesta.
- **No aplica a B3:** codificación de grupos de tratamiento, día 0, ventanas AR/CAR o exigencia de panel balanceado. Los cuatro regímenes derivan de bisagras, no de dummies de categorías a estimar.

## 4. El estimador es el que se quería

- [x] Especificación acordada: una ecuación MCO por empresa sobre toda la serie elegible, constante, SPY y dos bisagras aditivas; parámetros constantes. Sin interacción, rezagos, agravamiento/recuperación ni controles macroeconómicos adicionales.
- [x] Diseño completo con constante/SPY/bisagras: rango algebraico certificado, SVD/rango numérico, correlaciones/VIF y condición con escalas comparables; activaciones y variabilidad separable documentadas localmente. No se estimó.
- [ ] Implementación/verificación de MCO posterior al cierre conjunto de umbrales e inferencia.
- [x] Leverage de X y concentración en intervalos/bloques calculados sin la dependiente; no equivalen a influencia sobre coeficientes estimados.
- [ ] Diagnosticar residuos, ACF, heterocedasticidad, estabilidad e influencia tras estimar. Conservar los límites de exogeneidad y de pocos bloques activos.
- [ ] Configurar inferencia robusta antes de resultados: HAC es propuesta del HTML, con ancho de banda y tratamiento de huecos por documentar. Considerar dependencia temporal/transversal; no imponer automáticamente el agrupamiento por episodio del estudio de eventos anterior.
- [ ] Contrastes bilaterales γ_D=0, γ_A=0 y Wald conjunto con covarianza robusta, intervalos de confianza y política de multiplicidad predefinida. No se eligió todavía Holm ni otra regla operativa.
- **No aplica a B3:** trampa de todas las categorías dummy con constante y AME de modelos no lineales. B3 es lineal en parámetros con funciones bisagra conocidas una vez fijados los umbrales.
- [ ] Interpretar γ en puntos porcentuales de **log-rendimiento** por 100 nT de exceso; β por un punto porcentual de SPY. No aplicar automáticamente `exp(b)−1` a estas pendientes.
- [ ] Comparar modelos con la misma dependiente/muestra; no seleccionar umbrales por R² o significancia.

## 5. Hay al menos una verificación independiente

- [x] Integración actual: dos implementaciones físicas sobre todos los intervalos únicos, extremos/horas Dst del catálogo y pruebas adversariales de unión. Geometría contrastada con pseudoinversa independiente y certificados racionales; huellas, conservación y repetición de productos registradas localmente.

- [x] **Física histórica:** Dst OMNI contra WDC de Kioto vía SpaceWeatherLive; cuaderno 01, tabla 2, y cuaderno 03, tabla 13. Doce días con Dst final: diferencia 0 nT; cuatro de 2024 con Dst provisional: diferencias −4 a +12 nT, según el registro físico.
- [x] **Física histórica por dos vías:** Spearman manual frente a `DataFrame.corr(method="spearman")`, diferencia máxima < 1e−12 (cuaderno 03, §12); faltantes frente a `verificar_omni_eventos.py` y 5,520 horas de ventanas coincidentes con la continua (§13). Esa intersección no es el total de 5,928 horas de las 28 ventanas.
- [x] **Documental actual:** conteos/percentiles de los 19 episodios verificados directamente en CSV, sin regenerar tablas ni ejecutar scripts analíticos.
- [ ] **Econométrica futura:** MCO contra implementación independiente o identidad algebraica (residuos suman cero y son ortogonales a todas las columnas del diseño dentro de tolerancia). No aplica una comprobación de AR/CAR de ventanas.

## 6. Los signos y las magnitudes tienen sentido

- [x] Hipótesis y unidades fijadas documentalmente antes de estimar: contrastes bilaterales, sin imponer signo negativo. Costos, expectativas o demanda de mitigación pueden alterar el signo.
- [x] Magnitudes físicas registradas: continua Dst −422 a +77 nT y AE 3 a 2,597 nT; ventanas incluyen Dst −589 nT en marzo de 1989, fuera de la serie continua (tabla 18).
- [ ] Comparar estimaciones y magnitudes con mecanismos/literatura y explicar discrepancias, precisión y límites. No hay resultados financieros estimados que interpretar todavía.
- [ ] Reportar principal y cuatro sensibilidades de un umbral a la vez, sin escoger el resultado más significativo. Un coeficiente no distinguible de cero no prueba ausencia de efecto económicamente relevante.

## 7. El uso de IA está documentado

- [x] README declara usos de IA; la armonización previa y esta integración con Codex quedan registradas en [bitácora](docs/bitacora_investigacion.md).
- [ ] Cada integrante confirma bibliografía contra la fuente real. Conservar estados parciales del [registro empresarial](docs/investigacion_empresas_candidatas/investigacion_inicial/reference-verification.md); esta revisión local no reconsultó enlaces externos ni certificó todas las referencias.
- [ ] Cada integrante confirma procedencia de sus cifras. Los conteos y diagnósticos actuales salen de código reproducible sobre datos locales, con manifiestos y huellas; no son estimaciones econométricas.
- [ ] Cada integrante puede explicar el código y las decisiones entregadas; confirmación personal pendiente.
