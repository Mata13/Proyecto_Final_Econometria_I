# Incorporación privada B3 · 22 de diciembre de 2026

La API de GitHub, consultada con el proveedor local de credenciales, confirmó HTTP 200, `Mata13/Proyecto_Final_Econometria_I`, `private: true` y `visibility: private`. No se guardaron credenciales. La respuesta está en [visibilidad_autenticada_local.json](visibilidad_autenticada_local.json).

Se prepararon **424 archivos de datos/evidencia**: 56 originales financieros autorizados (28 CSV y 28 JSON), 150 productos congelados preexistentes y 218 copias de evidencia en sus destinos del PR #6. Sus rutas, procedencia, tamaño y SHA-256 están en el [manifiesto final completo](manifiesto_transferencia_completada.json). El [inventario inicial](archivos_incorporados.csv) y [manifiesto inicial](manifiesto_transferencia.json) conservan el primer estado parcial, sin sobrescribirlo. Los datos financieros ya existían localmente; no se reemplazaron ni se descargaron nuevos precios.

Las **17 referencias** del reporte y README, correspondientes a 16 destinos únicos, se resuelven ahora localmente; [comprobación por enlace](referencias_financieras_resueltas.csv). La disponibilidad desde GitHub o desde otro clon requiere que los estudiantes agreguen y publiquen los archivos después de revisar esta preparación.

## Contraste con el árbol vigente

El plan histórico se contrastó archivo por archivo: 478 entradas idénticas se conservaron; 18 diferencias documentales, de código de reproducción y requisitos se preservaron en su versión actual, sin sobrescritura; 218 faltantes se copiaron; el contraste inicial conserva el estado parcial de las dos copias que se completaron después de liberar espacio. Se omitieron la nota desactualizada `LEER_ANTES_DE_REPRODUCIR.md` y la duplicación histórica de requisitos `entornos/requirements-fisico-historico.txt`, manteniendo las instrucciones y organización vigentes. Véase [decisiones_plan_actual.csv](decisiones_plan_actual.csv).

Hay una diferencia entre fuentes históricas de auditoría: para `resultados/reporte_final/auditoria/cierre_intervencion.json` se copió la versión final local cuyo hash coincide con `mapa_rutas_entrega.csv` (f70b87e44a70a182726b5f8d8d80b3a570e36c5b9a0e04b38759552c0dece567). La versión del candidato tiene hash 31a7bc926c00dbd5574301cdb1be7f58f0c3a842f5f093c5f982549d402a5770 y se conserva intacta. El manifiesto nuevo registra ambas huellas. No es una modificación del análisis ni una discrepancia numérica.

Los documentos y manifiestos recibidos son antecedentes históricos: sus referencias a visibilidad pública o estados pendientes describen el momento en que se generaron. Este comprobante registra el estado actual sin reescribirlos. Los registros de reproducción certificada y del intento histórico incompleto conservan su clasificación y bytes; no acreditan una nueva ejecución.

## Incidencia de almacenamiento resuelta

La transferencia completa prevista necesita 171,248,533 bytes de nuevas copias; había aproximadamente 105 MB libres. El primer intento se detuvo por falta de espacio; se retiraron únicamente sus 34 archivos nuevos incompletos y se verificó después la conservación de todos los preexistentes. El sistema no admite reflinks. El segundo intento dejó copias completas verificadas y ningún archivo truncado.

Tras la confirmación del usuario y comprobar aproximadamente 565 MB libres, se completaron y verificaron los **dos destinos complementarios** (111,766,137 bytes en total):

- `resultados/reporte_final/complementarios/conjunta/observaciones.csv`: 64,017,263 bytes.
- `resultados/reporte_final/complementarios/conjunta/base_econometrica_b3.csv`: 47,748,874 bytes.

El registro [pendientes_transferencia.csv](pendientes_transferencia.csv) conserva el estado anterior y sus fuentes/huellas; el manifiesto final registra ambos como copiados. Los mismos contenidos ya están en `datos/bursatiles/procesados_locales/conjunta_b3/observaciones.csv` y `base_econometrica_b3.csv`, incluidos y verificados en los 150 productos preparados para Git. Las entradas originales y las dos copias definitivas están preparadas; no quedan impedimentos de incorporación por espacio en este cierre. No se borraron datos ni archivos ajenos para ganar espacio.

## Archivos exactos para Git

[archivos_git_preparados.txt](archivos_git_preparados.txt) enumera **439 archivos**, uno por línea: los 424 datos/evidencias y los 15 comprobantes nuevos de esta carpeta. Ningún nombre de directorio sirve como sustituto del listado. Se incluyen los dos destinos cuya copia ya se completó. Los registros parciales se preservan como antecedentes, no como el estado vigente.

Se separan **206 rutas ignoradas** de originales/productos congelados en [archivos_git_ignorados.txt](archivos_git_ignorados.txt) y **233 rutas ordinarias** de evidencia/comprobantes en [archivos_git_normales.txt](archivos_git_normales.txt). El índice del proyecto no se modificó. Tras revisar, desde la raíz se pueden preparar exactamente esas rutas con:

```bash
git --literal-pathspecs add -f --pathspec-from-file=resultados/reporte_final/auditoria/transferencia_privada_20261222/archivos_git_ignorados.txt
git --literal-pathspecs add --pathspec-from-file=resultados/reporte_final/auditoria/transferencia_privada_20261222/archivos_git_normales.txt
```

Estos comandos **no se ejecutaron**. Las exclusiones globales permanecen activas. [SHA256SUMS](SHA256SUMS) permite comprobar desde la raíz todos los archivos preparados excepto el propio archivo de sumas:

```bash
sha256sum -c resultados/reporte_final/auditoria/transferencia_privada_20261222/SHA256SUMS
```

Se excluyeron cachés, cookies, credenciales, sesiones, entornos virtuales y temporales. Las dos bases `.cache_yfinance` sólo permanecen en su antecedente local; no se transfieren. El escaneo de patrones de alta confianza no encontró coincidencias en los archivos preparados; [alcance de higiene](higiene_transferencia.json). Los manifiestos históricos pueden mencionar las bases excluidas para conservar su trazabilidad, sin contener ni transferir sus valores de sesión.

Se comprobaron por hash los contenidos de los 1,472 archivos preexistentes de la instantánea: ninguno cambió ni se eliminó. Se convirtieron seis enlaces simbólicos absolutos de `conjunta_b3/revalidacion_financiera/` en enlaces relativos a los mismos productos incluidos en la lista Git, para que funcionen desde otro clon. El contenido y SHA-256 de sus destinos no cambian; [registro exacto de portabilidad](enlaces_portables.csv). El manifiesto de transferencia expresa integridad del contenido; este registro complementa los cambios de metadatos de los enlaces. README, reporte, análisis, código y resultados originales quedan intactos. HEAD e índice Git se conservan. No se hicieron commits, push, nuevas estimaciones, pruebas econométricas completas, cambios de entorno ni reproducción en otra computadora.
