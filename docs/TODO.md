# TODO — Pendientes aún no integrados al itinerario

Lista de pendientes que aún no se han incorporado al itinerario del proyecto. El itinerario contempla los pasos necesarios para completar la etapa en curso. Una vez concluida esta etapa, se elaborará un nuevo itinerario para la siguiente fase del proyecto. En esta sección se registran los pendientes que no se han incorporado al itinerario vigente, pero que deberán resolverse a continuación.

**Actualización: 20 de diciembre de 2026.** El [itinerario](itinerario.md) contiene la secuencia vigente B3; esta lista conserva tareas complementarias y antecedentes, sin autorizar ampliaciones de alcance. El [HTML](especificacion_metodologica_final.html) y la [ficha](../ficha_especificacion.md) son las especificaciones vigentes. Los umbrales definitivos, base sincronizada e inferencia siguen pendientes; la selección de nueve empresas y SPY ajustado ya están cerrados.

## Documentación y consistencia

- [ ] Completar la referencia al catálogo original de tormentas y explicar el criterio de selección de los eventos descargados.
- [ ] Revisar las discrepancias entre las fechas e intensidades del catálogo original y las observadas en los datos OMNI.
- [x] Identificar como antecedentes las decisiones anteriores del README de `omni_tormentas/` y enlazar B3, conservando inventario y evidencia física (20 dic).
- [ ] En una revisión posterior autorizada, contextualizar explicaciones históricas de los notebooks exploratorios. En esta intervención los notebooks son archivos protegidos y no se modifican; sus análisis no constituyen la especificación B3.
- [x] Corregir los enlaces desactualizados y agregar la descripción del inventario de eventos en el README de `docs/investigacion_empresas_candidatas/` (2026-12-16).
- [ ] Verificar las referencias bibliográficas que finalmente utilizaremos para fundamentar la investigación.

## Organización de resultados

- [ ] Organizar `resultados/` separando la exploración física, la exploración financiera y el análisis econométrico.
- [ ] Actualizar las rutas de salida de los notebooks conforme a la nueva organización.
- [ ] Agregar un README en `resultados/` que describa las tablas y figuras, qué notebook las genera y cómo interpretarlas.

## Reproducibilidad

- [x] Ordenar los requisitos: `requirements.txt` corresponde al entorno definitivo y los históricos están en `entornos/`. Instalación comprobada en Linux; en Windows nativo no se ha probado.
- [x] Documentar Python 3.11.9 para la parte física en README y el entorno distinto de selección en el manifiesto/lista de verificación. Pendiente comprobar entorno efectivo de la futura etapa B3.
- [x] README principal conserva instalación y orden de reproducción física; la reproducción integral financiera desde copia limpia sigue pendiente.
- [ ] Verificar las condiciones de redistribución de los datos financieros antes de incorporarlos al repositorio público.
- [ ] Comprobar que los resultados puedan reproducirse desde una copia limpia del repositorio.

## Preparación de la entrega final

- [x] Adaptar ficha y lista de verificación a B3, jerarquía y selección vigente (20 dic).
- [ ] Completar sus resultados y decisiones operativas sólo después de sincronización/diagnóstico y ejecución real, sin marcar pruebas futuras como hechas.
- [ ] Elaborar el reporte final utilizando el borrador del proyecto como base.
- [ ] Comprobar que todas las cifras, tablas y figuras del reporte estén respaldadas por el código y los resultados del repositorio.
- [x] Incorporar declaración de IA en README y registrar armonización B3 en bitácora.
- [ ] Confirmar personalmente la declaración y contribuciones antes de entregar.
- [ ] Documentar las contribuciones de ambos integrantes.
- [ ] Revisar que ambos integrantes comprendan y puedan explicar los procedimientos y resultados.
- [ ] Revisar la coherencia final entre el reporte, la ficha de especificación, la documentación y el código.

---

**Antecedente cerrado — solicitud de disponibilidad/adquisición:** se diagnosticaron 28 candidatos y adquirieron 20 empresas y ocho referencias antes de seleccionar nueve para B3. La solicitud antigua de localizar fuentes y preparar descargas ya no es una instrucción pendiente; no se programan descargas para instrumentos excluidos.
