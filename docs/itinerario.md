# Itinerario de trabajo

> **Estado al 22 de diciembre de 2026:** reporte y README integrados para revisión, confirmaciones de Marco y Luis registradas con su alcance en la [lista](../lista_de_verificacion.md). El [cierre vigente](cierre_entrega_estudiantes.md) sustituye los pendientes de redacción de las etapas históricas siguientes. Transferencia financiera pendiente por origen público.

**Actualización: 21 de diciembre de 2026 (UTC−6).** B3 y nueve empresas conservados; sincronización, diagnósticos conjuntos y etapa de estimación B3 completados, con productos locales. La [selección documentada](seleccion_universo_b3.md) actualiza los planes anteriores: las reconstrucciones de instrumentos excluidos y referencias internacionales no son requisitos para avanzar.

## Etapas concluidas

- [x] Investigación inicial y complementaria, consolidación de 28 candidatos con identidades y referencias separadas.
- [x] Diagnóstico de disponibilidad y correspondencias; adquisición local de 20 empresas y ocho referencias, registro con huellas y auditoría de los 56 originales.
- [x] Documentación de calidad financiera y criterios de tratamiento, conservando sus límites y los originales.
- [x] Integración histórica de cambios de master en `feat/add_financial_data`, incluido el catálogo del compañero; el registro de selección documenta que entonces se incorporaron sin commit. Esta armonización comenzó con el árbol limpio y no realizó otra integración.
- [x] Evaluar los 28 candidatos según pertinencia Dst/AE, evidencia, identidad, pares ajustados, compatibilidad SPY, episodios y costo; seleccionar nueve y justificar 19 exclusiones.
- [x] Ampliar el inventario existente y generar relación empresa–episodio–mecanismo, resumen y manifiesto verificables, sin descargas, rendimientos ni estimación.
- [x] Registrar B3: mínimo Dst y máximo AE por cierre a cierre UTC, rendimiento logarítmico porcentual ajustado, SPY ajustado único, una regresión por empresa, beta y sensibilidades constantes, sin interacciones Dst–AE, términos explícitos de agravamiento/recuperación ni rezagos, sin controles macroeconómicos adicionales; MCO y activación independiente por bisagras. Umbrales definitivos cerrados antes de estimar: D100/A1000.
- [x] Armonizar HTML, ficha de la materia, lista de verificación y documentación; establecer jerarquía y separar antecedentes de acuerdos vigentes. Verificar por lectura local los 19 episodios únicos y sus cifras, sin regenerar resultados ni reejecutar análisis.

## Integración completada y revisión previa a estimación

- [x] Base financiera auditada integrada desde `55bd84be`, con nueve tramos, cierres UTC, DST/abreviadas y trazabilidad. Revalidación financiera: 38 pruebas y notebook ejecutado en salida independiente, sin modificar sus resultados anteriores.
- [x] Reutilizar los 47,220 intervalos elegibles y la base financiera local; unión uno a uno sobre las cuatro claves del contrato, sin pérdidas, imputaciones, balanceo o filtros de extremos. Rendimientos revalidados desde precios y originales, sin duplicar GSAT ni cruzar CEG. Base conjunta exclusivamente local.
- [x] Agregación física definitiva mediante el módulo/cuaderno de Marco: 7,185 intervalos únicos, cobertura completa, dos implementaciones coincidentes, 19 episodios representados y provisionales intactos. Las diez exclusiones empresariales corresponden sólo a dos intervalos temporales de junio de 2005.
- [x] Diagnóstico conjunto de nueve configuraciones: regímenes, variabilidad, excesos, bloques, duración, episodios; rango exacto/numérico, SVD/condición, correlaciones/VIF con SPY, variación ortogonal, leverage y concentración sin usar la dependiente. Soporte RTX/EXC desglosado. [Procedimiento y productos](diagnostico_conjunto_b3.md).
- [x] Cierre anterior a estimación: D100/A1000, cuatro sensibilidades de un umbral, muestra constante y sin balanceo. Motivos físicos/documentales y límites RTX/EXC en [procedimiento](estimacion_b3.md); selección de 54 bloques por Z² sellada antes de usar resultados.
- [x] Inferencia congelada: HAC Bartlett L=5 sesiones originales y n/(n-p), HAC10/20 y HC1 complementarios; z, IC marginales 95% y Wald asintóticos. Holm 18 contrastes físicos y nueve conjuntos como familias separadas. Estimados M0/MD/MA/MDA y cuatro sensibilidades; residuos, dependencia contemporánea, influencia y exclusiones individuales de bloques documentados localmente.

La tabla 16 acredita 250,560 horas por índice; los intervalos definitivos usan 250,439 horas únicas completas. Dst provisional y AE *quick look* desde 2021 limitan homogeneidad, especialmente RTX/EXC. La base sincronizada y los 19 episodios representados no certifican independencia ni suficiencia de inferencia. SPY puede dejar factores sin controlar y absorber respuesta común al mercado.

El [HTML](especificacion_metodologica_final.html) fija la especificación extensa y alternativas, la [ficha](../ficha_especificacion.md) la sintetiza, este itinerario organiza implementación, la [bitácora](bitacora_investigacion.md) conserva historia y los documentos especializados aportan evidencia.

Permanece el pendiente administrativo de anexar el documento de permiso anunciado, conservando la confirmación previa y las huellas. No se programan nuevas descargas ni investigaciones extensas de instrumentos excluidos. La etapa B3 implementa y ejecuta las 72 especificaciones, el notebook reproducible y sus verificaciones; las cifras se conservan en el reporte local. Pendiente: revisión e interpretación final por ambos integrantes y anexar el permiso anunciado. No se altera la muestra a la vista de resultados. No hubo descargas, cambios de dependencias, commits ni push.

## Revisión posterior

- [x] Código modular, plantilla sin salidas, tablas/figuras y reporte consolidado en almacenamiento local ignorado.
- [x] Contraste QR/SVD y residuos ortogonales; HAC contiguo estándar, casos sintéticos irregulares y simetría/PSD; integridad y reproducción en manifiestos locales.
- [ ] Ambos: revisar las cifras financieras y sus límites, explicar magnitud/precisión/robustez y confirmar bibliografía y procedencia para la entrega. Las exclusiones de bloques son diagnósticos, sin justificar descartes.


## Preparación de evidencia para entrega · 21 dic 2026

- [x] Rama `feat/final-delivery` sobre `master` actualizado `9afa08b`; visibilidad pública comprobada en GitHub, sin modificarla.
- [x] Inventario técnico y colección de ocho tablas principales, ocho figuras existentes y complementarios; [índice para redactar y auditar](evidencia_reporte_final.md).
- [x] Originales y productos anteriores conservados; huella documental histórica desactualizada identificada y explicada sin reescribir el manifiesto antiguo.
- [x] Copia nueva con originales financieros y sin procesados locales iniciales: reconstrucción definitiva, cuadernos y 102 pruebas aprobadas. 96/97 productos coinciden por SHA; sólo cambia el conteo de antecedentes en una frase del reporte técnico.
- [x] Verificaciones independientes consolidadas; referencia HAC adicional sobre muestras reales con huecos, rendimientos desde originales y Holm contra statsmodels.
- [x] Cierre exacto transitivo del entorno B3 y preparación local de estructura privada; [ejecución y límites](reproducibilidad_entrega_final.md).
- [ ] Reproducción histórica integral sin derivados previos: falta el entorno provisional 4.13.1; se conservaron sus productos versionados sólo como referencias de comparación.
- [ ] Instalación y ejecución en otra máquina limpia. La prueba actual utiliza otra carpeta y el entorno instalado; no certifica la instalación física histórica.
- [ ] Incorporar originales/metadatos y productos en el repositorio privado autorizado, completar el reporte/README y las revisiones personales. La rúbrica consultada indica modalidad pública y una fecha anterior; coordinar recepción/acceso con el profesor.

No se hicieron descargas de datos/paquetes, cambios analíticos, commits ni push.
