# Itinerario de trabajo

Por ahora vamos a completar la documentación física, investigar las fuentes financieras y comprobar qué series podemos adquirir. Después cruzaremos ambas líneas para decidir juntos qué empresas, fenómenos y métodos vale la pena estudiar.

## Datos físicos — Marco

- [ ] Terminar los README de las dos carpetas de OMNI siguiendo las [instrucciones de documentación](../datos/instrucciones_documentacion_datos.md).
- [ ] Comparar las tormentas que ya se tienen con los [eventos de la investigación documental](investigacion_empresas_candidatas/investigacion_inicial/eventos_documentados_investigacion_empresas.md). Revisar cuáles ya están cubiertos por la serie continua y conseguir los datos físicos relevantes que falten.
- [ ] Documentar las nuevas descargas de la misma manera que las anteriores. Si algún evento o variable no está disponible, anotarlo.

## Empresas y datos bursátiles — Luis

- [x] Concluir la [investigación documental complementaria](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md) de los 15 episodios pendientes, incluyendo mediciones, mitigaciones, incertidumbres y casos sin candidato bursátil directo.
- [x] Consolidar el [inventario de empresas candidatas](investigacion_empresas_candidatas/empresas_candidatas.csv), conservando las identidades históricas, relaciones, referencias y limitaciones de ambas investigaciones.
- [ ] Investigar las fuentes financieras: revisar proveedores ya identificados; después Yahoo Finance mediante yfinance y fuentes alternativas según cobertura. Evaluar fuentes especializadas o académicas para emisores históricos cuando el esfuerzo se justifique. Registrar acceso, licencias y condiciones de redistribución.
- [ ] Comprobar preliminarmente la identidad de los instrumentos y la disponibilidad de precios diarios, ajustes, volumen y acciones corporativas. Registrar fuentes utilizables, limitaciones y cobertura preliminar, sin confundir muestras puntuales con series completas.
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
