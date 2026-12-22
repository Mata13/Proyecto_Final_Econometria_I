# Guía de reproducción

Esta guía amplía las instrucciones del [README](../README.md#reproducción-y-verificación). La primera parte describe el procedimiento vigente y lo que se ha comprobado; la segunda conserva el registro de la reconstrucción del 21 de diciembre de 2026.

## Procedimiento vigente

1. **Clonar** la rama principal con `git clone -c core.longpaths=true`. El archivo `.gitattributes` evita que Git cambie los finales de línea y, con ellos, las huellas SHA-256.
2. **Instalar** Python 3.10.12 y [requirements.txt](../requirements.txt) en un entorno nuevo, y registrar el kernel `python3` dentro de ese entorno. `.venv-b3/bin/python -m jupyter kernelspec list` permite comprobar que el kernel apunta al entorno. Los [entornos históricos](../entornos/README.md) no se necesitan.
3. **Comprobar los originales**: 28 CSV y 28 JSON en `datos/bursatiles/descargas_locales/`. Sin ellos el ejecutor se detiene al preparar la copia.
4. **Ejecutar** `codigo/reproducir_entrega_final.py probar` con una carpeta de destino y una de salida que no existan.

El ejecutor clona el commit actual en la carpeta de destino, retira de esa copia los productos financieros procesados, copia los 56 originales verificando sus huellas y reconstruye todas las etapas. El repositorio de origen y sus resultados no se modifican. Los cambios que no estén en un commit no se incluyen en la prueba.

Requisitos del sistema: Git, `/tmp` o una carpeta equivalente, enlaces simbólicos y sockets locales para Jupyter. Se recomienda Linux, macOS o WSL. En Windows nativo no se ha probado.

**Cómo leer el resultado.** `comparacion_productos.json` indica, para cada producto, si la huella es idéntica y, si no lo es, la diferencia numérica máxima. Los campos globales de igualdad exigen huellas idénticas, así que pueden ser falsos en otro procesador aunque todas las cifras coincidan dentro de la tolerancia (relativa 1e-10, absoluta 1e-12). En ese caso debe revisarse la diferencia por archivo.

No deben usarse los comandos `todo` y `empaquetar` de `codigo/preparar_evidencia_final.py`: pertenecen a la preparación histórica y pueden reemplazar colecciones ya congeladas.

## Prueba en otra computadora

Realizada el 22 de diciembre de 2026 con asistencia de Claude, en un equipo Linux distinto del de desarrollo, sobre una copia nueva del commit `d3b52b3` con la reorganización de requisitos ya aplicada.

**Datos.** Los 438 archivos listados en el [registro de incorporación](../resultados/reporte_final/auditoria/transferencia_privada_20261222/SHA256SUMS) coinciden con su huella, incluidos los 56 originales de precios.

**Instalación.** Python 3.10.12, entorno vacío e instalación desde el índice público con el `requirements.txt` de la raíz. Terminó sin errores y `pip check` no encontró conflictos.

**Ejecución.** Se usó el comando `probar` del procedimiento vigente, sin modificar parámetros, umbrales, muestras ni estimadores. Tardó 393 segundos.

| Etapa | Resultado |
|---|---|
| Eventos, cuadernos exploratorios 01 a 03 y catálogo | Ejecutados |
| Selección de empresas | Ejecutada; inventario idéntico |
| Calendario provisional de la etapa exploratoria | No regenerado: exige `exchange_calendars` 4.13.1 |
| Procesamiento financiero desde los originales y su cuaderno | Ejecutados |
| Agregación física (cuaderno 04) y diagnóstico conjunto (cuaderno 05) | Ejecutados |
| Estimación (cuaderno 06), segunda corrida y validación final | Ejecutadas; las dos corridas coinciden en 37 de 37 productos |

**Pruebas:** 102 aprobadas de 102 (23 físicas, 38 financieras, 19 de integración y 22 de estimación), sin omisiones.

**Comparación con los 97 productos entregados**

| Productos | Comparados | Resultado |
|---|---:|---|
| Tablas CSV | 67 | 36 con SHA-256 idéntico y 31 dentro de la tolerancia. Diferencia absoluta máxima: 5.8e-11, en una suma de cuadrados |
| Figuras PNG | 28 | Ningún píxel distinto; cambian los bytes del archivo |
| Contraste con la implementación estándar (JSON) | 1 | Diferencia máxima 1.7e-15 |
| Reporte técnico de estimación | 1 | Cambia sólo el conteo de archivos previos revisados |

Los campos `tablas_definitivas_identicas` y `flujo_definitivo_reproducido` de `ejecucion.json` quedaron en falso porque exigen huellas idénticas en todas las tablas. Los campos `misma_maquina` e `instalacion_entorno_limpio` son textos fijos del programa y no describen esta prueba.

Las figuras de la exploración inicial se volvieron a dibujar, pero no forman parte de la comparación.

**Lo que no se ha comprobado:** la ejecución en Windows nativo y el entorno histórico de la exploración física (Python 3.11.9).

## Registro histórico de la reconstrucción del 21 de diciembre

El texto siguiente describe la preparación anterior al cierre y se conserva por trazabilidad. Los estados que menciona (repositorio público, materiales pendientes de incorporar, instalación no probada) corresponden a esa fecha. Los requisitos se citan con su ubicación actual; la [tabla de correspondencia](../entornos/README.md#correspondencia-con-los-manifiestos) indica la anterior.

> **Adición de cierre académico:** consultar [fe de erratas de CTRL-2001-11-24](fe_erratas_CTRL-2001-11-24.md), [preparación editorial](preparacion_reporte_final.pdf) y [pasos de incorporación privada](cierre_academico.md). Se conservan este procedimiento y sus comprobantes históricos; no se reejecuta B3. El PR #5 ya está integrado, pero el paquete financiero sigue local y pendiente de incorporación privada. La revisión detectó dos bases `.cache_yfinance` en el candidato histórico: se excluyen del nuevo plan; no ejecutar `empaquetar` ni copiar el paquete completo sin filtrar esas cachés.

Este procedimiento complementa el README histórico, sin sustituirlo por un
reporte final. Base congelada: `9afa08bf5613fff223ff6b7fddd7492b49dbf630`.
No instala paquetes ni descarga datos durante la ejecución de las pruebas.

## Insumos y estructura

El candidato local `resultados/entrega_final_local/paquete_privado/` contiene
`README.md`, `requirements.txt`, `.gitignore`, `datos/`, `codigo/`, `docs/`,
`entornos/` y `resultados/reporte_final/`. No contiene `.git`, commits ni una
declaración de entrega completada. Su `LEER_ANTES_DE_REPRODUCIR.md` explica la
correspondencia con el árbol de trabajo.

`resultados/entrega_final_local/insumos_reproduccion.csv` identifica todos los
originales y metadatos financieros con sus rutas y huellas, además de código,
datos físicos y referencias históricas. Deben acompañar al repositorio privado:

1. Los 28 CSV y 28 JSON de `datos/bursatiles/descargas_locales/`. Aunque se estiman
   nueve empresas, el lector verifica las 28 adquisiciones completas; SPY es el
   benchmark de la estimación y las demás adquisiciones conservan trazabilidad.
2. `datos/bursatiles/registro_descargas.csv`, mapa de instrumentos y referencias,
   inventarios, criterios empresariales congelados y documentación de calendario.
   Las cachés de proveedores y de permiso no son entradas numéricas del flujo.
3. Originales OMNI continuos, por tormenta y por evento, sus descripciones,
   `datos/eventos/` y la referencia física local. No se consultan fuentes nuevas.
4. Código y cuadernos fuente; para la comparación histórica, los provisionales
   versionados y los manifiestos antiguos. La base financiera, los rendimientos,
   el contrato definitivo, el agregado físico definitivo, la base conjunta y las
   estimaciones se regeneran en la copia de prueba.

Las exclusiones Git de originales/derivados financieros siguen activas. El
paquete entero también está ignorado mientras el repositorio sea público. Para
incorporarlo posteriormente, comprobar primero la visibilidad privada y revisar
`manifiesto_paquete_privado.json`; no basta con clonar el origen público, porque
allí no están los originales financieros. Esta intervención no hace `git add`,
commit, push ni cambios de visibilidad.

## Entornos separados

| Etapa | Entorno documentado | Archivo exacto |
|---|---|---|
| Finanzas, física definitiva, conjunta, estimación y verificaciones B3 | Python 3.10.12; NumPy 1.26.0, pandas 2.1.1, SciPy 1.11.4, Matplotlib 3.8.3, exchange_calendars 4.5.3, statsmodels 0.14.1 | `requirements.txt`, cierre transitivo del entorno instalado |
| Exploración física histórica | Python 3.11.9 y versiones originales | `entornos/requirements-fisico-historico.txt` |
| Calendario físico provisional | Entorno físico anterior más exchange_calendars 4.13.1 | `entornos/requirements-fisica-b3.txt` junto con los requisitos físicos históricos |

Los archivos anteriores de requisitos financieros/conjuntos/estimación se
preservan con sus versiones exactas. No se unifican con el entorno físico
histórico. `auditoria/entorno_ejecutado.json` identifica el Python real y las
dependencias transitivas de la prueba. No es un entorno instalado desde cero.
El cierre incluye yfinance 0.2.64 porque las pruebas sintéticas de adquisición
consultan sus metadatos de versión, aun con la consulta financiera simulada.
El procesamiento desde originales no invoca al proveedor. Se necesita Git
instalado para la clonación local y los registros de procedencia.

Preparación futura en una máquina con los paquetes ya autorizados/disponibles
(no ejecutada en esta intervención):

```bash
python3.10 -m venv .venv-b3
.venv-b3/bin/python -m pip install -r requirements.txt
.venv-b3/bin/python -m ipykernel install --prefix .venv-b3 --name python3
```

Los ejecutores actuales solicitan el kernel `python3`. Antes de ejecutar,
comprobar con `.venv-b3/bin/python -m jupyter kernelspec list` que el kernel
seleccionado apunta a ese intérprete. Puede registrarse como `python3` dentro
del prefijo del entorno (`--prefix .venv-b3 --name python3`), sin reemplazar el
kernel de otro entorno. El archivo `kernel.json` debe señalar el Python del
entorno B3. Los sockets locales de Jupyter deben estar permitidos.

Crear un segundo entorno con Python 3.11.9 para los requisitos físicos
históricos/provisionales; registrar y seleccionar su propio kernel. No instalar
los dos conjuntos en el mismo entorno. No se ensayó su instalación aquí y no
se promete que todas las versiones históricas estén disponibles en un índice.

## Prueba realizada desde otra carpeta

Se ejecutó este comando, con permisos para los sockets locales de Jupyter:

```bash
OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg python3 codigo/reproducir_entrega_final.py probar \
  --destino /tmp/econometria_entrega_limpia_20261221_b \
  --salida resultados/entrega_final_local/reproduccion_certificada
```

El ejecutor rechaza destinos existentes y destinos dentro del repositorio.
Clona localmente `master`, sin red ni commits, añade el ejecutor nuevo aún sin
commit y copia **sólo los originales financieros** desde el árbol de origen.
Comprueba que no existe `datos/bursatiles/procesados_locales/` antes de ejecutar
y elimina los productos definitivos heredados del clon. Los provisionales
versionados permanecen explícitamente como referencias del contraste histórico
exigido por `conjunta_b3.py`; no intervienen en el cálculo de rendimientos o en
las matrices de estimación. Esa dependencia impide declarar cumplida la prueba
estricta de todo el historial sin derivados previos.

El orden ejecutado queda registrado por etapa en `ejecucion.json`:

1. Scripts de verificación/resumen/maestra de eventos.
2. Cuadernos 01, 02 y 03, guardando los ejecutados en la copia y sin alterar
   plantillas. Se ejecutaron con el Python disponible; esto no certifica su
   antiguo entorno 3.11.9 ni la igualdad binaria de sus gráficos históricos.
3. Catálogo y selección empresarial con criterios congelados. Se exige
   inventario empresarial idéntico al de origen.
4. Intento explícito de calendario provisional: falla al exigir 4.13.1 frente
   a 4.5.3. El fallo se conserva y no se cambia la condición del script.
5. `python3 -m codigo.financiero.procesar_finanzas`, desde originales; después
   `python3 -m codigo.financiero.ejecutar_notebook`.
6. `codigo/ejecutar_diagnosticos_b3.py fisico`, `conjunto` y `financiero`.
7. `codigo/validar_estimacion_b3.py preparar`, `notebook`, `pruebas`,
   `reproducir` y `validar`. El nuevo cierre de la prueba no sustituye el cierre
   histórico: congela la misma configuración antes de estimar y se compara la
   selección de bloques con el producto histórico.
8. Comparación contra tablas/figuras del origen; separación entre diferencias
   de bytes, contenido numérico y reporte con distinto conteo de antecedentes.

`ejecucion.json` y los logs son la autoridad sobre etapas realmente completadas,
tiempos y estado final. `comparacion_productos.json` reporta SHA-256 y, cuando
un CSV difiere, columnas y errores máximos con `rtol=1e-10, atol=1e-12` como
criterio informativo de reproducción. No se alteran las tolerancias del estimador.
Los notebooks ejecutados están en la copia bajo sus rutas habituales; sus
metadatos de ejecución no tienen por qué coincidir binariamente.

El ejecutor se interrumpió después de estimar, antes de registrar el final de
las pruebas. Se completó la misma copia sin reconstruir otra vez sus insumos:

```bash
OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg python3 codigo/reproducir_entrega_final.py continuar \
  --destino /tmp/econometria_entrega_limpia_20261221_b \
  --salida resultados/entrega_final_local/reproduccion_certificada
OPENBLAS_NUM_THREADS=1 python3 codigo/reproducir_entrega_final.py comparar \
  --destino /tmp/econometria_entrega_limpia_20261221_b \
  --salida resultados/entrega_final_local/reproduccion_certificada
```

La continuación repitió las suites para registrar retorno satisfactorio,
ejecutó la segunda corrida y validó. `comparar` amplía la comprobación a las
figuras definitivas/conjuntas/financieras y a la referencia estándar. El resumen
numérico generado está en `resultados/entrega_final_local/resumen_ejecucion.md`.
Los cuadernos y manifiestos de la copia se conservan además en
`reproduccion_certificada/productos_ejecutados/`, con sus huellas.

La prueba anterior, detenida por sockets, se conserva en
`resultados/entrega_final_local/reproduccion/`. No se presenta como completada.
La prueba exitosa por carpeta tampoco equivale a instalar dependencias o
reproducir desde otra máquina. El JSON mantiene explícitamente falsa la
reproducción histórica integral mientras quede esa limitación.

## Regeneración de la colección y preparación del candidato

Sobre los productos ya ejecutados, sin reestimar:

```bash
OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg python3 codigo/preparar_evidencia_final.py todo
python3 codigo/preparar_evidencia_final.py empaquetar
```

Después de ejecutar la comparación de una prueba nueva, el comando
`python3 codigo/preparar_evidencia_final.py resumen` conserva sus comprobantes y
genera el resumen técnico. El comando se usa antes de `empaquetar` para incluir
los comprobantes en el candidato.

`todo` captura una instantánea si todavía no existe; preserva una anterior,
genera tablas/afirmaciones, contrasta originales/HAC/Holm/calendario, produce
inventarios y copia complementarios sin tocar las salidas fuente. `integridad`
comprueba que los archivos protegidos no cambiaron. `empaquetar` copia los
insumos, código, productos y documentación al candidato y genera su manifiesto;
no publica nada. Ejecutarlo después de terminar la comparación para incluir
el inventario actualizado. La colección principal se aloja en
`resultados/reporte_final/` dentro del candidato; sus fuentes y configuraciones
se conservan en los manifiestos.

## Discrepancias y alcance pendiente

La fuente documental antigua del manifiesto de selección se conserva mediante
una copia recuperada desde `34fc3f8`, su diff posterior y explicación en
`auditoria/`. No se corrige retrospectivamente el manifiesto. El contraste PMC
registra diferencias conocidas de 1999-12-31, 2005-06-01 y 2025-01-09, sin
modificar el calendario usado. Las diferencias numéricas y tolerancias de
implementaciones alternativas están en `auditoria/verificacion_independiente.json`.

Falta la reproducción histórica estricta con su entorno provisional, la
instalación en una máquina limpia, la incorporación privada autorizada y la
redacción/revisión humana. No se completan declaraciones personales, contribuciones
ni verificaciones bibliográficas en nombre de los integrantes.
