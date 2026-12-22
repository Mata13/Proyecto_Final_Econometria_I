# Actividad geomagnética y rendimientos bursátiles de empresas potencialmente expuestas

**Proyecto final de Econometría I · Facultad de Ciencias, UNAM · 2027-I**

| Integrante | Cuenta | Correo |
|---|---|---|
| Marcos Mata Rodriguez | 415119571 | mata.m21zk@ciencias.unam.mx |
| Luis Gerardo Canales Ocampo | 310072410 | lgco@ciencias.unam.mx |

## Pregunta y motivación

¿Existe una asociación entre la intensidad de la actividad geomagnética y los rendimientos bursátiles de empresas potencialmente expuestas, una vez considerado el comportamiento general del mercado, durante condiciones en las que resulta plausible una transmisión económica?

Las tormentas geomagnéticas pueden perturbar tecnologías de transmisión eléctrica, navegación, comunicaciones satelitales y perforación direccional. Una afectación operativa, una medida de mitigación o un cambio de expectativas puede repercutir en la valuación de una empresa. Este mecanismo motiva la investigación, pero no se presupone un efecto negativo ni se atribuyen pérdidas a una empresa sin evidencia documental.

![Mecanismo conceptual](resultados/reporte_final/figuras/DAG_mecanismo_causal.svg)

El diseño final es un **modelo de regresión continua por regímenes de activación geomagnética** (en adelante, modelo por regímenes), con una ecuación por empresa. Es un estudio de asociación contemporánea en media condicional, no un diseño de identificación causal ni un estudio de eventos AR/CAR. La trayectoria de decisiones, el marco físico, los datos, los diagnósticos y la discusión de resultados se desarrollan en el **[reporte académico completo](docs/reporte_final.pdf)**.

## Datos y metodología

- Datos físicos horarios NASA/GSFC OMNI 2: Dst y AE, 250,560 horas por índice, sin faltantes, del 1 de enero de 1998 al 1 de agosto de 2026 a las 23 UTC. La calidad de las versiones recientes es preliminar.
- Datos financieros diarios: cierres ajustados de Yahoo Finance adquiridos mediante yfinance. Se seleccionaron nueve de 28 candidatos: PEG, IRDM, GSAT, DE, HAL, SLB, RTX, EXC y TRMB. SPY ajustado es el benchmark común. Los originales se comparten sólo dentro del repositorio privado, conforme a la autorización de uso.
- Sincronización cierre a cierre UTC, incluidos intervalos de fines de semana y sesiones abreviadas. Se conserva el mínimo Dst y máximo AE del intervalo. Se utilizaron 47,220 filas empresa–sesión sobre 7,185 intervalos únicos, sin balancear historias. Los episodios documentales motivan selección y umbrales, pero no delimitan la muestra.
- Modelo principal: rendimiento logarítmico porcentual, constante, SPY y dos bisagras aditivas e independientes. Las bisagras son cero hasta sus umbrales y escalan los excesos por 100 nT. Los umbrales principales, 100 nT para la intensidad Dst y 1000 nT para AE, se fijaron antes de estimar.
- MCO, covarianza HAC de Bartlett de cinco sesiones originales, contrastes bilaterales y Wald conjunto asintóticos. Holm al 5% en la familia principal de 18 contrastes y, por separado, en la familia secundaria de nueve Wald. Sensibilidades de umbrales y ancho de banda sin selección por significancia.

$$
r_{i,t}=\alpha_i+\beta_i r_{SPY,t}
+\gamma_{D,i}\max\left(0,\frac{-\min Dst_{i,t}-100}{100}\right)
+\gamma_{A,i}\max\left(0,\frac{\max AE_{i,t}-1000}{100}\right)+\varepsilon_{i,t}.
$$

## Resultados principales

1. Ninguno de los 18 contrastes físicos individuales rechaza al 5% después de Holm. EXC presenta una pendiente Dst de 0.5202 puntos porcentuales de log-rendimiento por 100 nT adicionales sobre el umbral (IC marginal al 95%: [0.1728, 0.8676]); su p individual ajustado es 0.0601.
2. El Wald conjunto secundario de EXC rechaza con p ajustado 0.0139. Sin embargo, al reducir el umbral Dst de 100 a 50 nT, su pendiente cambia a 0.0567 y el p nominal conjunto aumenta de aproximadamente 0.00155 a 0.94560. El resultado depende del régimen adoptado y debe interpretarse con cautela.
3. La mejora en ajuste global al añadir ambas bisagras es pequeña: la mayor corresponde a EXC, aproximadamente 0.210 puntos porcentuales de R² adicional respecto al modelo con SPY solamente.

![Estimaciones de las sensibilidades físicas](resultados/reporte_final/principal/figuras/coeficientes_principales.png)

Los intervalos de la figura son marginales, no simultáneos. La evidencia no permite sostener una asociación contemporánea robusta bajo la especificación estudiada; tampoco demuestra ausencia de efectos, causalidad o irrelevancia económica. Los tramos cortos, la concentración en pocos bloques, el control de mercado agregado y la posibilidad de efectos dinámicos o sobre volatilidad delimitan las conclusiones.

[Tablas y figuras de resultados](resultados/reporte_final/) · [Índice de evidencia: origen de cada cifra](docs/evidencia_reporte_final.pdf)

## Reproducción y verificación

El entorno es Python 3.10.12 con las versiones exactas de [requirements.txt](requirements.txt), único archivo que se necesita para reproducir el modelo. Los entornos de las etapas exploratorias se conservan en [entornos/](entornos/README.md) y no deben instalarse junto con éste. Las instrucciones son para Linux, macOS o WSL (el subsistema de Linux en Windows); el flujo completo no se ha probado en Windows nativo.

**1. Clonar.** La opción `core.longpaths` evita errores por rutas largas en Windows.

```bash
git clone -c core.longpaths=true https://github.com/Mata13/Proyecto_Final_Econometria_I.git
cd Proyecto_Final_Econometria_I
```

**2. Instalar.**

```bash
python3.10 -m venv .venv-b3
.venv-b3/bin/python -m pip install -r requirements.txt
.venv-b3/bin/python -m ipykernel install --prefix .venv-b3 --name python3
```

**3. Comprobar los datos.** La reproducción completa usa 56 archivos originales de precios (28 CSV y 28 JSON). El siguiente comando debe devolver 56:

```bash
find datos/bursatiles/descargas_locales -type f | wc -l
```

**4. Reproducir.** El programa trabaja en una copia nueva fuera del repositorio, parte de los originales y no descarga precios. La carpeta de destino y la de salida no deben existir.

```bash
OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg .venv-b3/bin/python codigo/reproducir_entrega_final.py probar \
  --destino /tmp/econometria_reproduccion \
  --salida resultados/entrega_final_local/reproduccion_nueva
```

El orden de ejecución es: eventos y exploración física, selección de empresas, procesamiento financiero, agregación física, diagnóstico conjunto, estimación, pruebas y comparación con los resultados entregados. En el equipo de prueba tardó unos siete minutos. El resumen queda en `comparacion_productos.json`, dentro de la carpeta de salida. En otro procesador pueden aparecer diferencias de redondeo; el criterio es una tolerancia relativa de 1e-10 y absoluta de 1e-12.

**Qué se ha comprobado**

| Prueba | Alcance | Resultado |
|---|---|---|
| Reconstrucción desde los originales, en otra carpeta de la misma computadora | Flujo definitivo completo | 102 pruebas aprobadas; 96 de 97 productos con huella SHA-256 idéntica. La diferencia restante es una frase de un reporte técnico |
| Instalación desde cero y reconstrucción desde los originales en otra computadora (Linux, Python 3.10.12), ejecutadas con asistencia de Claude | Flujo definitivo completo | 102 pruebas aprobadas. 67 de 67 tablas coinciden: 36 con huella idéntica y 31 dentro de la tolerancia. 28 de 28 figuras son idénticas píxel por píxel |
| Verificación independiente del cálculo | MCO por QR, SVD y statsmodels; covarianza HAC por dos implementaciones | Diferencias máximas de 9.99e-15 (coeficientes) y 1.55e-15 (covarianza) |

**Límites.** El calendario de una etapa exploratoria anterior requiere una versión distinta de `exchange_calendars` y no se regeneró; se usa sólo como referencia de comparación, no como dato de la estimación. La reproducción numérica no valida los supuestos del modelo ni demuestra causalidad.

**Documentos**

- [Ficha de especificación](ficha_especificacion.md) y [especificación metodológica extensa](docs/especificacion_metodologica_final.pdf)
- [Lista de verificación](lista_de_verificacion.md)
- [Guía detallada de reproducción](docs/reproducibilidad_entrega_final.md)
- [Procesamiento financiero](codigo/financiero/PROCESAMIENTO_B3.md), [agregación física](docs/fisica_b3_agregacion.md), [diagnóstico conjunto](docs/diagnostico_conjunto_b3.md) y [estimación](docs/estimacion_b3.md)

En los nombres de archivos y en la documentación técnica, «B3» es el identificador interno del modelo por regímenes, y una clave como «D100/A1000» indica los umbrales en nT de Dst y AE.

## Declaratoria conjunta de uso de inteligencia artificial

Durante el desarrollo del proyecto los estudiantes utilizaron herramientas de inteligencia artificial generativa, principalmente ChatGPT, Codex y Claude (incluidas herramientas de asistencia para programación), como apoyo para la investigación documental, la discusión y contraste de alternativas metodológicas, la organización de información, el desarrollo y revisión de código, el diagnóstico de datos, la automatización de pruebas y la preparación de documentación y redacción académica.

La formulación de la pregunta, la delimitación del alcance, las decisiones sobre empresas y variables, la elección del modelo por regímenes, de los umbrales y de la estrategia de inferencia, así como la discusión e interpretación de los resultados, se realizaron mediante revisión y deliberación de los estudiantes. Las propuestas generadas por IA se examinaron y modificaron cuando no eran congruentes con los datos, el mecanismo conceptual o los objetivos del proyecto. No se consideran fuentes científicas por sí mismas. Las referencias utilizadas se contrastaron con los documentos originales o con la evidencia pertinente, registrando el alcance de las consultas y las limitaciones.

El código se revisó con comprobaciones de integridad, pruebas de ejecución, implementaciones numéricas alternativas y reconstrucción del flujo definitivo desde originales. Los estudiantes revisaron el reporte, comprenden el planteamiento, las decisiones y los límites de los resultados, y asumen la responsabilidad académica de los contenidos entregados. Se documentan las limitaciones de las verificaciones realizadas, sin atribuir a la IA la capacidad de demostrar causalidad o validar automáticamente los supuestos econométricos.

## Contribuciones de los integrantes

- **Marcos Mata Rodriguez:** organización, documentación y exploración de los datos físicos; fundamentación geomagnética; integración del catálogo de episodios y revisión de evidencia documental; desarrollo y diagnóstico de la agregación física; redacción y revisión bibliográfica del marco físico y documental.
- **Luis Gerardo Canales Ocampo:** investigación documental complementaria y fundamentación de la selección empresarial; adquisición, diagnóstico y procesamiento financiero; diseño y documentación econométrica, integración conjunta y verificación del modelo; análisis e interpretación de resultados, sensibilidad e inferencia; coordinación de reproducibilidad y preparación de entrega.
- **Trabajo conjunto:** formulación y discusión de la pregunta, contraste de alternativas, cierre del diseño, decisiones de tratamiento y umbrales, revisión de supuestos y limitaciones, interpretación y revisión del reporte académico.

Las contribuciones describen el trabajo principal de cada integrante, no una división excluyente. Ambos participaron en la comprensión y revisión del proyecto.
