# Itinerario de trabajo

**Actualización: 20 de diciembre de 2026 (UTC−6).** Se adopta B3 continuo por regímenes y se cierra el universo en nueve empresas. La [selección documentada](seleccion_universo_b3.md) actualiza los planes anteriores: las reconstrucciones de instrumentos excluidos y referencias internacionales no son requisitos para avanzar.

## Etapas concluidas

- [x] Investigación inicial y complementaria, consolidación de 28 candidatos con identidades y referencias separadas.
- [x] Diagnóstico de disponibilidad y correspondencias; adquisición local de 20 empresas y ocho referencias, registro con huellas y auditoría de los 56 originales.
- [x] Documentación de calidad financiera y criterios de tratamiento, conservando sus límites y los originales.
- [x] Integración histórica de cambios de master en `feat/add_financial_data`, incluido el catálogo del compañero; el registro de selección documenta que entonces se incorporaron sin commit. Esta armonización comenzó con el árbol limpio y no realizó otra integración.
- [x] Evaluar los 28 candidatos según pertinencia Dst/AE, evidencia, identidad, pares ajustados, compatibilidad SPY, episodios y costo; seleccionar nueve y justificar 19 exclusiones.
- [x] Ampliar el inventario existente y generar relación empresa–episodio–mecanismo, resumen y manifiesto verificables, sin descargas, rendimientos ni estimación.
- [x] Registrar B3: mínimo Dst y máximo AE por cierre a cierre UTC, rendimiento logarítmico porcentual ajustado, SPY ajustado único, una regresión por empresa, beta y sensibilidades constantes, sin interacciones Dst–AE, términos explícitos de agravamiento/recuperación ni rezagos, sin controles macroeconómicos adicionales; MCO y activación independiente por bisagras. Umbrales definitivos pendientes.
- [x] Armonizar HTML, ficha de la materia, lista de verificación y documentación; establecer jerarquía y separar antecedentes de acuerdos vigentes. Verificar por lectura local los 19 episodios únicos y sus cifras, sin regenerar resultados ni reejecutar análisis.

## Siguiente etapa — trabajo conjunto físico y financiero

- [ ] Luis: implementar validación y base financiera continua de PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB, con los recortes de la tabla central; preservar originales y trazabilidad. Convertir horas reales de cierre a UTC, atendiendo horario de verano y sesiones abreviadas; evitar rellenos y cruces de huecos.
- [ ] Ambos: construir intervalos consecutivos de empresa y SPY con convención ajustada consistente. Controlar las acciones corporativas que afecten esos intervalos, sin duplicar el split GSAT ni cruzar el ajuste CEG excluido. Construir rendimientos sólo en esa etapa, después de validar.
- [ ] Marco: comprobar cobertura física por intervalo y agregar mínimo Dst/máximo AE de las series continuas. Usar el cruce documental para interpretar mecanismos, sin limitar la muestra a sus soportes.
- [ ] Ambos: cerrar umbrales tras diagnosticar los intervalos sincronizados. Principales propuestos Dst −100 nT y AE 1,000 nT; sensibilidad Dst −50/−200 y AE 500/1,500 nT, un umbral a la vez, con muestra constante por empresa y sin seleccionar por significancia ni reabrir empresas por respuesta bursátil. No exigir panel balanceado. Verificar cuatro cuadrantes, excesos, colinealidad, bloques activos y soporte de los tramos cortos RTX/EXC.
- [ ] Ambos: documentar configuración de inferencia antes de resultados (propuesta HAC, ancho de banda, huecos y multiplicidad), muestra efectiva y reglas de horas parciales/bordes; actualizar ficha/lista con evidencias reales. Sólo después, estimar M0/MD/MA/MDA por empresa y ejecutar contrastes/sensibilidades; interpretar parámetros constantes como supuesto y asociaciones condicionadas a SPY, sin causalidad demostrada.

La tabla 16 acredita 250,560 horas por índice, sin faltantes, duplicados ni códigos de faltante, pero Dst provisional y AE *quick look* desde 2021 limitan homogeneidad. Los 47,230 pares potenciales y la cobertura de 19 episodios son diagnósticos de fechas civiles/ventanas documentales, no sincronización, independencia ni validación de umbrales. SPY puede dejar factores sin controlar y absorber respuesta común al mercado.

El [HTML](especificacion_metodologica_final.html) fija la especificación extensa y alternativas, la [ficha](../ficha_especificacion.md) la sintetiza, este itinerario organiza implementación, la [bitácora](bitacora_investigacion.md) conserva historia y los documentos especializados aportan evidencia.

Permanece el pendiente administrativo de anexar el documento de permiso anunciado, conservando la confirmación previa y las huellas. No se programan nuevas descargas ni investigaciones extensas de instrumentos excluidos. Esta intervención termina antes de construir la base sincronizada, calcular rendimientos, diagnosticar regímenes o estimar modelos.
