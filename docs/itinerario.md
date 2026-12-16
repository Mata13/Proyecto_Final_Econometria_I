# Itinerario de trabajo

Por ahora vamos a completar lo que tenemos de datos físicos y bursátiles, y a cruzar los eventos que cada uno encontró. Con eso podremos decidir juntos qué empresas, fenómenos y métodos vale la pena estudiar.

## Datos físicos — Marco

- [ ] Terminar los README de las dos carpetas de OMNI siguiendo las [instrucciones de documentación](../datos/instrucciones_documentacion_datos.md).
- [ ] Comparar las tormentas que ya se tienen con los [eventos de la investigación documental](investigacion_empresas_candidatas/eventos_documentados_investigacion_empresas.md). Revisar cuáles ya están cubiertos por la serie continua y conseguir los datos físicos relevantes que falten.
- [ ] Documentar las nuevas descargas de la misma manera que las anteriores. Si algún evento o variable no está disponible, anotarlo.

## Empresas y datos bursátiles — Luis

- [ ] Descargar los precios de las empresas candidatas y de las nuevas que se identifiquen. Documentar la fuente, método y fecha de descarga, ticker, mercado, moneda, frecuencia, cobertura y ajustes de precios.
- [ ] Revisar la calidad de las series: faltantes, duplicados, anomalías, discontinuidades y cambios de ticker o acciones corporativas. Distinguir días sin negociación de faltantes reales y documentar cualquier limpieza o procesamiento.
- [ ] Revisar los eventos de la línea física que no aparecen en la investigación documental y buscar noticias, informes o fuentes que permitan identificar afectaciones y empresas relacionadas. Registrar también los casos en los que no se encuentre evidencia.
- [ ] Preparar un reporte breve de disponibilidad bursátil para todas las empresas candidatas, con las fechas efectivamente cubiertas, frecuencia, problemas de calidad y limitaciones. Así podremos ver cuáles son utilizables y cuáles requieren más información.

## Trabajo de ambos

- [ ] Cruzar los registros de datos físicos y financieros. Para facilitarlo, anotar en tablas las fechas y horas (en UTC cuando se conozcan), el fenómeno, la empresa o afectación, la fuente y el archivo de datos relacionado. Distinguir la fecha del fenómeno de la afectación y de la noticia. Si no se conoce la hora, no asignarle una arbitrariamente.
- [ ] Revisar qué empresas tienen datos físicos y bursátiles compatibles, qué mecanismos podemos justificar y cuántos episodios independientes podemos estudiar. Considerar también la variabilidad financiera y la capacidad de detectar un efecto.
- [ ] Con esa información, elegir juntos la pregunta, hipótesis, muestra, variables, ventanas y metodología que utilizaremos. Registrar lo acordado en la [bitácora](bitacora_investigacion.md) antes de continuar con la estimación.

Después del cruce distribuiremos el trabajo de análisis econométrico, validación y redacción del reporte. Cada avance debe quedar documentado junto con los archivos o resultados que genera, de manera que el otro pueda entenderlo y utilizarlo sin explicaciones adicionales.
