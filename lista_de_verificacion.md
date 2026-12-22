# Lista de verificación antes de entregar — B3

Adaptación de `Clase_15_CodigoAsistidoPorIA/05_Reproducibilidad/lista_de_verificacion.md`, actualizada el **22 de diciembre de 2026 (UTC−6)** para la integración estudiantil sobre `feat/final-report`, base `f85cb59`. Referencias vigentes: [ficha](ficha_especificacion.md) y [HTML](docs/especificacion_metodologica_final.html). Conserva los siete apartados de la materia.

- `[x]` = comprobado; se identifica la evidencia y, si corresponde, su ejecución histórica.
- `[ ]` = pendiente; incluye comprobaciones posteriores a sincronización/estimación, aún no ejecutadas.
- **No aplica a B3** = requisito de otro diseño, sin presentarlo como prueba realizada.

El 22 de diciembre se repitió el flujo definitivo completo en otra computadora, con el entorno instalado desde cero; véase la [guía](docs/reproducibilidad_entrega_final.md#prueba-en-otra-computadora). Las demás marcas de ejecución se refieren a los comprobantes de cada etapa. El cierre de umbrales, inferencia y bloques se registró antes de estimar; resultados y verificaciones en `datos/bursatiles/procesados_locales/estimacion_b3/`.

## 1. El cuaderno corre

- [x] **Ejecución física histórica:** cuadernos 01, 02 y 03 con *Restart & Run All* el 20 dic, celdas en orden y 0 errores, según el registro incorporado de master (`82508fa`). No es una nueva ejecución de esta intervención ni un modelo financiero.
- [x] La corrida física completa registrada acredita que ninguna celda dependió de variables borradas en aquella versión.
- [x] Rutas físicas relativas documentadas: cuadernos con `RAIZ`, scripts con `Path(__file__)` (comprobación previa incorporada de master).
- [x] Insumos físicos en `datos/`; adquisición financiera y registro disponibles en esta rama. El [manifiesto de selección](resultados/seleccion_b3_validacion.json) registra 28 adquisiciones/56 originales verificados; los precios locales no se versionan. Esto no acredita reproducción financiera desde una copia pública limpia.
- [x] Reproducción completa, desde los originales financieros autorizados, en un entorno instalado desde cero y en otra computadora: 102 pruebas aprobadas y productos coincidentes. [Alcance](docs/reproducibilidad_entrega_final.md#prueba-en-otra-computadora).
- [ ] Anexar el documento de permiso anunciado, conservando la confirmación previa.
- [x] Base sincronizada ejecutada y validada, junto con cuadernos físico definitivo y conjunto; resultados/procedencia en [procedimiento](docs/diagnostico_conjunto_b3.md). Las plantillas quedan sin salidas y los derivados financieros, locales.
- [x] Estimación y ejecución: 72 especificaciones, plantilla `codigo/06_estimacion_b3.ipynb` sin salidas y ejecución local; fórmulas y reproducción en [procedimiento](docs/estimacion_b3.md).

## 2. El ambiente está declarado

- [x] `requirements.txt` registra las 74 versiones exactas del entorno definitivo (Python 3.10.12), incluida `yfinance==0.2.64`. Los entornos históricos y su correspondencia están en [entornos/](entornos/README.md).
- [x] Python 3.11.9 es el entorno físico histórico documentado en la [guía](docs/reproducibilidad_entrega_final.md). La selección B3 registra Python 3.10.12, pandas 2.1.1 y NumPy 1.26.0 en su manifiesto: son ejecuciones distintas, no un único entorno ya certificado.
- [x] Semillas físicas históricas: `default_rng(2026)` para permutaciones y `default_rng(2027)` para bootstrap del cuaderno 03. B3 no adopta el placebo ni su semilla del diseño anterior.
- [x] Entorno efectivo de sincronización registrado en manifiestos y `entornos/requirements-conjunta-b3.txt`: Python 3.10.12, pandas 2.1.1 y NumPy 1.26.0, sin cambios de dependencias. El calendario no se reconstruye; se usa el contrato financiero certificado.
- [x] Entorno efectivo de estimación: Python 3.10.12 y versiones instaladas en manifiesto; statsmodels 0.14.1, `entornos/requirements-estimacion-b3.txt`.

## 3. Los datos son los que se cree

- [x] [Tabla 16](resultados/tabla_16_serie_continua_dst_ae.csv): **250,560 horas por índice**, 0 horas faltantes, 0 duplicados y 0 códigos de faltante en Dst/AE; cobertura 1998-01-01–2026-08-01 23 UTC. Códigos: Dst 99999, AE 9999. Completitud no implica calidad uniforme: Dst provisional y AE *quick look* desde 2021.
- [x] Faltantes físicos documentados en cuadernos 01–03, tablas 1, 3, 14 y 15. El AE 999 nT revisado es real, no el código 9999.
- [x] Universo cerrado: PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB, con recortes de la [selección](docs/seleccion_universo_b3.md), sin panel balanceado y SPY ajustado único.
- [x] Revisión documental independiente de tablas [18](resultados/tabla_18_catalogo_episodios.csv) y [19](resultados/tabla_19_empresa_episodio_b3.csv): filtrar `episodio_relevante_cubierto_b3=si`, deduplicar `id_episodio` y unir extremos del catálogo da 82 vínculos y 19 episodios únicos. Percentiles lineales 10/25/50: −Dst 201.6/215/237 nT y AE 1182.2/1503/1664 nT. Cobertura estricta Dst −50/−100/−200: 19/18/17 de 19; AE 500/1000/1500: 19/19/14 de 19. Son extremos de ventanas documentales, sin validación predictiva ni definitiva de umbrales.
- [x] Suma independiente de pares en el inventario de seleccionadas: **47,230 potenciales**. Fechas civiles y disponibilidad cercana no certifican observaciones sincronizadas ni independencia estadística.
- [x] Precios, fórmula de rendimientos y extremos/tramos revalidados; pruebas financieras reconstruyen desde originales, sin duplicar split GSAT ni cruzar CEG. No se rellenan precios ni puentean huecos; la señal GSAT de posible arrastre se conserva.
- [x] Cierres UTC del contrato auditado conservados; duración y cobertura completa contrastadas por dos agregaciones físicas. 47,220 filas, 7,185 intervalos únicos, sin horas parciales/faltantes; diez exclusiones financieras conocidas, sin pérdidas nuevas.
- [x] N y huella de claves iguales en M0/MD/MA/MDA y cuatro sensibilidades: 47,220 filas totales y ocho especificaciones por empresa; evidencia `muestra_modelos.csv`.
- [x] Soporte, cuatro regímenes, variación ortogonal de regresores, bloques, concentración, duración y RTX/EXC diagnosticados en nueve configuraciones, sin usar la dependiente.
- [x] D100/A1000 definitivos y cuatro sensibilidades congelados antes de estimar; justificación documental/física, variación separable, multicolinealidad y concentración en el procedimiento y `cierre_previo.json`.
- **No aplica a B3:** codificación de grupos de tratamiento, día 0, ventanas AR/CAR o exigencia de panel balanceado. Los cuatro regímenes derivan de bisagras, no de dummies de categorías a estimar.

## 4. El estimador es el que se quería

- [x] Especificación acordada: una ecuación MCO por empresa sobre toda la serie elegible, constante, SPY y dos bisagras aditivas; parámetros constantes. Sin interacción, rezagos, agravamiento/recuperación ni controles macroeconómicos adicionales.
- [x] Diseño completo con constante/SPY/bisagras: rango algebraico certificado, SVD/rango numérico, correlaciones/VIF y condición con escalas comparables; activaciones y variabilidad separable documentadas localmente. La etapa de estimación posterior reutiliza este diseño.
- [x] MCO QR/SVD y statsmodels contrastados; ortogonalidad y suma de residuos verificadas dentro de tolerancia.
- [x] Leverage de X y concentración en intervalos/bloques calculados sin la dependiente; no equivalen a influencia sobre coeficientes estimados.
- [x] Distribución, QQ, evolución, ACF de residuos/cuadrados, Koenker–BP/BG5/ARCH5, dependencia contemporánea con N por pareja, leverage/Cook/DFFITS/DFBETAS y exclusiones individuales de bloques preseleccionados por Z². Sin descartar filas principales ni validar exogeneidad por pruebas residuales.
- [x] HAC Bartlett L=5 sesiones originales y corrección n/(n-p), sin comprimir huecos; HAC10/20 y HC1 complementarios. Simetría/PSD; HAC contiguo estándar y dos referencias sintéticas independientes con huecos. Límites temporales/transversales y pocos bloques documentados.
- [x] z bilaterales, IC marginales 95% y Wald chi² asintóticos. Holm al 5% sobre 18 contrastes físicos MDA principal; familia secundaria separada de nueve Wald. IC marginales sin ajuste simultáneo; MD/MA/sensibilidades complementarios.
- **No aplica a B3:** trampa de todas las categorías dummy con constante y AME de modelos no lineales. B3 es lineal en parámetros con funciones bisagra conocidas una vez fijados los umbrales.
- [x] Gamma en pp de log-rendimiento por 100 nT de exceso, beta por un pp de SPY; sin aplicar exp(b)-1. Reporte distingue magnitud, precisión, significancia y robustez.
- [x] Comparación descriptiva de los cuatro modelos y sensibilidades con idéntica muestra; sin selección por ajuste/significancia.

## 5. Hay al menos una verificación independiente

- [x] Integración actual: dos implementaciones físicas sobre todos los intervalos únicos, extremos/horas Dst del catálogo y pruebas adversariales de unión. Geometría contrastada con pseudoinversa independiente y certificados racionales; huellas, conservación y repetición de productos registradas localmente.

- [x] **Física histórica:** Dst OMNI contra WDC de Kioto vía SpaceWeatherLive; cuaderno 01, tabla 2, y cuaderno 03, tabla 13. Doce días con Dst final: diferencia 0 nT; cuatro de 2024 con Dst provisional: diferencias −4 a +12 nT, según el registro físico.
- [x] **Física histórica por dos vías:** Spearman manual frente a `DataFrame.corr(method="spearman")`, diferencia máxima < 1e−12 (cuaderno 03, §12); faltantes frente a `verificar_omni_eventos.py` y 5,520 horas de ventanas coincidentes con la continua (§13). Esa intersección no es el total de 5,928 horas de las 28 ventanas.
- [x] **Documental actual:** conteos/percentiles de los 19 episodios verificados directamente en CSV, sin regenerar tablas ni ejecutar scripts analíticos.
- [x] **Econométrica ejecutada:** QR frente a SVD, statsmodels y ortogonalidad; HAC/HC1 estándar, casos sintéticos irregulares y simetría/PSD. Tablas de verificación y pruebas locales.

## 6. Los signos y las magnitudes tienen sentido

- [x] Hipótesis y unidades fijadas documentalmente antes de estimar: contrastes bilaterales, sin imponer signo negativo. Costos, expectativas o demanda de mitigación pueden alterar el signo.
- [x] Magnitudes físicas registradas: continua Dst −422 a +77 nT y AE 3 a 2,597 nT; ventanas incluyen Dst −589 nT en marzo de 1989, fuera de la serie continua (tabla 18).
- [x] Magnitudes, signos e incertidumbre interpretados como asociaciones condicionadas; reservas sobre mecanismos, mezcla de negocios, soporte RTX/EXC y alternativas del HTML. No se realizó una nueva revisión externa de literatura.
- [x] Principal y cuatro sensibilidades, HAC10/20/HC1 y 41 exclusiones individuales de bloques; resultados complementarios, sin escoger configuración favorable.

## 7. El uso de IA está documentado

- [x] README declara usos de IA; la armonización previa y esta integración con Codex quedan registradas en [bitácora](docs/bitacora_investigacion.md).
- [x] Marco (Marcos Mata Rodriguez) confirmó la revisión bibliográfica, su aprobación de la declaratoria conjunta de IA y su comprensión del proyecto, según la confirmación aportada por el usuario para este cierre. El [registro empresarial](docs/investigacion_empresas_candidatas/investigacion_inicial/reference-verification.md) conserva sus estados históricos; no se sustituyen por una nueva consulta técnica de las fuentes.
- [x] Luis revisó y aprobó el desarrollo narrativo y metodológico del reporte, según la confirmación aportada por el usuario.
- [x] Procedencia técnica de las cifras del reporte/README cotejada con productos originales e índice de evidencia; corrección y alcance en el [cierre](docs/cierre_entrega_estudiantes.md). No constituye una confirmación personal adicional de cada integrante.
- [x] Declaratoria conjunta de IA y contribuciones estudiantiles integradas en el README, conservando su texto.
- [ ] Confirmación explícita de Luis sobre la declaratoria conjunta de IA y su capacidad de explicar el código; no se infiere de su aprobación narrativa/metodológica. Ratificación final de ambos del conjunto integrado y sus contribuciones.

## Evidencia de la etapa de estimación

- [x] Integridad de los 350 archivos previos de datos/resultados y de las huellas de manifiestos físicos/conjuntos; originales y resultados previos preservados.
- [x] Suites físicas, financieras, integración y estimación ejecutadas; logs y conteos en `estimacion_b3/validacion_final.json` local.
- [x] Segunda corrida en salida separada y comparación de huellas de tablas, figuras y reporte; ejecución de notebook completa y plantilla sin salidas.
- [x] Resultados numéricos, manifiestos y notebook ejecutado en almacenamiento local ignorado por Git. Sin commits ni push.

La revisión humana tiene las confirmaciones parciales anteriores; siguen pendientes la ratificación final del conjunto integrado y anexar el documento de permiso anunciado. Las
marcas anteriores acreditan comprobaciones técnicas, sin demostrar exogeneidad,
causalidad ni suficiencia de episodios físicos independientes.


## Preparación de evidencia para entrega · 21 dic 2026

- [x] Base y rama verificadas contra GitHub; origen público y colecciones financieras completas ignoradas.
- [x] [Índice técnico](docs/evidencia_reporte_final.md), inventario local, tablas/figuras principales y complementarios con procedencia generados por código.
- [x] Copia nueva sin procesados financieros locales iniciales: reconstrucción definitiva y 102 pruebas; 96/97 productos idénticos por SHA, diferencia documental explicada.
- [x] Verificación alternativa HAC sobre muestras reales, reconstrucción desde originales, Holm y calendario; máximos/tolerancias en el informe local de auditoría.
- [x] Una fuente documental histórica discrepante explicada y recuperada desde Git; manifiestos anteriores preservados.
- [x] Requisitos exactos B3 separados de los entornos históricos y candidato local de entrega preparados.
- [ ] Historial íntegro sin derivados previos: reproducir provisionales con su versión certificada. Se reutilizaron referencias provisionales versionadas para comparación; no se marca esta exigencia como cumplida.
- [x] Instalación desde cero y ejecución del flujo definitivo completo en otra computadora (Linux, Python 3.10.12). [Alcance](docs/reproducibilidad_entrega_final.md#prueba-en-otra-computadora).
- [x] Reporte académico y README estudiantiles integrados; revisión de cifras y rutas documentada en el cierre vigente.
- [x] Figuras editoriales del PR #6 seleccionadas; productos y manifiestos históricos conservados.
- [x] Transferencia al repositorio privado completada; [registro](resultados/reporte_final/auditoria/transferencia_privada_20261222/LEER_TRANSFERENCIA.md).
- [x] Preparación de reproducción adaptada para un clon privado con procesados congelados y verificada con archivos sintéticos; no se ejecutó el análisis.
- [x] Los 56 originales de precios y los 150 productos procesados están en el repositorio privado (`d3b52b3`); huellas y enlaces comprobados desde un clon nuevo.
- [ ] Coordinación de acceso/recepción con el profesor y anexo documental del permiso ya declarado.
- [ ] Ratificaciones personales restantes, descritas en el apartado 7; conservar las confirmaciones ya aportadas.

Los logs, notebooks ejecutados, huellas y límites están en `resultados/entrega_final_local/`. No se realizaron commits ni push.
