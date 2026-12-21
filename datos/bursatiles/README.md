# Información bursátil: diagnóstico y adquisición local

**Jerarquía vigente:** [HTML metodológico](../../docs/especificacion_metodologica_final.html) → [ficha formal](../../ficha_especificacion.md); el [itinerario](../../docs/itinerario.md) registra implementación y la bitácora, cambios históricos. Este README documenta evidencia y procedimientos financieros. Los estados pendientes de los informes de adquisición/diagnóstico se leen a su fecha, no como decisiones B3 todavía abiertas.

**Actualización 2026-12-20:** se cerró la [selección B3 de nueve empresas](../../docs/seleccion_universo_b3.md), reutilizando la auditoría y los originales locales. La [tabla central ampliada](../../docs/investigacion_empresas_candidatas/empresas_candidatas.csv) y el [resumen generado](../../resultados/seleccion_b3_resumen.md) contienen tramos, pares ajustados consecutivos con SPY y las 19 exclusiones. No hubo nuevas descargas ni cambios de originales. El diagnóstico y las propuestas de adquisición que siguen se conservan como antecedentes; SPY ajustado ya es el benchmark único acordado.

**Diagnóstico: 16 de diciembre de 2026; adquisición: 17 de diciembre local / 18 de diciembre de 2026 UTC; auditoría posterior: 17 de diciembre, UTC−6.** Se adquirieron series originales locales para 20 empresas y ocho referencias. No constituyen muestra econométrica ni validación completa. La auditoría calculó variaciones únicamente diagnósticas; no hay base definitiva de rendimientos. Las investigaciones documentales originales y la línea física permanecen intactas.

## Alcance B3 y límites de la siguiente etapa

PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB conservan los recortes de la selección. Se empleará toda la serie elegible de cada una, sin panel balanceado: log-rendimientos porcentuales ajustados, SPY ajustado único y mínimo Dst/máximo AE por intervalo efectivo cierre a cierre UTC. Una ecuación MCO por empresa, parámetros constantes y dos bisagras de activación independiente, sin interacción, rezagos, agravamiento/recuperación ni controles macroeconómicos adicionales.

Los **47,230 pares potenciales** y los 19 episodios únicos cubiertos usan fechas civiles/ventanas documentales; no son observaciones sincronizadas ni exposiciones independientes. Faltan calendarios, cierres efectivos UTC, horario de verano y sesiones abreviadas; medianoche del proveedor no es cierre. La tabla 16 registra 250,560 horas por índice sin faltantes, duplicados ni códigos de faltante; completitud no es calidad homogénea (Dst provisional y AE *quick look* desde 2021). Los tramos cortos RTX/EXC pueden limitar regímenes/precisión. SPY puede dejar factores sin controlar y absorber parte de una respuesta geomagnética común; se interpretarán asociaciones condicionadas a SPY, sin causalidad demostrada.

Principales propuestos Dst −100 nT y AE 1,000 nT; sensibilidad Dst −50/−200 y AE 500/1,500, un umbral a la vez y sin selección por significancia. Los umbrales definitivos requieren diagnóstico sincronizado; la cobertura documental del [HTML](../../docs/especificacion_metodologica_final.html#cobertura-19) no los valida ni prueba capacidad predictiva.

## Auditoría de calidad y preparación del procesamiento

La [auditoría empírica](auditoria_calidad.md) reproduce los principales hallazgos de la revisión independiente de ChatGPT sobre el commit `0df32e7c6381124e8685c7cdd5df23cbd1beca12`, con procedimientos locales y fuentes externas identificadas. Las 56 huellas coinciden; los **172,299 cierres no nulos** no son un conteo de observaciones financieramente utilizables. Incluyen un cierre cero de ENB, señales de precios arrastrados y observaciones anteriores a los tramos preliminares de identidad. Integridad de adquisición y calidad financiera son comprobaciones distintas.

Se documentaron calendarios con exchange_calendars 4.13.1, 215 filas vacías canadienses fuera de sus sesiones, 69 señales de arrastre de Fortum y dos inconsistencias de apertura frente al máximo. Los cierres extraordinarios de HKEX explican ausencias que el calendario propone como sesiones; Toronto 2001-09-11 también requiere reconocer negociación interrumpida. OMXHPI tiene un hueco de 261 sesiones y termina en 2015; OMXH25 empieza en 2013 y presenta otras discrepancias. Sus índices no se empalman. Los ajustes de escisiones, continuidad y varias excepciones siguen por corroborar.

Los [criterios de tratamiento](../../docs/criterios_tratamiento_datos_financieros.md) separan requisitos estructurales, propuestas operativas y decisiones pendientes. La documentación prepara las funciones de validación y los notebooks posteriores; todavía no se implementaron ni se construyeron series procesadas. Las secciones de adquisición y diagnóstico siguientes conservan sus resultados históricos; sus pendientes se precisan mediante esta auditoría.

Se examinaron **28 candidatos**, con **37 combinaciones de candidato, instrumento y proveedor**: 28 principales, tres cotizaciones alternativas y seis rutas especializadas. Se intentaron 25 símbolos distintos de Yahoo (CTP sirve como sondeo para dos identidades separadas). Se recuperaron **21 series**, de las cuales **20** coinciden preliminarmente en nombre, símbolo, mercado, moneda y tipo de instrumento; Gazprom coincide como emisor actual, pero conserva pendiente el enlace histórico. Esto no acredita continuidad de todos los precios retrospectivos.

Hay evidencia de observaciones cercanas para **13 candidatos y 33 registros de episodios o intervalos**. No son 33 tormentas independientes; los dos meses de Delta se contabilizan por separado. Otros siete candidatos con serie e identidad preliminarmente verificadas tienen eventos fuera del periodo, anteriores a su instrumento o sin fecha. Gazprom carece de cobertura para sus episodios.


## Preparación y ejecución de la adquisición: 17 de diciembre de 2026

**Registro histórico:** las secciones siguientes conservan lo ejecutado y las propuestas a esa fecha. La selección y el benchmark B3 ya están cerrados; resolver fuentes/mercados de excluidas no es requisito para avanzar. No se reescriben resultados del diagnóstico ni de adquisición.

**Resultado: 20/20 empresas y 8/8 referencias recuperadas**, con yfinance 0.2.64, periodo solicitado **1997-01-01–2026-08-01 inclusivo** (`end=2026-08-02`), diario. Se incluyeron las siete referencias iniciales y una adicional finlandesa, OMX Helsinki 25, tras comprobar que el All-Share PI sólo entrega cierres hasta 2015. Se conservan ambos índices por separado. Las descargas ocurrieron entre 2026-12-18T02:18:52 y 02:20:45 UTC, correspondientes al 17 de diciembre por la noche en UTC−6.

El usuario confirmó expresamente que ya obtuvo el permiso previo y que incorporará el documento al repositorio privado junto con los datos. Se procedió sobre esa confirmación, registrada localmente en `.cache/confirmacion_permiso_usuario.json`, con huella en cada adquisición. **El documento todavía no se inspeccionó**; el respaldo figura como `declaracion_usuario`, `documento_pendiente=True`, sin inventar fecha de concesión ni vencimiento. No se cambió la visibilidad ni se incluyeron originales en Git.

El [registro de descargas](registro_descargas.csv) conserva **57 filas de historial**: 27 no adquiridas en la primera ejecución sin permiso, un error DNS de DE en el entorno restringido, 28 adquisiciones exitosas tras habilitar red y una reutilización real de DE comprobada sin red. Son **28 adquisiciones únicas**, cada una con CSV y JSON lateral (56 archivos, aproximadamente 22 MB en conjunto). No se borraron los resultados anteriores. El [inventario del diagnóstico](inventario_disponibilidad.csv) permanece intacto; no se utilizó su caché resumida como fuente de precios.

La verificación de adquisición comprueba **28 archivos de series legibles y sus 28 JSON, todas las huellas y correspondencias, sin inconsistencias de archivos**. En total se recibieron **175,585 filas y 172,299 cierres no nulos**; 120,424 cierres empresariales y 51,875 de referencias. La identidad actual coincide preliminarmente para los 28 bajo el mapa revisado. TSX conserva una alerta inicial por el código de difusión esperado: `TOR` se amplió a `TSI|TOR` al recibir `exchangeName=TSI`, `fullExchangeName=Toronto`, CAD, `INDEX` y el nombre correcto. La verificación comunica esta reevaluación informativa; el registro y el JSON de adquisición conservan la alerta original y no se reescriben.

### Cobertura por instrumento del lote

Las fechas corresponden a cierres no nulos del **conjunto completo recibido**; N excluye filas sin Close. El tramo de identidad se registra por separado. Una serie recuperada no implica que cubra todo el periodo ni que su continuidad esté acreditada.

| Grupo | ID / símbolo | Primer cierre | Último cierre | N cierres | Sin cierre |
|---|---|---|---|---:|---:|
| adicional | PEG / `PEG` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| principal | H / `H.TO` | 2015-11-17 | 2026-07-31 | 2,687 | 0 |
| adicional | FTS / `FTS.TO` | 1997-01-02 | 2026-07-31 | 7,433 | 72 |
| principal | IRDM / `IRDM` | 2008-03-20 | 2026-07-31 | 4,620 | 0 |
| principal | GSAT / `GSAT` | 2006-11-02 | 2026-07-31 | 4,965 | 0 |
| principal | VSAT / `VSAT` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| adicional | TSAT / `TSAT` | 2005-07-27 | 2026-07-31 | 5,286 | 0 |
| principal | DE / `DE` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| adicional | HAL / `HAL` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| principal | SLB / `SLB` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| adicional | UAL / `UAL` | 2006-02-06 | 2026-07-31 | 5,153 | 0 |
| principal | DAL / `DAL` | 2007-05-03 | 2026-07-31 | 4,842 | 0 |
| adicional | ALK / `ALK` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| principal | ENB / `ENB.TO` | 1997-01-02 | 2026-07-31 | 7,434 | 71 |
| principal | FORTUM / `FORTUM.HE` | 2000-01-03 | 2026-07-31 | 6,745 | 0 |
| adicional | CGN / `1816.HK` | 2014-12-10 | 2026-07-31 | 2,864 | 0 |
| principal | RTX / `RTX` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| principal | EXC / `EXC` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| principal | RKLB / `RKLB` | 2020-11-24 | 2026-07-31 | 1,426 | 0 |
| principal | TRMB / `TRMB` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| referencia | SP500 / `^GSPC` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| referencia | NDX / `^NDX` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| referencia | SPY / `SPY` | 1997-01-02 | 2026-07-31 | 7,441 | 0 |
| referencia | QQQ / `QQQ` | 1999-03-10 | 2026-07-31 | 6,891 | 0 |
| referencia | TSX / `^GSPTSE` | 1997-01-02 | 2026-07-31 | 7,433 | 72 |
| referencia | OMXH / `^OMXHPI` | 1997-01-01 | 2015-12-18 | 4,590 | 2936 |
| referencia | HSI / `^HSI` | 1997-01-02 | 2026-07-31 | 7,287 | 121 |
| referencia | OMXH25 / `^OMXH25` | 2013-03-05 | 2026-07-31 | 3,351 | 14 |

Los 20 candidatos previstos tienen correspondencia única en el mapa empresarial, sin discrepancias de símbolo respecto del diagnóstico. Siguen pendientes GAZP, CMP98, CTP00, NSI98, NSH99, EAS, RTN y UAL-HIST; no se buscaron exhaustivamente fuentes adicionales ni se sustituyeron por sucesoras.

Límites preliminares: IRDM desde 2009-09-29 (4,235 cierres), TSAT desde 2021-11-19 (1,177), RTX desde 2020-04-03 (1,589), EXC desde 2000-10-23 (6,480) y RKLB desde 2021-08-25 (1,238). Los originales anteriores se conservan sin atribuirlos a esas identidades. Se mantienen las reservas sobre GHL, Loral, UTX, SPAC Vector, predecesoras/reorganizaciones EXC y su escisión de 2022; UAL/DAL posteriores a quiebra; GSAT y sus cambios de mercado/split; Fortum/Neste y cotizaciones distintas de ENB. El recorte por fecha no prueba continuidad económica.

### Referencias generales investigadas

La [correspondencia de referencias](../../codigo/financiero/referencias_mercado.csv) está separada de candidatos/disponibilidad. Los símbolos se localizaron en fichas de Yahoo; las convenciones e historia documental se contrastaron con administradores/emisores. Los extremos y conteos efectivos están en la tabla anterior y se contrastaron con metadatos. Las fechas de creación/base siguientes no acreditan historia Yahoo adicional ni integridad diaria. Se corrigió el código esperado de difusión TSX tras recibir `TSI`.

| ID | Símbolo Yahoo e identidad | Convención e historia documental |
|---|---|---|
| SP500 | [^GSPC](https://finance.yahoo.com/quote/%5EGSPC/) | Índice S&P 500 de precios, USD; [S&P DJI](https://www.spglobal.com/spdji/en/indices/equity/sp-500/) fecha su lanzamiento en 1957. No es la variante de retorno total. |
| NDX | [^NDX](https://finance.yahoo.com/quote/%5ENDX/) | Nasdaq-100 de precios, USD. La [ficha Nasdaq](https://indexes.nasdaqomx.com/docs/fs_xndx.pdf) distingue NDX de XNDX (retorno total) y documenta historia de la familia desde 1985. |
| SPY | [SPY](https://finance.yahoo.com/quote/SPY/) | ETF S&P 500, USD; [emisor](https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-sp-500-etf-trust-spy): inicio 1993-01-22, distribuciones trimestrales. Precio negociado, gastos y distribuciones propios. |
| QQQ | [QQQ](https://finance.yahoo.com/quote/QQQ/) | ETF Nasdaq-100, USD; [Invesco](https://www.invesco.com/qqq-etf/en/home.html): inicio 1999-03-10. No puede representar 1997 ni se equipara con NDX. Revisar cambios de estructura del fondo durante la historia. |
| TSX | [^GSPTSE](https://sg.finance.yahoo.com/quote/%5EGSPTSE/) | S&P/TSX Composite de precios, CAD; [S&P DJI](https://www.spglobal.com/spdji/en/indices/equity/sp-tsx-composite-index): lanzamiento 1977 y variantes Price, Total y Net Total diferentes. |
| OMXH | [^OMXHPI](https://finance.yahoo.com/quote/%5EOMXHPI/history/) | OMX Helsinki All-Share PI; [Nasdaq](https://indexes.nasdaqomx.com/index/overview/omxhpi): base 1990-12-28. [Aviso Nasdaq](https://view.news.eu.nasdaq.com/view?id=bef869bb289b5836a9119746accc2a499&lang=en) distingue PI de GI. Yahoo etiqueta Stockholm/EUR: verificar mercado de difusión y convención anterior al euro; no asumir activo sueco. |
| HSI | [^HSI](https://finance.yahoo.com/quote/%5EHSI/) | Hang Seng, HKD; identidad contrastada con [administrador HSI](https://www.hsi.com.hk/eng/indexes/all-indexes/hsi). Se propone la variante de precios, sin asumir retorno total. |
| OMXH25 | [^OMXH25](https://finance.yahoo.com/quote/%5EOMXH25/history/) | Referencia adicional ante el truncamiento de OMXHPI. [Nasdaq](https://indexes.nasdaqomx.com/Index/Overview/OMXH25) describe una cesta de 25 valores líquidos; su [tabla de variantes](https://indexes.nasdaqomx.com/docs/Index_Versions_OMXH25.pdf) identifica OMXH25 como Price Return, EUR. Composición distinta de All-Share PI; no empalmar. |

Hay referencias adquiridas para los cuatro mercados. Estados Unidos y Canadá alcanzan los extremos objetivo; HSI/Hong Kong también, con filas vacías intermedias por revisar. Para Finlandia, OMXHPI sirve preliminarmente hasta 2015 y OMXH25 desde 2013 hasta 2026; ninguno ofrece por sí solo toda la cobertura objetivo y no se unen automáticamente. SPY/QQQ aportan la posibilidad de conservar precios ajustados por distribuciones además de los índices de precios. **Adj Close en un índice de precios no lo convierte en retorno total.** Tampoco el precio ajustado de un ETF equivale exactamente al índice: incorpora condiciones del fondo, gastos, distribuciones y metodología del proveedor. No se adquirieron variantes adicionales de retorno total ni se asignaron benchmarks definitivos a empresas.

### Condiciones de acceso, uso y almacenamiento revisadas el 17 de diciembre

El uso previsto es exclusivamente universitario, académico, interno y no comercial. Las [condiciones oficiales Yahoo para México](https://legal.yahoo.com/mx/es/yahoo/terms/otos/index.html) localizadas inicialmente exigen permiso previo para automatizar. Tras la primera ejecución sin adquisición, el usuario confirmó que **ya obtuvo ese permiso** y pidió proceder. Se acepta esa confirmación como respaldo operativo de esta ejecución y se distingue del documento, que sigue por anexar y no fue examinado. El registro identifica esa procedencia y la huella de la declaración local, sin presentar como verificado un contrato no recibido.

La [ayuda de proveedores](https://help.yahoo.com/kb/account/SLN2310.html) restringe redistribución; un repositorio privado por sí solo no concede derechos. Se mantiene el alcance académico indicado y los originales excluidos de Git; el usuario gestionará la incorporación del permiso y datos conforme a su autorización. No se publicó información, modificó visibilidad, compraron servicios ni usaron credenciales. La licencia Apache del [código yfinance](https://github.com/ranaroussi/yfinance) es distinta de los derechos de los datos y derivados.

Las páginas legales se localizaron indexadas; falló su apertura íntegra y no se afirma una revisión completa de todos los términos. La [ayuda oficial de CSV](https://help.yahoo.com/kb/finance-app-for-ios/download-historical-data-yahoo-finance-sln2311.html) describe otra vía de descarga, no utilizada. La confirmación del usuario resolvió el impedimento operativo anterior sin atribuir un alcance contractual adicional ni inventar vigencia. El [procedimiento del código](../../codigo/financiero/README.md#permiso-previo-y-ejecución-autorizada) explica ambos tipos de respaldo.

### Organización y convenciones del descargador

```text
datos/bursatiles/
├── README.md
├── inventario_disponibilidad.csv   # diagnóstico del día 16, conservado
├── registro_descargas.csv          # historial de ejecuciones/adquisiciones concretas
└── descargas_locales/              # originales locales excluidos de Git
    ├── empresas/                  # CSV + JSON por adquisición/instrumento
    └── benchmarks/                # referencias separadas
```

`descargas_locales/` y `.cache/` ya están excluidas por [`.gitignore`](../../.gitignore). No se crearon carpetas procesadas vacías ni panel. Los originales financieros adquiridos permanecen locales y fuera de los cambios de Git. Se mantiene el repositorio con su visibilidad actual.

El [script](../../codigo/financiero/descargar_datos.py) conserva **todas** las filas y columnas de `history` en CSV, con metadatos JSON, parámetros, versión y UTC; son la respuesta original de la biblioteca, no el HTTP bruto anterior a yfinance. El lector restaura la zona horaria y verifica archivos. Cada adquisición usa un nombre nuevo con ID, clave de solicitud y UUID. Cambios de parámetros/resultados no sobrescriben originales; la reconsulta explícita crea otra versión. Una reutilización conserva archivo y fecha de adquisición y registra otra ejecución. Cada CSV/JSON tiene SHA-256 en el registro; se verificaron las 56 huellas reales. Los cambios de criterio de identidad se informan por separado, sin alterar las adquisiciones originales.

Parámetros y variables objetivo siguen los del diagnóstico: Open, High, Low, Close, Adj Close, Volume, Dividends, Stock Splits y Capital Gains si se reciben, con `auto_adjust=False`, `back_adjust=False`, `actions=True`, `repair=False`, `keepna=True`, diario. OHLC puede estar ajustado por splits Yahoo; no se afirma precio original de cinta. No se convierte moneda, interpola, ajusta manualmente ni construyen rendimientos. La presencia de un campo o un cero de acción corporativa no prueba su integridad histórica.

El conjunto completo recibido y el tramo de identidad se resumen por separado, sin guardar un recorte como si probara continuidad. Mantener atención sobre GHL/IRDM, Loral/TSAT, UTX/RTX, Vector/RKLB, predecesoras/EXC y escisión 2022, UAL/DAL posteriores a reorganización, GSAT y sus cambios de mercado/split, Fortum/Neste y cotizaciones separadas de ENB. Los [límites del mapa](../../codigo/financiero/instrumentos_proveedores.csv) se respetan; los campos vacíos no acreditan continuidad completa.

### Diferencias, validaciones y siguiente etapa

Los 20 instrumentos empresariales reproducen **sin diferencias** los extremos, filas recibidas, cierres no nulos, filas sin cierre y conteos/extremos de identidad del diagnóstico del día 16. No se comparan valores de precios con aquel diagnóstico porque sólo conservó resúmenes. La nueva contribución empírica es conservar originales de las 20 empresas y ocho referencias con trazabilidad y controles básicos.

No se encontraron fechas duplicadas en ninguna de las **175,585 filas**, desorden temporal ni filas fuera del periodo solicitado. Todos los archivos contienen Open, High, Low, Close, Adj Close, Volume, Dividends y Stock Splits; SPY y QQQ incluyen además Capital Gains. Todos tienen Adj Close disponible para sus cierres no nulos, sin certificar la metodología de ajuste. Hay dividendos registrados en 18 de los 28 instrumentos y splits en 13; estos conteos incluyen el conjunto completo, incluso predecesoras, y no se atribuyen automáticamente al tramo posterior de identidad. Capital Gains no presenta importes distintos de cero.

Se conservaron **3,286 filas sin Close**, sin atribuirlas a sesiones faltantes:

| Instrumento | Sin Close | Intervalo de esas filas | Observación básica |
|---|---:|---|---|
| FTS.TO | 72 | 1997-03-28–2004-12-28 | Reproduce diagnóstico. |
| ENB.TO | 71 | 1997-03-28–2004-12-28 | Reproduce diagnóstico. |
| ^GSPTSE | 72 | 1997-03-28–2004-12-28 | Filas vacías por contrastar con calendario canadiense. |
| ^OMXHPI | 2,936 | 2006-10-16–2026-07-31 | Último cierre no nulo 2015-12-18; filas posteriores no aportan cobertura. |
| ^HSI | 121 | 1997-02-06–2017-08-23 | Contrastar calendario y respuesta Yahoo. |
| ^OMXH25 | 14 | 2013-06-21–2024-12-06 | Contrastar calendario y respuesta Yahoo. |

Estas filas carecen de todos los OHLC y no registran acciones corporativas distintas de cero. El resto de instrumentos no presenta filas sin cierre. No se eliminaron, interpolaron ni clasificaron como días hábiles faltantes.

Validaciones ejecutadas: 19 pruebas sin red (ocho originales + cuatro de conservación + siete del descargador, ahora también con confirmación explícita y reevaluación de identidad); auditoría real de 28 CSV y 28 JSON, huellas y correspondencias; selección de 20 empresas y ocho referencias; comparación de resúmenes empresariales con diagnóstico; reutilización real de DE con consulta de red bloqueada; exclusión Git, enlaces y conservación de la línea física/investigación original. El error DNS inicial quedó en el historial y se resolvió al ejecutar con red habilitada. La auditoría tiene cero inconsistencias y una reevaluación informativa de TSX.

Pendientes concretos:

1. Incorporar el documento del permiso anunciado por el usuario y relacionarlo con la confirmación provisional, conservando las huellas históricas.
2. Completar corroboraciones de calendarios históricos y excepciones a partir de la [auditoría](auditoria_calidad.md), que ya contrasta las filas vacías y las sesiones con bibliotecas versionadas. No asumir continuidad por extremos coincidentes ni eliminar contradicciones automáticamente.
3. Verificar acciones corporativas, liquidez, ajustes, moneda histórica y continuidad económica por fecha antes de construir rendimientos. Investigar el inicio de Hydro One y Fortum si se requieren esos tramos. Evaluar las dos referencias finlandesas sin empalmarlas ni asignar aún benchmark definitivo.
4. Explorar después rendimientos/volumen/variabilidad y cruzar mecanismos físicos, exposición vigente y cronología informativa. Las decisiones conjuntas de muestra, pregunta, hipótesis y metodología siguen pendientes; no se seleccionó por movimientos bursátiles.

Los cambios abarcan el descargador y sus pruebas, mapa de referencias, registro, diagnóstico y pruebas previas, ambos README financieros y README/bitácora/itinerario/borrador. No se modificaron dependencias, mapa empresarial, inventario diagnóstico, investigaciones originales, datos físicos, notebooks ni resultados físicos. No se realizaron commits ni push.

---

## Antecedente: diagnóstico del 16 de diciembre de 2026

Las secciones siguientes conservan los resultados y reservas de la intervención anterior; el plan de entonces queda actualizado por la ejecución descrita arriba.

## Objetivo y archivos

- Periodo objetivo: **1997-01-01 a 2026-08-01, ambos inclusivos**, diario. No es criterio definitivo de inclusión. Yahoo recibe `end=2026-08-02`, porque su extremo final es exclusivo. El sábado 2026-08-01 no obliga a exigir una observación.
- Variables: Open, High, Low, Close, Adj Close, Volume, Dividends y Stock Splits. Las 21 respuestas con precios contienen esas ocho columnas. La presencia de una columna no garantiza integridad; se registran también sus conteos no nulos. Otras acciones, como escisiones, pueden no estar representadas adecuadamente.
- [Inventario de disponibilidad](inventario_disponibilidad.csv): evidencia operativa y resultados por instrumento/fuente. No contiene precios ni volumen por fecha.
- [Correspondencia de instrumentos](../../codigo/financiero/instrumentos_proveedores.csv): decisiones explícitas de símbolo, moneda, mercado, tramo de identidad, consulta y alternativas; es un insumo revisable, no un maestro de valores definitivo.
- [Script e instrucciones](../../codigo/financiero/README.md): ejecución, reutilización y pruebas.
- `.cache/`: resultados locales de consultas, fechas con cierre y metadatos seleccionados; también caché interna de yfinance. Se excluye de Git. No se guardan las series de precios recuperadas. Sin esta caché, una reproducción exige volver a consultar al proveedor y puede cambiar por revisiones retrospectivas.

## Resultados de los 28 candidatos

Las fechas son **primera y última observación con Close no nulo**. «Tramo» aplica límites documentales al resultado recibido, sin construir una base procesada ni demostrar por sí solo la continuidad de la acción. N es el total recibido con cierre, antes de esos límites. Todos los finales son 2026-07-31 salvo Gazprom.

| Candidato | Símbolo / fuente principal | Cobertura recuperada; N | Resultado preliminar |
|---|---|---|---|
| PEG | PEG / Yahoo | 1997-01-02–2026-07-31; 7,441 | Identidad preliminar verificada; evento 1989 fuera del objetivo. |
| H | H.TO / Yahoo | 2015-11-17–2026-07-31; 2,687 | Parcial; observaciones para 2024; no cotizaba en 1989/2003. Revisar inicio frente a IPO 2015-11-05. |
| FTS | FTS.TO / Yahoo | 1997-01-02–2026-07-31; 7,433 | Identidad preliminar verificada; sin evento propio fechado; 72 filas adicionales sin cierre. |
| IRDM | IRDM / Yahoo | 2008-03-20–2026-07-31; 4,620 | Tramo Iridium desde 2009-09-29: 4,235 observaciones; antes vehículo GHL. Eventos 2022/2024 con observaciones. |
| GSAT | GSAT / Yahoo | 2006-11-02–2026-07-31; 4,965 | Parcial respecto a 1997; eventos 2022/2024 cubiertos preliminarmente; revisar split y mercados. |
| VSAT | VSAT / Yahoo | 1997-01-02–2026-07-31; 7,441 | Identidad preliminar verificada; observaciones alrededor de Halloween 2003. |
| TSAT | TSAT / Yahoo | 2005-07-27–2026-07-31; 5,286 | Yahoo hereda historia anterior: tramo Telesat desde 2021-11-19, 1,177 observaciones. No elegible para 1994. |
| DE | DE / Yahoo | 1997-01-02–2026-07-31; 7,441 | Identidad preliminar verificada; observaciones alrededor de mayo 2024. |
| HAL | HAL / Yahoo | 1997-01-02–2026-07-31; 7,441 | Identidad preliminar verificada; falta fecha del caso operativo para comprobar ventana. |
| SLB | SLB / Yahoo | 1997-01-02–2026-07-31; 7,441 | Identidad preliminar verificada; observaciones alrededor de marzo 2015. |
| UAL | UAL / Yahoo | 2006-02-06–2026-07-31; 5,153 | Identidad actual verificada; no representa la acción de 2003/2005. |
| UAL-HIST | UALAQ / sondeo Yahoo | Sin serie | Identidad OTCBB UALAQ.OB documentada; símbolo Yahoo no resuelto. QuoteMedia OTC potencial con licencia; CRSP no garantiza OTC. |
| DAL | DAL / Yahoo | 2007-05-03–2026-07-31; 4,842 | Nueva acción posterior a quiebra; observaciones en enero y marzo 2012. Fecha documental sólo mensual. |
| ALK | ALK / Yahoo | 1997-01-02–2026-07-31; 7,441 | Identidad preliminar verificada; sin evento propio fechado. |
| ENB | ENB.TO / Yahoo | 1997-01-02–2026-07-31; 7,434 | Toronto/CAD preferido; observaciones 2000–2004. Hay 71 filas adicionales sin cierre; no empalmar ENBR/NYSE. |
| CMP98 | CTP / sondeo Yahoo | Sin serie | Identificación documental parcial; canje a CMP Group 1998-09-01. Confirmar maestro; CRSP pendiente. |
| NSI98 | TMX Daily Record; NSI histórico tentativo | Sin extracción | Acción histórica parcialmente identificada; símbolo de fuente secundaria; acceso comercial pendiente. |
| NSH99 | TMX Daily Record; sin ticker confirmado | Sin extracción | Instrumento histórico sin símbolo primario confirmado; no sustituir por EMA.TO. |
| CTP00 | CTP / sondeo Yahoo | Sin serie | CTP/NYSE acreditado en SEC; fusión Energy East 2000. CRSP pendiente. |
| FORTUM | FORTUM.HE / Yahoo | 2000-01-03–2026-07-31; 6,745 | No recupera 1998–1999 pese a IPO 1998-12-18; sí hay observaciones cercanas 2000–2004. |
| GAZP | GAZP.ME / Yahoo | 2010-03-03–2022-05-24; 3,043 | Emisor local RUB reconocido; 1,062 filas adicionales sin cierre. No cubre 2000–2003 ni el final objetivo; enlace RTS/DR pendiente. |
| EAS | EAS / sondeo Yahoo | Sin serie | EAS/NYSE documentado; adquisición en efectivo 2008; CRSP pendiente. |
| RTN | RTN / sondeo Yahoo | Sin serie | Acción NYSE suspendida 2020-04-03; CRSP pendiente. No reemplazar por RTX histórico. |
| CGN | 1816.HK / Yahoo | 2014-12-10–2026-07-31; 2,864 | Acción H identificada; no elegible para episodio 2004. |
| RTX | RTX / Yahoo | 1997-01-02–2026-07-31; 7,441 | Tramo RTX desde 2020-04-03: 1,589 observaciones; antes herencia UTX. Episodios 2024–2026 con observaciones. |
| EXC | EXC / Yahoo | 1997-01-02–2026-07-31; 7,441 | Tramo EXC desde 2000-10-23: 6,480 observaciones; antes predecesora. Revisar escisión 2022; episodio 2024 con observaciones. |
| RKLB | RKLB / Yahoo | 2020-11-24–2026-07-31; 1,426 | Tramo Rocket Lab desde 2021-08-25: 1,238 observaciones; antes Vector/SPAC. Observaciones noviembre 2025. |
| TRMB | TRMB / Yahoo | 1997-01-02–2026-07-31; 7,441 | Identidad preliminar verificada y ticker histórico documentado; observaciones cercanas a ocho episodios 1998–2005. |

Las filas sin cierre se excluyen del conteo de observaciones; podrían ser filas de acciones corporativas, celdas vacías o problemas del proveedor. **No se etiquetan como sesiones faltantes**. No se detectaron fechas duplicadas entre las observaciones con cierre. En aquel diagnóstico no se comprobaron calendarios bursátiles, integridad diaria, precios atípicos ni ajustes completos; la auditoría posterior documenta los contrastes realizados y las corroboraciones pendientes.

## Fuentes investigadas y grado de comprobación

Se revisaron primero las evaluaciones originales. En la inicial, CRSP/WRDS, TAQ, Alpha Vantage y Nasdaq Data Link eran sobre todo **fuentes generales**, no series extraídas por identidad. Hydro One ni siquiera tenía proveedor individual comprobado. En la complementaria, TMX/QuoteMedia se asociaban concretamente a NSPI/NSH y ENB; Nasdaq Nordic/Datastream a Fortum; Yahoo a muestras RKLB y RTX; Stock Analysis on Net a un cierre de RTX. Los rótulos CRSP/TAQ/IvyDB seguían siendo posibilidades por candidato, sin acceso comprobado. Gazprom no tenía producto resuelto. Se conservan esas diferencias sin reescribir los originales.

| Proveedor original / producto | Instrumentos pertinentes y cobertura declarada | Variables, acceso y automatización | Comprobación y condiciones |
|---|---|---|---|
| **Yahoo Finance / endpoint histórico chart**, acceso con **yfinance** | Cotizaciones US, TSX, Helsinki, HKEX y GAZP.ME de la tabla; la cobertura efectiva es la observada arriba, no una promesa universal desde 1997. | Diario OHLC, Adj Close, volumen, dividendos/splits; automatización Python sin clave propia. | Único proveedor de series efectivamente recuperadas en esta ejecución. yfinance es una biblioteca independiente, no el proveedor ni una API contratada. Uso personal según su documentación; derechos sobre precios y proveedores aguas arriba pendientes. |
| **CRSP / US Stock Database**, distribución **WRDS** | Históricos US, especialmente CMP98, CTP00, EAS y RTN; cobertura general anterior a 1997, según bolsa. No acredita la presencia de cada acción ni seguimiento OTC de UALAQ. | Archivos diarios, maestro PERMNO/PERMCO/CUSIP, cierre, volumen, distribuciones y factores; OHLC según periodo/campo. Web o SQL/Python WRDS, con cuenta y licencia de producto. | Sólo documentación. Suscripción institucional no confirmada; ni WRDS ni la biblioteca Python otorgan licencia CRSP. No equiparar un factor de splits con un cierre de retorno total; revisar diccionario y contrato. |
| **TMX Group / Daily Record** | TSX; archivo general desde 1998. Prioridad NSI98/NSH99; alternativa para inicio de H o datos canadienses insuficientes. | Registro diario de negociación, dividendos, avisos y cambios; PDF entregado por correo/CD según ficha, no una API OHLC ajustada confirmada. Extracción automatizable sólo después de obtener los archivos y permiso. | Página de producto consultada; sin cuenta ni extracción. Exige autenticación para precio; precio individual no incluye redistribución. Verificar columnas y disponibilidad de cada ejemplar. |
| **QuoteMedia / Historical Data, comercializado también mediante TMX PowerStream** | Catálogo: valores canadienses desde 1990-05-17 y OTCBB desde 1996-08-30. NSI98/NSH99 y UALAQ son candidatos, no presencias comprobadas. | OHLCV diario, ajustes y datos de acciones corporativas; API/feed por contrato. | Catálogo primario indexado; URL TMX original no recuperada en lectura directa. No se usó una API ni una licencia. Confirmar identificadores, cobertura de deslistados, convenciones de canjes y redistribución. |
| **Nasdaq / Nordic & Baltic HistoricalView** | Fortum/Helsinki; alternativa para 1998–1999. Historia exacta por instrumento pendiente. | Archivo histórico de negociación y mercado; solicitar producto/entrega. No asumir que entregue Adj Close o dividendos listos. Automatización posterior según formato. | Página de producto revisada; sin extracción ni suscripción. Licencia comercial, permisos de uso y redistribución por confirmar. |
| **LSEG / Datastream, DSWS** | Globales e históricos; Fortum y segmentos Gazprom RTS/DR, tras resolver códigos. Cobertura diaria exacta no comprobada. | Series de precio, volumen y tipos de ajuste según código; Workspace/Excel o API DSWS REST/JSON/SOAP. | Documentación de API; cuenta, entitlement y licencia pendientes. Ni la biblioteca ni un ticker comercial actual resuelven el maestro histórico. |
| **Sharadar / Equity Prices SEP, Nasdaq Data Link Tables** | Valores US activos y deslistados; documentación SEP anuncia desde enero 1998. Alternativa razonable a CRSP para CTP/EAS/RTN, sin presencia individual acreditada. | OHLCV, precios con distintas convenciones, acciones y maestro; API/tablas con suscripción y clave. | Sólo documentación. No satisface por sí sola enero–diciembre 1997. Cobertura OTC UALAQ por verificar; no asumirla. Sin compra; redistribución depende de licencia. |
| **Alpha Vantage / TIME_SERIES_DAILY y DAILY_ADJUSTED** | Acciones globales, cobertura general anunciada de 25+ años; símbolos y deslistados de este universo sin comprobar. | API JSON/CSV con clave; OHLCV y, en Adjusted, cierre ajustado, dividendos y splits. Adjusted es Premium. | Alternativa general; no se solicitó clave ni se consultaron instrumentos. Cuotas, historia completa del plan, licencia y publicación pendientes; no ofrece ventaja concreta frente a las series Yahoo ya recuperadas. |
| **MOEX / ISS** | Acción local GAZP por mercado y tablero; no sustituye automáticamente RTS ni los DR Londres de 2000–2003. | Maestro y resultados históricos/candles mediante API; consulta por tablero y paginación. Convenciones de ajustes y dividendos requieren producto específico. | Documentación primaria revisada; no se extrajeron precios ISS. Acceso gratuito diferido no demuestra licencia de histórico/redistribución ni cobertura anterior a 2006. Ruta potencial para validar datos posteriores; no prioridad para los episodios antiguos. |
| **NYSE / Daily TAQ** | Negociación/cotizaciones US; ficha declara historia desde 1993. | Trades/quotes intradía con licencia; agregación diaria sería trabajo adicional. | Fuente general ya reportada; no se adquirió ni se investigó exhaustivamente. No es sustituto directo de cierre ajustado diario. |
| **OptionMetrics / IvyDB US** | Opciones US según elegibilidad; no son precios de acciones para todos los candidatos. | Opciones EOD/IV, licencia académica/comercial. | Sólo revisión del alcance original; fuera de prioridad de esta intervención. |
| **Digrin, Stock Analysis on Net e informes corporativos** | Digrin EMA mensual; cierre puntual RTX; estadísticas anuales Fortum. | Consulta web/manual, sin diario continuo confirmado por instrumento. | No se convirtieron en series ni acreditan ventanas. Los informes/SEC verifican identidad, no sustituyen un proveedor de OHLCV. |

No se buscaron más alternativas para las series satisfactorias. FTS/NYSE, ENB/NYSE y TSAT/TSX quedan identificadas y separadas, **sin consulta efectiva**, porque no aportan una mejora demostrada a las principales. TSX evita el inicio tardío de FTS en NYSE y la reconstrucción ENBR/NYSE para ENB. TSAT/Nasdaq ofrece acceso automatizable, pero necesita recorte temporal y nunca representa Anik 1994. CGN se distingue como acción H; no se mezcla con la acción A de Shenzhen.

## Identidades históricas y evidencia primaria

- **UAL antigua:** el [10-K de UAL](https://www.sec.gov/Archives/edgar/data/100517/000110465907019919/a06-25698_210k.htm) documenta UALAQ.OB en OTCBB desde 2003-04-03 hasta 2006-02-01 y la cancelación de esa acción. Se sondeó `UALAQ`, sin afirmar que fuera símbolo válido de Yahoo. Para los episodios de 2003/2005 hace falta un archivo OTC; CRSP podría terminar al deslistarse en NYSE. [Informe del emisor, apartado de negociación](https://ir.united.com/static-files/d52512c1-237d-44cb-89ae-8517f087d298#page=16).
- **Central Maine Power / CMP Group:** el [10-Q SEC de 2000](https://www.sec.gov/Archives/edgar/data/1059259/000001867500000041/0001.txt) acredita holding desde 1998-09-01, canje 1:1 y CTP/NYSE para CMP Group. El [catálogo contemporáneo CSI de octubre 1998](https://csidata.com/techjournal/csinews/199810/page03.htm) registra CTP pasando de Central Maine Power a CMP Group. Aún falta confirmar identificador permanente y clase anterior a septiembre 1998. El mismo sondeo CTP se reutilizó para ambas filas, sin fusionarlas. La fecha de fusión no equivale a última sesión exacta.
- **Energy East:** [comunicado registrado en SEC](https://www.sec.gov/Archives/edgar/data/1046861/000104686107000080/e8k112007e99-1.htm) acredita EAS/NYSE y contraprestación en efectivo; [registro SEC de septiembre 2008](https://www.sec.gov/Archives/edgar/data/1046861/000117339908000003/edgar.xml) mantiene EAS. Falta maestro y última sesión; no se usa Iberdrola como sustituto.
- **Nova Scotia Power / NS Power Holdings:** el [AIF de Emera registrado en SEC](https://www.sec.gov/Archives/edgar/data/1127248/000119312511043457/dex42.htm) confirma los cambios de nombre de NS Power Holdings a Emera, pero no basta para acreditar el enlace diario NSPI/NSH. Las fechas de canje 1:1 en enero 1999 y negociación desde enero 6 provienen de la reconstrucción documental anterior y requieren original/boletín de bolsa. NSI sigue tentativo y NSH sin ticker primario confirmado. EMA.TO y sus precios mensuales retrospectivos no se adoptan como sustituto.
- **Raytheon / RTX:** [8-K de cierre de fusión](https://www.sec.gov/Archives/edgar/data/1047122/000119312520097237/d827106d8k.htm) y [aviso NYSE](https://www.sec.gov/Archives/edgar/data/876661/000087666120000291/ruleprovisionnotice.htm) confirman RTN suspendida el 2020-04-03 y canje por 2.3348 UTX. La serie larga RTX no es la serie antigua RTN; se delimita desde 2020-04-03 para esta evaluación.
- **Gazprom:** el [prospecto del emisor alojado en bolsa](https://ise-prodnr-eu-west-1-data-integration.s3-eu-west-1.amazonaws.com/legacy/Base%20Prospectus_58b2c5ee-a08a-46a8-8dff-1d9fbbe84ec0.pdf#page=158) distingue recibos de 1996 y conversión al programa de 2006. El [aviso del emisor en SGX de 2022](https://links.sgx.com/FileOpen/2022.04.29%20Gazprom%20delisting%20of%20depositary%20receipts.ashx?App=Announcement&FileID=715527#page=1) identifica los DR y su terminación. GAZP.ME es acción local RUB; no demuestra continuidad con RTS/DR 2000–2003. El inicio 2006 del tramo MICEX es un límite conservador pendiente de maestro, no fecha de IPO del emisor ni exclusión de Gazprom histórica.

Otros límites del mapa se apoyan en [Iridium, informe 2011](https://investor.iridium.com/download/Iridium_2011_AR_FINAL.pdf#page=84), [Fortum](https://www.fortum.com/investors/share-information), [Fortis 2016](https://www.fortisinc.com/docs/default-source/finance-regulatory-reports/annual-reports/fortisar2016_sedar.pdf#page=12), [Rocket Lab](https://rocketlabcorp.com/updates/rocket-lab-completes-merger-with-vector-acquisition-corporation-to-become-publicly-traded-end-to-end-space-company/) y [comunicado Exelon del 2000](https://www.sec.gov/Archives/edgar/data/1109357/000095015700000578/0002.txt). Para límites no revalidados externamente, como el IPO Hydro One o Telesat, se conserva el respaldo y las reservas de las investigaciones originales. No todos son fechas exactas de primera sesión: algunos delimitan la combinación corporativa.

## Cómo interpretar el inventario

La clave es `id_registro`, con candidato, instrumento y fuente distinguibles. `id_candidato` enlaza con [empresas_candidatas.csv](../../docs/investigacion_empresas_candidatas/empresas_candidatas.csv), que conserva exposición y evidencia empresarial. El mapa permite símbolos compartidos en tramos diferentes y mercados alternativos sin empalmarlos.

Los campos solicitados se complementan con:

- `estado_consulta`: `recuperada`, `error_consulta`, `vacia_no_concluyente` o `no_consultada`; separa resultado técnico de elegibilidad.
- `fin_api_exclusivo`, `version_yfinance`, `parametros_consulta`: versión exacta y solicitud reproducible.
- `numero_filas_respuesta`, `filas_sin_cierre`, `fechas_duplicadas`, `conteos_no_nulos`: separan filas devueltas de observaciones con cierre no nulo para este diagnóstico.
- `primera/ultima_observacion_identidad`, `observaciones_identidad`: fechas con cierre dentro del tramo preliminar, además de la cobertura total recibida. No se exporta la serie recortada. Los conteos de variables/acciones corresponden a **toda la respuesta**, por lo que, por ejemplo, los dividendos TSAT anteriores a 2021 no se atribuyen a Telesat.
- `metadatos_proveedor`, `url_identidad`, `estado_identidad`: evidencia y grado de identificación. La verificación automática comprueba emisor actual y correspondencia con el mapa; no certifica clase/ISIN, mercados por año ni toda la historia retrospectiva.
- `cobertura_eventos`: JSON con ID y precisión original, conteos antes/durante/después, fechas cercanas y restricciones. `fecha_consulta` es la fecha UTC de consulta de precios conservada en caché; en filas sin extracción es la fecha de revisión del registro.

| Estado de disponibilidad | Significado |
|---|---|
| `recuperada_identidad_verificada` | Coincidencia preliminar de identidad y extremos a menos de siete días del objetivo; no prueba continuidad diaria. |
| `recuperada_cobertura_parcial` | Inicio posterior o final anterior al objetivo, tramo delimitado o ausencia de observaciones cercanas; no implica exclusión. |
| `recuperada_identidad_pendiente` | Hay precios, pero emisor/mercado/moneda discrepan o falta comprobar continuidad histórica. |
| `fuente_potencial_sin_comprobacion` | Fuente/cotización identificada, sin extracción efectiva. |
| `acceso_especializado_pendiente` | Necesita credenciales, suscripción o licencia académica/comercial no confirmadas. |
| `instrumento_historico_no_identificado` | Falta resolver símbolo/maestro del instrumento histórico. |
| `error_consulta` | Falló la petición; `tipo_error` distingue conexión, restricción del proveedor, identificación/metadatos, ausencia aparente u otro error. |
| `no_elegible_eventos_documentados` | El instrumento posterior no corresponde a los episodios registrados; la consulta técnica se conserva aparte. Aplica a UAL actual, TSAT y CGN, no a sus posibles antecedentes. |
| `vacia_no_concluyente` | La petición no aporta cierres; no demuestra inexistencia. No apareció en esta corrida. |

«Información no localizada en las fuentes consultadas» es una conclusión documental acotada que requeriría búsquedas de archivos completadas. **No se asigna aquí**: los fallos Yahoo y los accesos pendientes no permiten concluir ausencia histórica. `historica_documentada_simbolo_proveedor_pendiente` acredita evidencia del instrumento antiguo, no su acceso en Yahoo; `identidad_historica_parcial` y `historico_no_identificado` conservan reservas.

Se buscan observaciones hasta siete días calendario antes y después del episodio, y dentro del intervalo documental. Un sábado sin observación durante el día puede tener viernes/lunes alrededor: ENB y Fortum en 2001-03-31 ofrecen ese ejemplo. No se mide tasa de faltantes ni se decide mover el evento a una sesión. Los meses de Delta se expanden para buscar observaciones, **sin inventar el día del incidente**. `fuera_periodo_solicitado` distingue PEG/1989 de no elegibilidad bursátil. Para Gazprom, `fuera_tramo_consultado_continuidad_pendiente` no excluye sus acciones/DR antiguos. Sin serie, la cobertura permanece `sin_comprobacion`.

## Parámetros, acceso y redistribución

Se utilizó **yfinance 0.2.64** instalado en el entorno; se inspeccionaron su firma y docstring de `PriceHistory.history`, además de la [referencia oficial](https://ranaroussi.github.io/yfinance/reference/yfinance.price_history.html). La versión web puede evolucionar; el pin y la inspección del código instalado fijan la interfaz efectivamente probada. Parámetros explícitos: `interval='1d'`, `auto_adjust=False`, `back_adjust=False`, `actions=True`, `repair=False`, `keepna=True`, `prepost=False`, `rounding=False`, `raise_errors=True`, `timeout=20`, además de `start/end` por fila.

`auto_adjust=False` conserva **Close y Adj Close separados**. No significa que OHLC sea el precio nominal original de cinta sin ajustes de splits del proveedor. [Yahoo describe Adj Close](https://help.yahoo.com/kb/SLN28256.html) como ajustado por splits y distribuciones; no se certificó su cálculo. `repair=False` evita reparaciones automáticas durante el diagnóstico. Dividendos/splits cero sólo indican que la respuesta no registra acciones de ese tipo; no prueban ausencia histórica.

Yahoo Finance es el agregador consultado; las bolsas y suministradores aguas arriba pueden diferir por mercado. La [tabla oficial de proveedores y sufijos](https://help.yahoo.com/kb/yahoo-finance-plus/partnerships-sln2310.html) se localizó indexada, pero no se recuperó íntegra por lectura directa: no se atribuye el origen de cada serie a un proveedor upstream específico. Los sufijos `.TO`, `.HE`, `.HK` y `.ME` se contrastaron con los metadatos recuperados.

La [documentación de yfinance](https://ranaroussi.github.io/yfinance/) remite a términos Yahoo y describe la API como de uso personal. La licencia del código de la biblioteca **no concede derechos sobre los datos**. No se recuperaron íntegramente las páginas legales enlazadas en esta sesión; deben comprobarse el contrato aplicable, acceso automatizado, uso académico y cualquier publicación derivada. Este repositorio público contiene sólo código, referencias y resultados de disponibilidad, **sin series financieras descargadas**. Las rutas locales de descargas/caché están ignoradas por Git; eso no sustituye revisar permisos antes de una adquisición definitiva.

Referencias adicionales de producto: [CRSP, guía de datos](https://www.crsp.org/crsp_pdf/crsp-us-stock-indexes-databases-data-descriptions-guide-crspaccess/), [TMX Daily Record](https://www.tmxwebstore.com/products/daily-record), [QuoteMedia, catálogo](https://qrm-version.wdev.quotemedia.com/pdfs/QuoteMediaDataCoverage.pdf#page=12), [Nordic HistoricalView](https://www.nasdaq.com/products/data/nordic-baltic/historicalview), [Datastream DSWS](https://developers.lseg.com/en/api-catalog/eikon/datastream-web-service), [SEP](https://data.nasdaq.com/databases/SEP/documentation?anchor=sample-data), [Alpha Vantage](https://www.alphavantage.co/documentation/), [MOEX ISS](https://www.moex.com/a2920), [Daily TAQ](https://www.nyse.com/data-products/catalog/daily-taq) e [IvyDB](https://optionmetrics.com/united-states/). Son documentación de producto, no comprobaciones de presencia de nuestros instrumentos. No se adquirieron servicios ni se asumió licencia institucional.

## Limitaciones de ejecución y siguiente intervención

El entorno restringido no resolvía dominios; las consultas se ejecutaron con red habilitada. Una prueba HTTP directa a Yahoo devolvió 429, mientras yfinance sí pudo recuperar las series; no se extrapola ese bloqueo al resto de los instrumentos. Los sondeos UALAQ, CTP, EAS y RTN terminaron en `YFTzMissingError`, clasificado como identificación/metadatos no resueltos. No se resolvió si Yahoo conserva esos precios bajo otro código. La petición auxiliar de metadatos Gazprom emitió una advertencia de posible deslistado, aunque la consulta histórica principal entregó datos: se conserva su resultado parcial.

No se completaron extracciones de CRSP, TMX, QuoteMedia, LSEG, SEP ni Nordic HistoricalView por falta de acceso confirmado. No se intentó comprarlo. Tampoco se hicieron consultas adicionales a las cotizaciones alternativas, ni series de Alpha Vantage o MOEX, por no aportar una mejora inmediata demostrada al objetivo. Se dio prioridad a una fuente común automatizable; no se usó comportamiento de rendimientos como criterio.

Orden propuesto para la adquisición definitiva, sujeto a revisión del equipo:

1. **Confirmar condiciones de uso y almacenamiento local**. Implementar después un script de descarga separado, con manifiesto de adquisición y credenciales fuera del repositorio. Acordar variables y convención de ajuste sin fijar aún muestra/metodología.
2. **Primer bloque Yahoo de acceso comprobado:** DE, VSAT, SLB, TRMB, ENB.TO y FORTUM.HE para episodios antiguos/recientes; GSAT, H.TO, IRDM, RTX, EXC y RKLB para episodios recientes. Respetar tramos del mapa; revisar Neste 2005, GSAT 2025, EXC 2022 y combinaciones/vehículos predecesores. DAL puede añadirse con reserva sobre precisión mensual y fenómeno de protones. Son 13 candidatos con observaciones cercanas, no una muestra seleccionada.
3. **Cobertura por validar:** obtener calendario oficial y comparar cada sesión, duplicados, cierres/volumen nulos, ajustes y acciones. Investigar hueco inicial Hydro One y 1998–1999 Fortum sólo si se requieren esas fechas; contrastar una muestra de acciones corporativas con documentos del emisor. Precisar fechas operativas, alertas y noticias antes de alinear eventos.
4. **Bloque disponible sin episodio aplicable dentro de esta búsqueda:** PEG, FTS y HAL/ALK requieren ampliar el periodo o fechar/justificar episodios. UAL actual, TSAT y CGN quedan para posibles episodios posteriores, sin retrotraerlos a 2003/2005, 1994 o 2004.
5. **Pendientes históricos:** verificar acceso universitario a CRSP para CMP98/CTP00/EAS/RTN y a TMX/QuoteMedia para NSI98/NSH99; pedir primero maestro y presencia por fecha, sin comprometer pago. UALAQ exige cobertura OTC explícita; Gazprom requiere segmento RTS/DR y licencia verificable. Si no hay acceso, conservar los registros y continuar con el primer bloque. SEP es alternativa US desde 1998 si posteriormente se autoriza un acceso existente; no asumir compra.

Validaciones de esta intervención: ejecución real del diagnóstico; 28 IDs documentales cubiertos; 37 claves únicas; separación de tramos y cotizaciones; ocho pruebas locales sobre errores, identidad, fines de semana, precisión mensual, filas sin cierre, caché y conservación de subconjuntos; regeneración sin red a partir de caché. No se valida todavía la adquisición definitiva ni la calidad econométrica.
