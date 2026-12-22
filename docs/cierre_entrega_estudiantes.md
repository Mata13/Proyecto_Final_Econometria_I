# Integración estudiantil y cierre de entrega

> **Estado posterior:** este documento es un registro histórico. El repositorio ya es privado, los requisitos se reorganizaron ([correspondencia](../entornos/README.md)) y la [guía de reproducción](reproducibilidad_entrega_final.md) describe el estado vigente.

22 de diciembre de 2026 (UTC−6), rama `feat/final-report`, base `f85cb59239c7476039632d964a14530771d5f971`.

Se integró `README_final.md` como [README de la raíz](../README.md), conservando el archivo recibido. El [reporte estudiantil](reporte_final.pdf) ya estaba en su destino solicitado y se revisó allí. Se conservaron su estructura, estilo narrativo, contenido conceptual, metodología e interpretación. No se ejecutaron cuadernos, descargas, nuevos análisis ni estimaciones. No se hicieron commits, push ni cambios en el índice Git.

## Cifras y correcciones

El [cotejo por cifra](../resultados/reporte_final/auditoria/integracion_estudiantil/cotejo_cifras.csv) contrasta los cinco cuadros del reporte con los CSV originales: muestra/primer cierre, regímenes, coeficientes e IC, Wald/Holm y sensibilidades de EXC. Incluye las cifras principales repetidas en el README, ajuste incremental, sensibilidad de covarianza, exclusiones de EXC, signos, pruebas residuales y los comprobantes históricos de reproducción. Las fuentes y sus hashes se contrastan con la procedencia de las tablas y el [índice de evidencia](evidencia_reporte_final.pdf).

| Lugar | Texto recibido | Texto integrado | Justificación |
|---|---|---|---|
| Reporte, tabla 3, SLB, límite superior del IC de gamma AE | 0.0619 | **0.0620** | Original `ic95_superior_marginal=0.061989558136783744` en `datos/bursatiles/procesados_locales/estimacion_b3/coeficientes_principales.csv`; redondeo a cuatro decimales. La tabla principal 03 conserva el mismo valor original. |
| README, cobertura física | «desde enero de 1998 hasta agosto de 2026» | «del 1 de enero de 1998 al 1 de agosto de 2026 a las 23 UTC» | Precisión de extremos según tabla 16; se mantienen 250,560 horas por índice. |
| Reporte, fuente de tabla 5 | Sólo tabla de sensibilidad EXC | Se añade `complementarios/estimacion/wald_complementarios.csv` | La tabla 07 contiene las pendientes y sus p individuales; los p Wald del cuadro provienen de este otro producto. No se modifican las cifras. |

Las fechas del primer cierre de la tabla 1 se cotejan con el extremo inicial del intervalo, no con la primera sesión del rendimiento: por ejemplo, 1998-01-02 frente a 1998-01-05. No se corrigen fechas que ya son correctas. Los porcentajes de regímenes usan intervalos únicos; los incrementos de R² se expresan en puntos porcentuales. Los IC son marginales y las dos familias Holm permanecen separadas.

Las cifras físicas y documentales de los apartados 2–3 se contrastan con las tablas históricas, el manifiesto editorial, el marco conceptual, los inventarios y los registros documentales existentes. Las cantidades económicas citadas de terceros se conservan como cifras bibliográficas con la revisión de Marco confirmada por el usuario; no se presentan como salidas econométricas ni como una nueva verificación externa de este cierre. Fechas de referencias, identificadores, cuentas y numeración de secciones se conservan del texto estudiantil. El [inventario de líneas con cifras](../resultados/reporte_final/auditoria/integracion_estudiantil/inventario_lineas_con_cifras.csv) distingue esos usos y sus fuentes.

## Rutas y presentación

Se seleccionaron las versiones editoriales del PR #6 para mayo de 2024, dispersión D100/A1000, EV-2022-02 y el DAG. Se comprobaron sus hashes y los de sus fuentes, además de la decodificación de las figuras citadas. La [fe de erratas](fe_erratas_CTRL-2001-11-24.md) ya está incorporada en la discusión del reporte. El texto y las leyendas no se reescribieron.

El [registro por enlace](../resultados/reporte_final/auditoria/integracion_estudiantil/rutas_verificadas.csv) distingue destinos existentes y destinos financieros aún pendientes. Para cada destino faltante citado se exige una correspondencia en el mapa del PR #6 y un origen local con el hash esperado. Mantener la ruta definitiva evita presentar una ruta local ignorada como evidencia disponible desde un clon. La navegación remota de GitHub no se ha probado: estos cambios aún no están publicados.

## Confirmaciones humanas y estados

Según las confirmaciones aportadas por el usuario para este cierre:

- Marco confirmó la revisión bibliográfica, su aprobación de la declaratoria conjunta de IA y su comprensión del proyecto.
- Luis revisó y aprobó el desarrollo narrativo y metodológico del reporte.
- La declaratoria conjunta de IA y las contribuciones recibidas se integraron sin reescritura en el README. No se infiere una confirmación adicional de Luis sobre la declaratoria o la explicación del código, ni una ratificación final de ambos de los cambios actuales.

La [lista de verificación](../lista_de_verificacion.md), ficha, itinerario, índice de evidencia y notas de preparación distinguen ahora estos estados del cierre histórico. Sus marcas de ejecución numérica remiten a comprobantes anteriores; no se presentan como pruebas nuevas.

## Visibilidad y transferencia

La consulta autenticada de GitHub confirmó `visibility=public` para `Mata13/Proyecto_Final_Econometria_I`; [respuesta conservada](../resultados/reporte_final/auditoria/integracion_estudiantil/consulta_visibilidad.json). También se confirmó que el [PR #6](https://github.com/Mata13/Proyecto_Final_Econometria_I/pull/6) fue integrado con el commit que sirve de base local. **No se cumplió la condición explícita de destino privado. No se incorporaron originales financieros ni la evidencia financiera definitiva.**

La autorización condicional del usuario ya existe. Cuando se confirme el destino privado, se podrá seguir la secuencia del [PR #6](cierre_academico.md#secuencia-exacta-de-incorporación-futura): lista cerrada de 716 transferibles, 28 pares CSV/JSON originales, copias faltantes con hash y revisión de diferencias. Se preservan el candidato de 718 archivos, los mapas, el plan y todos sus manifiestos históricos. Las dos bases `.cache_yfinance` permanecen exclusivamente en el antecedente local y están excluidas del listado transferible. No se copió el candidato completo ni se ejecutó `empaquetar`.

El plan histórico debe volver a compararse con el árbol al transferir: README y documentos ya cambiaron por esta integración. Las diferencias vigentes se conservan; no se sustituyen por copias históricas. La transferencia futura debe producir un manifiesto nuevo y resolver los enlaces financieros. Las reglas globales de exclusión financiera siguen activas.

## Reproducción e integridad comprobadas en este cierre

El README contiene pregunta, datos/modelo, resultados, ficha, lista, declaración de IA, contribuciones y comandos de preparación/reproducción. La [guía](reproducibilidad_entrega_final.md) distingue su uso futuro desde un clon privado del registro histórico. Se corrigió sólo la preparación del ejecutor: clonar el commit de origen, retirar los procesados heredados únicamente del árbol y del índice de la copia nueva, copiar exclusivamente los originales permitidos y rechazar salidas existentes. El modelo, estimadores, diagnósticos y reglas analíticas no cambian.

La preparación se probó con 56 archivos sintéticos, un procesado heredado seguido en un índice Git temporal y una caché ficticia: conserva la fuente, omite la caché, verifica hashes y rechaza destinos dentro del origen o un original alterado antes de limpiar la copia. No usa precios reales ni ejecuta análisis. `.venv-b3` y `.cache_yfinance` quedan excluidos por Git.

La [verificación final](../resultados/reporte_final/auditoria/integracion_estudiantil/verificacion_final.json) coteja todos los archivos de la instantánea de inicio, el candidato histórico y los manifiestos de procedencia. Sólo admite documentos, `.gitignore` y el ajuste de preparación descrito. Datos, resultados congelados y código analítico se conservan por hash. Se comprueba sintaxis Python, `git diff --check`, HEAD e índice. Los comprobantes nuevos se alojan en una subcarpeta propia; no se ejecuta el validador del PR #6 ligado a otro HEAD ni se sobrescriben sus comprobantes.

Comando de comprobación documental, sin reestimación:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 codigo/verificar_integracion_estudiantil.py
```

## Pendientes que impiden declarar la entrega completa

| Pendiente | Estado actual |
|---|---|
| Confirmar destino privado y transferir originales/evidencia definitiva | Bloqueado por visibilidad pública comprobada; enlaces financieros todavía pendientes. No se cambió la visibilidad. |
| Acceso del profesor y modalidad de recepción | Sin comprobante nuevo de aceptación/acceso. La modalidad privada debe coordinarse con la recepción prevista por la materia. |
| Documento de permiso anunciado | La autorización previa se conserva; no se localizó el anexo documental anunciado. No se vuelve a solicitar autorización de adquisición. |
| Ratificación estudiantil del conjunto integrado | Pendiente de revisión final y de las confirmaciones personales restantes indicadas en la lista. Se respetan las confirmaciones ya aportadas. |

Son **limitaciones históricas**, sin declararlas resueltas: instalación desde cero en otra máquina; reproducción íntegra del calendario provisional con exchange_calendars 4.13.1; fuente documental histórica cuyo hash cambió y cuya versión original está recuperada; intento anterior interrumpido por sockets. La reconstrucción definitiva previa conserva 102 pruebas aprobadas y 96/97 productos idénticos por SHA, con una diferencia documental explicada. No se repitió en este cierre.

La falta histórica de comprobante primario específico de CC BY 4.0/pie de figura de Pennati corresponde a un JPG que **no citan ni reproducen los dos textos integrados**; no se presenta como una nueva comprobación concluida. El DAG se atribuye al proyecto, sin inventar autoría individual. Las reservas de exogeneidad, temporalidad, soporte y causalidad del reporte son limitaciones metodológicas, no fallas de integridad que se subsanen mediante este cierre.
