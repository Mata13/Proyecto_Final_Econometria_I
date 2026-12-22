# Cierre técnico para integración académica

> **Estado posterior:** este documento es un registro histórico. El repositorio ya es privado, los requisitos se reorganizaron ([correspondencia](../entornos/README.md)) y la [guía de reproducción](reproducibilidad_entrega_final.md) describe el estado vigente.

> **Actualización de estado, 22 de diciembre de 2026:** el [cierre estudiantil](cierre_entrega_estudiantes.md) registra la integración del reporte y README, las confirmaciones humanas aportadas y la nueva consulta autenticada de GitHub. El origen sigue público y la transferencia sigue pendiente. El texto siguiente es el comprobante histórico del PR #6; sus manifiestos y su validador ligado a la base anterior se preservan sin regenerarlos.

Preparación del 21 de diciembre de 2026 (UTC−6), sobre `feat/academic-report`,
base Git `72d441c554f9a3134b1fd4e0b114bc5d7ee3b346`. B3 permanece congelado.
No se crea el reporte estudiantil `docs/reporte_final.pdf`, no se sustituye el
README y no se realizan commits, push, integración remota ni cambios de visibilidad.
En el README sólo se añade una referencia documental de cierre.

La [fe de erratas](fe_erratas_CTRL-2001-11-24.md) rectifica la interpretación de
CTRL-2001-11-24; la [preparación editorial](preparacion_reporte_final.pdf) contiene
figuras, atribuciones y rutas relativas listas para la futura redacción.

## Estado comprobado del PR y del candidato

La consulta de GitHub confirma `private=false`, `visibility=public` para
`Mata13/Proyecto_Final_Econometria_I`. El [PR #5](https://github.com/Mata13/Proyecto_Final_Econometria_I/pull/5)
ya está **cerrado e integrado**, con commit de integración `72d441c…`.
Su rama fue `feat/final-delivery`, cabeza `777a11242de9fd4e75ede38f216bd53f144ff7ac`.
Los diez archivos de su diff agregan preparación/reproducción, documentación y
exclusiones Git; el candidato financiero completo **no se incorporó** en ese PR.
La [consulta guardada](../resultados/reporte_final/auditoria/consulta_github.json)
registra metadatos, ramas y lista de archivos revisados.

Se revisa como antecedente intacto
`resultados/entrega_final_local/paquete_privado/`, junto con
`manifiesto_paquete_privado.json`. El validador verifica cada huella del candidato
y que no comparte inodos con sus fuentes del árbol actual. La deduplicación entre
copias internas no implica enlace con originales. No se vuelve a ejecutar
`empaquetar`, porque actualizaría el candidato histórico y su manifiesto.
Las adiciones editoriales de este cierre se mantienen fuera de él.

Se detectaron **dos cachés dentro del candidato histórico**:
`datos/bursatiles/descargas_locales/.cache_yfinance/cookies.db` y
`datos/bursatiles/descargas_locales/.cache_yfinance/tkr-tz.db`.
No son originales financieros ni insumos B3. El inventario histórico los rotuló
por pertenecer a `descargas_locales/`; esa rotulación es incorrecta para estos
dos archivos. Se conservan el inventario y candidato anteriores, pero el mapa
nuevo los marca **EXCLUIDOS**, sin ruta de entrega. El listado
[de archivos transferibles](../resultados/reporte_final/archivos_transferibles_privados.csv)
contiene 716 entradas y excluye ambas bases. No copiar el candidato entero ni
ejecutar el empaquetador histórico sin un filtro de cachés: podría reincorporarlas.
La primera revisión por nombres exactos pasó por alto `.cache_yfinance`; la
verificación final reconoce prefijos `.cache*` y bases de sesión `.db`.

El [plan por archivo](../resultados/reporte_final/plan_incorporacion_privada.csv)
es una comparación en seco: `identico; no copiar`, `conservar actual; revisar
diferencia` o `copiar solo tras confirmar privado`. No ejecuta copia, seguimiento
Git o publicación. Diferencias de README, requisitos y documentos exigen conservar
el trabajo vigente y revisar la intención del candidato; no reemplazar todo el
repositorio por su contenido.

## Secuencia exacta de incorporación futura

Estos pasos están **pendientes**, condicionados a confirmar la visibilidad y a
la autorización de incorporación. No se ejecutan durante esta intervención.

1. Confirmar con credenciales autorizadas la identidad del repositorio de destino
   y su propiedad privada. Una consulta autenticada de
   `GET /repos/Mata13/Proyecto_Final_Econometria_I` debe devolver tanto
   `private: true` como `visibility: private`. Puede comprobarse con
   `gh api repos/Mata13/Proyecto_Final_Econometria_I --jq '{full_name,private,visibility}'`.
   Guardar la respuesta y fecha de la comprobación. Si se eligiera otro destino,
   verificar su `full_name` explícitamente. No basta un error 404 anónimo ni el
   nombre «paquete privado». No cambiar automáticamente la visibilidad.
2. Preparar una copia de trabajo limpia del destino privado con los cambios
   editoriales de esta rama incorporados de manera revisada. No volver a integrar
   el PR #5: ya forma parte de `master`. Revalidar que las fuentes B3 mantienen
   las huellas del cierre y que el catálogo conserva sus bytes históricos.
3. Volver a ejecutar `codigo/validar_cierre_academico.py` en este árbol de origen
   para comprobar el paquete antes de transferirlo. El script usa la instantánea
   de esta intervención; en un clon con un nuevo HEAD se debe contrastar con este
   comprobante archivado, sin sobrescribirlo ni fingir el mismo HEAD.
4. Usar `plan_incorporacion_privada.csv`: copiar únicamente los archivos faltantes
   autorizados desde `paquete_privado/`, cotejando SHA-256 con su manifiesto y
   exigiendo pertenencia a `archivos_transferibles_privados.csv`.
   Para `datos/bursatiles/descargas_locales/` transferir los 28 pares CSV/JSON;
   para `datos/bursatiles/procesados_locales/` transferir los respaldos congelados
   que se desea entregar. Los idénticos se omiten y las diferencias se revisan.
   No copiar `.git`, caches de proveedor, permisos de sesión o archivos temporales.
5. Copiar el contenido local de `principal/`, `complementarios/`, `auditoria/`,
   inventarios y registros de reproducción a sus destinos exactos del
   `mapa_rutas_entrega.csv` bajo `resultados/reporte_final/`. No anidar
   `paquete_privado/` dentro de la entrega. Conservar los manifiestos históricos;
   registrar las equivalencias de rutas y hashes en un manifiesto nuevo de
   transferencia. Si ya existe un destino, exigir igualdad o revisión; no
   sobrescribir los nuevos comprobantes de cierre.
6. Mantener `requirements.txt` histórico en el árbol vigente y usar explícitamente
   `entornos/requirements-entrega-b3.txt` para B3. El candidato propone otro
   `requirements.txt` y una copia histórica en `entornos/requirements-fisico-historico.txt`;
   esa diferencia no se adopta de manera automática. No mezclar entornos.
7. Sólo en el destino confirmado privado, preparar una lista explícita de archivos
   financieros a seguir. Las reglas actuales los ignoran, por lo que una inclusión
   futura debe hacerse por rutas revisadas (por ejemplo con `git add -f -- <rutas>`
   exactas del manifiesto), sin eliminar protecciones globales ni usar
   `git add -f .`. Revisar el diff preparado y escanear secretos antes de cualquier
   commit. **Nada de este paso se ejecutó aquí.**
8. Los estudiantes completan `docs/reporte_final.pdf` y el README sintético de
   presentación/reproducción. Integran la fe de erratas, seleccionan las nuevas
   figuras y verifican contribuciones, declaraciones y atribuciones. Comprobar
   que los enlaces del mapa se resuelven desde `docs/`; los destinos financieros
   deben dejar de estar pendientes después de la transferencia privada.
9. En un clon nuevo del repositorio privado y un entorno instalado desde cero,
   ejecutar la guía de reproducción y registrar versiones, kernel, retornos,
   logs y comparaciones. Resolver por separado el entorno histórico provisional.
   La aceptación de la modalidad privada y el acceso del profesor siguen siendo
   coordinaciones humanas pendientes, documentadas por el cierre anterior.

## Archivos y función en la entrega

La [clasificación por entrada](../resultados/reporte_final/clasificacion_insumos.csv)
conserva el inventario original de insumos con sus SHA-256 y la columna
`necesario`. El código heredado valida insumos adicionales a los usados en la
matriz numérica: no depurar adquisiciones ni referencias sólo porque no sean
regresores. El [mapa de evidencia](../resultados/reporte_final/mapa_rutas_entrega.csv)
clasifica las salidas y distingue lo disponible de lo pendiente.

| Clase | Rutas y motivo |
|---|---|
| Indispensables para reconstruir el flujo definitivo actual | `codigo/financiero/` (procesamiento, validación, selección, calendarios y cuaderno 04), `codigo/omni.py`, `codigo/fisica_b3.py`, cuaderno físico 04, `codigo/conjunta_b3.py`, cuaderno 05, `codigo/estimacion_b3.py`, `codigo/diagnosticos_estimacion_b3.py`, cuaderno 06 y ejecutores/validadores/pruebas usados por `codigo/reproducir_entrega_final.py`. Versiones exactas en `entornos/requirements-entrega-b3.txt`. |
| Originales indispensables | `datos/bursatiles/descargas_locales/`: 28 CSV y 28 JSON, incluido SPY; el lector audita todas las adquisiciones. `datos/bursatiles/registro_descargas.csv`, mapa de instrumentos, criterios/inventario empresarial, metadatos y reglas de calendario. `datos/omni_tormentas_continuo/`: originales horarios y formato. No descargar precios nuevos para sustituirlos. |
| Dependencias documentales/de validación del ejecutor heredado | Inventarios de `docs/investigacion_empresas_candidatas/`, `datos/eventos/`, originales `datos/omni_eventos/` y `datos/omni_tormentas/`, generadores/cuadernos 01–03 y tablas 08/16/18/19. El diagnóstico conjunto consume también CSV de `resultados/fisica_b3/provisional/` como contraste histórico. No forman la matriz de rendimientos pero son necesarios para el flujo completo actualmente implementado. |
| Productos definitivos regenerables y evidencia congelada | Contrato en `resultados/financiero/`, `resultados/fisica_b3/definitivo/`, bases financieras/conjuntas y estimación en `datos/bursatiles/procesados_locales/`. Son salidas que se reconstruyen desde originales; se conservan para comparación y auditoría, sin ejecutarlas en este cierre. |
| Evidencia complementaria para el reporte | `principal/`, `complementarios/`, verificaciones independientes, inventarios y `reproduccion_certificada/` de la colección local; derivados editoriales nuevos, atribuciones y esta documentación. Las tablas financieras son privadas. |
| Históricos, sin función en la matriz B3 | Figuras/cuadernos exploratorios originales, notas metodológicas previas, copia documental anterior, intento `reproduccion/` limitado por sockets. Los provisionales son históricos pero conservan la dependencia de contraste indicada arriba: no llamarlos prescindibles para el ejecutor actual. |
| Fuera de la entrega | `.git/` del candidato, `__pycache__/`, `.pyc`, checkpoints, caché del proveedor `datos/bursatiles/.cache/`, sesiones/cookies y credenciales, entornos instalados y archivos de trabajo temporal. |

## Validaciones de esta intervención

Se auditan hashes de todos los archivos existentes capturados al inicio,
incluido el candidato ignorado, los originales físicos/financieros, catálogo,
manifiestos y salidas B3. Sólo se permiten diez cambios documentales enumerados
en el comprobante; sus versiones anteriores se conservan en
`resultados/reporte_final/auditoria/documentos_base/`. Los generadores históricos
y cuadernos no se editan. El índice Git y HEAD deben permanecer idénticos.

El código editorial comprueba las fuentes antes/después de dibujar, los conteos
de regímenes contra la tabla 04 definitiva y los extremos/fechas de EV-2022-02
contra la maestra. Se revisan visualmente las tres figuras nuevas, y se validan
la decodificación PNG/JPG, XML del SVG, ausencia de recursos activos externos y
resolución de enlaces locales. La repetición del dibujado debe conservar las
huellas de las nuevas figuras en este mismo entorno.

La revisión de entrega busca patrones de credenciales de alta confianza en los
archivos actuales y en el candidato, sin imprimir valores coincidentes.
Registra las dos cachés heredadas y comprueba su exclusión de la lista de
transferencia; los directorios financieros ignorados siguen sin archivos
rastreados. La caché local `datos/bursatiles/.cache/` y los bytecodes preexistentes
siguen ignorados y fuera del candidato. Las dos bases `.cache_yfinance` copiadas
históricamente se preservan sólo como antecedentes locales; no se usa ni se
transfiere su contenido. El escaneo no acredita ausencia
matemática de todo secreto posible ni audita todo el historial Git.

El [comprobante de revisión](../resultados/reporte_final/auditoria/revision_entrega.json)
y el [contraste de integridad](../resultados/reporte_final/auditoria/integridad_despues.json)
registran resultados y archivos creados/modificados. Se generan con
`PYTHONDONTWRITEBYTECODE=1 python3 codigo/validar_cierre_academico.py`.
No se repiten las suites econométricas: esta intervención sólo cambia documentos
y presentación, y verifica los productos congelados mediante sus huellas.

Resultado final: **1,435 archivos preexistentes comprobados**, 1,425 idénticos y
diez documentos con cambios editoriales respaldados. Los **718 archivos del
candidato histórico** mantienen sus huellas; dos cachés quedan excluidas de la
lista de 716 archivos transferibles. El plan distingue 484 idénticos, 220
faltantes que requieren incorporación privada y doce diferencias para revisión.
El mapa contiene 632 correspondencias y la clasificación conserva 200 entradas
de reproducción. Las cuatro figuras derivadas repiten sus bytes en el entorno
actual; [comprobante de repetición](../resultados/reporte_final/auditoria/verificacion_editorial.json).
Los enlaces locales, la sintaxis de ambos scripts y `git diff --check` pasan.
El escaneo de alta confianza no produjo coincidencias; no hay archivos seguidos
en las tres rutas financieras/locales protegidas. HEAD e índice Git no cambiaron.

## Alcance de reproducción y pendientes críticos

| Aspecto | Estado y comprobante |
|---|---|
| Reconstrucción definitiva de B3 | Ya realizada en otra carpeta de la misma máquina desde originales financieros, sin derivados locales iniciales; comprobantes históricos en `resultados/entrega_final_local/reproduccion_certificada/ejecucion.json` y `comparacion_productos.json`. Se preservan sin reejecución. |
| Reproducción histórica integral | Parcialmente pendiente: calendario provisional exige `exchange_calendars 4.13.1`; el entorno ejecutado dispone de 4.5.3. Se reutilizaron provisionales versionados como referencias. No se certifica el entorno físico histórico Python 3.11.9. |
| Instalación en otra máquina | No comprobada; falta instalar dependencias desde cero y confirmar kernel/ruta de Python y sockets Jupyter. No confundir la copia nueva con una máquina limpia. |
| Incorporación privada | Pendiente: el repositorio sigue público. No se mueve ni se sigue información financiera. |
| Atribuciones | SVG disponible con variante de contraste; confirmar autoría individual con estudiantes. JPG disponible y atribuido en el marco existente; falta conservar comprobante primario de licencia específica CC BY 4.0/pie de Fig. 1 de Pennati, cuyo acceso completo falló en este cierre. |
| Textos y entrega | Reporte y README finales a cargo de estudiantes; contribuciones, declaraciones personales y verificaciones bibliográficas siguen pendientes donde corresponda. Verificar acceso y modalidad de recepción con el profesor. |

Los nuevos archivos son los dos scripts editoriales/de validación, las tres
notas de cierre, cuatro figuras derivadas (tres PNG y un SVG), su manifiesto,
mapas CSV y comprobantes bajo `resultados/reporte_final/`. El inventario exacto
se obtiene del contraste de integridad. No se publica nada.
