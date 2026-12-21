# Validación y diagnóstico financiero B3

Ejecución del 20 de diciembre de 2026 (UTC−6), partiendo de `master` actualizado `78eae59`. Procedimiento y reproducción: [PROCESAMIENTO_B3.md](../../codigo/financiero/PROCESAMIENTO_B3.md). Cifras de cobertura verificables en [cobertura_b3.csv](cobertura_b3.csv) y procedencia/huellas en [validacion_financiera_b3.json](validacion_financiera_b3.json). Se conservan los nueve instrumentos, recortes y SPY ajustado único acordados.

## Resultado y reconciliación de intervalos

**47,220 intervalos financieramente elegibles**, frente a **47,230** pares potenciales previos. La diferencia es **−10** por una excepción horaria pendiente de certificar para SPY/AMEX el 1 de junio de 2005. No se pierde cobertura por precios nulos, no positivos o sesiones ausentes en los tramos seleccionados.

| Empresa | Primer cierre del tramo | Sesiones esperadas | Pares previos | Intervalos elegibles | Diferencia |
|---|---|---:|---:|---:|---:|
| PEG | 1998-01-02 | 7,188 | 7,187 | 7,185 | −2 |
| IRDM | 2009-09-29 | 4,235 | 4,234 | 4,234 | 0 |
| GSAT | 2006-11-02 | 4,965 | 4,964 | 4,964 | 0 |
| DE | 1998-01-02 | 7,188 | 7,187 | 7,185 | −2 |
| HAL | 1998-01-02 | 7,188 | 7,187 | 7,185 | −2 |
| SLB | 1998-01-02 | 7,188 | 7,187 | 7,185 | −2 |
| RTX | 2022-09-14 | 973 | 972 | 972 | 0 |
| EXC | 2022-02-03 | 1,126 | 1,125 | 1,125 | 0 |
| TRMB | 1998-01-02 | 7,188 | 7,187 | 7,185 | −2 |

Todos terminan el 2026-07-31. El primer rendimiento termina en la segunda sesión del tramo: 1998-01-05 para las cinco historias largas, 2009-09-30 IRDM, 2006-11-03 GSAT, 2022-09-15 RTX y 2022-02-04 EXC. No se usa el cierre previo al inicio de ningún tramo. La serie descriptiva global SPY tiene 7,185 intervalos, sin duplicarla por empresa.

Los diez enlaces excluidos terminan **2005-06-01 y 2005-06-02**, para PEG, DE, HAL, SLB y TRMB. Se conserva cada precio original, pero no se inventa su instante efectivo. La sesión 2005-06-03 vuelve a ser elegible contra el cierre del día 2; no se calcula un rendimiento que salte del 31 de mayo al 2 de junio. Los nueve primeros cierres tampoco producen rendimientos y ya estaban descontados en los 47,230 pares previos. Motivos exactos: [exclusiones_intervalos_b3.csv](exclusiones_intervalos_b3.csv).

## Integridad, identidad y precios

- Se verificaron **28 CSV y 28 JSON** contra las huellas del registro, correspondencias internas y huellas históricas de selección; se repitió la comprobación al terminar. Todos permanecen íntegros. No se realizaron nuevas adquisiciones financieras.
- Se comprobaron identidad/ticker del instrumento seleccionado, moneda USD, tipo acción/ETF y fechas locales sin duplicados ni desorden. La identidad continúa teniendo el alcance preliminar documentado: no acredita exposición económica constante en toda la historia.
- En las sesiones esperadas de las nueve empresas y SPY: **cero filas ausentes, cero precios faltantes, cero precios inválidos**, cero precios con observación fuera del calendario y cero infracciones OHLC con tolerancia absoluta `1e-8`.
- Se distingue fin de semana, festivo/cierre extraordinario, sesión sin fila, precio faltante e inválido. El rendimiento exige Close y Adj Close finitos y estrictamente positivos en ambos extremos; se usa exclusivamente Adj Close en la fórmula.
- **GSAT, 2018-06-26:** volumen cero y cierre idéntico al registro previo. Es una señal de posible arrastre en una sesión esperada; queda marcada y **conservada**. No hay evidencia suficiente para llamarla error o corregirla.
- Se mantuvieron todos los extremos elegibles. Ninguna observación se excluyó por magnitud, signo, correlación o relación con tormentas. No hubo correcciones, imputaciones, empalmes ni ajuste adicional de dividendos/splits.

## Acciones corporativas

Se revisaron las acciones registradas dentro de cada tramo: PEG 115, IRDM 14, GSAT 1, DE 115, HAL 115, SLB 116, RTX 15, EXC 18 y TRMB 3; SPY 115. Estos son días con acción registrada, no una certificación exhaustiva de todos los cambios empresariales.

Se comparó la evolución del cociente Adj Close/Close con los dividendos registrados: razón esperada `1/(1-D_t/Close_previo)`, tolerancia relativa `5e-6`, sin tolerancia absoluta. No hay alertas de discrepancia bajo esta comprobación interna. Un split ya incorporado a OHLC no requiere que ese cociente salte; las acciones y sus cálculos detallados quedan en almacenamiento local. La compatibilidad interna no certifica retorno total exacto, derechos de accionistas ni cambios de negocio.

- **GSAT 2025-02-11:** registro local de consolidación 1:15 concordante con R15 de la auditoría. Se conservaron exactamente los precios ajustados del proveedor; la prueba independiente del rendimiento del día descarta una aplicación adicional del split. No se exige ausencia de movimientos grandes como criterio general de validez.
- **EXC:** el factor local de distribución CEG del 2022-02-02 está fuera de todos los intervalos. El cierre inicial es 2022-02-03 y el primer par termina el 4; no se reconstruyó ni se certificó el tratamiento de la distribución excluida.
- **IRDM:** ambos extremos son posteriores o iguales a 2009-09-29; no se incorpora el vehículo GHL.
- **RTX:** ambos extremos son posteriores o iguales a 2022-09-14; no se incorpora UTX/RTN ni el periodo anterior al contrato WAAS acordado.

## Calendarios y compatibilidad UTC

Biblioteca instalada **exchange_calendars 4.5.3**, reglas locales **b3-us-2**, zona histórica `America/New_York`. Las versiones, alias, hashes de código y excepciones están en el manifiesto. Se atendieron DST y cierres abreviados; las pruebas cubren la reforma de 2007, fines de semana de 71/73 horas, festivos, abreviadas y cierres extraordinarios.

Dos bibliotecas locales coincidieron en las 7,188 fechas, tras aplicar el cierre Carter del 2025-01-09 (R13). Se revisaron dos discrepancias horarias: el **1999-12-31 se conserva el cierre 13:00 ET**, respaldado por el historial NYSE; el **2005-06-01 NYSE cerró 15:56 ET**, excepción que XNYS omite. Se incorpora esta hora para NYSE, pero **no se certifica la hora del precio diario SPY/AMEX** con un alias de otra bolsa. Por eso los diez enlaces quedan apartados, pendientes de corroboración. El traslado del fondo a Arca es posterior, desde 2009-02-24. Fuentes: [historial NYSE, revisión noviembre 2008, pp. 19 y 21](https://www.ltadvisors.net/Info/research/closings.pdf), [prospecto del fondo en SEC](https://www.sec.gov/Archives/edgar/data/884394/000095012309003326/y01192be485bpos.htm) y [reglas versionadas de exchange_calendars](https://github.com/gerrymanoim/exchange_calendars/tree/4.5.3).

Los alias no acreditan independencia de calendarios NYSE/Nasdaq/Arca ni todos los traslados históricos. No se dispone de cinta intradía para verificar la última negociación de cada valor. Son limitaciones de calendario documentadas; la tabla no debe describirse como una certificación de cada transacción histórica. **En todos los intervalos emitidos coinciden los dos cierres UTC de empresa y SPY**; la misma pareja temporal recibe el mismo rendimiento SPY.

## Diagnóstico exploratorio y sus límites

El [notebook](../../codigo/financiero/04_diagnostico_financiero_b3.ipynb) y su copia ejecutada local presentan estadísticos, distribuciones y cuantiles normales, extremos, volatilidad móvil/anual, autocorrelaciones de rendimientos/cuadrados, Pearson/Spearman con SPY, correlación móvil y bloques civiles fijos. Todos los estadísticos numéricos de rendimientos, observaciones extremas y figuras se conservan **exclusivamente en la carpeta local ignorada**.

Se observan colas más pesadas que la normal y asimetrías heterogéneas. GSAT concentra alta dispersión y numerosos cierres repetidos; HAL destaca por una cola negativa pronunciada. Las variaciones de volatilidad y la dependencia en los cuadrados son compatibles con agrupamiento de volatilidad; la autocorrelación de rendimientos a un rezago es más reducida. La relación con SPY cambia por empresa y periodo; EXC muestra incluso correlaciones móviles de signo distinto en partes de su tramo. Son alertas descriptivas de heterogeneidad e inestabilidad, no pruebas de quiebres estructurales o inestabilidad de parámetros de B3.

La verificación de precios y factores no encuentra una razón mecánica para descartar los extremos. Tampoco prueba que todos sean movimientos financieros genuinos: sus noticias o causas particulares no se investigaron y permanecen sin determinar. No se atribuyen a tormentas ni se seleccionan empresas por su respuesta. Se conservan B3 y todos sus supuestos; no se han estimado regresiones, residuos o inferencia definitiva.

## Pendientes y condiciones de integración

1. Corroborar la hora/convención del precio SPY/AMEX del 2005-06-01 antes de recuperar los diez enlaces apartados; si surge incompatibilidad, mantener exclusión. No tolerar silenciosamente diferencias temporales ni cambiar la convención acordada para recuperarlos.
2. Mantener la señal GSAT 2018-06-26 y las causas de extremos como incertidumbres documentadas; no corregir sin evidencia independiente. El ajuste CEG sigue sin certificarse y permanece fuera del tramo.
3. Marco/Claude debe consumir [intervalos_elegibles_b3.csv](intervalos_elegibles_b3.csv), registrar su huella, conservar exactamente sus cuatro columnas y devolver Dst mínimo/AE máximo con cobertura horaria, bordes y estados de calidad. Sólo horas completas contenidas en el intervalo; la elegibilidad financiera no valida automáticamente cobertura física.
4. La unión posterior será local, uno a uno sobre las cuatro columnas, respetando toda la serie por empresa. Después corresponde diagnosticar soporte físico, acordar umbrales definitivos e inferencia y, en otra etapa, estimar y diagnosticar residuos/estabilidad.
5. El permiso para compartir precios y derivados continúa pendiente. La base, los diagnósticos y el cuaderno ejecutado quedan fuera de Git. El contrato de fechas está separado para coordinación.

## Verificación de entrega

**38 pruebas automatizadas aprobadas**, incluidas las 16 nuevas pruebas de procesamiento/calendarios y la reconstrucción independiente de todos los rendimientos desde los originales. El notebook se ejecutó de principio a fin: siete celdas de código sin errores, siete tablas y siete figuras locales. Se comprobaron las huellas de productos y fuentes contra el manifiesto, la plantilla sin salidas, los enlaces documentales y `git diff --check`.

Los casos de descarga de la suite previa usan respuestas simuladas: sus mensajes «descargada» no son adquisiciones reales. La ejecución del notebook requirió autorización para que Jupyter abriera sus puertos locales, bloqueados en el sandbox; no realizó consultas externas. Se verificó mediante Git que los únicos archivos previamente seguidos modificados son `.gitignore` y el README de `codigo/financiero/`; los módulos, productos y documentación financiera son archivos nuevos.

La línea física, notebooks de Marco, catálogos, originales y documentos metodológicos centrales permanecen sin modificaciones de esta intervención. No hubo commits ni push.
