# Auditoría de calidad de los datos financieros locales

**Comprobación: 17 de diciembre de 2026, UTC−6. Rama: `feat/add_financial_data`. Base: `0df32e7c6381124e8685c7cdd5df23cbd1beca12`.**

## 1. Objetivo, alcance y procedencia

Se contrastan los hallazgos de una auditoría independiente de ChatGPT, transcritos por el usuario en la solicitud de esta intervención, con las adquisiciones locales de **20 empresas y ocho referencias**. Esa transcripción es la referencia comparativa, no una fuente adicional de precios ni un informe cuyo código se haya recibido. Los originales son CSV de `yfinance.Ticker.history` y JSON laterales, adquiridos de Yahoo Finance con yfinance 0.2.64; no son el HTTP bruto previo a la biblioteca. Véanse [adquisición y condiciones](README.md) y [registro](registro_descargas.csv).

El periodo solicitado fue 1997-01-01–2026-08-01 inclusivo, diario; la API recibió `end=2026-08-02`. Las adquisiciones ocurrieron el 18 de diciembre UTC, noche del 17 en UTC−6. Se revisaron el inventario de candidatos, mapas, diagnóstico, descargador, inventario de disponibilidad, historial y los 56 originales. No se consultaron nuevas series, modificaron originales, construyeron datos procesados ni estimaron modelos. Los cocientes de precios de la sección 6 son exclusivamente diagnósticos.

En este documento **cierre no nulo** significa `Close.notna()`, incluso si es cero. **Observación financieramente utilizable** requiere además identidad, sesión, precio y convención apropiados al análisis. No se ofrece un conteo definitivo de observaciones utilizables. Los [fundamentos metodológicos](../../docs/criterios_tratamiento_datos_financieros.md) separan hechos de propuestas de tratamiento.

Estados de contraste: **reproducido** (mismo resultado bajo definición explícita), **reproducido parcialmente** (sólo una parte o interpretación corroborada), **no reproducido** (resultado incompatible con el cálculo), **pendiente de corroboración externa** (el registro existe, pero su interpretación no está acreditada) y **nuevo hallazgo** (detalle adicional a la solicitud).

| Bloque de la auditoría de ChatGPT | Resultado de esta intervención |
|---|---|
| Integridad, conteos, identidad preliminar y cobertura empresarial | Reproducido. |
| Sesiones estadounidenses, filas vacías canadienses y conteos finlandeses | Reproducido con exchange_calendars 4.13.1. |
| Cierres extraordinarios de Hong Kong de septiembre de 2023 | Reproducido y corroborado con HKEX. |
| Huecos de Finlandia, solapamientos con Fortum, tres anomalías y ocho conteos de extremos propuestos | Reproducido. Se precisan fechas y definiciones más abajo. |
| Toronto 2001-09-11 y naturaleza de los ajustes corporativos | Reproducido parcialmente: discrepancias locales y operaciones corroboradas; no se certifica cada precio o factor. |
| Causa de ENB cero y corrección completa de escisiones/continuidad | Pendiente de corroboración externa. |
| Comparación con software antiguo, arrastres CGN y otros extremos | Nuevos hallazgos. |

No quedó ningún conteo de referencia **no reproducido** al usar la versión 4.13.1 y las definiciones indicadas. Esto no convierte en hechos las hipótesis causales pendientes.

## 2. Integridad de archivos y reproducibilidad

Se reutilizaron `verificar_registro`, `leer_original`, `instrumentos`, `resumir` y `huella` de [descargar_datos.py](../../codigo/financiero/descargar_datos.py), y la lectura/resumen del [diagnóstico](../../codigo/financiero/verificar_disponibilidad.py). Se deduplicó el historial por `id_adquisicion`, no por ticker: la reutilización de DE no es otra serie. El historial contiene 57 filas y 28 adquisiciones únicas.

| Comprobación | ChatGPT | Recalculado |
|---|---:|---:|
| Empresas / referencias | 20 / 8 | 20 / 8 |
| CSV / JSON | 28 / 28 | 28 / 28 |
| Huellas SHA-256 coincidentes | 56 | 56 |
| Filas totales | 175,585 | 175,585 |
| Close no nulo / sin Close | 172,299 / 3,286 | 172,299 / 3,286 |
| Close no nulo empresarial / referencias | 120,424 / 51,875 | 120,424 / 51,875 |
| Fechas duplicadas en todas las filas | 0 | 0 |
| Filas fuera del periodo solicitado | 0 | 0 |
| Series con desorden temporal | 0 | 0 |

El verificador informa cero problemas y una reevaluación informativa de identidad TSX (`pendiente_o_discrepante` en adquisición; `verificada_preliminarmente` con el mapa actual `TSI|TOR`). Se conserva el registro/JSON anterior. Integridad aquí significa que archivos, manifiesto y resúmenes concuerdan; no certifica la realidad económica de sus datos.

**Entorno:** Python 3.10.12, pandas 2.1.1, NumPy 1.26.0 y yfinance 0.2.64 (versión de adquisición y entorno; no se invocó su consulta). Calendarios: exchange_calendars **4.13.1**, instalado aisladamente en `/tmp` sin dependencias adicionales; contraste con la versión preexistente **4.5.3**. No se modificó `requirements.txt` ni el entorno instalado del proyecto. Los scripts exploratorios y sus resúmenes quedaron temporales, fuera del repositorio; el procedimiento portable se conserva aquí.

### Definiciones y núcleo de reproducción

Desde la raíz, con las versiones anteriores y los originales locales presentes, este núcleo lee sin red y permite reconstruir los conteos por instrumento, diferencias de calendario, señales de arrastre, anomalías OHLC y extremos:

```python
import json
import numpy as np
import pandas as pd
import exchange_calendars as xc
from codigo.financiero import descargar_datos as d

print(d.verificar_registro())
filas = {f['id_adquisicion']: f for f in d.vd.leer_csv(d.REGISTRO)
         if f['ruta_archivo']}
mapa = {i['id_instrumento']: i for i in d.instrumentos()}
cal = {n: xc.get_calendar(n, start='1997-01-01', end='2026-08-01')
       for n in ['XNYS', 'XTSE', 'XHEL', 'XHKG', 'XSTO']}
for f in filas.values():
    i = mapa[f['id_instrumento']]
    original = d.leer_original(f)  # verifica ambas huellas y vínculos
    original.index = original.index.tz_localize(None).normalize()
    x = original.loc[i.get('inicio_identidad') or '1997-01-01':
                     i.get('fin_identidad') or '2026-08-01']
    c = x['Close'].dropna()
    n = {'CAD': 'XTSE', 'EUR': 'XHEL', 'HKD': 'XHKG'}.get(i['moneda'], 'XNYS')
    todas = cal[n].sessions
    s = todas[(todas >= c.index.min()) & (todas <= c.index.max())]
    faltan, extra = s.difference(c.index), c.index.difference(s)
    arrastre = x.index[(x.Volume == 0) & x.Close.eq(x.Close.shift(1))].difference(todas)
    eps = 1e-8
    ohlc = ((x.High + eps < x.Low) | (x.High + eps < x.Open)
            | (x.High + eps < x.Close) | (x.Low - eps > x.Open)
            | (x.Low - eps > x.Close))
    p = x['Adj Close'].where(x['Adj Close'] > 0).dropna()
    R = p / p.shift(1) - 1  # sin relleno; puede atravesar varias sesiones
    num = original.apply(pd.to_numeric, errors='coerce')
    assert not (original.notna() & num.isna()).any().any()
    assert not np.isinf(num).any().any()
    print(i['id_instrumento'], len(original), original.Close.notna().sum(),
          len(c), len(faltan), len(extra), len(arrastre),
          ohlc.sum(), (R.abs() > .25).sum())
    # Inspeccionar faltan, extra, x.loc[ohlc], precios <= 0 y acciones
    # sin escribir sobre original ni sobre los archivos adquiridos.
```

`leer_original` restaura primero la zona del JSON; después se retira la zona conservando la **fecha civil del proveedor**, sin convertir medianoches a fechas UTC. Los calendarios se generan para todo el periodo explícito, sin usar su ventana móvil predeterminada. Se filtran sus etiquetas entre primer y último Close no nulo del tramo efectivo; esto evita exigir cobertura anterior al primer dato y permite contar `1997-01-01` de OMXHPI como observación extra, aunque la primera sesión sea el día 2.

Para los faltantes externos al tramo efectivo se usa el calendario completo del objetivo. Los intervalos de ausencia se agrupan por posiciones consecutivas del calendario, no por días civiles consecutivos. La intersección de fechas no nulas de Fortum y cada referencia produce los solapamientos de la sección 7. La cobertura empresarial por fecha se define por extremos de cada tramo, y se distingue de la intersección exacta de observaciones.

## 3. Identidad bursátil y cobertura temporal

Dentro de los límites inclusivos del [mapa](../../codigo/financiero/instrumentos_proveedores.csv) hay **108,929** cierres empresariales no nulos; fuera, **11,495**. Ambos conteos reproducen ChatGPT. No se eliminó ninguna fila del original.

| Instrumento | Close no nulo recibido | Dentro | Fuera | Inicio del tramo del mapa y significado preliminar |
|---|---:|---:|---:|---|
| RTX | 7,441 | 1,589 | 5,852 | 2020-04-03: combinación UTX/Raytheon; historia previa heredada de UTX, no RTN. |
| TSAT | 5,286 | 1,177 | 4,109 | 2021-11-19: cotización Telesat tras combinación; posible historia Loral anterior. |
| EXC | 7,441 | 6,480 | 961 | 2000-10-23: negociación de Exelon; tramo anterior de predecesora, no atribuido automáticamente. |
| IRDM | 4,620 | 4,235 | 385 | 2009-09-29: combinación con vehículo GHL; no representa la antigua Iridium quebrada. |
| RKLB | 1,426 | 1,238 | 188 | 2021-08-25: Rocket Lab tras Vector/SPAC; antes no era la misma exposición operativa. |

Los límites proceden del mapa y de sus referencias documentales, contrastadas con el inventario empresarial; no se revisó de nuevo cada maestro histórico. El [antecedente de identidades](README.md#identidades-históricas-y-evidencia-primaria) conserva SEC, emisores y reservas. Los límites separan cambios relevantes de emisor, negocio o vehículo; **no demuestran** equivalencia de derechos, correcta reconstrucción del proveedor ni estabilidad de la exposición dentro del tramo. Usar toda la historia indistintamente añadiría años de otra empresa/vehículo y permitiría atribuciones retrospectivas falsas.

### Cobertura efectiva de las 20 empresas

Todos los últimos Close no nulos son **2026-07-31**. Las fechas siguientes ya respetan el mapa y no descuentan arrastres, precios cero ni anomalías.

| Empresa / ticker | Primer Close en tramo | N en tramo | Ampliación del universo por extremos |
|---|---|---:|---:|
| PEG / PEG | 1997-01-02 | 7,441 | 9 iniciales |
| FTS / FTS.TO | 1997-01-02 | 7,433 | Incluida en las 9 |
| VSAT / VSAT | 1997-01-02 | 7,441 | Incluida en las 9 |
| DE / DE | 1997-01-02 | 7,441 | Incluida en las 9 |
| HAL / HAL | 1997-01-02 | 7,441 | Incluida en las 9 |
| SLB / SLB | 1997-01-02 | 7,441 | Incluida en las 9 |
| ALK / ALK | 1997-01-02 | 7,441 | Incluida en las 9 |
| ENB / ENB.TO | 1997-01-02 | 7,434 | Incluida en las 9; incluye un cierre cero |
| TRMB / TRMB | 1997-01-02 | 7,441 | Incluida en las 9 |
| FORTUM / FORTUM.HE | 2000-01-03 | 6,745 | 10 |
| EXC / EXC | 2000-10-23 | 6,480 | 11 |
| UAL / UAL | 2006-02-06 | 5,153 | 12 |
| GSAT / GSAT | 2006-11-02 | 4,965 | 13 |
| DAL / DAL | 2007-05-03 | 4,842 | 14 |
| IRDM / IRDM | 2009-09-29 | 4,235 | 15 |
| CGN / 1816.HK | 2014-12-10 | 2,864 | 16 |
| H / H.TO | 2015-11-17 | 2,687 | 17 |
| RTX / RTX | 2020-04-03 | 1,589 | 18 |
| RKLB / RKLB | 2021-08-25 | 1,238 | 19 |
| TSAT / TSAT | 2021-11-19 | 1,177 | 20 |

Hay nueve instrumentos con datos desde la primera sesión de 1997. Por extremos, el número se mantiene entre incorporaciones y llega a veinte en noviembre de 2021; no es el número observado cada día, pues los mercados tienen festivos distintos. La intersección literal de fechas con Close no nulo de las veinte contiene **1,080 fechas**, dentro del intervalo común **2021-11-19–2026-07-31**, antes de validar financieramente. No es una propuesta de panel ni una intersección con referencias o datos físicos.

UAL tiene límite documental 2006-02-02 pero primer dato 2006-02-06; H, límite 2015-11-05 pero primer dato 2015-11-17; Fortum, límite 1998-12-18 pero primer dato 2000-01-03. Esos huecos iniciales no entran en el contraste de sesiones del tramo efectivo. Siguen pendientes si se necesitan sus fechas. UAL/DAL posteriores a quiebra, reorganización de RKLB de 2025, Exelon/Constellation, Fortum/Neste y cambios de mercados/estructura de GSAT mantienen reservas específicas. Los ocho candidatos sin adquisición no desaparecen del universo documental ni se reemplazan por sucesoras.

## 4. Calendarios y sesiones

Se generaron calendarios exchange_calendars 4.13.1 para **1997-01-01–2026-08-01**, con primera/última sesión 1997-01-02 y 2026-07-31. Totales generados: XNYS 7,441; XTSE 7,432; XHEL 7,429; XHKG 7,288; XSTO 7,425. Los conteos por instrumento usan sólo su tramo efectivo.

| Calendario aplicado | Instrumentos | Mercado y zona de fecha del proveedor |
|---|---|---|
| XNYS | PEG, IRDM, GSAT, VSAT, TSAT, DE, HAL, SLB, UAL, DAL, ALK, RTX, EXC, RKLB, TRMB; SP500, NDX, SPY, QQQ | Acciones NYSE/Nasdaq/NYSE American según época; ETF Arca/Nasdaq; índices de difusión SNP/NIM. Fechas `America/New_York`. |
| XTSE | H.TO, FTS.TO, ENB.TO, TSX | Toronto; `America/Toronto`. `TSI` en TSX es código de difusión, no otro país. |
| XHEL | Fortum, OMXHPI, OMXH25 | Helsinki; Fortum `Europe/Helsinki`; los índices Yahoo `Europe/Stockholm`. |
| XHKG | CGN, HSI | Hong Kong; `Asia/Hong_Kong`. |
| XSTO | Contraste de Fortum y las referencias finlandesas | Stockholm; sólo comparación de calendarios, no reasignación del mercado. |

La biblioteca resuelve `XNAS`, `NASDAQ`, `ARCX` y `XASE` como alias de XNYS. Se usa esa aproximación de **días** comunes para las 19 series estadounidenses; no se certifican todos los horarios históricos ni la negociación del índice como si fuera una acción. No faltan sesiones esperadas ni sobran observaciones en esas 19 series dentro de sus tramos efectivos: **reproducido**.

**Límites:** XHKG usa festivos precalculados con límites declarados 1960-01-01–2049-12-31. XNYS, XTSE, XHEL y XSTO no declaran límites duros; poder generar 1997 no demuestra que cada regla histórica o cierre excepcional esté completo. XHEL aplica reglas recurrentes, incluyendo fin de año, sin acreditar todos sus cambios históricos. La biblioteca es un contraste revisable, no la autoridad final. No se reconstruyeron aperturas/cierres intradía; los índices pueden tener convenciones de difusión distintas. Fuentes de implementación: R01–R03; comprobaciones oficiales puntuales: R04–R12.

### Canadá

| Instrumento | Filas sin Close | De ellas, sesiones XTSE | Sesiones esperadas sin Close en tramo efectivo | Close fuera de XTSE |
|---|---:|---:|---:|---|
| FTS.TO | 72 | 0 | 0 | 2001-09-11 |
| ENB.TO | 71 | 0 | 0 | 2001-09-11; 2003-05-19 |
| TSX | 72 | 0 | 0 | 2001-09-11 |
| H.TO | 0 | 0 | 0 | Ninguno |

Las **215** filas vacías caen fuera de XTSE: **reproducido**. El calendario incluye como cierres completos 2001-09-11 y 2001-09-12, mientras FTS, ENB y TSX sí tienen Close el día 11. El comunicado de TSE reproducido por Mondo Visione confirma cierre y reapertura el 13; Bank of Canada confirma cierre el 12. La crónica contemporánea de AP publicada en *News & Record* el 11 indica que Toronto terminó de negociar a media mañana (R04–R06). Se recuperó ese último contenido indexado; falló la apertura íntegra del PDF. La evidencia respalda una sesión iniciada e interrumpida, **sin fijar una hora exacta** ni validar cada cierre Yahoo. No procede borrar el día 11 por contradicción con XTSE.

En particular ENB tiene volumen cero y cierre repetido ese día, mientras la existencia de negociación en el mercado no implica negociación o actualización en cada instrumento. La clasificación de esa fila sigue abierta. El cero de ENB de 2003-05-19 se trata en la sección 5.

### Hong Kong

| Serie | Sesiones XHKG sin Close en tramo efectivo | Close fuera de XHKG |
|---|---|---|
| CGN | 2023-09-01; 2023-09-08 | 2016-08-02; 2016-10-21; 2017-08-23 |
| HSI | 1997-02-06; 2012-03-19; 2023-09-01; 2023-09-08 | 1997-05-14; 1998-05-04; 1998-08-17 |

HKEX confirma que **no hubo negociación** el 2023-09-01 por tifón y el 2023-09-08 por lluvia negra y condiciones extremas (R07–R08). Son excepciones omitidas por el calendario usado; las dos series no presentan fila en esas fechas. No son faltantes financieros acreditados.

**Nuevo hallazgo:** las tres observaciones extra de CGN tienen volumen cero y Close exactamente igual al registro anterior. HKEX confirma cancelación de sesiones en esas tres fechas de 2016/2017 (R09–R11): son compatibles con arrastres en días cerrados. HSI, a diferencia de CGN, tiene una fila sin OHLC en 2017-08-23. Las otras discrepancias de HSI requieren contrastar archivo/convenciones históricas antes de clasificar; entre las cuatro ausencias, sólo 1997-02-06 tiene fila vacía y las otras tres no tienen fila. No se investigó exhaustivamente cada fecha adicional antigua.

### Finlandia y contraste con Stockholm

| Instrumento | Sesiones XHEL sin Close | Close fuera de XHEL | Sesiones XSTO sin Close | Close fuera de XSTO |
|---|---:|---:|---:|---:|
| Fortum | 0 | 69 | 13 | 84 |
| OMXHPI | 269 | 94 | 269 | 98 |
| OMXH25 | 19 | 5 | 15 | 2 |

Los conteos XHEL son **idénticos** a ChatGPT. Los extras de Fortum abarcan 2000-01-06–2006-12-26 (67) y 2010-12-31/2012-12-31 (dos). Los 69 tienen volumen cero y Close igual al anterior. El aviso de Nasdaq Helsinki para 2010 confirma que 2010-12-31 fue festivo, además de Epifanía e Independencia (R12); no acredita por sí solo todos los años.

Cambiar a XSTO no resuelve la calidad: pierde sesiones finlandesas o agrega otras esperadas. OMXH25 omite varios 6 de junio, festivo sueco bajo ciertas reglas de XSTO, pero contiene cinco 6 de diciembre con cierre repetido y volumen cero, festivo finlandés. Las implementaciones difieren también en Pentecostés histórico; no se presupone que sus reglas sean completas. El patrón justifica revisar difusión y calendario histórico, **no concluir que el índice sea sueco** por la zona horaria. La lista precisa de ausencias de ambas referencias está en la sección 7.

### Sensibilidad a versión: diferencia explicada, sin cambiar datos

La versión instalada 4.5.3 genera una sesión adicional estadounidense, **2025-01-09**, ausente en las 19 series. La versión 4.13.1 la excluye; Nasdaq confirma el cierre por duelo por Jimmy Carter (R13). XHKG 4.5.3 también propone **2024-09-06**, ausente en CGN/HSI, mientras 4.13.1 lo excluye y HKEX confirma cierre por tifón (R14). XHEL/XTSE/XSTO no cambiaron en este contraste. La divergencia inicial desaparece al igualar versiones; no es una diferencia en los originales ni un faltante nuevo de precios.

## 5. Faltantes, precios arrastrados y observaciones inválidas

| Serie | Filas sin Close, archivo completo | Filas sin Close en sesiones dentro de su tramo efectivo |
|---|---:|---:|
| FTS.TO | 72 | 0 |
| ENB.TO | 71 | 0 |
| TSX | 72 | 0 |
| OMXHPI | 2,936 | 262 |
| HSI | 121 | 1 |
| OMXH25 | 14 | 7 |
| Resto | 0 | 0 |

Las **3,286** filas sin Close carecen también de Open, High, Low y Adj Close y no tienen acciones corporativas distintas de cero. Los faltantes contra calendario pueden incluir fechas sin ninguna fila, por lo que estas cifras no equivalen a las ausencias de las secciones 4 y 7. En particular, las filas vacías posteriores a 2015 de OMXHPI no amplían su cobertura.

Se comprobó en los 28 originales completos, y de nuevo en tramos de identidad: cero valores no numéricos distintos de faltantes, cero infinitos, cero volúmenes negativos y cero discordancias de disponibilidad conjunta Close/Adj Close. La conversión numérica se usó para detectar texto que se volviera NaN, no para corregirlo. Sólo una fila tiene precios no positivos: **ENB.TO, 2003-05-19**; no hay precios negativos. Los cinco campos Open/High/Low/Close/Adj Close valen **0**, Volume **0**, Dividends **0.10375**, Stock Splits **0**. Reproduce exactamente el registro reportado.

La fecha está fuera de XTSE (Victoria Day en sus reglas) y contiene una acción sin precio utilizable. Es compatible con un registro de dividendo colocado en día sin sesión; **no se corroboró con fuente primaria la fecha ex ni la causa de los ceros**. Se conserva como precio inválido para rendimientos y acción corporativa por investigar, sin reinterpretar el cero como pérdida real ni mover el dividendo a otra fecha. No hay filas con Close nulo y acción distinta de cero; ENB muestra por qué esa prueba sola sería insuficiente.

Fortum tiene **119** observaciones con Close y volumen cero: las 69 extra ya descritas y **50 en sesiones XHEL**, como reportó ChatGPT. **Nuevo detalle:** 29 de las 50 forman el bloque de sesiones 2002-02-18–2002-03-28; las otras 21 son fechas dispersas entre 2000-03-13 y 2007-06-01. Se debe revisar la cobertura de volumen; no se deduce invalidez de todos sus precios. En índices el volumen cero es frecuente: OMXHPI tiene 4,590/4,590 cierres con volumen cero; ese campo no representa necesariamente actividad negociada de un activo.

La señal exacta `Volume == 0 & Close == Close.shift(1) & fecha fuera del calendario` también selecciona 92/94 extras de OMXHPI, los cinco de OMXH25, los tres de CGN y un extra de HSI (1998-08-17). Son detalles adicionales, sujetos a las reservas históricas del calendario. No basta un cierre repetido para invalidar una sesión real.

## 6. Consistencia OHLC, ajustes y acciones corporativas

Se exigió `Low <= Open, Close <= High` y `Low <= High`, con **tolerancia absoluta 1e-8 unidades del precio** y tolerancia relativa cero, sin redondear. Se compararon sólo pares disponibles; la ausencia de un campo se diagnostica por separado. El cero de ENB satisface esas desigualdades, pero falla la positividad.

| Instrumento y fecha | Evidencia local | Alcance |
|---|---|---|
| Fortum, 2003-04-28 | Open 4.621892929077148 > High 4.592026233673096 | Inconsistencia OHLC; Close está entre Low y High. |
| CGN, 2020-05-07 | Open 1.850000023841858 > High 1.840000033378601 | Inconsistencia OHLC; Close está entre Low y High. |
| ENB, 2003-05-19 | Todos los precios cero; dividendo 0.10375 | Invalida su uso como cierre para rendimientos; investigar acción. |

No aparecen más infracciones OHLC con esa tolerancia, dentro ni fuera de los tramos; los tres registros de referencia quedan **reproducidos**. Los errores de apertura afectan análisis intradía/rangos; por sí solos no prueban que los cierres o rendimientos de cierre de esas fechas sean erróneos. No se propone sustituir aperturas ni eliminar toda la fila sin evidencia adicional.

### Movimientos superiores al 25%: diagnóstico reproducido

Se calculó **rendimiento simple** `AdjClose_t / AdjClose_previo - 1`, usando sólo precios finitos estrictamente positivos dentro del tramo inclusivo del mapa, sin traer una observación anterior al inicio de identidad. Se retiraron temporalmente los Adj Close nulos/no positivos antes de formar pares; no se rellenó. Se cuentan cambios con **valor absoluto estrictamente mayor a 0.25**. Son observaciones positivas consecutivas, no necesariamente sesiones consecutivas. En las ocho series de referencia no hay huecos de Close ni diferencias con la variante que conserva todas las filas y rompe enlaces ante NaN.

| Instrumento | ChatGPT | Recalculado |
|---|---:|---:|
| GSAT | 29 | 29 |
| VSAT | 11 | 11 |
| UAL | 10 | 10 |
| TRMB | 7 | 7 |
| RKLB | 4 | 4 |
| TSAT | 3 | 3 |
| HAL | 3 | 3 |
| ALK | 3 | 3 |

**Nuevos hallazgos respecto a la lista proporcionada:** IRDM, 2026-06-29 (+25.4366%); SLB, 2020-03-09 (−27.4214%); DAL, 2008-07-16 (+26.5524%) y 2020-03-18 (−25.9924%). Las otras 17 series no superan el umbral bajo esta convención. No se atribuye causalidad a tormentas ni se corroboraron noticias para clasificar esos cuatro cambios. El umbral no selecciona muestra ni determina exclusiones.

### Acciones estructurales prioritarias

| Caso | Evidencia externa y registro local | Evaluación |
|---|---|---|
| GSAT, 2025 | Emisor confirma consolidación 1:15 y traslado a Nasdaq, negociación ajustada desde 2025-02-11 (R15). CSV: Stock Splits = 0.06666666666666667 ese día. La razón de Adj Close 11/10 de febrero es aproximadamente 1.03974. | Operación corroborada y columna compatible; ausencia de salto 15× es compatible con historia ya ajustada. No ajustar otra vez ni certificar toda la historia por un par. |
| EXC, 2022 | SEC: distribución de una CEG por cada tres EXC, separación efectiva 2022-02-01 (R16). CSV registra Stock Splits = **1.402** el **2022-02-02**, sin dividendo en efectivo ese día. | El campo no es prueba de un split ordinario ni coincide necesariamente con fecha jurídica. Pendiente reconstruir el factor y comprobar el tratamiento de la distribución. |
| Fortum/Neste, 2005 | Emisor: una Neste por cuatro Fortum, registro 2005-04-05, pago 15 de abril y anotación alrededor del 18; efectivo 0.58 (R17). CSV registra Dividends = 0.58 el 2005-04-01; **ningún Stock Splits no cero en toda la serie**. | Operación corroborada, representación local incompleta para certificar rendimiento total. No inferir del campo vacío que no hubo distribución en especie ni sustituir fechas ex por fechas de pago. |
| IRDM, TSAT, RTX, EXC, RKLB; UAL y DAL | Límites, vehículos, combinaciones y quiebras de la sección 3 y fuentes del mapa; RKLB 2025 aún por revisar. | Recortes preliminares reproducidos; continuidad económica y derechos por fecha pendientes de verificación final. |

Se distinguen movimientos económicos, ajustes, posibles errores y casos sin resolver: los dos Open > High son inconsistencias internas; ENB cero es inutilizable como precio; las operaciones corporativas anteriores están acreditadas, pero no todos sus factores; los extremos son variaciones numéricas de naturaleza aún no determinada. La presencia de Close y Adj Close juntos no verifica sus ajustes. Para contrastar se podrán examinar cambios del cociente Adj Close/Close, eventos registrados y documentos del emisor, sin corregir originales. La política económica de ajustes se desarrolla en los criterios metodológicos.

## 7. Cobertura de referencias de mercado

SP500, NDX y SPY ofrecen 7,441 cierres desde 1997-01-02; QQQ, 6,891 desde 1999-03-10. TSX ofrece 7,433 desde 1997-01-02, y HSI, 7,287 desde 1997-01-02, con las discrepancias anteriores. Todos llegan al 2026-07-31. Índices de precios y ETF con distribuciones tienen convenciones diferentes; ninguna referencia está asignada definitivamente a una empresa.

### Finlandia: extremos, ausencias e intersecciones

| Serie | Primer/último Close no nulo | N no nulo | Intersección literal con Fortum |
|---|---|---:|---:|
| Fortum | 2000-01-03–2026-07-31 | 6,745 | — |
| OMXHPI | 1997-01-01–2015-12-18 | 4,590 | 3,807 |
| OMXH25 | 2013-03-05–2026-07-31 | 3,351 | 3,346 |

Estos son conteos previos a depuración de calendarios; los tres valores de referencia y los extremos quedan **reproducidos**. No representan pares de rendimientos comparables ni sesiones simultáneas ya validadas.

**OMXHPI:** el último Close previo al hueco grande es **2014-05-19** y el siguiente **2015-06-05**. El intervalo sin Close **2014-05-20–2015-06-04** contiene **261 sesiones XHEL**. Las otras ocho ausencias de sesión dentro de sus extremos son **2006-10-16, 2006-10-18, 2007-06-06, 2008-06-06, 2011-06-06, 2012-06-06, 2013-05-10 y 2013-06-06**, sumando 269. No hay cierres posteriores a 2015-12-18: **2015-12-21–2026-07-31** contiene otras **2,664 sesiones XHEL** sin Close, fuera del tramo efectivo de comparación. Las filas del archivo que continúan hasta 2026 no suplen esa ausencia.

**OMXH25:** no hay cobertura local antes de **2013-03-05** (4,064 sesiones XHEL del objetivo hasta 2013-03-04; no se afirma inexistencia del índice). Sus 19 ausencias internas son:

| Año | Fechas esperadas XHEL sin Close |
|---|---|
| 2013 | 05-10; 06-06 |
| 2014 | 02-17; 06-06 |
| 2016 | 06-06 |
| 2017 | 01-02; 09-04 |
| 2019 | 06-06; 06-10; 06-17; 08-05 |
| 2021 | 02-15; 05-31; 07-05 |
| 2022 | 06-06 |
| 2023 | 06-06 |
| 2024 | 02-19; 06-06 |
| 2025 | 06-06 |

Son 19 intervalos de una sesión; no todos tienen fila explícita vacía. Los cinco extras son **2017-12-06, 2019-12-06, 2021-12-06, 2022-12-06 y 2023-12-06**, todos con volumen cero y cierre repetido. Hay siete filas sin Close en sesiones esperadas de este tramo y doce sesiones ausentes sin fila.

Nasdaq distingue **All-Share**, que incluye las acciones listadas, de **OMXH25**, cesta de 25 acciones activas ponderada por capitalización, con límite de peso y revisiones. PI y OMXH25 son variantes de precios; GI identifica otras variantes (R18–R20). No son la misma cartera, exposición ni metodología. La historia de un índice tampoco se deduce de la fecha inicial que entrega Yahoo. No se empalmaron. Si Fortum resulta relevante para la muestra, será necesario resolver su referencia y las anomalías de fechas, valorar ventanas cubiertas o investigar alternativas; no se inició una búsqueda exhaustiva adicional.

## 8. Implicaciones para el procesamiento y análisis

La adquisición está íntegra, pero no existe una base financieramente depurada. Deberán separarse: lectura con huellas; delimitación de identidad; clasificación de sesiones y excepciones; precios utilizables según variable; acciones y factores de ajuste; y pares de precios con duración de intervalo. Los criterios y su estado se desarrollan en el [documento metodológico](../../docs/criterios_tratamiento_datos_financieros.md).

Un panel balanceado de las veinte empresas desde 1997 no es viable con estas identidades; exigir cobertura común restringiría al periodo posterior a noviembre de 2021 y aun así requeriría calendarios y referencias compatibles. Conservar únicamente las nueve historias largas cambiaría el universo y no corregiría selección ni supervivencia. Un panel no balanceado o ventanas por empresa/episodio son alternativas por discutir, no decisiones adoptadas.

La calidad no se decidirá por la dirección o tamaño de rendimientos alrededor de tormentas. Las posibilidades de analizar otros episodios de una empresa se mantienen abiertas, condicionadas a exposición vigente, mecanismo físico, identidad y cronología informativa. No se transfieren incidentes documentados de otras entidades ni se presupone exposición constante.

Para la futura implementación conviene usar como casos de verificación: cero de ENB, dos Open > High, Canadá 2001-09-11, cierre extraordinario HKEX 2023 y sus arrastres de 2016/2017, 69 señales de Fortum, hueco de 261 sesiones de OMXHPI, 19 ausencias OMXH25, cambio de versión de calendarios, límites de cinco identidades y conteos de extremos. Añadir explícitamente un caso de precio ausente entre dos sesiones: el diagnóstico de cocientes no debe convertirse sin aviso en rendimiento diario.

## 9. Limitaciones y comprobaciones pendientes

- **Pendiente de corroboración externa:** causa y fecha ex del registro ENB cero; factores de escisión EXC y distribución Fortum/Neste; continuidad y derechos de predecesoras, reorganizaciones e identidades históricas. Corroborar la operación no verifica el ajuste Yahoo.
- **Reproducido parcialmente:** negociación interrumpida de Toronto el 11 de septiembre de 2001 respaldada documentalmente, sin hora exacta ni validación independiente de cada cierre; contenido AP recuperado por índice de búsqueda, no apertura íntegra del PDF.
- **Pendiente:** discrepancias antiguas HSI, posibles convenciones de difusión finlandesa, calendarios históricos oficiales completos y bloques de volumen cero. Las bibliotecas pueden extrapolar reglas y omitir excepciones.
- **Pendiente:** representación monetaria histórica, especialmente índices finlandeses anteriores al euro; huecos iniciales H/UAL/Fortum cuando las fechas sean relevantes; sesgo de supervivencia y acceso a históricos sin adquisición.
- **Pendiente de revisión conjunta:** benchmarks, muestra, ventanas, convención de rendimiento, alineación de eventos y tratamiento estadístico de faltantes. Ningún extremo se clasificó como efecto geomagnético.
- **Alcance de la evidencia:** la solicitud no proporcionó el código de la auditoría de ChatGPT. Se reproducen sus resultados con las definiciones aquí expuestas, no una equivalencia de todos sus procedimientos. No se verificó toda la historia contra otra fuente de precios.

Se verificaron al inicio y al cierre las huellas originales y el estado de Git: sólo cambian documentos solicitados; no se alteran precios, mapas, inventarios, registro, dependencias, reportes documentales originales, código ni resultados físicos. No se agregaron originales a Git, ni se realizaron commits, push, merge o cambios de visibilidad. Los enlaces locales se comprobaron. No existen todavía `validar_datos.py`, series procesadas ni notebook financiero. Este documento puede ampliarse con nuevas observaciones, manteniendo fuente, definición y estado de cada hallazgo.

## 10. Referencias consultadas

Consulta: **17 de diciembre de 2026, UTC−6**. Las fechas indicadas corresponden al documento, no a una nueva consulta de precios. Cuando la apertura completa falló se indica; no se presenta la recuperación indexada como lectura integral.

- **R01.** Proyecto exchange_calendars, *Release 4.13.1*, 5 de febrero de 2026. Versión utilizada: https://github.com/gerrymanoim/exchange_calendars/releases/tag/4.13.1
- **R02.** Proyecto exchange_calendars, *calendar_utils.py*, versión 4.13.1, sin fecha propia: alias de mercados. https://github.com/gerrymanoim/exchange_calendars/blob/4.13.1/exchange_calendars/calendar_utils.py. Se inspeccionó también el código local de la distribución.
- **R03.** Proyecto exchange_calendars, implementaciones versionadas: [XTSE](https://github.com/gerrymanoim/exchange_calendars/blob/4.13.1/exchange_calendars/exchange_calendar_xtse.py), [XHEL](https://github.com/gerrymanoim/exchange_calendars/blob/4.13.1/exchange_calendars/exchange_calendar_xhel.py), [XSTO](https://github.com/gerrymanoim/exchange_calendars/blob/4.13.1/exchange_calendars/exchange_calendar_xsto.py) y [XHKG](https://github.com/gerrymanoim/exchange_calendars/blob/4.13.1/exchange_calendars/exchange_calendar_xhkg.py), sin fecha propia. Código local inspeccionado; reglas y cobertura no equivalen a certificación de bolsa.
- **R04.** Bank of Canada, *Bank of Canada update on financial markets*, 12 de septiembre de 2001: https://www.bankofcanada.ca/2001/09/bank-canada-update-financial-markets/
- **R05.** Toronto Stock Exchange, *Toronto Stock Exchange /CDNX To Reopen Thursday, September 13, 2001*, 12 de septiembre de 2001, comunicado reproducido por Mondo Visione: https://mondovisione.com/media-and-resources/news/toronto-stock-exchange-cdnx-to-reopen-thursday-september-13-2001-2011124/
- **R06.** Lisa Singhania, Associated Press, *U.S. trading brought to halt*, en *News & Record*, edición EXTRA, p. 8, 11 de septiembre de 2001. Crónica contemporánea; texto recuperado indexado, apertura íntegra del PDF fallida: https://bloximages.newyork1.vip.townnews.com/greensboro.com/content/tncms/assets/v3/editorial/0/dd/0dd97d9a-0aa9-11ec-88be-5ff1d16b217a/612eaa2e08a47.pdf.pdf
- **R07.** HKEX, *No Trading Today in Securities and Derivatives Markets Due to Issuance of Typhoon Signal No. 8*, 1 de septiembre de 2023: https://www.hkex.com.hk/News/Market-Communications/2023/2309012news?sc_lang=en
- **R08.** HKEX, *No Trading Today in Securities and Derivatives Markets Due to Black Rainstorm Warning and Extreme Conditions*, 8 de septiembre de 2023: https://www.hkex.com.hk/News/Market-Communications/2023/2309083news?sc_lang=en
- **R09.** HKEX, *No Trading Today in Securities and Derivatives Markets due to Issuance of Typhoon Signal No. 8*, 2 de agosto de 2016: https://www.hkex.com.hk/News/Market-Communications/2016/1608022news?sc_lang=en
- **R10.** HKEX, mismo título, 21 de octubre de 2016: https://www.hkex.com.hk/News/Market-Communications/2016/1610212news?sc_lang=en
- **R11.** HKEX, *No Trading Today in Securities and Derivatives Markets due to Issuance of Typhoon Signal No. 10*, 23 de agosto de 2017: https://www.hkex.com.hk/News/Market-Communications/2017/1708232news?sc_lang=en
- **R12.** Nasdaq Helsinki Oy, *TRADING CALENDAR 2010*, aviso 375/2009 en GlobeNewswire: https://www.globenewswire.com/news-release/2009/09/17/136474/0/en/trading-calendar-2010.html. Metadato de publicación 17 de septiembre de 2009; encabezado interno 17 de octubre de 2009. Se conserva esa diferencia; la lista de cierres corresponde a 2010.
- **R13.** Nasdaq, *Equity Corporate Actions Alert #2024-632: Trade Settlement and EX dates for Thursday, January 9, 2025*, 31 de diciembre de 2024: https://nasdaqtrader.com/TraderNews.aspx?id=ECA2024-632
- **R14.** HKEX, *No Trading Today in Securities and Derivatives Markets Due to Issuance of Typhoon Signal No. 8*, 6 de septiembre de 2024: https://www.hkex.com.hk/News/Market-Communications/2024/2409062news?sc_lang=en
- **R15.** Globalstar, *Globalstar Transfers to Nasdaq Global Select Market*, 7 de febrero de 2025: https://investors.globalstar.com/news-releases/news-release-details/globalstar-transfers-nasdaq-global-select-market
- **R16.** Exelon Corporation, *Form 8-K*, evento 1 de febrero de 2022, apartados 1.01/2.01, SEC EDGAR: https://www.sec.gov/Archives/edgar/data/1109357/000110465922010604/tm224978d1_8k.htm
- **R17.** Fortum Corporation, *Fortum's AGM Approves Dividend Distribution of 85 % of Neste Oil Shares – Neste Oil Shares Approved*, 31 de marzo de 2005: https://www.fortum.com/media/2005/03/fortums-agm-approves-dividend-distribution-85-neste-oil-shares-neste-oil-shares-approved
- **R18.** Nasdaq, *Overview for OMXHPI*, sin fecha: https://indexes.nasdaqomx.com/Index/Overview/OMXHPI
- **R19.** Nasdaq, *Overview for OMXH25*, sin fecha: https://indexes.nasdaqomx.com/Index/Overview/OMXH25
- **R20.** Nasdaq, *OMXH25 Index Versions*, copyright 2021: https://indexes.nasdaqomx.com/docs/Index_Versions_OMXH25.pdf. Distingue PRICE RETURN EUR de GI; no se usa la fecha base para inferir disponibilidad Yahoo.
- **R21.** Yahoo Help, *What is the adjusted close?*, sin fecha, contenido indexado recuperado, apertura íntegra fallida: https://help.yahoo.com/kb/SLN28256.html. Convención declarada del proveedor, no verificación de cada ajuste.

Fuentes locales reproducibles: [mapa empresarial](../../codigo/financiero/instrumentos_proveedores.csv), [referencias](../../codigo/financiero/referencias_mercado.csv), [inventario empresarial](../../docs/investigacion_empresas_candidatas/empresas_candidatas.csv), [inventario diagnóstico](inventario_disponibilidad.csv), [historial de adquisiciones](registro_descargas.csv) y originales locales identificados por `ruta_archivo`, `ruta_metadatos`, IDs y SHA-256. Las rutas originales permanecen excluidas de Git; sus contenidos no se reproducen como series en este documento.
