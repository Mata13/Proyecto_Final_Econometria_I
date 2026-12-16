# Itinerario de trabajo

Por ahora vamos a completar la documentación física y preparar la adquisición financiera a partir del diagnóstico preliminar. Después cruzaremos ambas líneas para decidir juntos qué empresas, fenómenos y métodos vale la pena estudiar.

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
- [ ] Confirmar condiciones de uso, almacenamiento y redistribución antes de la adquisición definitiva. Comprobar si contamos con acceso universitario a CRSP, TMX, QuoteMedia o LSEG; no asumir ni contratar suscripciones.
- [ ] Revisar los tramos de IRDM, TSAT, RKLB, RTX y EXC y sus acciones corporativas; priorizar los 13 candidatos con observaciones cercanas. Resolver maestro/acceso para CMP98, CTP00, EAS, RTN, NSI98, NSH99 y UALAQ; Gazprom requiere reconstrucción RTS/DR. Conservarlos pendientes si falta acceso.
- [ ] Implementar los procedimientos de descarga en `codigo/financiero/`, después de identificar fuentes utilizables; mantener adquisición y diagnóstico en scripts independientes y funciones reutilizables importables.
- [ ] Descargar series financieras continuas, incluyendo historia previa suficiente cuando sea posible. Documentar fuente, método y fecha de descarga, ticker, mercado, moneda, frecuencia, cobertura y ajustes, respetando las condiciones de redistribución.
- [ ] Validar la cobertura y calidad efectiva: faltantes, duplicados, anomalías, discontinuidades, cambios de ticker y acciones corporativas. Distinguir días sin negociación de faltantes reales y documentar el procesamiento. Preparar un reporte breve por candidato con fechas efectivas, problemas y limitaciones.
- [ ] Realizar la exploración financiera inicial, principalmente en notebooks, para caracterizar rendimientos, volumen y variabilidad según los datos disponibles. Evaluar después intradía, opciones y volatilidad implícita si resultan pertinentes.
- [ ] Preparar los resultados financieros y sus limitaciones para integrarlos con la información física en el trabajo de ambos.

## Trabajo de ambos

- [ ] Cruzar los registros de datos físicos y financieros. Para facilitarlo, anotar en tablas las fechas y horas (en UTC cuando se conozcan), el fenómeno, la empresa o afectación, la fuente y el archivo de datos relacionado. Distinguir la fecha del fenómeno de la afectación y de la noticia. Si no se conoce la hora, no asignarle una arbitrariamente.
- [ ] Revisar qué empresas tienen datos físicos y bursátiles compatibles, qué mecanismos podemos justificar y cuántos episodios independientes podemos estudiar. Considerar también la variabilidad financiera y la capacidad de detectar un efecto.
- [ ] Con esa información, elegir juntos la pregunta, hipótesis, muestra, variables, ventanas y metodología que utilizaremos. Registrar lo acordado en la [bitácora](bitacora_investigacion.md) antes de continuar con la estimación.

Después del cruce distribuiremos el trabajo de análisis econométrico, validación y redacción del reporte. Cada avance debe quedar documentado junto con los archivos o resultados que genera, de manera que el otro pueda entenderlo y utilizarlo sin explicaciones adicionales.
