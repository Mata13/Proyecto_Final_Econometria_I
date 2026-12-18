# Itinerario de trabajo

Por ahora vamos a completar la documentación física y preparar el procesamiento financiero a partir de la auditoría documentada, conservando pendientes históricos y límites de cobertura. Después cruzaremos ambas líneas para decidir juntos qué empresas, fenómenos y métodos vale la pena estudiar.

## Datos físicos — Marco

- [ ] Terminar los README de las dos carpetas de OMNI siguiendo las [instrucciones de documentación](../datos/instrucciones_documentacion_datos.md).
- [ ] Comparar las tormentas que ya se tienen con los [eventos de la investigación documental](investigacion_empresas_candidatas/investigacion_inicial/eventos_documentados_investigacion_empresas.md). Revisar cuáles ya están cubiertos por la serie continua y conseguir los datos físicos relevantes que falten.
- [ ] Documentar las nuevas descargas de la misma manera que las anteriores. Si algún evento o variable no está disponible, anotarlo.

## Empresas y datos bursátiles — Luis

- [x] Concluir la [investigación documental complementaria](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md) de los 15 episodios pendientes, incluyendo mediciones, mitigaciones, incertidumbres y casos sin candidato bursátil directo.
- [x] Consolidar el [inventario de empresas candidatas](investigacion_empresas_candidatas/empresas_candidatas.csv), conservando las identidades históricas, relaciones, referencias y limitaciones de ambas investigaciones.
- [x] Investigar las fuentes financieras ya reportadas, Yahoo Finance mediante yfinance y alternativas especializadas razonables. Registrar productos concretos, acceso y condiciones de uso conocidas o pendientes en el [diagnóstico bursátil](../datos/bursatiles/README.md); las licencias institucionales no están confirmadas.
- [x] Realizar una primera evaluación de identidad y disponibilidad de los 28 candidatos: 21 series recuperadas temporalmente, 20 identidades verificadas preliminarmente y cobertura cercana para 13 candidatos. Conservar errores, tramos históricos y casos sin extracción en el [inventario de disponibilidad](../datos/bursatiles/inventario_disponibilidad.csv).
- [x] Implementar y ejecutar `codigo/financiero/verificar_disponibilidad.py`, con correspondencia de instrumentos, funciones importables, subconjuntos, caché de resúmenes y ocho pruebas sin red.
- [x] Revisar condiciones oficiales Yahoo para automatización, almacenamiento, uso académico interno e intercambio entre integrantes; documentar el impedimento inicial de permiso y distinguir código, datos y derivados.
- [x] Registrar la confirmación del usuario de haber obtenido el permiso previo y ejecutar las adquisiciones conforme a esa instrucción, con originales locales excluidos de Git.
- [ ] Anexar el documento del permiso anunciado y relacionarlo con el respaldo provisional, sin reescribir huellas históricas. Comprobar acceso universitario a CRSP, TMX, QuoteMedia o LSEG para pendientes históricos sin contratar suscripciones.
- [ ] Revisar los tramos de IRDM, TSAT, RKLB, RTX y EXC y sus acciones corporativas; contemplar los 20 candidatos en los dos bloques de adquisición, también para otros episodios compatibles, sin fijar muestra. Resolver maestro/acceso para CMP98, CTP00, EAS, RTN, NSI98, NSH99 y UALAQ; Gazprom requiere reconstrucción RTS/DR. Conservarlos pendientes si falta acceso.
- [x] Implementar `codigo/financiero/descargar_datos.py` independiente/importable: originales locales, registro con parámetros/huellas, selección, reutilización, errores y auditoría. Corregir conservación del diagnóstico y verificar las 19 pruebas sin red.
- [x] Preparar el mapa independiente de siete referencias de mercado y ejecutar el lote de 20 empresas + siete referencias: 27 registros no adquiridos por permiso no acreditado; cero consultas nuevas de series.
- [x] Comprobar cobertura y metadatos de las siete referencias iniciales y OMX Helsinki 25 adicional. Documentar código TSI/Toronto y límites de Finlandia: All-Share PI hasta 2015; OMXH25 desde 2013. No empalmar ni asignar benchmarks definitivos.
- [x] Descargar series continuas de las 20 empresas y ocho referencias con parámetros explícitos, metadatos, fechas, huellas y límites de identidad. Auditar 28 CSV + 28 JSON; comprobar reutilización de DE sin red y conservar errores/resultados anteriores.
- [x] Reproducir y documentar la auditoría independiente posterior a la adquisición: integridad, tramos, cobertura por empresa, calendarios, faltantes, precios, extremos diagnósticos y acciones estructurales. Conservar diferencias de versión y corroboraciones pendientes en [auditoria_calidad.md](../datos/bursatiles/auditoria_calidad.md).
- [x] Preparar los [fundamentos de tratamiento financiero](criterios_tratamiento_datos_financieros.md), distinguiendo criterios estructurales, propuestas operativas y decisiones pendientes, sin fijar muestra ni metodología.
- [ ] Completar corroboraciones de calendarios históricos, continuidad, ajustes y acciones corporativas identificadas en la auditoría; resolver las referencias finlandesas si Fortum resulta relevante. Revisar conjuntamente las propuestas de tratamiento.
- [ ] Implementar funciones importables de validación y procesamiento; usar los casos documentados para verificar identidad, sesiones, precios, acciones y duración de intervalos.
- [ ] Construir las series financieras procesadas con clasificaciones y motivos trazables, conservando originales y transformaciones separados.
- [ ] Construir rendimientos después de validar la convención de precios, distribuciones y continuidad.
- [ ] Realizar la exploración financiera inicial, principalmente en notebooks, para caracterizar rendimientos, volumen y variabilidad según los datos disponibles. Evaluar después intradía, opciones y volatilidad implícita si resultan pertinentes.
- [ ] Preparar los resultados financieros y sus limitaciones para integrarlos con la información física en el trabajo de ambos.

## Trabajo de ambos

- [ ] Discutir la propuesta de ampliar combinaciones empresa–episodio según mecanismo físico, exposición vigente e identidad bursátil; integrar episodios documentados, preseleccionados y detectados sistemáticamente, considerando aprendizaje, mitigación, expectativas y cronología informativa.
- [ ] Cruzar los registros de datos físicos y financieros. Para facilitarlo, anotar en tablas las fechas y horas (en UTC cuando se conozcan), el fenómeno, la empresa o afectación, la fuente y el archivo de datos relacionado. Distinguir la fecha del fenómeno de la afectación y de la noticia. Si no se conoce la hora, no asignarle una arbitrariamente.
- [ ] Revisar qué empresas tienen datos físicos y bursátiles compatibles, qué mecanismos podemos justificar y cuántos episodios independientes podemos estudiar. Considerar también la variabilidad financiera y la capacidad de detectar un efecto.
- [ ] Con esa información, elegir juntos la pregunta, hipótesis, muestra, variables, ventanas y metodología que utilizaremos. Registrar lo acordado en la [bitácora](bitacora_investigacion.md) antes de continuar con la estimación.

Después del cruce distribuiremos el trabajo de análisis econométrico, validación y redacción del reporte. Cada avance debe quedar documentado junto con los archivos o resultados que genera, de manera que el otro pueda entenderlo y utilizarlo sin explicaciones adicionales.
