# Agregación física B3: contrato, convenciones y reproducción

**Etapa:** física B3 (diagnóstico de umbrales). **Fecha:** 20–21 de diciembre de 2026 (UTC−6).
**Estado actualizado, 21 dic 2026:** módulo validado y diagnóstico definitivo ejecutado
sobre el contrato financiero original (47,220 filas, 7,185 intervalos únicos).
Véanse el [reporte definitivo](reporte_fisico_b3_definitivo.md) y el
[procedimiento conjunto](diagnostico_conjunto_b3.md). Los provisionales se conservan como antecedentes.
Nada de este documento fija umbrales definitivos.

## 1. Archivos de esta etapa

| Archivo | Qué es |
|---|---|
| `codigo/fisica_b3.py` | Módulo reutilizable: lectura de la serie, contrato de entrada, agregación, bisagras, regímenes y bloques. Reutiliza `leer_omni`, `RELLENOS`, `marcar_rellenos`, `version_dst` y `version_ae` de `codigo/omni.py`, sin modificarlo. |
| `codigo/test_fisica_b3.py` | 23 pruebas `unittest` con casos sintéticos. |
| `codigo/calendario_provisional_b3.py` | Intervalos PROVISIONALES XNYS por empresa. |
| `codigo/04_diagnostico_fisico_b3.ipynb` | Diagnóstico de umbrales y regímenes; separado de los cuadernos 01–03. |
| `entornos/requirements-fisica-b3.txt` | `exchange_calendars==4.13.1` y sus dependencias (sólo para el calendario provisional). |
| `resultados/fisica_b3/provisional/` | Intervalos provisionales, tablas `tabla_b3p_*` y figuras `fig_b3p_*`. |
| `resultados/fisica_b3/definitivo/` | Productos definitivos ejecutados con `FUENTE = "definitivo"` (tablas `tabla_b3d_*`), agregado y manifiesto físico. |
| `docs/reporte_fisico_b3_provisional.md` | Reporte breve de resultados provisionales, limitaciones y propuestas. |

## 2. Contrato de entrada

Una fila por intervalo empresa–sesión. Se aceptan columnas adicionales y **se conservan** en la salida.

| Columna | Tipo | Regla |
|---|---|---|
| `id_candidato` | texto | Identificador del inventario (`PEG`, `IRDM`, …). Sin vacíos. |
| `fecha_sesion` | `AAAA-MM-DD` | Fecha **local** de la sesión que termina el intervalo. |
| `cierre_anterior_utc` | ISO 8601 con zona UTC | Ejemplo: `1998-01-02T21:00:00Z` (también `+00:00`). |
| `cierre_utc` | ISO 8601 con zona UTC | Debe ser posterior a `cierre_anterior_utc`. |

`validar_intervalos` **falla** (no corrige) si falta una columna, si una marca no declara zona,
si su zona no es UTC (aunque represente el mismo instante, p. ej. `-06:00`), si
`cierre_anterior_utc >= cierre_utc` o si se repite el par (`id_candidato`, `cierre_utc`).

`diagnosticar_secuencia` añade, por empresa:
- `relacion_con_anterior`: `primero`, `contiguo` (empieza en el cierre previo), `hueco` o
  `solapamiento`. Un hueco o solapamiento es un problema de sincronización por explicar.
- `dias_cierre_utc_menos_fecha_sesion`: fecha UTC del cierre menos la fecha local. No se fija el
  valor correcto (depende del mercado); en XNYS provisional es 0 en los 47 230 intervalos.

## 3. Convención temporal

**Hora OMNI.** La documentación de OMNI 2 (NASA SPDF, `ow_data.html`,
https://omniweb.gsfc.nasa.gov/html/ow_data.html, consultada el 20 dic 2026) indica que el
registro con hora `HR` es el promedio de HR:00 a HR+1:00 (su ejemplo: la hora «1» va de 01:00 a
02:00). En el módulo cada hora se identifica por su **inicio** y ocupa `[HR, HR+1 h)`.

**Regla de inclusión** (HTML metodológico): una hora entra en el intervalo sólo si su intervalo
horario completo está entre los dos cierres:

```text
inicio_hora >= cierre_anterior_utc   y   inicio_hora + 1 h <= cierre_utc
```

Consecuencias: (1) la hora que empieza en el cierre actual no entra, así que **no se usa
información física posterior al cierre**; (2) la hora que empieza en el cierre anterior sí
entra, porque la regla la excluye del intervalo anterior; cada hora pertenece a lo sumo a un
intervalo de una secuencia contigua; (3) una hora que cruza un cierre que no está en punto es
**parcial**: no se usa y se cuenta en `horas_parciales_borde`. La regla para usar horas
parciales sigue siendo una decisión pendiente del equipo; con cierres XNYS no se presentan
(todos caen en hora entera UTC).

**Versiones de calidad.** `version_dst` (final hasta 2020-12-31; provisional después) y
`version_ae` (provisional 1990–2020; *quick look* desde 2021) de `omni.py`. La página de OMNI
consultada el 20 dic 2026 ya indica Dst provisional hasta 2026-10-31 y *quick look* desde el
2026-11-01; `omni.py` conserva su corte anterior (2026-09-30). Como la serie del proyecto
termina el 2026-08-01, ninguna etiqueta cambia. No se modificó `omni.py`.

## 4. Salida de `agregar_dst_ae`

Además de las columnas de entrada (con los cierres como marcas UTC):

| Columna | Significado |
|---|---|
| `duracion_h` | Horas entre los dos cierres. |
| `horas_completas_esperadas` | Horas `[HR, HR+1)` contenidas entre los cierres. |
| `horas_parciales_borde` | Horas que cruzan un cierre (0, 1 o 2). |
| `horas_en_serie` | Horas esperadas que existen en la serie OMNI. |
| `horas_validas_dst`, `horas_validas_ae` | Horas con valor (sin código de faltante). |
| `cobertura_completa_dst`, `cobertura_completa_ae` | Todas las horas esperadas tienen valor. |
| `dst_min_nt`, `ae_max_nt` | Extremos **sólo si la cobertura es completa**; si no, NaN. |
| `x_dst_nt` = −`dst_min_nt`, `x_ae_nt` = `ae_max_nt` | Intensidades de B3 (nT). |
| `dst_min_disponible_nt`, `ae_max_disponible_nt` | Extremo sobre las horas disponibles, sólo para diagnóstico. **No usar como regresor.** |
| `dst_min_inicio_hora_utc`, `ae_max_inicio_hora_utc` | Inicio de la hora del extremo. **Empate: la primera hora.** |
| `version_dst_en_extremo`, `version_ae_en_extremo` | Versión de calidad en la hora del extremo. |
| `versiones_dst_en_intervalo`, `versiones_ae_en_intervalo`, `mezcla_versiones` | Versiones presentes en el intervalo. |
| `problema_cobertura` | `ninguno` o una lista separada por `;` de `sin_horas_completas`, `horas_parciales_en_borde`, `horas_fuera_de_serie_omni`, `dst_faltante`, `ae_faltante`. |

**Sin imputación.** Un faltante nunca se rellena ni se vuelve «inactivo»: deja `x_*_nt` en NaN,
la bisagra hereda el NaN y el régimen queda NaN. Cómo tratar esos intervalos en la regresión es
decisión del equipo. En la serie actual no hay faltantes de Dst ni de AE (tabla 16).

**Regresores.** `bisagra(x, c) = max(0, x − c)/100` (sin valor por omisión para `c`; en igualdad
exacta vale 0). `regimen(z_dst, z_ae)` da `ninguno`, `solo_dst`, `solo_ae` o `ambos`.

**Bloques.** `identificar_bloques(activo, contiguo, tolerancia)`: un bloque es una sucesión de
intervalos activos con a lo sumo `tolerancia` intervalos inactivos entre dos activos; un hueco
de secuencia siempre lo corta. Tolerancia 0 es la regla principal y 1 la sensibilidad. Un
bloque no es una tormenta física.

## 5. Cómo reproducir

Desde la raíz del repositorio, en el `.venv`:

```bash
pip install -r entornos/requirements-fisico-historico.txt -r entornos/requirements-fisica-b3.txt
python -m unittest discover -s codigo -p "test_fisica_b3.py" -v
python codigo/calendario_provisional_b3.py
```

Después, abrir `codigo/04_diagnostico_fisico_b3.ipynb` y ejecutar *Restart & Run All*. No hay
aleatoriedad en el cuaderno; las pruebas usan la semilla declarada `SEMILLA_PRUEBAS = 20261220`
para generar intervalos sintéticos.

**Modo definitivo vigente:** `FUENTE = "definitivo"` es el predeterminado. Se lee
directamente `resultados/financiero/intervalos_elegibles_b3.csv`, sin copiarlo ni
regenerar el calendario. Ejecutar `python3 codigo/ejecutar_diagnosticos_b3.py fisico`.
Se verifica el SHA-256 contra el manifiesto financiero y al terminar. Se conserva
el contrato exacto de cuatro columnas. Los cinco huecos tras las exclusiones
de junio de 2005 se documentan y cortan bloques. No se sobrescriben provisionales.
El comando de instalación anterior corresponde al entorno provisional histórico;
la reproducción definitiva reutiliza el entorno financiero instalado sin cambios.

## 6. Verificación independiente

1. **Dos implementaciones** (`agregar_dst_ae` con búsqueda binaria y aritmética entera;
   `agregar_dst_ae_referencia` hora por hora con un diccionario de marcas de tiempo): coinciden
   en las 7 187 secuencias únicas provisionales y en 200 intervalos sintéticos aleatorios con
   faltantes, horas parciales y empates (`tabla_b3p_02`, prueba `DosImplementaciones`).
2. **Valor conocido 1:** aplicado a las 26 ventanas documentales de la tabla 18 dentro de la
   serie continua, el módulo reproduce exactamente `dst_min_nT`, `ae_max_nT` y la hora del
   mínimo de Dst del catálogo, que salieron de otros archivos y otro código (`tabla_b3p_02`).
3. **Valor conocido 2:** el calendario provisional da, empresa por empresa, el mismo número de
   intervalos que `pares_consecutivos_potenciales_b3` del inventario (47 230 en total); el script
   se detiene si no coincide.
4. **Valor conocido 3:** la cobertura documental por umbral reproduce la del HTML (Dst 19/18/17;
   AE 19/19/14); el cuaderno se detiene si no coincide.

## 7. Uso de IA

Módulo, pruebas, calendario provisional, cuaderno y este documento los escribió Claude
(Anthropic) a petición del equipo. Las cifras salen del código.

**Actualización de ejecución:** las dos implementaciones coinciden en los 7,185 intervalos definitivos y el contraste con las 26 ventanas conserva todos los extremos y horas Dst. La plantilla usa una selección explícita de columnas en `groupby.apply` compatible con pandas 2.1.1; la plantilla queda sin salidas y la ejecución física se guarda aparte. Adaptación y validación conjunta asistidas por Codex.
