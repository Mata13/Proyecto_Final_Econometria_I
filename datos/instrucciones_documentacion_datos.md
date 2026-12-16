# Documentación de los datos OMNI

Agregar un `README.md` en cada una de las siguientes carpetas, siguiendo las estructuras que se indican a continuación. El objetivo es que ambos podamos entender qué datos tenemos, cómo se obtuvieron y cómo utilizarlos.

## 1. README de `datos/omni_tormentas/`

El README de esta carpeta deberá contener los siguientes apartados.

### Descripción de los datos

Explicar brevemente:

- Qué catálogo se utilizó para seleccionar las tormentas, incluyendo el nombre y enlace de la fuente original.
- Cómo se definieron las ventanas de descarga (±3 días respecto a qué fecha u hora del evento).
- Qué significan las fechas y los valores de intensidad que aparecen en los nombres de los archivos.

### Fuente y características de los datos

Completar la siguiente tabla con la información correspondiente a los datos descargados en esta carpeta.

| Característica | Descripción |
|---|---|
| Proveedor de datos | |
| Enlace a la fuente original | |
| Producto de datos utilizado | |
| Fecha de descarga | |
| Método de descarga (manual, API, script, etc.) | |
| Frecuencia temporal | |
| Zona horaria | |
| Formato de los archivos | |

### Inventario de archivos

Incluir dentro del mismo README una tabla con todos los archivos de datos que contiene la carpeta, siguiendo esta estructura:

| Nombre del archivo | Fecha del evento | Dst reportado en el catálogo (nT) | Inicio de los datos (UTC) | Fin de los datos (UTC) |
|---|---|---:|---|---|
| archivo_1.lst | AAAA-MM-DD | Valor | AAAA-MM-DD HH:MM | AAAA-MM-DD HH:MM |
| archivo_2.lst | AAAA-MM-DD | Valor | AAAA-MM-DD HH:MM | AAAA-MM-DD HH:MM |

Agregar una fila por cada archivo de datos de la carpeta.

### Descripción de las columnas de los archivos de datos

Describir todas las columnas que contienen los archivos de datos de esta carpeta, respetando el orden en el que aparecen originalmente.

| Número de columna | Nombre de la variable | Descripción de la variable | Unidades |
|---:|---|---|---|
| 1 | Año | Año de la observación | No aplica |
| 2 | Día del año | Día correspondiente dentro del año | No aplica |
| 3 | Hora | Hora de la observación | Horas |
| 4 | ... | ... | ... |

Agregar una fila por cada columna de los archivos de datos, utilizando las definiciones y unidades proporcionadas por la fuente original.

### Valores faltantes o inválidos

Explicar brevemente cómo se identificaron los valores faltantes o inválidos en los archivos de datos de esta carpeta.

Completar la siguiente tabla:

| Variable | Código de valor faltante | Cantidad detectada | Tratamiento aplicado |
|---|---|---:|---|
| Variable 1 | 9999 | | |
| Variable 2 | 999.9 | | |
| Variable 3 | | | |

Los códigos anteriores son ilustrativos. Utilizar los códigos correspondientes a cada variable según la documentación original de OMNI.

Si no se aplicó ningún tratamiento, indicarlo explícitamente.

### Procesamiento de los datos

Indicar si los archivos de esta carpeta conservan los datos tal como se descargaron o si se realizó algún procesamiento posterior.

En caso de haber realizado modificaciones, describir brevemente cuáles fueron e indicar el nombre y ubicación del script o notebook utilizado.

---

## 2. README de `datos/omni_tormentas_continuo/`

El README de esta carpeta deberá contener los siguientes apartados.

### Descripción de los datos

Explicar brevemente:

- Qué información contiene la serie continua.
- Cuál es su periodo total de cobertura.
- Cómo se dividió la descarga en bloques temporales.

### Fuente y características de los datos

Completar la siguiente tabla con la información correspondiente a los datos descargados en esta carpeta.

| Característica | Descripción |
|---|---|
| Proveedor de datos | |
| Enlace a la fuente original | |
| Producto de datos utilizado | |
| Fecha de descarga | |
| Método de descarga (manual, API, script, etc.) | |
| Frecuencia temporal | |
| Zona horaria | |
| Formato de los archivos | |

### Inventario de archivos

Incluir dentro del mismo README una tabla con todos los archivos de datos que contiene la carpeta, siguiendo esta estructura:

| Nombre del archivo | Inicio de los datos (UTC) | Fin de los datos (UTC) |
|---|---|---|
| archivo_1.lst | AAAA-MM-DD HH:MM | AAAA-MM-DD HH:MM |
| archivo_2.lst | AAAA-MM-DD HH:MM | AAAA-MM-DD HH:MM |

Agregar una fila por cada archivo de datos de la carpeta.

Indicar debajo de la tabla si existen huecos o solapamientos entre los bloques temporales.

### Descripción de las columnas de los archivos de datos

Describir todas las columnas que contienen los archivos de datos de esta carpeta, respetando el orden en el que aparecen originalmente.

| Número de columna | Nombre de la variable | Descripción de la variable | Unidades |
|---:|---|---|---|
| 1 | Año | Año de la observación | No aplica |
| 2 | Día del año | Día correspondiente dentro del año | No aplica |
| 3 | Hora | Hora de la observación | Horas |
| 4 | ... | ... | ... |

Agregar una fila por cada columna de los archivos de datos, utilizando las definiciones y unidades proporcionadas por la fuente original.

### Valores faltantes o inválidos

Explicar brevemente cómo se identificaron los valores faltantes o inválidos en los archivos de datos de esta carpeta.

Completar la siguiente tabla:

| Variable | Código de valor faltante | Cantidad detectada | Tratamiento aplicado |
|---|---|---:|---|
| Variable 1 | 9999 | | |
| Variable 2 | 999.9 | | |
| Variable 3 | | | |

Los códigos anteriores son ilustrativos. Utilizar los códigos correspondientes a cada variable según la documentación original de OMNI.

Si no se aplicó ningún tratamiento, indicarlo explícitamente.

### Procesamiento de los datos

Indicar si los archivos de esta carpeta conservan los datos tal como se descargaron o si se realizó algún procesamiento posterior.

En caso de haber realizado modificaciones, describir brevemente cuáles fueron e indicar el nombre y ubicación del script o notebook utilizado.

---

## Consideraciones finales

Cada README deberá contener todos los apartados y tablas indicados para su respectiva carpeta, aunque parte de la información sea igual en ambos.

Todas las tablas deberán estar directamente dentro del README correspondiente. No es necesario generar archivos adicionales para los inventarios.

Por ahora, el objetivo es únicamente documentar los datos existentes y los procedimientos que ya se realizaron, sin necesidad de realizar nuevos análisis.