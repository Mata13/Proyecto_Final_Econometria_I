# Selección B3: resumen reproducible

Generado por `codigo/financiero/seleccionar_universo_b3.py`. Evaluación: 2026-12-20.

28 candidatos evaluados; 9 seleccionados; 19 excluidos.

| Empresa (ID) | Tramo de cierres | Cierres válidos | Pares consecutivos potenciales | Episodios: vínculo previo + analogía adicional | Propios cubiertos | Costo |
|---|---|---:|---:|---:|---:|---|
| Public Service Enterprise Group (PEG) | 1998-01-02–2026-07-31 | 7188 | 7187 | 0 + 12 | 0 | bajo |
| Iridium Communications (IRDM) | 2009-09-29–2026-07-31 | 4235 | 4234 | 3 + 0 | 0 | bajo |
| Globalstar (GSAT) | 2006-11-02–2026-07-31 | 4965 | 4964 | 2 + 1 | 0 | moderado |
| Deere & Company (DE) | 1998-01-02–2026-07-31 | 7188 | 7187 | 1 + 14 | 1 | bajo |
| Halliburton (HAL) | 1998-01-02–2026-07-31 | 7188 | 7187 | 0 + 13 | 0 | bajo |
| Schlumberger Limited / SLB (SLB) | 1998-01-02–2026-07-31 | 7188 | 7187 | 1 + 12 | 0 | bajo |
| RTX Corporation (RTX) | 2022-09-14–2026-07-31 | 973 | 972 | 4 + 1 | 0 | bajo |
| Exelon Corporation (EXC) | 2022-02-03–2026-07-31 | 1126 | 1125 | 1 + 2 | 0 | bajo |
| Trimble Navigation Limited (TRMB) | 1998-01-02–2026-07-31 | 7188 | 7187 | 8 + 7 | 0 | bajo |

Los pares requieren cuatro cierres positivos (empresa y SPY en dos sesiones consecutivas),
identidad y ambos extremos dentro del tramo. No son rendimientos ni observaciones sincronizadas.
La cobertura de episodios exige ambos cierres dentro del soporte documental existente;
los soportes no definen ventanas econométricas. No se cuentan controles sin mecanismo documentado.

| Excluido | Costo | Justificación |
|---|---|---|
| H | moderado | Sólo H.TO/CAD adquirido; incorporar moneda y mercado alternativo agrega trabajo fuera del diseño US/USD con SPY. |
| FTS | moderado | Serie adquirida FTS.TO/CAD; alternativa NYSE/USD identificada pero no adquirida. No se descarga ni convierte moneda. |
| VSAT | alto | Los antecedentes reutilizados sustentan riesgo satelital general y Halloween mixto; no un canal geomagnético específico suficientemente sustentado para Dst/AE en sus activos. |
| TSAT | alto | Anik 1994 precede a la acción desde 2021 y su mecanismo principal es electrónico. No se presume exposición LEO efectiva en el tramo por un proyecto futuro. |
| UAL | alto | Principales casos son radio R3/protones; los de 2003/2005 no pertenecen a la acción actual. La dependencia GNSS genérica no basta para incluirla. |
| UAL-HIST | alto | No existe original local UALAQ; reconstrucción OTC y mecanismos dominados por R/S fuera de Dst/AE. |
| DAL | alto | Disponibilidad US/USD buena, pero los casos principales de 2012 son de protones y tienen precisión mensual original; no justifican Dst/AE por sí solos. |
| ALK | alto | Datos US/USD utilizables no compensan falta de vínculo empresarial específico; los mecanismos HF/radiación no quedan representados por Dst/AE. |
| ENB | moderado | Mecanismo pertinente, pero sólo ENB.TO/CAD está adquirido; adoptar USD requeriría instrumento adicional o moneda y cronología. |
| CMP98 | alto | Instrumento histórico sin original local; maestro preholding y acceso siguen sin resolver. |
| NSI98 | alto | Sin datos locales ni ticker primario resuelto; exigiría archivo histórico canadiense y validación de canje. |
| NSH99 | alto | Sin serie local y sin símbolo primario confirmado; reconstrucción histórica desproporcionada. |
| CTP00 | alto | CTP/NYSE está documentado pero no hay original; resolver histórico/adquisición supera el alcance autorizado. |
| FORTUM | alto | Sólo Helsinki/EUR y participación histórica diluida; distribución Neste 2005 y calendario exigen tratamiento adicional incompatible con simplificación US/USD. |
| GAZP | alto | No hay original local y diagnóstico GAZP.ME/RUB 2010-2022 no cubre casos 2000-2003; requiere reconstruir RTS/DR. |
| EAS | alto | EAS/NYSE histórico acreditado, sin original local; no se adquiere ni reconstruye serie deslistada. |
| RTN | alto | RTN histórica carece de original y no equivale a RTX retrospectivo; requeriría reconstrucción/adquisición. |
| CGN | alto | Acción H HKD desde 2014, sin elegibilidad en E09; mercado, moneda y ajustes de calendario incompatibles con diseño simple US/USD. |
| RKLB | alto | Fabricó las naves, no operó el lanzador afectado; el aplazamiento E14 y su causalidad no justifican exposición geomagnética propia. |
