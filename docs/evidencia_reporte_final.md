# Índice técnico para el reporte final B3

> **Estado al 22 de diciembre de 2026:** [reporte estudiantil](reporte_final.md) y README integrados para revisión. Las cifras se cotejaron con los CSV y comprobantes congelados; la [corrección de redondeo y el alcance](cierre_entrega_estudiantes.md) quedan registrados. Las rutas L siguen siendo locales y los destinos privados siguen pendientes. Los estados «reporte pendiente» y la consulta pública del texto siguiente son antecedentes históricos.

> **Actualización de cierre académico:** [fe de erratas de CTRL-2001-11-24](fe_erratas_CTRL-2001-11-24.md), [figuras editoriales y mapa de rutas](preparacion_reporte_final.md) y [revisión técnica del candidato](cierre_academico.md). La clasificación de control para ese episodio es histórica y no acredita ausencia de afectación. Las rutas L siguientes conservan su procedencia local; el mapa nuevo define sus destinos privados. No se modifica B3.

Preparación del 21 de diciembre de 2026, UTC−6, sobre `feat/final-delivery`.
Base: `9afa08bf5613fff223ff6b7fddd7492b49dbf630`, coincidente con `master`
local y remoto después de integrar la estimación. No se modifica la especificación,
la muestra ni los productos anteriores. Este documento sirve para localizar y
auditar evidencia; el reporte académico sigue pendiente.

Se consultaron la [guía oficial](https://github.com/benjov/Econometria-I-2026/blob/main/Proyecto_Final/README.md),
la [rúbrica](https://github.com/benjov/Econometria-I-2026/blob/main/Proyecto_Final/RUBRICA.md)
y el [README de la plantilla](https://github.com/benjov/Econometria-I-2026/blob/main/Proyecto_Final/plantilla/README.md).
Sus identificadores y la consulta de visibilidad están registrados en
`resultados/entrega_final_local/auditoria/consulta_github.json`.
GitHub confirma visibilidad **pública**; por eso la colección completa permanece
local, ignorada por Git. Las rutas locales de este índice no estarán disponibles
en un clon público. La incorporación posterior debe hacerse en el repositorio
privado autorizado, sin publicar esos archivos en el origen público.

## Entradas para redactar y comprobar afirmaciones

Todas las rutas siguientes son relativas a la raíz. Abreviaturas:

- `E = datos/bursatiles/procesados_locales/estimacion_b3/`.
- `C = datos/bursatiles/procesados_locales/conjunta_b3/`.
- `F = resultados/fisica_b3/definitivo/`.
- `L = resultados/entrega_final_local/`.

El [inventario local completo](../resultados/entrega_final_local/inventario_evidencia.csv)
registra nombre, significado, unidades, ruta exacta, generador, configuración,
procedencia, condición de reproducción, SHA-256 y columnas de cada producto.
`L/afirmaciones_cuantitativas.json` deriva sus cifras de CSV ejecutados: tamaño
de muestra, número de especificaciones, familias/rechazos Holm y filas EXC.
Cada bloque del JSON identifica sus fuentes. No usar cifras de conversaciones.

| Afirmación que debe comprobarse | Evidencia de origen | Generador y comprobación |
|---|---|---|
| Universo empresarial, identidad, tramos y exclusiones | `docs/investigacion_empresas_candidatas/empresas_candidatas.csv`; `resultados/seleccion_b3_resumen.md`; `resultados/seleccion_b3_validacion.json` | `codigo/financiero/seleccionar_universo_b3.py`, criterios congelados en `criterios_seleccion_b3.py`; inventario idéntico en la copia nueva |
| Episodios documentados y su relación con las empresas | `resultados/tabla_18_catalogo_episodios.csv`; `resultados/tabla_19_empresa_episodio_b3.csv`; `F/tabla_b3d_10_episodios_documentales_e_intervalos.csv`; `F/tabla_b3d_11_episodios_representados_por_umbral.csv` | `construir_eventos.py`, `construir_catalogo.py`, selección y cuaderno físico; documentación histórica conservada, sin nueva investigación bibliográfica |
| Muestra y sincronización definitiva | `resultados/financiero/cobertura_b3.csv`, `intervalos_elegibles_b3.csv`, `exclusiones_intervalos_b3.csv`, `calendario_sesiones_utc.csv`; `C/base_econometrica_b3.csv`; `E/muestra_modelos.csv` | `procesar_finanzas.py`, `fisica_b3.py`, `conjunta_b3.py`; cuatro claves, cardinalidad uno a uno, rendimientos desde originales y huella constante de muestra |
| Soporte de umbrales, duración y concentración | `F/tabla_b3d_03_distribucion_intensidades.csv` a `tabla_b3d_09_variabilidad_por_regimen.csv`; `F/distribucion_activacion_por_duracion.csv`; `C/concentracion.csv`, `bloques.csv` | Cuadernos 04/05 y módulos físicos/conjuntos; nueve combinaciones de soporte, bloques 0/1; no son nuevas especificaciones econométricas |
| Multicolinealidad e identificabilidad del diseño | `C/diseno.csv`, `variacion_vif.csv`, `correlaciones.csv`, `leverage_top5_principal.csv` | `conjunta_b3.py`: menor racional, SVD, condición comparable, VIF con SPY y variación ortogonal; distinguir de la tabla física con sólo dos regresores |
| M0/MD/MA/MDA y muestra compartida | `E/coeficientes_todos.csv`, `comparacion_modelos.csv`, `muestra_modelos.csv` | `estimacion_b3.py`, `ejecutar_estimacion_b3.py`; sin cambiar tramos o eliminar extremos |
| Coeficientes, incertidumbre e inferencia individual | `E/coeficientes_principales.csv`, `contrastes_fisicos_holm.csv` | Principal MDA D100/A1000 HAC5; IC normales marginales 95%; Holm de 18 contrastes físicos, sin ajustar alpha/beta en esa familia |
| Inferencia conjunta | `E/wald_conjunto_holm.csv`, `wald_complementarios.csv` | Wald de dos restricciones; familia secundaria Holm de nueve pruebas; no equivale al contraste individual |
| Ajuste e incremento frente a M0 | `E/comparacion_modelos.csv`; `L/principal/tabla_06_ajuste_incremental.csv` | Restas de R²/R² ajustado existentes, por empresa; RMSE/AIC/BIC descriptivos, sin selección por ajuste |
| Sensibilidad de EXC y de las otras empresas | `E/sensibilidad_umbrales.csv`, `sensibilidad_inferencia.csv`, `estabilidad.csv`; tabla principal 07 | Cuatro cambios de un umbral y HC1/HAC10/20 ya especificados; no convertir una sensibilidad favorable en hallazgo principal |
| Influencia y exclusiones de bloques | `E/residuos_influencia.csv`, `top_influencia.csv`, `bloques_preseleccionados.csv`, `exclusiones_bloques.csv`, `cierre_previo.json` | Diagnósticos existentes; selección previa por Z² conservada; exclusiones individuales, sin acumularlas ni modificar la muestra principal |
| Residuos y dependencia transversal | `E/resumen_residuos.csv`, `pruebas_residuos.csv`, `acf_residuos.csv`, `residuos_anuales.csv`, `dependencia_contemporanea.csv` | `diagnosticos_estimacion_b3.py`; N auxiliares, pares efectivos y fechas comunes; no confundir diagnósticos con pruebas confirmatorias |

## Colección principal

Generada por `codigo/preparar_evidencia_final.py tablas`, leyendo exclusivamente
salidas existentes. [Vista de todas las tablas](../resultados/entrega_final_local/principal/tablas_principales.md)
y `L/principal/procedencia_tablas.json` conservan fuentes y operaciones de
presentación. Los CSV mantienen 17 cifras significativas; la vista Markdown
redondea para lectura.

| Archivo en `L/principal/` | Uso y unidades |
|---|---|
| `tabla_01_muestra_empresa.csv` | Fechas, intervalos potenciales/elegibles, exclusiones y horas físicas por empresa |
| `tabla_02_soporte_umbrales.csv` | Activaciones y cuatro regímenes del principal; umbrales en nT, conteos de intervalos |
| `tabla_03_coeficientes_ic.csv` | MDA/HAC5: alpha en pp, beta en pp/pp, gamma y sus SE/IC en pp por 100 nT de exceso |
| `tabla_04_p_nominal_holm.csv` | p nominales y Holm individual; familia principal |
| `tabla_05_wald_conjunto.csv` | Wald conjunto, dos grados de libertad y Holm secundario |
| `tabla_06_ajuste_incremental.csv` | R²/R² ajustado e incrementos adimensionales; RMSE en pp |
| `tabla_07_sensibilidad_EXC.csv` | Magnitudes, SE, IC marginales y p nominales complementarios de EXC |
| `tabla_08_diagnosticos_residuales.csv` | Distribución residual en pp y p auxiliares; sin corrección Holm confirmatoria |

`L/principal/figuras/` contiene copias binarias de ocho gráficos existentes:
`coeficientes_principales.png`, `sensibilidad_umbrales.png`,
`sensibilidad_covarianzas.png`, `residuos_EXC.png`,
`dependencia_contemporanea.png`,
`fig_b3d_03_regimenes_nueve_combinaciones.png`,
`fig_b3d_04_bloques_por_empresa.png` y
`fig_b3d_05_dispersion_regimenes_principal.png`.
`procedencia_figuras.json` enlaza cada copia con su original y huella.
Los títulos y unidades originales se conservan. Los IC dibujados son marginales,
no simultáneos después de Holm.

## Respaldo y verificaciones

`L/complementarios/` conserva copias auditadas en `estimacion/`, `conjunta/`,
`fisica_definitiva/` y `financiero/`. Incluye todas las empresas, sensibilidades,
influencia, exclusiones, ACF, dependencia, figuras y manifiestos pertinentes.
Los originales y manifiestos de origen permanecen en sus rutas anteriores.

`L/auditoria/verificacion_independiente.md` y `.json` consolidan máximos,
tolerancias, métodos y alcance. `hac_independiente_muestra_real.csv` añade una
referencia de las muestras MDA reales: coeficientes por SVD de statsmodels,
pseudoinversa y pares a distancia de sesiones mediante diccionario, sin importar
el estimador ni la búsqueda de pares HAC B3. Se contrasta con las covarianzas
guardadas HC1/HAC5/HAC10/HAC20. Las pruebas existentes conservan los dos
contrastes sintéticos independientes para huecos.

También se reconstruyen rendimientos desde precios originales, se comprueba Holm
con statsmodels, se recopilan QR/SVD, ortogonalidad, suma residual, simetría/PSD y
agregación física por dos implementaciones. `calendario_contraste_independiente.csv`
y `.json` registran el contraste con PMC y sus diferencias históricas, sin
modificar el calendario ni atribuir al calendario NYSE la certificación de AMEX.

Una segunda ejecución del mismo código acredita repetibilidad; las implementaciones
alternativas y las identidades acreditan verificación numérica. Ninguna de ellas
comprueba exogeneidad, causalidad o independencia entre empresas.

## Reproducción y discrepancias que deben acompañar la evidencia

Consultar [procedimiento externo](reproducibilidad_entrega_final.md) y
`L/reproduccion_certificada/ejecucion.json`, que registra cada comando, versión,
retorno, log y tiempo. El nombre de la carpeta no certifica el flujo histórico
completo: falta el entorno provisional 4.13.1 y no se probó instalar en otra
máquina. `comparacion_productos.json` distingue igualdad binaria de diferencias
de contenido y de presentación. El intento anterior limitado por sockets queda
conservado en `L/reproduccion/`.

La auditoría inicial detectó una huella documental histórica desactualizada en
`resultados/seleccion_b3_validacion.json`: su fuente de criterios corresponde a
`34fc3f8`, antes de la ampliación documental de `78eae59`. En `L/auditoria/`
se conservan la fuente histórica, el diff y
`explicacion_discrepancia_documental.json`. No se reescribe el manifiesto antiguo.
La copia nueva regenera la selección con los criterios congelados y exige
identidad del inventario empresarial.

`integridad_inicial.json` y `integridad_final.json` documentan la conservación de
los archivos anteriores; `documentacion_base/` conserva los documentos antes de
añadir las notas de esta intervención. No se modifican las declaraciones
personales de IA, contribuciones o verificación bibliográfica.

## Pendientes para la entrega

- Incorporar originales/metadatos y resultados sólo después de verificar un
  repositorio privado autorizado. El candidato local está en
  `L/paquete_privado/`; `L/manifiesto_paquete_privado.json` enumera sus archivos.
- Resolver la reproducción histórica estricta de provisionales en su entorno
  certificado, sin sustituir versiones. La prueba definitiva usa esos productos
  versionados únicamente como referencias de comparación, por lo que no cumple
  todavía una ejecución integral sin ningún derivado previo.
- Instalar y probar los entornos aislados en una máquina limpia; la prueba actual
  usa otra carpeta en la misma máquina y los paquetes ya disponibles.
- Redactar el reporte y actualizar después el README de entrega; revisar con el
  equipo unidades, incertidumbre, soporte y límites de interpretación.
- Cada integrante completa sus declaraciones, contribuciones y verificaciones
  bibliográficas. Conservar las confirmaciones y anexos de permiso existentes.
- La rúbrica consultada pide una liga pública y fija el 20 de diciembre de 2026;
  la instrucción de esta entrega requiere un repositorio privado. Coordinar con
  el profesor acceso y recepción; esta preparación no envía mensajes ni presume
  aceptación de una fecha o modalidad distinta.
