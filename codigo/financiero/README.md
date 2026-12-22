# Línea empresarial y financiera

## Procesamiento financiero implementado (20 de diciembre de 2026)

La [documentación operativa](PROCESAMIENTO_B3.md) describe validación, calendarios UTC, rendimientos y diagnóstico de las nueve empresas y SPY. El [reporte de ejecución](../../resultados/financiero/reporte_validacion_b3.md) registra **47,220 intervalos elegibles**: diez menos que los 47,230 pares previos por el cierre SPY/AMEX pendiente de certificar el 2005-06-01. Las 56 huellas originales coinciden. Se conservan selección, recortes y metodología; no se ejecuta ni modifica la línea física.

```bash
python3 -m codigo.financiero.procesar_finanzas
python3 -m codigo.financiero.ejecutar_notebook
python3 -m unittest discover -s codigo/financiero -p 'test_*.py' -v
```

Tabla de intervalos para la agregación física: [`resultados/financiero/intervalos_elegibles_b3.csv`](../../resultados/financiero/intervalos_elegibles_b3.csv), con exactamente las cuatro columnas acordadas y sin precios/rendimientos. La base financiera, tablas, figuras y notebook ejecutado se guardan en **`datos/bursatiles/procesados_locales/`**, excluida de Git. La [plantilla del notebook](04_diagnostico_financiero_b3.ipynb) se versiona sin salidas. No se descargan series ni se estima B3. Dependencias propias: [requirements-procesamiento.txt](../../entornos/requirements-procesamiento.txt), sin alterar el entorno físico.

**Las referencias a procesamiento pendiente que siguen describen el estado anterior a esta implementación.** La sincronización física, umbrales definitivos, estimación y diagnósticos de residuos siguen pendientes.

**Especificación y próxima etapa:** el [HTML B3](../../docs/especificacion_metodologica_final.html) es la referencia extensa y la [ficha](../../ficha_especificacion.md) su síntesis. La implementación pendiente se organiza en el [itinerario](../../docs/itinerario.md); los comandos siguientes documentan herramientas existentes y no indican que esta intervención documental las haya ejecutado.

## Selección B3 vigente (20 de diciembre de 2026)

[`seleccionar_universo_b3.py`](seleccionar_universo_b3.py) reutiliza evaluaciones y originales, sin red, y amplía `empresas_candidatas.csv` sin cambiar sus 18 campos anteriores. Las decisiones documentales están en [`criterios_seleccion_b3.py`](criterios_seleccion_b3.py); los precios sólo comprueban disponibilidad, positividad y pares consecutivos, sin calcular retornos. Se seleccionan PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB con SPY ajustado único, conservando todos sus recortes. B3 utiliza una ecuación MCO por empresa, parámetros constantes, log-rendimientos porcentuales ajustados y mínimo Dst/máximo AE por intervalo cierre a cierre UTC, con activación independiente por bisagras. Se aprovecha toda la serie elegible sin panel balanceado; sin interacción, rezagos, agravamiento/recuperación ni controles macroeconómicos adicionales. Fundamento, diccionario y límites: [selección documentada](../../docs/seleccion_universo_b3.md).

```bash
python3 codigo/financiero/seleccionar_universo_b3.py
# Comparación sin sobrescribir las salidas vigentes:
python3 codigo/financiero/seleccionar_universo_b3.py --directorio-salida /tmp/revision_b3
```

Requiere originales locales verificables, pandas y NumPy; no agrega dependencias ni instala calendarios. Produce `resultados/tabla_19_empresa_episodio_b3.csv`, `seleccion_b3_resumen.md` y `seleccion_b3_validacion.json`. Las 56 huellas se verifican antes y después. Los conteos por episodio usan los soportes documentales existentes, sin definir ventanas econométricas. Las alternativas, benchmarks pendientes y planes previos que siguen quedan como historial, no como tareas para avanzar con B3.

Los 47,230 pares potenciales y la cobertura de 19 episodios usan fechas civiles/soportes documentales; no son observaciones sincronizadas, exposiciones independientes ni validación de umbrales. La sincronización requiere calendarios, cierres efectivos UTC, horario de verano y sesiones abreviadas. La tabla 16 registra 250,560 horas por índice sin faltantes, duplicados ni códigos de faltante, con Dst provisional y AE *quick look* desde 2021. RTX/EXC pueden tener soporte/precisión limitados. SPY no controla todos los factores y puede absorber respuesta común; se estudiarán asociaciones condicionadas, sin causalidad demostrada.

Principales propuestos: Dst −100 nT y AE 1,000 nT; sensibilidad Dst −50/−200 y AE 500/1,500, un umbral a la vez, sin escoger por significancia. Definitivos pendientes del diagnóstico sincronizado. El manifiesto conserva la ejecución original de selección y sus huellas documentales históricas; no se regenera por esta edición de documentación.

## Antecedentes de consolidación, diagnóstico y adquisición

**Las secciones restantes conservan procedimientos y estados de las ejecuciones previas.** Sus benchmarks alternativos, selección pendiente, nuevas adquisiciones o ventanas no son requisitos actuales B3. Las funciones de adquisición siguen documentadas para trazabilidad; esta intervención no descarga ni ejecuta procesamiento.

Aquí se agrupa el código financiero. Al 16 de diciembre de 2026 se implementó y ejecutó el diagnóstico preliminar de los 28 candidatos. Se recuperaron temporalmente 21 series; de ese diagnóstico sólo se conservan resultados de disponibilidad. El 17 de diciembre local / 18 UTC se adquirieron 20 empresas y ocho referencias, tras confirmar el usuario haber obtenido permiso previo. Se conservan las primeras ejecuciones sin adquisición y el error DNS inicial resuelto. La revisión posterior de los originales quedó en la [auditoría de calidad](../../datos/bursatiles/auditoria_calidad.md), acompañada de [fundamentos de tratamiento](../../docs/criterios_tratamiento_datos_financieros.md). El procesamiento sigue pendiente. Los notebooks físicos y `codigo/omni.py` conservan su ubicación.

## Procedimiento de consolidación documental

El [inventario unificado](../../docs/investigacion_empresas_candidatas/empresas_candidatas.csv) se revisa directamente contra las dos investigaciones. Sus [convenciones y decisiones](../../docs/investigacion_empresas_candidatas/README.md) definen identidades históricas, casos no elegibles, campos e identificadores. Por su tamaño y el carácter interpretativo de los vínculos, no se incorpora un script de consolidación. Las equivalencias son decisiones documentales, no reglas derivadas del nombre comercial o ticker.

Para mantenerlo:

1. Revisar las filas empresariales iniciales, las relaciones de `entidades_y_proxies.csv` y las combinaciones de `disponibilidad_financiera.csv`, manteniendo los originales como fuentes independientes.
2. Identificar emisor y tramo bursátil. Consolidar coincidencias de identidad; separar reorganizaciones sin continuidad acreditada. Registrar información desconocida como pendiente y conservar las restricciones por evento.
3. Recuperar mecanismo, relación, sujeto de la clase documental y limitaciones. Añadir referencias con prefijo de investigación, eventos, fuentes y filas originales; no convertir un proveedor o accionista en operador afectado.
4. Guardar el CSV en UTF-8, con coma como delimitador y ` | ` para listas. Revisar que no se pierdan campos entre comillas al editarlo en una hoja de cálculo.
5. Contrastar cobertura de IDs: 14 iniciales y 16 complementarios, tres coincidencias y desdoblamiento de United dan 28 registros. Revisar claves duplicadas, diferencias históricas, eventos y referencias contra los originales; actualizar conteos y documentación si cambia el universo.

## Diagnóstico reproducible

[`verificar_disponibilidad.py`](verificar_disponibilidad.py) lee el inventario empresarial y [`instrumentos_proveedores.csv`](instrumentos_proveedores.csv). Este último explicita símbolo por proveedor, clase/tramo, mercado, moneda, nombres esperados, fechas documentales, fuentes y cotizaciones alternativas. Nunca se interpreta `id_candidato` como ticker. Las identidades históricas sin símbolo confirmado se conservan sin consulta o como sondeos explícitamente tentativos; no se sustituyen por sucesoras.

El script solicita precios diarios temporalmente, verifica metadatos, registra extremos, columnas, número de cierres no nulos, filas vacías y errores por consulta. El conteo usa `Close.notna()` y no certifica validez financiera. Contrasta observaciones alrededor de los episodios del inventario documental, conservando precisión mensual y restricciones por instrumento. No calcula rendimientos, alinea definitivamente eventos ni exporta series.

Dependencias: Python 3.10 o posterior, pandas (ya declarado en el proyecto) y **yfinance 0.2.64**, la versión probada. Las dependencias transitivas las resuelve pip; no se volcó el entorno ni se refactorizaron las dependencias físicas. En un entorno donde pandas ya esté instalado:

```bash
python3 -m pip install yfinance==0.2.64
```

Se inspeccionó la firma/docstring de `yfinance.scrapers.history.PriceHistory.history` instalada y la [documentación oficial](https://ranaroussi.github.io/yfinance/reference/yfinance.price_history.html). Se configuran `auto_adjust=False`, `back_adjust=False`, `actions=True`, `repair=False`, `keepna=True`, `prepost=False`, `rounding=False`, `raise_errors=True`, `interval='1d'` y `timeout=20`. Close y Adj Close se conservan separados durante la consulta; OHLC puede incorporar ajustes por splits de Yahoo. No se garantiza precio original de cinta sin ajustar.

Desde la raíz del repositorio:

Los ejemplos con red describen la interfaz del diagnóstico anterior y se utilizan bajo el permiso previo confirmado por el usuario; ese script no lee el respaldo local del descargador. Para revisiones locales utilice `--solo-cache`, que conserva la evidencia aunque falte la caché.

```bash
# Todos los candidatos; las alternativas no se descargan por defecto.
python3 codigo/financiero/verificar_disponibilidad.py

# Subconjunto; conserva las otras filas del inventario existente.
python3 codigo/financiero/verificar_disponibilidad.py --candidatos DE TRMB ENB

# Regenerar sin red con resultados locales de la consulta anterior.
python3 codigo/financiero/verificar_disponibilidad.py --solo-cache

# Reconsultar una serie, incluidos errores previos; evita repetir todo el lote.
python3 codigo/financiero/verificar_disponibilidad.py --candidatos RTN --refrescar

# Otro periodo/salida y, si se justifica, cotizaciones alternativas.
python3 codigo/financiero/verificar_disponibilidad.py --candidatos FTS --inicio 2016-01-01 --fin 2026-08-01 --alternativas --salida /tmp/diagnostico_fts.csv
```

En Windows puede utilizarse `python` en lugar de `python3`. Las rutas internas se resuelven desde el archivo, por lo que también es posible ejecutarlo con ruta absoluta desde otra carpeta. `--fin` es inclusivo; la API recibe el día siguiente. Para una salida experimental usar `--salida` separado: si cambia el periodo o los parámetros respecto de las filas existentes, el script exige una salida independiente y no modifica el inventario anterior.

Desde Python/Jupyter, con directorio de trabajo en la raíz:

```python
from codigo.financiero.verificar_disponibilidad import diagnosticar, extraer_eventos

filas = diagnosticar(candidatos=["DE", "TRMB"], solo_cache=True,
                    salida="/tmp/diagnostico_notebook.csv")
[(f["id_candidato"], f["primera_observacion"], f["estado_disponibilidad"])
 for f in filas]
```

Se puede usar una ruta relativa portable para `salida` en Windows. Importar el módulo no consulta la red ni escribe archivos: la ejecución está protegida con `if __name__ == '__main__':`. Para consultar de nuevo desde Python: `diagnosticar(candidatos=['DE'], refrescar=True)`.

## Entradas, salidas y caché

| Archivo | Función |
|---|---|
| `docs/investigacion_empresas_candidatas/empresas_candidatas.csv` | Los 28 IDs y fechas/intervalos de eventos; no se modifica. |
| `codigo/financiero/instrumentos_proveedores.csv` | Correspondencias revisables y rutas potenciales: 37 registros, incluidos alternativas y proveedores especializados. |
| `datos/bursatiles/inventario_disponibilidad.csv` | Resultado estructurado sin precios: 37 claves `id_registro` distinguibles. |
| `datos/bursatiles/.cache/` | Resúmenes JSON con fechas de cierres, conteos y metadatos, incluidos errores; caché interna de yfinance, ignorada en Git. |
| `datos/bursatiles/README.md` | Fuentes, acceso/licencias, tabla de los 28 candidatos, estados, hallazgos y plan de adquisición. |

La clave de caché combina esquema, versión yfinance, símbolo y parámetros/periodo. Se reutiliza una consulta compartida (CTP) y se reevalúan las identidades y eventos con el mapa vigente. La caché **no contiene niveles de precios**; tampoco se publica. Errores guardados no se reintentan hasta `--refrescar`. Para cambiar el directorio local se dispone de `--cache RUTA`. `--solo-cache` no usa la red. Si falta la caché, conserva íntegra la fila previa y su fecha; registra `accion_ejecucion=sin_cache`. Si no había evidencia, deja la consulta sin comprobar. Omitir alternativas conserva también sus resultados previos (`omitida`); no reconstruye fechas de cierres a partir del CSV público. Esta opción no requiere importar yfinance.

No se configuraron credenciales ni se extrajeron precios de proveedores especializados. Las rutas CRSP/TMX/QuoteMedia/LSEG quedan como evidencia documental; este script sólo automatiza **Yahoo Finance mediante yfinance**. El proveedor y la biblioteca son entidades diferentes. Una respuesta vacía, metadatos ausentes o el texto «possibly delisted» no prueban inexistencia histórica. El inventario añade `accion_ejecucion` (`consulta_nueva`, `reutilizada`, `omitida`, `sin_cache`, `error_consulta_nueva`) y `fecha_revision`, separados del resultado técnico `estado_consulta` y la fecha de la evidencia `fecha_consulta`. Un error nuevo se registra como evidencia nueva; la omisión no equivale a ese error. Las filas antiguas pueden carecer de los campos nuevos hasta una revisión, sin perder su procedencia. El inventario del 16 de diciembre se mantiene sin regenerar.

La metodología exacta y las condiciones de acceso/uso están en el [README de datos](../../datos/bursatiles/README.md).

## Orden de trabajo y validación

1. Revisar inventario empresarial, fuentes documentales y mapa de instrumentos.
2. Ejecutar o reutilizar el diagnóstico; atender errores, cobertura, identidad y permisos.
3. Acreditar acceso/licencias, tramos y alcance de adquisición para las 20 identidades, sin limitarlo a incidentes propios.
4. Ejecutar el descargador independiente preparado una vez documentado permiso aplicable; conservar datos localmente conforme a su alcance.
5. Consultar la auditoría documentada de calendarios, cobertura y anomalías; completar la corroboración de ajustes y acciones corporativas antes de procesar o explorar.
6. Implementar posteriormente funciones importables de validación y procesamiento a partir de los criterios revisados. No existen todavía `validar_datos.py`, series procesadas ni notebook financiero. Los cocientes diagnósticos de la auditoría no constituyen rendimientos definitivos.

Pruebas sin red:

```bash
python3 -m unittest discover -s codigo/financiero -p 'test_*.py' -v
```

Las ocho pruebas originales cubren fines de semana, precisión mensual, no elegibilidad/continuidad, conexión y restricciones, discrepancia monetaria, filas sin cierre, reutilización de consulta/subconjuntos y caché con fin inclusivo. El diagnóstico real recuperó 21 series; se verificó preliminarmente la identidad de 20. La verificación no sustituye una auditoría de todos los identificadores y cambios bursátiles por fecha.

## Convenciones para el desarrollo posterior

- Implementar adquisición y diagnóstico preferentemente en scripts Python independientes, con funciones importables y un punto de entrada protegido por `if __name__ == "__main__":`.
- Reservar notebooks principalmente para explorar, visualizar, interpretar y comunicar; importar funciones reutilizables sin duplicarlas.
- Construir rutas portables desde la ubicación del archivo o la raíz del proyecto, por ejemplo mediante `pathlib`, con compatibilidad razonable entre Windows y Linux.
- Mantener adquisición y diagnóstico en esta carpeta; incorporar procesamiento y exploración cuando exista trabajo concreto. No crear archivos vacíos, paquetes ni configuración adicional sin necesidad.

`01_exploracion_bursatil.ipynb` sigue siendo un nombre futuro orientativo; no se creó un notebook ni datos procesados.


## Adquisición local preparada

[`descargar_datos.py`](descargar_datos.py) conserva el DataFrame completo de `yfinance.Ticker.history` y sus metadatos: no recorta predecesoras, elimina filas sin cierre, ordena, deduplica, convierte monedas ni calcula rendimientos. Son originales de la interfaz de la biblioteca, **no el cuerpo HTTP bruto anterior al procesamiento de yfinance**. Se escribe CSV UTF-8 con `Date` y offsets horarios; un JSON lateral conserva zona horaria, nombre del índice, metadatos recibidos, parámetros y vínculo con el instrumento. `leer_original` restaura fechas locales y verifica huellas/correspondencia, con lectura de flotantes `round_trip`.

Dependencias: Python 3.10+, pandas y yfinance 0.2.64, ya presentes en [`requirements.txt`](../../requirements.txt). No se añadieron conectores ni dependencias. Importar el módulo no consulta ni escribe. Las rutas por defecto se resuelven desde el archivo; una ruta relativa proporcionada por el usuario se interpreta desde su directorio de ejecución.

[`instrumentos_proveedores.csv`](instrumentos_proveedores.csv) sigue siendo la fuente de símbolos empresariales, sin cambios. Los dos bloques contienen 13 y siete IDs; GAZP y los otros siete históricos no forman parte de este lote. [`referencias_mercado.csv`](referencias_mercado.csv) añade ocho referencias separadas con tipo, moneda, convención, fuentes y cobertura documental; no altera el inventario empresarial. Los límites de identidad son reservas de uso, no prueba de continuidad. La verificación preliminar exige nombre, símbolo, mercado, moneda y el tipo correspondiente (`EQUITY`, `INDEX` o `ETF`).

### Terminal

Desde cualquier directorio, usando la ruta del script que corresponda:

```bash
# Sin respaldo de permiso: registra los 28 casos pendientes, SIN consultar precios.
python3 codigo/financiero/descargar_datos.py

# Selecciones independientes; también quedan pendientes mientras no se acredite permiso.
python3 codigo/financiero/descargar_datos.py --tipo empresas --bloque principal
python3 codigo/financiero/descargar_datos.py --tipo empresas --bloque adicional
python3 codigo/financiero/descargar_datos.py --tipo empresas --candidatos DE ENB CGN
python3 codigo/financiero/descargar_datos.py --tipo benchmarks --referencias SP500 TSX OMXH HSI

# Auditoría local: no añade ejecuciones ni usa red.
python3 codigo/financiero/descargar_datos.py --verificar-registro
```

Argumentos: `--tipo todos|empresas|benchmarks`, `--bloque todos|principal|adicional` (sólo delimita empresas), `--candidatos ID ...`, `--referencias ID ...`, `--inicio` (1997-01-01), `--fin` inclusivo (2026-08-01), `--registro RUTA`, `--destino RUTA`, `--refrescar`, `--autorizacion RUTA` y `--verificar-registro`. Se rechazan selecciones desconocidas/incompatibles y periodos invertidos. Código de salida 1 si queda algún instrumento no adquirido, sin cierres o con error; 0 para un lote íntegramente descargado/reutilizado o una auditoría sin inconsistencias. La primera ejecución sin respaldo terminó con código 1; los lotes posteriores autorizados y las auditorías terminaron con código 0.

### Permiso previo y ejecución autorizada

Las [condiciones revisadas](../../datos/bursatiles/README.md#condiciones-de-acceso-uso-y-almacenamiento-revisadas-el-17-de-diciembre) motivaron la primera ejecución sin adquisición. El usuario confirmó después haber obtenido permiso previo y pidió proceder; se aceptó esa confirmación y se descargaron las series. El respaldo local `.cache/confirmacion_permiso_usuario.json` está marcado como `declaracion_usuario`, con documento por anexar, sin fingir haberlo examinado ni inventar vigencia. Para un documento ya revisado puede utilizarse este esquema:

```json
{
  "proveedor": "Yahoo Finance",
  "fuente_permiso": "Referencia verificable al permiso real y al alcance revisado",
  "automatizacion": true,
  "uso_academico_interno": true,
  "almacenamiento_local": true,
  "vigente_hasta": "AAAA-MM-DD"
}
```

Es un esquema de documentación, no una licencia ni un ejemplo ejecutable válido. No basta la finalidad educativa de yfinance ni una aceptación de riesgo del usuario. El intercambio entre integrantes debe estar cubierto por separado antes de compartir; no se exige autorización de publicación pública. El archivo no contiene credenciales. Para documentos, el programa exige alcance completo y vigencia UTC; para confirmaciones explícitas del usuario, exige tipo, mensaje y fecha de confirmación, sin imponer una fecha de vencimiento que no fue informada. No certifica por sí solo la autenticidad o suficiencia jurídica del permiso. Registra su huella; el expediente real se conserva localmente. No se utiliza este archivo para habilitar automáticamente el diagnóstico antiguo.

La ejecución real utilizó el respaldo de la conversación:

```bash
python3 codigo/financiero/descargar_datos.py --autorizacion datos/bursatiles/.cache/confirmacion_permiso_usuario.json
```

El registro incorpora `autorizacion_tipo` y `autorizacion_documento_pendiente`, además de la huella del respaldo. No se rellenan esos campos retroactivamente en las filas históricas. El documento anunciado por el usuario se relacionará después con la confirmación, conservando las huellas de esta ejecución.

Para un documento revisado o una reconsulta posterior:

```bash
python3 codigo/financiero/descargar_datos.py --tipo empresas --candidatos DE ENB --autorizacion datos/bursatiles/.cache/permiso_yahoo.json
python3 codigo/financiero/descargar_datos.py --tipo benchmarks --autorizacion datos/bursatiles/.cache/permiso_yahoo.json
# Reconsulta explícita: crea otra adquisición, conserva todos los originales previos.
python3 codigo/financiero/descargar_datos.py --tipo empresas --candidatos DE --refrescar --autorizacion datos/bursatiles/.cache/permiso_yahoo.json
```

### Python y funciones importables

Con la raíz del proyecto en el path de Python/notebook:

```python
from codigo.financiero.descargar_datos import descargar, instrumentos, leer_original, verificar_registro

mapa = instrumentos(tipo="empresas", bloque="adicional")
filas = descargar(tipo="empresas", candidatos=["DE"], registro="/tmp/registro_prueba.csv")
# Sin autorización, filas registra no_adquirida_condiciones_uso; no hay archivo que leer.
informe = verificar_registro()

# Sólo tras una adquisición autorizada real:
# originales = leer_original(fila_adquirida)
```

`descargar` acepta los argumentos funcionales del CLI, salvo `--verificar-registro`, que llama a `verificar_registro`. `instrumentos` admite además rutas alternativas para los mapas. `resumir` realiza sólo controles básicos; `guardar_original` y `leer_original` permiten revisar serialización/correspondencia. `comprobar_autorizacion` lee el respaldo local (documento o confirmación explícita del usuario) antes de cualquier adquisición o reutilización. No se usa la caché resumida del diagnóstico como fuente de precios.

### Archivos e historial

El [registro de descargas](../../datos/bursatiles/registro_descargas.csv) es un historial acumulativo por ejecución, separado del inventario de disponibilidad. Incluye IDs de ejecución/adquisición/instrumento, símbolo, grupo/bloque, parámetros y su clave compatible, fecha de registro y de adquisición UTC, versión, identidad, conteos, variables, acciones, rutas y SHA-256 tanto de CSV como de JSON. Los pendientes conservan vacíos los campos no comprobados, sin ceros ni fechas ficticias. Cada instrumento queda registrado al terminar, aunque otro falle o el lote se interrumpa. Usar un solo proceso escritor a la vez.

El nombre local combina ID, huella de solicitud y UUID de adquisición. Los CSV/JSON se crean con modo exclusivo y nunca se reemplazan; el registro se actualiza mediante archivo temporal. Un cambio de periodo, parámetros, versión, símbolo o criterios de identidad produce otra clave y archivos independientes. `--refrescar` conserva otra versión incluso si el resultado es idéntico. Una adquisición compatible se reutiliza sólo después de verificar archivos, vínculo y huellas; conserva fecha y versión originales y añade una fila de reutilización. Un archivo dañado se registra como error y requiere revisión o reconsulta explícita, sin reemplazo silencioso. Si falla la escritura/verificación, se conserva el error y cualquier archivo ya creado para inspección; la auditoría detecta CSV huérfanos. No se ofrece ejecución concurrente ni transacciones entre archivos.

`verificar_registro` comprueba legibilidad, SHA-256, vínculo, filas/columnas, extremos, cierre, duplicados en toda la respuesta, orden, acciones, identidad y archivos CSV sin registro. Los cambios de `estado_identidad` al reevaluar un mapa revisado se devuelven en `revisiones_identidad`, separados de errores de integridad; la fila y el JSON originales no se modifican. TSX conserva así la alerta inicial por `TOR` y su reevaluación tras incorporar `TSI` al criterio de difusión. Una auditoría sin archivos no acredita que se adquirieran series. El verificador comprueba integridad de adquisición, no calidad financiera completa. Los contrastes de calendario y precios se realizaron mediante sesiones locales temporales y se documentan en la auditoría; liquidez, ajustes definitivos, rendimientos y continuidad económica requieren trabajo posterior.

Las 19 pruebas sin red comprenden las ocho originales del diagnóstico, cuatro de conservación y siete del descargador con datos sintéticos temporales. Cubren CSV/JSON, zonas horarias con distintos offsets, filas sin cierre, duplicados conservados, tipos de instrumentos, tramos, huellas, reutilización, nuevas versiones/parámetros, errores individuales y ausencia de red sin permiso. No se mezclan las series sintéticas con datos de investigación.

Resultado real: 20 empresas + ocho referencias, 28 CSV y 28 JSON verificados; 57 filas de historial y cero inconsistencias de archivos. Se comprobó la reutilización de DE con acceso a red bloqueado. Las [coberturas y anomalías](../../datos/bursatiles/README.md#cobertura-por-instrumento-del-lote) incluyen el truncamiento de OMXHPI, OMXH25 adicional, filas sin cierre y límites de identidad. La coincidencia actual de identidad es preliminar y no acredita continuidad histórica.
