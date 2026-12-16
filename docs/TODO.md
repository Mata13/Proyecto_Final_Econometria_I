# TODO — Pendientes aún no integrados al itinerario

Lista de pendientes que aún no se han incorporado al itinerario del proyecto. El itinerario contempla los pasos necesarios para completar la etapa en curso. Una vez concluida esta etapa, se elaborará un nuevo itinerario para la siguiente fase del proyecto. En esta sección se registran los pendientes que no se han incorporado al itinerario vigente, pero que deberán resolverse a continuación.

## Documentación y consistencia

- [ ] Completar la referencia al catálogo original de tormentas y explicar el criterio de selección de los eventos descargados.
- [ ] Revisar las discrepancias entre las fechas e intensidades del catálogo original y las observadas en los datos OMNI.
- [ ] Eliminar del README de `omni_tormentas/` las referencias a decisiones metodológicas anteriores que ya no están vigentes.
- [ ] Actualizar las explicaciones de los notebooks exploratorios para que sean congruentes con la bitácora actual, conservando los análisis realizados.
- [x] Corregir los enlaces desactualizados y agregar la descripción del inventario de eventos en el README de `docs/investigacion_empresas_candidatas/` (2026-12-16).
- [ ] Verificar las referencias bibliográficas que finalmente utilizaremos para fundamentar la investigación.

## Organización de resultados

- [ ] Organizar `resultados/` separando la exploración física, la exploración financiera y el análisis econométrico.
- [ ] Actualizar las rutas de salida de los notebooks conforme a la nueva organización.
- [ ] Agregar un README en `resultados/` que describa las tablas y figuras, qué notebook las genera y cómo interpretarlas.

## Reproducibilidad

- [ ] Revisar y simplificar `requirements.txt`, conservando únicamente las dependencias necesarias y asegurando su compatibilidad con Windows y Linux.
- [ ] Documentar la versión de Python utilizada.
- [ ] Agregar al README principal instrucciones para instalar las dependencias y ejecutar los notebooks en el orden correspondiente.
- [ ] Verificar las condiciones de redistribución de los datos financieros antes de incorporarlos al repositorio público.
- [ ] Comprobar que los resultados puedan reproducirse desde una copia limpia del repositorio.

## Preparación de la entrega final

- [ ] Elaborar la ficha de especificación definitiva a partir de los acuerdos y análisis realizados.
- [ ] Elaborar el reporte final utilizando el borrador del proyecto como base.
- [ ] Comprobar que todas las cifras, tablas y figuras del reporte estén respaldadas por el código y los resultados del repositorio.
- [ ] Incorporar la declaración de uso de inteligencia artificial.
- [ ] Documentar las contribuciones de ambos integrantes.
- [ ] Revisar que ambos integrantes comprendan y puedan explicar los procedimientos y resultados.
- [ ] Revisar la coherencia final entre el reporte, la ficha de especificación, la documentación y el código.

---

Ahora, checa la lista de empresas candidatas y verifica la disponibilidad para descargar con yfinance, o indicame qué fuentes podemos usar en los que no estén disponibles. Una vez localizadas las fuentes crearemos scripts de descarga para verificar que haya datos disponibles en las ventanas de eventos registrados. 
