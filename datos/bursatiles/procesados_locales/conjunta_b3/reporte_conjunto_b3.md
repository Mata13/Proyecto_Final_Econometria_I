# Diagnóstico conjunto B3 · resultados locales

Ejecución del 21 de diciembre de 2026 (UTC−6). Sin modelos estimados.

Base: 47,220 empresa–intervalos; 7,185 intervalos únicos; nueve tramos no balanceados.
Contrato SHA-256: `0f61e9bdaaaf77f7500c1b42ca4f466b78344c0b8b31fe0c87a44c5c7fe83dab`. Unión exterior validada uno a uno sobre las cuatro claves, sin pérdidas ni filas adicionales.
Comparación provisional: {"filas_antes": 47230, "filas_ahora": 47220, "diferencias_claves": 10, "intervalos_unicos_antes": 7187, "intervalos_unicos_ahora": 7185, "cambios_fisicos_en_comunes": 0}.

## Identificabilidad y estabilidad numérica

81 diseños. Rangos algebraicos: {4: 81}; numéricos: {4: 81}.
Condición con escalas comparables: 1.166333–2.385306.
El certificado racional sólo acredita rango de las columnas observadas. SVD usa centrado y RMS ddof=0; constante 1, todas las normas √n. Las filas/menores, cuatro valores singulares y tolerancia están en diseno.csv.
VIF (incluyendo SPY y constante): 1.000001–1.966238. Variabilidad física ortogonal, proporción retenida y desviación ddof=1 están en variacion_vif.csv.
Las proyecciones ortogonales son exclusivamente de X; no se obtuvieron coeficientes, residuos, valores p ni ajuste de rendimientos empresariales.

| Empresa | N | Condición propuesta | Leverage máximo |
|---|---:|---:|---:|
| DE | 7185 | 1.7378 | 0.1122 |
| EXC | 1125 | 2.0552 | 0.3853 |
| GSAT | 4964 | 1.7687 | 0.3049 |
| HAL | 7185 | 1.7378 | 0.1122 |
| IRDM | 4234 | 1.7780 | 0.3087 |
| PEG | 7185 | 1.7378 | 0.1122 |
| RTX | 972 | 2.1108 | 0.3871 |
| SLB | 7185 | 1.7378 | 0.1122 |
| TRMB | 7185 | 1.7378 | 0.1122 |

## Soporte específico RTX y EXC

| Empresa | D / A | Regresor | Activos | Bloques tol0 | Top5 Z² | Top3 bloques Z² | Top5 variación ortogonal |
|---|---|---|---:|---:|---:|---:|---:|
| EXC | 50/500 | z_dst | 171 | 98 | 0.489 | 0.500 | 0.474 |
| EXC | 50/500 | z_ae | 648 | 210 | 0.135 | 0.150 | 0.094 |
| EXC | 50/1000 | z_dst | 171 | 98 | 0.489 | 0.500 | 0.419 |
| EXC | 50/1000 | z_ae | 114 | 90 | 0.536 | 0.502 | 0.466 |
| EXC | 50/1500 | z_dst | 171 | 98 | 0.489 | 0.500 | 0.466 |
| EXC | 50/1500 | z_ae | 9 | 7 | 0.932 | 0.869 | 0.793 |
| EXC | 100/500 | z_dst | 35 | 26 | 0.756 | 0.720 | 0.686 |
| EXC | 100/500 | z_ae | 648 | 210 | 0.135 | 0.150 | 0.098 |
| EXC | 100/1000 | z_dst | 35 | 26 | 0.756 | 0.720 | 0.666 |
| EXC | 100/1000 | z_ae | 114 | 90 | 0.536 | 0.502 | 0.467 |
| EXC | 100/1500 | z_dst | 35 | 26 | 0.756 | 0.720 | 0.752 |
| EXC | 100/1500 | z_ae | 9 | 7 | 0.932 | 0.869 | 0.849 |
| EXC | 200/500 | z_dst | 7 | 6 | 0.998 | 0.990 | 0.945 |
| EXC | 200/500 | z_ae | 648 | 210 | 0.135 | 0.150 | 0.148 |
| EXC | 200/1000 | z_dst | 7 | 6 | 0.998 | 0.990 | 0.926 |
| EXC | 200/1000 | z_ae | 114 | 90 | 0.536 | 0.502 | 0.543 |
| EXC | 200/1500 | z_dst | 7 | 6 | 0.998 | 0.990 | 0.982 |
| EXC | 200/1500 | z_ae | 9 | 7 | 0.932 | 0.869 | 0.927 |
| RTX | 50/500 | z_dst | 155 | 87 | 0.494 | 0.504 | 0.474 |
| RTX | 50/500 | z_ae | 566 | 181 | 0.154 | 0.170 | 0.108 |
| RTX | 50/1000 | z_dst | 155 | 87 | 0.494 | 0.504 | 0.417 |
| RTX | 50/1000 | z_ae | 99 | 78 | 0.566 | 0.529 | 0.505 |
| RTX | 50/1500 | z_dst | 155 | 87 | 0.494 | 0.504 | 0.472 |
| RTX | 50/1500 | z_ae | 9 | 7 | 0.932 | 0.869 | 0.793 |
| RTX | 100/500 | z_dst | 35 | 26 | 0.756 | 0.720 | 0.683 |
| RTX | 100/500 | z_ae | 566 | 181 | 0.154 | 0.170 | 0.114 |
| RTX | 100/1000 | z_dst | 35 | 26 | 0.756 | 0.720 | 0.666 |
| RTX | 100/1000 | z_ae | 99 | 78 | 0.566 | 0.529 | 0.509 |
| RTX | 100/1500 | z_dst | 35 | 26 | 0.756 | 0.720 | 0.751 |
| RTX | 100/1500 | z_ae | 9 | 7 | 0.932 | 0.869 | 0.848 |
| RTX | 200/500 | z_dst | 7 | 6 | 0.998 | 0.990 | 0.940 |
| RTX | 200/500 | z_ae | 566 | 181 | 0.154 | 0.170 | 0.168 |
| RTX | 200/1000 | z_dst | 7 | 6 | 0.998 | 0.990 | 0.927 |
| RTX | 200/1000 | z_ae | 99 | 78 | 0.566 | 0.529 | 0.577 |
| RTX | 200/1500 | z_dst | 7 | 6 | 0.998 | 0.990 | 0.982 |
| RTX | 200/1500 | z_ae | 9 | 7 | 0.932 | 0.869 | 0.926 |

La suma de leverage coincide con el rango; h>2p/n sólo marca observaciones para revisión. observaciones.csv conserva todas las filas/configuraciones, leverage y contribuciones ortogonales. bloques.csv permite identificar periodos dominantes sin usar la dependiente.

## Diagnóstico físico definitivo

Las once tablas y seis figuras físicas, la comparación de claves y la distribución exacta por duración están en resultados/fisica_b3/definitivo/. El reporte público docs/reporte_fisico_b3_definitivo.md explica cobertura, regímenes, bloques, calidad OMNI y representación documental.
Se conservan las intensidades originales, horas esperadas/válidas/parciales, versiones de calidad, duración, adquisición/huellas y alertas financieras de los dos extremos. Cualquier NaN físico se conserva en la base y detiene la geometría; no se convierte en inactividad ni se elimina silenciosamente.

## Recomendaciones para revisión

Mantener D100/A1000 como propuesta pendiente: no se detecta una imposibilidad algebraica, pero la concentración y los pocos bloques intensos de RTX/EXC limitan el soporte independiente. Umbrales altos pueden mantener rango con activaciones casi anidadas: eso no garantiza precisión. No se elige una configuración por condición mínima ni por rendimientos.
Revisar antes de estimar: umbrales, regla descriptiva de bloques y dependencia temporal/transversal; HAC (ancho de banda y tratamiento de los huecos); familia principal y multiplicidad. Las nueve combinaciones diagnostican soporte; las sensibilidades posteriores siguen siendo cuatro cambios de un umbral a la vez.
Suficiencia para inferencia queda abierta: requiere además supuestos sobre errores, dependencia y exogeneidad. No se calcularon residuos, potencia ni errores estándar de un modelo. Bloques no equivalen a tormentas independientes; las empresas comparten intervalos y SPY.

## Simplificaciones, motivos y alternativas

- Se conserva el entorno instalado y el contrato certificado para evitar recalcular calendarios con versiones distintas; futura actualización requiere una nueva auditoría de horarios.
- Duración sólo descriptiva, sin normalizar extremos: mantiene la especificación acordada, pero intervalos largos ofrecen más oportunidades de picos y difieren en composición temporal. Futuras sensibilidades podrían usar duración/dosis preespecificadas.
- Bloques por activación/continuidad con tolerancias 0/1: reproducibles y sensibles a huecos, pero pueden unir o dividir tormentas; alternativa futura es delimitar episodios físicos independientes.
- Extremos de índices globales y calidad histórica preservada: conservan trazabilidad y la muestra; no miden dosis local, duración de exposición ni calidad uniforme. Proxies locales o versiones revisadas exigirían insumos adicionales.
- Rango exacto de decimales almacenados y condición estandarizada: separan dependencia algebraica y escala numérica; no prueban identificabilidad causal ni estabilidad de parámetros.
- La base conserva todos los precios/rendimientos y alertas, sin imputación, winsorización ni balanceo. No se usa el rendimiento empresarial en los diagnósticos de configuración. No se modifican selección, recortes ni acciones corporativas.

Validación reproducible: codigo/test_conjunta_b3.py y manifiesto_validacion.json. Integridad histórica y repetición de productos: validacion_final.json; registro de ejecución de cuadernos: ejecuciones_notebooks.json. Ambos se escriben al concluir la validación externa.
