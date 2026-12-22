# Reproducción externa y preparación privada

> **Estado al 22 de diciembre de 2026:** reporte y README estudiantiles integrados para revisión. El repositorio continúa público: no se incorporaron originales ni evidencia financiera a sus destinos definitivos. Véase el [cierre vigente](cierre_entrega_estudiantes.md). Las secciones siguientes conservan la ejecución histórica; no acreditan una nueva corrida.

## Uso desde el futuro clon privado

Después de incorporar y revisar los materiales del plan del PR #6 en el destino confirmado privado, usar el entorno y comandos del [README](../README.md#reproducción-y-verificación). La revisión clonada debe contener este cierre, los originales autorizados y los productos congelados usados como referencia. El ejecutor ahora clona el commit actual, separado de las ramas; no exige que los cambios estén en `master`.

En la copia nueva retira `datos/bursatiles/procesados_locales/` heredado del clon privado y retira su seguimiento sólo del índice de la copia, registra sus huellas y copia exclusivamente los 28 pares CSV/JSON del listado transferible del PR #6, verificando sus SHA-256. Omite cachés, cookies y archivos de sesión. Esta limpieza se limita a la copia de prueba; el repositorio fuente y sus resultados congelados se conservan. Tanto el destino como la salida deben ser nuevos; `continuar` sólo se usa para una ejecución incompleta con el estado exigido por el script. El ajuste se verificó con datos sintéticos, sin ejecutar cuadernos ni estimaciones.

La instalación requiere Git, Python 3.10, acceso al índice de paquetes o paquetes locales y sockets Jupyter permitidos. El kernel `python3` dentro de `.venv-b3` debe apuntar al intérprete de ese entorno. No se ha probado una instalación limpia ni una nueva corrida integral desde un clon privado. La referencia provisional y el entorno histórico mantienen las limitaciones documentadas abajo. No ejecutar los comandos históricos `todo` o `empaquetar` para cerrar esta entrega: pueden reemplazar colecciones y manifiestos previos.

## Registro histórico preservado

> **Adición de cierre académico:** consultar [fe de erratas de CTRL-2001-11-24](fe_erratas_CTRL-2001-11-24.md), [preparación editorial](preparacion_reporte_final.md) y [pasos de incorporación privada](cierre_academico.md). Se conservan este procedimiento y sus comprobantes históricos; no se reejecuta B3. El PR #5 ya está integrado, pero el paquete financiero sigue local y pendiente de incorporación privada. La revisión detectó dos bases `.cache_yfinance` en el candidato histórico: se excluyen del nuevo plan; no ejecutar `empaquetar` ni copiar el paquete completo sin filtrar esas cachés.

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
| Finanzas, física definitiva, conjunta, estimación y verificaciones B3 | Python 3.10.12; NumPy 1.26.0, pandas 2.1.1, SciPy 1.11.4, Matplotlib 3.8.3, exchange_calendars 4.5.3, statsmodels 0.14.1 | `entornos/requirements-entrega-b3.txt`, cierre transitivo del entorno instalado |
| Exploración física histórica | Python 3.11.9 y versiones originales | `requirements.txt` del árbol original; en el candidato se conserva como `entornos/requirements-fisico-historico.txt` |
| Calendario físico provisional | Entorno físico anterior más exchange_calendars 4.13.1 | `requirements-fisica-b3.txt` junto con los requisitos físicos históricos |

Los archivos anteriores de requisitos financieros/conjuntos/estimación se
preservan sin cambios. No se unifican con el entorno físico histórico. El
`requirements.txt` del **candidato privado** contiene las versiones exactas del
cierre B3; el `requirements.txt` del **árbol actual** conserva su contenido
original. `auditoria/entorno_ejecutado.json` identifica el Python real y las
dependencias transitivas de la prueba. No es un entorno instalado desde cero.
El cierre incluye yfinance 0.2.64 porque las pruebas sintéticas de adquisición
consultan sus metadatos de versión, aun con la consulta financiera simulada.
El procesamiento desde originales no invoca al proveedor. Se necesita Git
instalado para la clonación local y los registros de procedencia.

Preparación futura en una máquina con los paquetes ya autorizados/disponibles
(no ejecutada en esta intervención):

```bash
python3.10 -m venv .venv-b3
.venv-b3/bin/python -m pip install -r entornos/requirements-entrega-b3.txt
.venv-b3/bin/python -m ipykernel install --prefix .venv-b3 --name b3-entrega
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
