# Procesamiento financiero B3

Implementación del acuerdo del 20 de diciembre de 2026, sobre `master` `78eae59`. Universo, recortes y SPY permanecen como están en el inventario. Este documento describe la implementación; no sustituye el HTML ni modifica la metodología. No se ejecutan módulos físicos, catálogos, selección empresarial ni herramientas de adquisición.

## Reproducción sin red

Desde la raíz del repositorio, con los originales locales y sus JSON disponibles:

```bash
python3 -m codigo.financiero.procesar_finanzas
python3 -m codigo.financiero.ejecutar_notebook
python3 -m unittest discover -s codigo/financiero -p 'test_*.py' -v
```

El segundo comando ejecuta el notebook y regenera sus siete tablas y siete figuras. Para generar sólo las tablas, usar `python3 -m codigo.financiero.diagnostico_financiero`. Importar los módulos no escribe ni consulta la red. El procesamiento no requiere yfinance ni una conexión: reutiliza el lector de originales, que importa yfinance únicamente dentro de la función de adquisición que aquí nunca se invoca.

Entorno comprobado: Python 3.10.12; versiones en [requirements-procesamiento.txt](../../entornos/requirements-procesamiento.txt) y en el manifiesto de ejecución. Se separan del [entorno físico histórico](../../entornos/requirements-fisico-historico.txt) para conservar las dependencias y el entorno de la línea física. No se instalaron paquetes. La auditoría anterior usó exchange_calendars 4.13.1; esta ejecución emplea **4.5.3**, disponible localmente, con excepciones explícitas versionadas. Cambiar versiones requiere revisar el calendario, las pruebas y las huellas de productos; no se presume equivalencia de resultados.

## Módulos

| Módulo | Responsabilidad |
|---|---|
| `validar_datos.py` | Integridad de las 28 adquisiciones/56 originales, fechas locales, identidad, clases de faltantes, señales de calidad y contraste de factores. |
| `calendarios.py` | Sesiones esperadas, cierres UTC, DST, abreviadas, excepciones y procedencia del calendario. |
| `procesar_finanzas.py` | Recortes, compatibilidad temporal de los dos extremos, enlaces consecutivos, rendimientos y productos separados por privacidad. |
| `diagnostico_financiero.py` | Estadísticos, extremos, autocorrelación, evolución temporal y relación descriptiva con SPY. |
| `ejecutar_notebook.py` | Ejecución con salidas guardadas exclusivamente en la carpeta local ignorada. |

Las funciones reciben DataFrames y devuelven productos nuevos. No alteran originales, añaden dividendos, reaplican splits, imputan, winsorizan ni filtran por magnitud o signo. Fechas duplicadas/desordenadas, identidad discrepante y texto no numérico detienen la ejecución. Los precios no finitos/no positivos y las sesiones sin precio rompen enlaces; las anomalías de volumen/OHLC quedan señaladas. Un precio fuera de calendario detiene el proceso para revisar la excepción, sin descartarlo por obedecer a una biblioteca.

El proceso verifica las huellas contra registro, JSON y manifiesto histórico de selección; repite la comprobación antes de publicar. Los CSV públicos se reemplazan atómicamente, para que el módulo físico no lea un archivo parcialmente escrito. No ejecutar dos procesos financieros simultáneos. La huella del contrato identifica la versión leída por Claude; si cambia durante una corrida, se debe repetir la integración.

## Calendario y límites históricos

Se utilizan las reglas XNYS de exchange_calendars 4.5.3. Sus alias NASDAQ/XNAS y NYSE American/Arca no aportan calendarios históricos independientes. Se convierten horas de `America/New_York` a UTC conforme a las reglas históricas de zona; no se usa un desplazamiento fijo ni se interpreta la medianoche Yahoo como cierre. El manifiesto registra versiones, hashes del código de calendario y excepciones locales (`b3-us-2`).

El contraste adicional con pandas_market_calendars 4.4.0 instalado coincidió en las **7,188 fechas** tras excluir Carter y mostró dos discrepancias horarias:

- **1999-12-31:** XNYS da 13:00 ET; PMC da 16:00. Se conserva 13:00, concordante con el documento histórico de NYSE, p. 19.
- **2005-06-01:** XNYS da 16:00 ET; PMC registra la interrupción NYSE a 15:56. Se incorpora **19:56 UTC para NYSE**. Nasdaq mantiene su regla ordinaria. La hora del precio SPY/AMEX no queda acreditada por un alias NYSE: se marca como **no certificada**, sin inventar un cierre. Los dos enlaces que la usan quedan no elegibles en las cinco historias que la cubren. No se asigna arbitrariamente la interrupción NYSE a SPY, ni se supone que el dato diario Yahoo refleja su última negociación exacta.

La migración SPY a NYSE Arca desde **2009-02-24** está documentada por el propio fondo en SEC; los metadatos actuales de Yahoo no certifican el mercado histórico. En días ordinarios se conserva la convención de cierre regular US de los calendarios; no se reconstruyen precios intradía o del mercado extendido. Para GSAT/EXC se conserva la historia de traslados declarada en inventario y la limitación de alias. Cualquier excepción de mercado adicional requiere comprobación, no una corrección automática.

Se excluye **2025-01-09** mediante una excepción idempotente: cierre por duelo nacional, referencia R13 de la auditoría vigente. Se prueban también 11–14 de septiembre de 2001, Reagan/Ford/Bush, Sandy, festivos, sesiones abreviadas y DST antes/después de la reforma de 2007. Los horarios representan cierres del calendario con las excepciones conocidas, no una verificación de todas las últimas transacciones de cada valor, suspensiones particulares o avisos históricos de bolsa.

Fuentes de calendario: [código exchange_calendars 4.5.3](https://github.com/gerrymanoim/exchange_calendars/tree/4.5.3), [documento histórico de NYSE, revisión noviembre 2008, copia alojada por un tercero, pp. 19 y 21](https://www.ltadvisors.net/Info/research/closings.pdf), [prospecto SPDR en SEC, apartado Exchange Listing](https://www.sec.gov/Archives/edgar/data/884394/000095012309003326/y01192be485bpos.htm) y [Nasdaq, aviso de 2025-01-09 ya documentado como R13](https://nasdaqtrader.com/TraderNews.aspx?id=ECA2024-632). Se consultó documentación de horarios para resolver discrepancias; no se adquirieron nuevas series financieras. La ejecución se reproduce sin consultar estas páginas.

## Productos que pueden coordinarse sin precios

Carpeta `resultados/financiero/`:

| Archivo | Contenido |
|---|---|
| `intervalos_elegibles_b3.csv` | Contrato exacto de cuatro columnas, UTF-8, coma, 47,220 registros. |
| `cobertura_b3.csv` | Conteos por empresa y comparación contra los 47,230 pares potenciales. |
| `exclusiones_intervalos_b3.csv` | Fecha y motivo por enlace no formado; incluye el primer cierre de cada tramo. |
| `calendario_sesiones_utc.csv` | Tres calendarios identificados por mercado; observación, certificación y abreviadas. SPY/AMEX 2005-06-01 tiene cierre vacío y certificación falsa. |
| `validacion_financiera_b3.json` | Versiones, reglas, fuentes, 56 huellas, huellas de productos y cobertura. |
| `reporte_validacion_b3.md` | Hallazgos y límites de esta ejecución. |

Contrato de integración, en este orden y sin columnas adicionales:

| Campo | Tipo y semántica |
|---|---|
| `id_candidato` | Texto; ID del inventario, no un ticker inferido. |
| `fecha_sesion` | `YYYY-MM-DD`; fecha civil local de la sesión final. |
| `cierre_anterior_utc` | ISO 8601 terminado en `Z`, extremo inicial efectivo según calendario validado. |
| `cierre_utc` | ISO 8601 terminado en `Z`, extremo final. |

Clave única: `(id_candidato, fecha_sesion)`. Todos los extremos están dentro del tramo seleccionado; `cierre_anterior_utc < cierre_utc`. Los dos cierres de SPY coinciden con los de la empresa en cada fila. Dos días seguidos en el CSV no necesariamente son sesiones adyacentes: para ello existe `posicion_sesion` en la base local. Fines de semana, festivos y cierres extraordinarios de día completo pueden producir intervalos civiles largos legítimos.

## Productos exclusivamente locales

Carpeta **`datos/bursatiles/procesados_locales/`**, excluida de Git por regla explícita. No mover ni publicar estos archivos mientras siga pendiente el alcance del permiso para compartir derivados.

| Archivo | Uso |
|---|---|
| `base_financiera_b3.csv` | 47,220 filas empresa–intervalo, precios de los cuatro extremos y rendimientos ajustados. |
| `serie_spy.csv` | Serie de referencia global, 7,185 intervalos; se usa una sola vez en sus descriptivos globales. |
| `clasificacion_fechas.csv` | Todas las fechas civiles de cada tramo y SPY: sesión, disponibilidad, validez, festivos y alertas. |
| `elegibilidad_sesiones.csv` | Máscaras de ambos extremos, horas compatibles y motivos de exclusión por sesión prevista. |
| `acciones_y_factores.csv` | Distribuciones/splits y cambios del cociente Adj Close/Close con alertas. |
| `revision_acciones_especiales.json` | Evidencia numérica local GSAT y EXC, incluidos factores fuera del tramo EXC sólo como diagnóstico. |
| `diagnostico/*.csv` | Descriptivos, ACF, resúmenes anuales y de bloques, extremos, evolución y relación SPY. |
| `diagnostico/figuras/*.png` | Siete figuras del notebook. |
| `diagnostico_financiero_b3_ejecutado.ipynb` | Cuaderno ejecutado, con tablas y gráficos; la plantilla versionable queda sin salidas. |

La base financiera contiene las cuatro columnas del contrato, `fecha_sesion_anterior`, `posicion_sesion`, `precio_adj_anterior_empresa`, `precio_adj_empresa`, `precio_adj_anterior_spy`, `precio_adj_spy`, `r_empresa_pct`, `r_spy_pct`, `duracion_horas`, indicadores de sesión actual/anterior abreviada, mercado y moneda, límites del tramo, versión del calendario/reglas y, por cada instrumento, `id_adquisicion`, `id_instrumento`, `sha256` y `sha256_metadatos` con sufijos `_empresa`/`_spy`. Las huellas enlazan los precios con originales y JSON; la fecha anterior identifica la fila exacta del original. Fórmula: `100 * (log(P_actual) - log(P_anterior))`, equivalente al logaritmo de su cociente. No se suman dividendos otra vez.

Al leer precios CSV para reproducir umbrales estrictos de diagnóstico usar `pd.read_csv(..., float_precision="round_trip")`. Esto evita cambiar representaciones de valores próximos al 25% al hacer otra lectura; la alerta se calcula directamente como `P_actual/P_anterior - 1`, sin ida y vuelta `exp(log(...))`.

## Diagnóstico y pruebas

La [plantilla del notebook](04_diagnostico_financiero_b3.ipynb) explica unidades, estimadores y límites. La asimetría y el exceso de Fisher usan las correcciones de pandas; desviaciones `ddof=1`; percentiles con interpolación lineal. Las autocorrelaciones son Pearson por pares a rezagos 1–20 **de sesiones previstas**, con número de pares. Las ventanas móviles de 21, 63 y 252 sesiones se reindexan al calendario y exigen cobertura completa: los huecos no se comprimen. Los bloques civiles de cinco años son fijos, con bordes parciales explícitos. No se aplican contrastes de residuos, quiebres de parámetros ni estimaciones MCO/B3.

Las pruebas sintéticas ejercitan precios cero/negativos/NaN/inf, fila ausente de empresa o SPY, cortes de identidad, festivos frente a faltantes, extremos conservados, no reaplicar splits, factores de dividendos, fechas duplicadas/desordenadas, zona horaria, contrato único y compatibilidad horaria. Las pruebas con originales reconstruyen independientemente todos los rendimientos desde las fechas de ambos extremos y verifican consecutividad del calendario. Se omiten estas últimas si aún no existe la base local; para validar una reproducción completa ejecutar primero el procesamiento.

## Entrega al módulo físico

1. Leer el contrato y registrar su SHA-256 de `validacion_financiera_b3.json`; verificar unicidad y UTC explícito.
2. Aplicar la regla de horas completas del HTML: para una etiqueta horaria `h` interpretada como inicio, incluirla sólo si `h >= cierre_anterior_utc` y `h + 1 hora <= cierre_utc`. Confirmar la convención de etiquetado con la línea física. No incluir una hora que contenga actividad posterior al cierre.
3. Devolver extremos Dst/AE, cobertura esperada/elegible/válida, horas parciales de borde y estados/versiones de calidad, conservando las cuatro columnas. No convertir falta física en cero.
4. Unir localmente con cardinalidad uno a uno sobre **las cuatro columnas** y comprobar las exclusiones; la fecha civil sola no garantiza identidad del intervalo. Mantener la muestra por empresa, sin balancearla.
5. Sólo después diagnosticar soporte físico conjunto, cerrar umbrales e inferencia y autorizar la estimación. Los 47,220 intervalos son financieramente elegibles; todavía no se certifica una muestra física sincronizada ni independencia de perturbaciones.

No se modificaron archivos físicos, notebooks de Marco, catálogos, originales ni documentos metodológicos centrales. No se realizaron commits ni push.
