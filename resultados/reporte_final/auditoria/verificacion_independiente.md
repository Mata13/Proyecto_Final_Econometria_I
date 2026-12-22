# Verificación técnica consolidada

Cálculos generados por `codigo/preparar_evidencia_final.py verificacion` sobre productos existentes. No se cambia la especificación ni se interpretan estos contrastes como identificación.

| comprobacion | valor |
|---|---|
| filas_verificacion_numerica | 140 |
| QR_SVD_max_absoluto | 9.992007221626409e-15 |
| ortogonalidad_relativa_max | 2.1754854593720306e-15 |
| ortogonalidad_tolerancia | 1e-10 |
| suma_residuos_max_absoluta | 1.4779288903810084e-12 |
| suma_residuos_criterio | La constante forma parte de X; se evalúa la identidad mediante la ortogonalidad normalizada, no con tolerancia absoluta inventada. |
| asimetria_covarianza_max | 1.3877787807814457e-17 |
| autovalor_covarianza_min | 3.663850169113813e-05 |
| PSD_violaciones | 0 |
| PSD_tolerancia | 1e-10 * max(1, norma espectral de la covarianza) |
| statsmodels_coef_MDA_max | 1.7763568394002505e-15 |
| statsmodels_HAC_contiguo_max | 1.5543122344752192e-15 |
| statsmodels_HC1_completo_max | 2.220446049250313e-16 |
| HAC_independiente_muestras_reales_max | 1.5543122344752192e-15 |
| HAC_independiente_alcance | 9 muestras MDA completas, con huecos reales; HC1/HAC5/HAC10/HAC20; cálculo SVD y pares por diccionario, sin importar estimacion_b3. |
| retornos_atol_pp | 1e-12 |
| huellas_originales_comprobadas | 56 |
| independencia | Reejecutar el mismo flujo sólo verifica reproducción. QR/SVD, statsmodels, identidades y HAC alternativo son contrastes de implementación; comparten datos y supuestos, no corroboran causalidad. |

Tablas originales: `estimacion_b3/verificacion_numerica.csv`, `validacion_estandar.json`; comparación adicional: `auditoria/hac_independiente_muestra_real.csv`. Las discrepancias absolutas se comparan elemento a elemento con atol + rtol*abs(referencia), no sólo con un máximo global. La SVD/QR original cubre todas las especificaciones y exclusiones; statsmodels/HAC contiguo cubre MDA. Los dos casos sintéticos HAC con huecos permanecen en `codigo/test_estimacion_b3.py`.
