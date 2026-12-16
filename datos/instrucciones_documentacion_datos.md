# Documentación de los datos OMNI

Agregar un `README.md` en cada una de las siguientes carpetas para documentar los datos descargados y facilitar su uso por ambos integrantes del equipo.

## 1. `datos/omni_tormentas/`

- Explicar brevemente el criterio de selección de las tormentas, incluyendo el nombre y enlace del catálogo original utilizado.
- Describir cómo se definieron las ventanas de descarga (±3 días, respecto a qué fecha u hora del evento).
- Explicar la nomenclatura de los archivos, incluyendo el significado de las fechas y los valores de intensidad que aparecen en sus nombres.
- Incluir un inventario con el nombre de cada archivo, el evento correspondiente, la intensidad reportada en el catálogo (indicador y unidades) y las fechas de inicio y fin de los datos descargados. Aclarar si la intensidad difiere de la observada en los datos.

## 2. `datos/omni_tormentas_continuo/`

- Describir qué contiene la serie continua, su periodo de cobertura y cómo se dividió la descarga en bloques temporales.
- Incluir un inventario con el nombre de cada archivo y las fechas de inicio y fin de su cobertura.
- Indicar si existen huecos o solapamientos entre los bloques.

## 3. Información común a ambos README

- **Fuente y adquisición:** nombre y enlace de la fuente original, producto de datos utilizado, fecha y método de descarga (manual, API, script, etc.).
- **Características de los datos:** frecuencia temporal, zona horaria y formato de los archivos.
- **Columnas:** tabla con las columnas en su orden original, nombre de la variable, significado y unidades.
- **Valores faltantes o inválidos:** códigos de relleno de cada variable (999, 9999, etc.), criterio para identificarlos, cantidad detectada y tratamiento aplicado.
- **Procesamiento:** indicar si los archivos conservan los datos originales o si fueron modificados. En caso de existir transformaciones, describirlas brevemente e indicar dónde se encuentra el código que las realiza.

La documentación debe permitir entender, localizar y utilizar los datos sin depender de explicaciones adicionales. No es necesario realizar nuevos análisis para elaborar estos README.
