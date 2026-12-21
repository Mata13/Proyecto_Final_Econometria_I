# Lista de verificación antes de entregar (recorrida)

Copia de `Clase_15_CodigoAsistidoPorIA/05_Reproducibilidad/lista_de_verificacion.md`,
recorrida el **20 de diciembre de 2026** sobre `master` en `5c6687c`.

- `[x]` = comprobado, con la evidencia al lado.
- `[ ]` = pendiente, o que solo puede confirmar un integrante.
- **No aplica todavía** = el punto es sobre un modelo estimado, y la estimación econométrica
  (estudio de eventos, `ficha_especificacion.md`) aún no está en el repositorio.

---

## 1. El cuaderno corre

- [x] **Reiniciar el kernel y ejecutar todo de principio a fin.** Los cuadernos 01, 02 y 03
      se corrieron con *Restart & Run All* el 20 dic: celdas numeradas de 1 a N, en orden y
      con 0 errores (commit `82508fa`).
- [x] Ninguna celda depende de una variable que se definió y luego se borró de una
      celda que ya no existe. *(Se sigue de la corrida completa en orden.)*
- [x] Las rutas de datos son **relativas**. Los cuadernos usan `RAIZ` (la raíz del
      repositorio) y los scripts usan `Path(__file__)`; `git grep` no encuentra rutas
      absolutas en `codigo/`.
- [ ] Los datos que el cuaderno necesita están en el repositorio, o el cuaderno los
      descarga con código.
      - Físicos: **sí**, están en `datos/` (OMNI).
      - Financieros: **pendiente**. Los precios no se versionan; `codigo/financiero/descargar_datos.py`
        los descarga, pero está en el PR #1 (`feat/add_financial_data`), sin fusionar.

## 2. El ambiente está declarado

- [x] `requirements.txt` incluye las bibliotecas usadas, con versión exacta (`==`), incluida
      `yfinance==0.2.64` para la parte financiera.
- [x] La versión de Python está anotada: **Python 3.11.9** (README, «Cómo reproducir»).
- [x] Si hay aleatoriedad, la **semilla está fija y declarada en el texto**. Solo el
      cuaderno 03 usa aleatoriedad: `np.random.default_rng(2026)` para permutaciones y
      `np.random.default_rng(2027)` para bootstrap, declaradas en las secciones 1 y 8. La
      ficha fija `default_rng(2026)` para el placebo del estudio de eventos.

## 3. Los datos son los que se cree

- [ ] `N` reportado coincide con el `N` que el modelo usó de verdad. **No aplica todavía.**
      En la parte física, los `N` del texto salen del código (por ejemplo, 250 560 horas y
      28 ventanas, cuaderno 03 secciones 2 y 13).
- [x] Los faltantes están contados y reportados, no descartados en silencio. Cuaderno 01,
      tabla 1; cuaderno 02, tabla 3; cuaderno 03, sección 3 (tablas 14 y 15, cantidad y
      porcentaje). Dst y AE tienen 0 faltantes.
- [ ] Las variables categóricas están codificadas **explícitamente**. **No aplica todavía**
      (no hay regresores categóricos).
- [ ] Al comparar dos modelos, ambos se estimaron sobre **la misma muestra**. **No aplica
      todavía.**

## 4. El estimador es el que se quería

- [ ] Ninguna variable dummy está incluida junto con todas sus categorías y la
      constante. **No aplica todavía.**
- [ ] Los errores estándar están al **nivel de agrupamiento** correcto. **Pendiente:** la
      ficha (§3) fija el **episodio** como unidad de inferencia, porque las empresas de una
      misma tormenta comparten la fecha. Falta comprobarlo en el código del estudio de eventos.
- [ ] Los efectos marginales de un modelo no lineal están promediados (AME). **No aplica**
      (el modelo de mercado es lineal).
- [ ] Los coeficientes con dependiente en logaritmos se interpretan con `exp(b) − 1`.
      **No aplica todavía.**
- [ ] No se comparan `R²` entre modelos con distinta variable dependiente. **No aplica
      todavía.**

## 5. Hay al menos una verificación independiente

- [x] El resultado se contrasta contra un **número publicado**. Dst de OMNI contra el
      publicado por el WDC de Kioto (vía SpaceWeatherLive): cuaderno 01, tabla 2, y
      cuaderno 03, tabla 13. Resultado: 12 días con Dst final, diferencia 0 nT; 4 días de
      2024 con Dst provisional, diferencias de −4 a +12 nT.
- [x] El mismo objeto se calcula por **dos vías independientes** que deben coincidir. La ρ
      de Spearman del cuaderno 03, escrita a mano, contra `DataFrame.corr(method="spearman")`:
      diferencia máxima menor que 1e-12 (sección 12). Además, el conteo de faltantes del
      cuaderno 03 coincide con el de `codigo/verificar_omni_eventos.py`, y las 5 520 horas
      de las ventanas coinciden con la serie continua (sección 13).
- [ ] Se comprueba una **identidad matemática**. **Pendiente para el estudio de eventos:**
      los residuales de MCO de la ventana de estimación suman cero y son ortogonales a `R_mt`
      (ficha, §4).

## 6. Los signos y las magnitudes tienen sentido

- [ ] **Antes de estimar** se anotó qué signo espera la teoría. Anotados en la ficha (§6),
      **antes** de calcular rendimientos; falta que el equipo los confirme y compararlos
      con lo estimado.
- [x] Las magnitudes son plausibles en las unidades de los datos (parte física): en la serie
      continua 1998–2026, Dst de −422 a +77 nT y AE de 3 a 2 597 nT (siempre ≥ 0); en las
      ventanas, el mínimo es −589 nT (marzo de 1989, tabla 18). Un AE de 999 nT se revisó y es un
      valor real; el código de faltante es 9999.
- [ ] Si un resultado contradice la literatura, el trabajo lo dice explícitamente.
      **Pendiente** (resultados financieros).

## 7. El uso de IA está documentado

- [x] El trabajo declara **en qué se usó** un asistente de IA (README, «Declaración del uso
      de inteligencia artificial»).
- [ ] **Toda cita bibliográfica fue verificada contra la fuente real.** Las referencias de
      `docs/marco_conceptual.md`, de los README de `datos/`, del cuaderno 03 y de la ficha se
      verificaron contra su fuente (DOI o página oficial). Las de la investigación
      empresarial tienen su propia verificación en
      `docs/investigacion_empresas_candidatas/investigacion_inicial/reference-verification.md`.
      **Falta que cada integrante lo confirme.**
- [ ] Ningún resultado numérico proviene de un modelo generativo. Las cifras de la parte
      física salen de correr el código (tablas de `resultados/`). **Falta que cada integrante
      lo confirme para su parte.**
- [ ] El alumno **puede explicar cada línea** del código que entrega. **Solo lo puede
      confirmar cada integrante.**
