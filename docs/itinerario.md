# Itinerario de trabajo

**Actualización: 21 de diciembre de 2026 (UTC−6).** B3 y nueve empresas conservados; sincronización definitiva y diagnósticos conjuntos completados, sin estimar. La [selección documentada](seleccion_universo_b3.md) actualiza los planes anteriores: las reconstrucciones de instrumentos excluidos y referencias internacionales no son requisitos para avanzar.

## Etapas concluidas

- [x] Investigación inicial y complementaria, consolidación de 28 candidatos con identidades y referencias separadas.
- [x] Diagnóstico de disponibilidad y correspondencias; adquisición local de 20 empresas y ocho referencias, registro con huellas y auditoría de los 56 originales.
- [x] Documentación de calidad financiera y criterios de tratamiento, conservando sus límites y los originales.
- [x] Integración histórica de cambios de master en `feat/add_financial_data`, incluido el catálogo del compañero; el registro de selección documenta que entonces se incorporaron sin commit. Esta armonización comenzó con el árbol limpio y no realizó otra integración.
- [x] Evaluar los 28 candidatos según pertinencia Dst/AE, evidencia, identidad, pares ajustados, compatibilidad SPY, episodios y costo; seleccionar nueve y justificar 19 exclusiones.
- [x] Ampliar el inventario existente y generar relación empresa–episodio–mecanismo, resumen y manifiesto verificables, sin descargas, rendimientos ni estimación.
- [x] Registrar B3: mínimo Dst y máximo AE por cierre a cierre UTC, rendimiento logarítmico porcentual ajustado, SPY ajustado único, una regresión por empresa, beta y sensibilidades constantes, sin interacciones Dst–AE, términos explícitos de agravamiento/recuperación ni rezagos, sin controles macroeconómicos adicionales; MCO y activación independiente por bisagras. Umbrales definitivos pendientes.
- [x] Armonizar HTML, ficha de la materia, lista de verificación y documentación; establecer jerarquía y separar antecedentes de acuerdos vigentes. Verificar por lectura local los 19 episodios únicos y sus cifras, sin regenerar resultados ni reejecutar análisis.

## Integración completada y revisión previa a estimación

- [x] Base financiera auditada integrada desde `55bd84be`, con nueve tramos, cierres UTC, DST/abreviadas y trazabilidad. Revalidación financiera: 38 pruebas y notebook ejecutado en salida independiente, sin modificar sus resultados anteriores.
- [x] Reutilizar los 47,220 intervalos elegibles y la base financiera local; unión uno a uno sobre las cuatro claves del contrato, sin pérdidas, imputaciones, balanceo o filtros de extremos. Rendimientos revalidados desde precios y originales, sin duplicar GSAT ni cruzar CEG. Base conjunta exclusivamente local.
- [x] Agregación física definitiva mediante el módulo/cuaderno de Marco: 7,185 intervalos únicos, cobertura completa, dos implementaciones coincidentes, 19 episodios representados y provisionales intactos. Las diez exclusiones empresariales corresponden sólo a dos intervalos temporales de junio de 2005.
- [x] Diagnóstico conjunto de nueve configuraciones: regímenes, variabilidad, excesos, bloques, duración, episodios; rango exacto/numérico, SVD/condición, correlaciones/VIF con SPY, variación ortogonal, leverage y concentración sin usar la dependiente. Soporte RTX/EXC desglosado. [Procedimiento y productos](diagnostico_conjunto_b3.md).
- [ ] Ambos: cerrar umbrales tras diagnosticar los intervalos sincronizados. Principales propuestos Dst −100 nT y AE 1,000 nT; sensibilidad Dst −50/−200 y AE 500/1,500 nT, un umbral a la vez, con muestra constante por empresa y sin seleccionar por significancia ni reabrir empresas por respuesta bursátil. No exigir panel balanceado. Verificar cuatro cuadrantes, excesos, colinealidad, bloques activos y soporte de los tramos cortos RTX/EXC.
- [ ] Ambos: documentar configuración de inferencia antes de resultados (propuesta HAC, ancho de banda, huecos y multiplicidad), muestra efectiva y reglas de horas parciales/bordes; actualizar ficha/lista con evidencias reales. Sólo después, estimar M0/MD/MA/MDA por empresa y ejecutar contrastes/sensibilidades; interpretar parámetros constantes como supuesto y asociaciones condicionadas a SPY, sin causalidad demostrada.

La tabla 16 acredita 250,560 horas por índice; los intervalos definitivos usan 250,439 horas únicas completas. Dst provisional y AE *quick look* desde 2021 limitan homogeneidad, especialmente RTX/EXC. La base sincronizada y los 19 episodios representados no certifican independencia ni suficiencia de inferencia. SPY puede dejar factores sin controlar y absorber respuesta común al mercado.

El [HTML](especificacion_metodologica_final.html) fija la especificación extensa y alternativas, la [ficha](../ficha_especificacion.md) la sintetiza, este itinerario organiza implementación, la [bitácora](bitacora_investigacion.md) conserva historia y los documentos especializados aportan evidencia.

Permanece el pendiente administrativo de anexar el documento de permiso anunciado, conservando la confirmación previa y las huellas. No se programan nuevas descargas ni investigaciones extensas de instrumentos excluidos. Esta intervención termina con base y diagnósticos previos validados; no se estimó ningún modelo ni se fijaron umbrales, HAC o multiplicidad. No hubo descargas, cambios de dependencias, commits ni push.
