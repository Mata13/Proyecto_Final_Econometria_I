# Universo empresarial definitivo para B3

**Decisión y revisión: 20 de diciembre de 2026 (UTC−6).** Se evaluaron los 28 registros de identidad del inventario existente y se seleccionaron **nueve empresas**: PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB. Cinco llevan la decisión «Seleccionado» y cuatro «Seleccionado con tramo o restricciones específicas». Se excluyen 19 registros de esta implementación; conservan toda su evidencia documental. No se fijó una cuota de empresas ni se consultó la respuesta bursátil a perturbaciones para decidir.

La tabla central sigue siendo [empresas_candidatas.csv](investigacion_empresas_candidatas/empresas_candidatas.csv): se preservan exactamente sus 18 campos anteriores y se añaden las evaluaciones y los conteos B3. El [resumen generado](../resultados/seleccion_b3_resumen.md) presenta los nueve tramos, cierres, pares, cobertura y las 19 exclusiones individuales. Las valoraciones interpretativas se mantienen explícitas en [criterios_seleccion_b3.py](../codigo/financiero/criterios_seleccion_b3.py), separadas de la comprobación numérica.

## Acuerdos aplicables y alcance

Se adopta la alternativa **B3: regresión lineal global, continua por regímenes**, una por empresa, con beta de mercado y sensibilidades geomagnéticas constantes por empresa. Se utilizarán el rendimiento logarítmico porcentual del cierre ajustado, el rendimiento de **SPY ajustado como único benchmark**, el **mínimo de Dst** y el **máximo de AE** dentro de cada intervalo financiero de cierre a cierre en UTC. No se incorporan interacciones Dst–AE, términos explícitos de agravamiento o recuperación ni rezagos. Los umbrales definitivos quedan pendientes del diagnóstico sincronizado. Principales propuestos Dst −100 nT y AE 1,000 nT; sensibilidad Dst −50/−200 y AE 500/1,500 nT, un umbral a la vez, sin seleccionar por significancia. Se usa MCO, con activación independiente por bisagras y sin controles macroeconómicos adicionales.

Los umbrales, agregaciones y ventanas del catálogo y de los cuadernos físicos son antecedentes de esos productos; **no se adoptan como umbrales o ventanas B3**. No se modifican el catálogo ni el trabajo físico incorporado desde master. Las alternativas y decisiones pendientes de documentos anteriores se leen como historial cuando difieran de este acuerdo. La [ficha](../ficha_especificacion.md) y la [lista de verificación](../lista_de_verificacion.md) ya reflejan estos acuerdos. El [HTML metodológico](especificacion_metodologica_final.html) conserva ecuación, unidades, hipótesis y alternativas; los umbrales definitivos siguen pendientes del diagnóstico sincronizado.

La selección fija empresas y límites conservadores de uso financiero; la muestra final de intervalos requerirá construir horas de cierre, comprobar la cobertura física del intervalo y aplicar las reglas de calidad. **B3 utilizará series continuas**, incluyendo sesiones ajenas al catálogo. Los episodios sólo documentan pertinencia y disponibilidad cercana. No se exige un panel balanceado ni se recortan todas las empresas al inicio de la más reciente.

Se eligen cotizaciones estadounidenses en USD con datos locales. Es una simplificación operativa para evitar conversión monetaria, sesiones internacionales y adquisiciones adicionales. No significa que SPY sea una cobertura completa del riesgo sectorial o que una regresión controle todos los factores financieros.

## Evidencia económica y elección

Se reutilizaron el [reporte inicial](investigacion_empresas_candidatas/investigacion_inicial/reporte_investigacion_empresas.md), su [verificación de referencias](investigacion_empresas_candidatas/investigacion_inicial/reference-verification.md), el [reporte complementario](investigacion_empresas_candidatas/investigacion_complementaria/investigacion_documental_geomagnetica.md) y sus tablas entidad–candidato, afectaciones y disponibilidad. No se repitió investigación externa. Las referencias con prefijos `inicial:` y `complementaria:` se mantienen en cada fila del inventario.

Las cuatro clases añadidas distinguen: (1) registro propio documentado —incluye filial, producto, medición o mitigación, sin implicar pérdida—; (2) exposición potencial respaldada; (3) relación económica indirecta o proxy; (4) exposición insuficientemente justificada. No sustituyen ni reinterpretan las clases A–D originales. Una fuente A de FAA, Gasum o Blue Origin no se convierte en una afectación del contratista, accionista o fabricante.

| Empresa | Fundamento para incluirla | Limitación que delimita la interpretación |
|---|---|---|
| PEG | Red PSE&G y antecedente Salem/GIC, inicial REF-020, REF-045 y REF-046. | El antecedente propio de 1989 queda fuera de la serie continua. La cobertura posterior es potencial, no una lista de daños PEG. |
| IRDM | Constelación LEO, riesgo corporativo y analogía de arrastre termosférico: inicial REF-013, REF-016, REF-051; complementaria S28, S58, S60. | Sólo canal de calentamiento/arrastre geomagnético; no atribuir pérdidas Starlink ni igualar altitudes y fases de misión. Historia GHL fuera del tramo. |
| GSAT | Constelación LEO y dependencia/riesgo reconocidos: inicial REF-013, REF-014 y REF-052. | Mismo alcance indirecto del arrastre, con distinta altitud. Split 2025 ya corroborado en auditoría R15: no reajustar por segunda vez. |
| DE | Productos StarFire/clientes afectados en Gannon y dependencia GNSS: inicial REF-003, REF-055 y REF-056. | Afectación de producto/cliente, sin pérdida contable de Deere acreditada. Verificación parcial de enlace corporativo; distinta resiliencia entre receptores. |
| HAL | Magnetometría MWD y mitigación propia SAGD: inicial REF-004, REF-017 y REF-057. | Caso sin fecha y atribución incompleta: no se asigna a ninguna tormenta del catálogo. No necesita incidente propio fechado para justificar B3 continuo. |
| SLB | MWD y observatorio de declinación vinculado en Alaska: inicial REF-058 a REF-060; complementaria E11/I36/S21. | Dependencia tecnológica, sin interrupción de pozo ni pérdida propia. No es un control no expuesto de HAL. |
| RTX | Proveedor contractual WAAS: complementaria S23, S26, S33, S36 y contrato S56 del 2022-09-14. | Clase 3: riesgo/posible demanda de mitigación indirectos, con signo no predeterminado; degradación FAA no es pérdida de RTX. |
| EXC | Utilities transmisoras y vínculo PJM: complementaria E13, S25, S57, S87. | Alerta o medida PJM no es daño individual Exelon. Se limita a la empresa posterior a la separación de CEG. |
| TRMB | Productos GPS ya documentados en 1998, aplicaciones y dependencia ionosférica: complementaria S100, S101, S102 y redes E02–E10. | No se identificó como proveedor de las redes afectadas ni incidente propio. El 10-K de 2003 publicado en 2004 no prueba conocimiento del mercado en 1998. |

Dst describe intensidad global de la perturbación, y AE actividad de electrochorros aurorales; se utilizan como **indicadores indirectos**, apoyados en el marco conceptual §§5–6 y los mecanismos de las investigaciones. Ninguno mide GIC, campo geoeléctrico, dB/dt o declinación local; tampoco mide TEC, centelleo GNSS o densidad termosférica a la altura de una constelación. AE horario suaviza picos y no localiza un activo. Esta limitación afecta interpretación y potencia, sin impedir estudiar una asociación reducida entre actividad geomagnética y rendimientos empresariales.

Para IRDM/GSAT se admite explícitamente el mecanismo geomagnético de calentamiento y arrastre, documentado en otros satélites LEO. Sus riesgos de partículas no se usan para justificar los coeficientes Dst/AE. En cambio, el respaldo reutilizado de **VSAT/TSAT** se concentra en riesgo satelital general/carga electrónica, con exposición GEO o futura LEO sin delimitar: no basta para incorporarlas automáticamente. El buen precio US/USD de VSAT no soluciona esa carencia. Anik 1994 tampoco pertenece al instrumento TSAT de 2021.

**UAL, UAL-HIST y DAL** aportan casos operativos valiosos, pero dominados por protones y apagones R/S; ALK añade una inferencia geográfica sin respaldo corporativo específico. La dependencia GNSS general no resuelve por sí sola ese desfase. **RKLB** fabricó las naves de una misión aplazada por otro operador durante condiciones solares mixtas: sin canal económico geomagnético suficientemente aislado, no se incluye.

**H, FTS y ENB** tienen mecanismos defendibles; se excluyen por el instrumento adquirido en CAD y el trabajo adicional para mantener un análisis US/USD. Las alternativas FTS/NYSE y ENB/NYSE no están descargadas; no se sustituyen ni empalman. **Fortum** suma EUR, exposición accionarial histórica diluida, distribución de Neste sin ajustar de forma certificada y problemas de calendario. **CGN** tiene instrumento HKD posterior al caso Ling'ao y necesidades adicionales de identidad/calendario. **GAZP** no tiene original y su diagnóstico no cubre sus episodios, con enlace RTS/DR pendiente. **CMP98, NSI98, NSH99, CTP00, EAS y RTN** carecen de originales: las reconstrucciones o adquisiciones históricas serían desproporcionadas. Las justificaciones individuales, clase, costo y problemas específicos de todos ellos permanecen en la tabla central y en el resumen generado.

El costo de utilización es **bajo** cuando bastan datos existentes y recorte explícito; **moderado** cuando existe una comprobación acotada de ajustes (GSAT), o haría falta resolver instrumento/moneda para una candidata extranjera; **alto** cuando habría que reconstruir instrumentos, ajustes complejos o fundamentar un canal físico-económico insuficiente. Para VSAT y aerolíneas el costo alto se refiere a justificar el uso en B3, aunque sus archivos US tengan buena cobertura. No se descalifica una acción por extremos bursátiles observados.

## Viabilidad financiera y tramos

Se reutilizan [mapa de instrumentos](../codigo/financiero/instrumentos_proveedores.csv), [disponibilidad](../datos/bursatiles/inventario_disponibilidad.csv), [registro de descargas](../datos/bursatiles/registro_descargas.csv), [referencias](../codigo/financiero/referencias_mercado.csv), [auditoría](../datos/bursatiles/auditoria_calidad.md) y [criterios de tratamiento](criterios_tratamiento_datos_financieros.md). La ejecución verificó las **28 adquisiciones únicas y sus 56 huellas**. Se conservan todos los originales y metadatos locales, sin publicar precios ni volumen diario.

Los límites físicos se leen de `resultados/tabla_16_serie_continua_dst_ae.csv`: 1998-01-01–2026-08-01. No se vuelve a diagnosticar Dst/AE ni se infiere por ello que todo futuro intervalo satisfaga automáticamente las reglas físicas. Los cinco instrumentos largos empiezan en el primer cierre de 1998, el 2 de enero; el primer par admisible termina el 5 de enero. No se utiliza el cierre de 1997 como extremo inicial de un intervalo que salga de la cobertura física.

- **IRDM:** primer cierre 2009-09-29; primer par termina el 30. Se excluye el vehículo GHL.
- **GSAT:** primer cierre 2006-11-02; primer par termina el 3. Se conserva la convención ajustada del proveedor, con reserva sobre dosis de arrastre y mercados históricos.
- **EXC:** primer cierre 2022-02-03; primer par termina el 4. La distribución CEG fue efectiva el 1 y el original registra el factor el 2 de febrero. Excluir hasta el 2 evita cruzar el ajuste pendiente; **no lo corrige ni lo certifica**. También homogeneiza parcialmente el negocio posterior a la separación. Se pierden episodios antiguos sin sacrificar los recientes de redes.
- **RTX:** primer cierre 2022-09-14; primer par termina el 15. Es un recorte económico conservador desde el contrato WAAS documentado, más estricto que la identidad financiera de 2020-04-03. No afirma que el negocio no existiera antes. Se omiten UTX, RTN antigua y el tramo sin ese respaldo contractual específico.

Todos los tramos terminan en **2026-07-31**. La serie local SPY tiene 7,441 cierres positivos y completos, contrastados en la auditoría contra sesiones US. Se reutilizan sus fechas como secuencia de sesiones, sin instalar otra versión de calendarios. XNYS y sus alias Nasdaq/Arca sustentan compatibilidad preliminar de días; no certifican cada horario histórico ni suspensiones individuales. La próxima etapa construirá horarios UTC, horario de verano y cierres abreviados. Los sellos de medianoche del proveedor no se interpretan como horas de cierre.

Un cierre admisible en esta comprobación exige `Close` y `Adj Close` finitos y estrictamente positivos. Un **par potencial** exige además ambos precios de SPY válidos, sesiones consecutivas de la secuencia SPY y ambos extremos dentro de identidad, cobertura física y recorte adoptado. No se divide ni se resta ningún precio. Un hueco no se puentea ni se rellena. Viernes–lunes puede ser consecutivo en sesiones. Los conteos aún no certifican todos los factores de distribuciones del proveedor: son viabilidad de implementación según la auditoría, no garantía de retorno total exacto.

Para excluidas con original se publican extremos de cobertura dentro de identidad y coincidencias de fechas con SPY como **diagnóstico**, no como observaciones B3. En las extranjeras ello no certifica calendario, moneda u horas compatibles; en particular no elimina los problemas ya descritos de Fortum/ENB/CGN. Las celdas de tramo utilizable y sesiones B3 quedan vacías para excluidas, en vez de presentar un cero como ausencia de datos.

La estabilidad de beta y sensibilidades es un supuesto de B3, **no un resultado de la auditoría**. Los tramos largos de DE, HAL, SLB, PEG y TRMB describen el emisor y su mezcla de negocios durante el tiempo; no acreditan exposición tecnológica uniforme, idénticos activos o conocimiento contemporáneo de cada riesgo desde 1998. Las fuentes por fecha se conservan para evitar atribuciones retrospectivas. No se emprenden nuevas reconstrucciones para resolver esa limitación; el reporte deberá interpretar los coeficientes como asociaciones promedio del tramo, sin identificar efectos causales locales.

## Relación empresa–episodio–mecanismo

Se examinan las **784 combinaciones posibles** de 28 candidatos y 28 episodios. Se conservan **314 relaciones** con antecedente documental o analogía de mecanismo explícita en [tabla_19_empresa_episodio_b3.csv](../resultados/tabla_19_empresa_episodio_b3.csv). Omitir una combinación significa que no se asignó un vínculo sustentado con estos insumos, no ausencia demostrada de exposición. Los dos controles sin afectación/mecanismo documentado permanecen en el catálogo y en la futura serie continua; no se inventan impactos para contarlos como evidencia empresarial.

Los vínculos previos se recuperan del campo original `eventos_documentados` y se corresponden con IDs del catálogo. United/HF/Suecia 2003 se agrupan en EV-2003-HAL; Deere/Nueva Zelanda/Gannon en EV-2024-GAN; enero y marzo de 2012 permanecen separados. No se cambia la fecha del mínimo físico para hacerla coincidir con una afectación. La precisión mensual original de Delta no se resuelve por disponer de un día del mínimo en el catálogo.

Las analogías adicionales son valoraciones documentales, visibles en los conjuntos `GRUPOS` del script, no clasificaciones derivadas de intensidad Dst/AE:

| Grupo | Regla documental de analogía | Límite |
|---|---|---|
| Redes GIC | Episodios con registros de redes, transformadores, GIC o acciones preventivas; incluidas otras regiones. | No implica que la empresa estuviera afectada ni mida la misma dosis local. |
| Magnetometría MWD | Episodios del grupo redes y E08 (GIC), como evidencia de perturbaciones magnéticas; E11 es el vínculo técnico específico SLB. | Inferencia más débil fuera de E11; no registra actividad de un pozo simultánea ni daño. |
| GNSS / contratista WAAS | Episodios con ionosfera, seguimiento GPS o WAAS; Halloween y Gannon según reportes originales. | En DE/TRMB no se identifica proveedor o receptor específico en las redes ajenas; RTX exige además su tramo contractual. |
| LEO | Bastille Day, Starlink febrero de 2022, Gannon y E13. | Distinta altitud y fase orbital; Bastille Day no queda cubierto por IRDM/GSAT. |
| Ductos | E06–E09, con registros Gasum/ductos. | ENB es comparable, no miembro de Gasum. |
| Accionistas / misión / aviación / GEO | Sólo antecedentes económicos explícitos o analogías sectoriales marcadas como inciertas. | No justifican por sí solos inclusión B3; relaciones accionarias no se prolongan fuera de fechas documentadas. |

Cada relación conserva identidad, pertinencia respecto a Dst/AE, intersección con serie continua, cobertura financiera, pares dentro del soporte documental, extremos de esos pares y las limitaciones. Un episodio se declara cubierto para B3 sólo si el candidato está seleccionado, tiene canal pertinente, no contradice identidad y cuenta con al menos un par cuyos **dos cierres** caen dentro de la ventana de datos ya registrada en el catálogo. No se crean ventanas econométricas ni se mueve un episodio a una sesión. Es una comprobación conservadora de disponibilidad cercana; no cuantifica disponibilidad a la hora exacta del impacto.

La suma del inventario da **47,230 pares potenciales empresa–sesión**, calculados con fechas civiles: no son todavía observaciones sincronizadas ni exposiciones estadísticamente independientes. La tabla 16 registra 250,560 horas por índice, sin faltantes, duplicados ni códigos de faltante; Dst provisional y AE quick look desde 2021 impiden equiparar completitud con calidad homogénea. Los tramos cortos RTX/EXC pueden limitar soporte y precisión. SPY puede dejar factores sin controlar y absorber respuesta geomagnética común.

Los **82 vínculos cubiertos corresponden a 19 episodios únicos**, sin sumar casos por empresa como tormentas independientes. El resumen descompone por empresa «vínculo previo + analogía adicional»: PEG 0+12, IRDM 3+0, GSAT 2+1, DE 1+14, HAL 0+13, SLB 1+12, RTX 4+1, EXC 1+2 y TRMB 8+7. Estos totales no miden fuerza de evidencia ni tamaño de muestra econométrica. Sólo DE tiene un episodio propio de producto/cliente dentro de su tramo; PEG tiene Salem fuera de cobertura y HAL una mitigación propia sin fecha. Las otras seleccionadas se justifican por exposición potencial o indirecta, sin atribuirles daños ajenos.

## Reproducción y validación

Desde la raíz, con pandas/NumPy y los originales locales existentes:

```bash
python3 codigo/financiero/seleccionar_universo_b3.py
python3 -m unittest discover -s codigo/financiero -p 'test_*.py' -v
```

No se invoca la función de descarga ni se importa yfinance para consultar. Importar los módulos no escribe ni usa la red. La ejecución normal amplía/regenera la tabla central y genera el cruce, resumen y [manifiesto de validación](../resultados/seleccion_b3_validacion.json). El manifiesto registra entorno, huellas de fuentes, huella semántica de las 18 columnas originales y las 56 huellas de archivos adquiridos. No contiene precios. La fecha de revisión documental es fija; no se finge una nueva consulta del proveedor.

El [HTML, actualización de 19 episodios](especificacion_metodologica_final.html#cobertura-19), documenta la verificación independiente de sus percentiles y cobertura por umbral. Son extremos de ventanas documentales, no de intervalos bursátiles sincronizados, capacidad predictiva ni validación definitiva de umbrales.

**Vigencia del manifiesto:** `seleccion_b3_validacion.json` conserva las huellas de las fuentes en la ejecución original de selección. La armonización documental posterior actualiza los criterios de tratamiento, cuya huella anterior queda en el manifiesto como registro histórico; los insumos numéricos y los originales no cambian y no se regenera el manifiesto histórico para aparentar una nueva ejecución.

Para una reproducción de comparación sin sobrescribir resultados:

```bash
python3 codigo/financiero/seleccionar_universo_b3.py --directorio-salida /tmp/revision_b3
```

Sin originales locales verificables se detiene; no sustituye precios por cachés resumidas ni vuelve a adquirirlos. Las pruebas nuevas cubren huecos de sesiones, positividad/valores finitos de ambos activos en ambos extremos y fronteras de tramo/soporte documental. La comprobación integral exige IDs únicos, cobertura de los 28 candidatos, preservación exacta de los campos previos, pares consecutivos y huellas inalteradas. La regeneración determinista se contrasta entre ambas rutas de salida.

**Registro histórico de la integración durante la selección, no estado Git actual:** aquella intervención trabajó en `feat/add_financial_data`. Al inicio detectó que aún no contenía los últimos cambios locales de master; se ejecutó `git merge --no-commit --no-ff master`, sin conflictos. Los cambios incorporados, incluidos cuadernos y catálogo, se conservan como llegaron de master. **En aquella intervención la integración quedó pendiente de commit por instrucción del usuario; no se hizo commit ni push.** Su diff incluía esa integración además de la selección. La armonización documental posterior comenzó con el árbol de trabajo limpio y no altera ni repite esa integración.

## Pendientes necesarios para la etapa siguiente

1. Construir la base continua por empresa con cierres reales en UTC, SPY ajustado y trazabilidad de identidad/recorte; agregar mínimo Dst y máximo AE por intervalo, comprobando la cobertura horaria efectiva. Respetar sesiones abreviadas y no rellenar huecos.
2. Diagnosticar Dst/AE y soporte de regímenes sobre esos intervalos, sin elegir empresas por reacción bursátil; sólo entonces acordar umbrales y verificar viabilidad B3 por empresa. Los recortes recientes pueden limitar el soporte y la precisión.
3. Al implementar rendimientos, mantener la convención ajustada del proveedor, sin duplicar splits, y comprobar las acciones registradas que afecten intervalos seleccionados. EXC no debe cruzar la distribución CEG; no se requiere resolver su factor previo ni los instrumentos excluidos para avanzar. GSAT conserva costo moderado por control acotado de su split ya documentado.

Se conserva el pendiente administrativo de anexar el documento de permiso anunciado, sin alterar el respaldo previo ni las huellas. No se reabre la búsqueda de fuentes, monedas ni acciones históricas excluidas. En esta etapa no se descargaron datos, calcularon rendimientos/correlaciones/regresiones, seleccionaron umbrales ni ejecutó diagnóstico estadístico detallado de Dst/AE.
