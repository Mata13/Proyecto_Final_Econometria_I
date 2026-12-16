# Línea empresarial y financiera

Aquí se agrupa el código financiero. Al 16 de diciembre de 2026 se implementó y ejecutó el diagnóstico preliminar de los 28 candidatos. Se recuperaron temporalmente 21 series; sólo se conservan resultados de disponibilidad. La adquisición definitiva y el procesamiento siguen pendientes. Los notebooks físicos y `codigo/omni.py` conservan su ubicación.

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

El script solicita precios diarios temporalmente, verifica metadatos, registra extremos, columnas, número de cierres válidos, filas vacías y errores por consulta. Contrasta observaciones alrededor de los episodios del inventario documental, conservando precisión mensual y restricciones por instrumento. No calcula rendimientos, alinea definitivamente eventos ni exporta series.

Dependencias: Python 3.10 o posterior, pandas (ya declarado en el proyecto) y **yfinance 0.2.64**, la versión probada. Las dependencias transitivas las resuelve pip; no se volcó el entorno ni se refactorizaron las dependencias físicas. En un entorno donde pandas ya esté instalado:

```bash
python3 -m pip install yfinance==0.2.64
```

Se inspeccionó la firma/docstring de `yfinance.scrapers.history.PriceHistory.history` instalada y la [documentación oficial](https://ranaroussi.github.io/yfinance/reference/yfinance.price_history.html). Se configuran `auto_adjust=False`, `back_adjust=False`, `actions=True`, `repair=False`, `keepna=True`, `prepost=False`, `rounding=False`, `raise_errors=True`, `interval='1d'` y `timeout=20`. Close y Adj Close se conservan separados durante la consulta; OHLC puede incorporar ajustes por splits de Yahoo. No se garantiza precio original de cinta sin ajustar.

Desde la raíz del repositorio:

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

En Windows puede utilizarse `python` en lugar de `python3`. Las rutas internas se resuelven desde el archivo, por lo que también es posible ejecutarlo con ruta absoluta desde otra carpeta. `--fin` es inclusivo; la API recibe el día siguiente. Para una salida experimental usar `--salida` separado: ejecutar otro periodo sobre la salida por defecto reemplaza las filas elegidas, no conserva un historial de corridas.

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

La clave de caché combina esquema, versión yfinance, símbolo y parámetros/periodo. Se reutiliza una consulta compartida (CTP) y se reevalúan las identidades y eventos con el mapa vigente. La caché **no contiene niveles de precios**; tampoco se publica. Errores guardados no se reintentan hasta `--refrescar`. Para cambiar el directorio local se dispone de `--cache RUTA`. `--solo-cache` no usa la red y deja explícita la falta de comprobación si el resultado no está disponible; no recupera fechas a partir del CSV resumido público. Esta opción no requiere importar yfinance.

No se configuraron credenciales ni se extrajeron precios de proveedores especializados. Las rutas CRSP/TMX/QuoteMedia/LSEG quedan como evidencia documental; este script sólo automatiza **Yahoo Finance mediante yfinance**. El proveedor y la biblioteca son entidades diferentes. Una respuesta vacía, metadatos ausentes o el texto «possibly delisted» no prueban inexistencia histórica. La metodología exacta y las condiciones de redistribución están en el [README de datos](../../datos/bursatiles/README.md).

## Orden de trabajo y validación

1. Revisar inventario empresarial, fuentes documentales y mapa de instrumentos.
2. Ejecutar o reutilizar el diagnóstico; atender errores, cobertura, identidad y permisos.
3. Resolver con el equipo acceso/licencias, tramos y alcance de una adquisición definitiva.
4. Implementar después el script independiente de descarga y su manifiesto; conservar datos localmente conforme a permisos.
5. Validar calendarios de sesiones, cobertura, ajustes y acciones corporativas antes de procesar o explorar.

Pruebas sin red:

```bash
python3 -m unittest discover -s codigo/financiero -p 'test_*.py' -v
```

Las ocho pruebas cubren fines de semana, precisión mensual, no elegibilidad/continuidad, conexión y restricciones, discrepancia monetaria, filas sin cierre, reutilización de consulta/subconjuntos y caché con fin inclusivo. El diagnóstico real recuperó 21 series; se verificó preliminarmente la identidad de 20. La verificación no sustituye una auditoría de todos los identificadores y cambios bursátiles por fecha.

## Convenciones para el desarrollo posterior

- Implementar adquisición y diagnóstico preferentemente en scripts Python independientes, con funciones importables y un punto de entrada protegido por `if __name__ == "__main__":`.
- Reservar notebooks principalmente para explorar, visualizar, interpretar y comunicar; importar funciones reutilizables sin duplicarlas.
- Construir rutas portables desde la ubicación del archivo o la raíz del proyecto, por ejemplo mediante `pathlib`, con compatibilidad razonable entre Windows y Linux.
- Mantener adquisición y diagnóstico en esta carpeta; incorporar procesamiento y exploración cuando exista trabajo concreto. No crear archivos vacíos, paquetes ni configuración adicional sin necesidad.

`descargar_datos.py` y `01_exploracion_bursatil.ipynb` siguen siendo nombres futuros orientativos; no existen todavía. No se implementó la adquisición definitiva.
