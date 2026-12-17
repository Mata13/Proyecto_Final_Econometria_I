# Marco conceptual: del Sol a la Tierra (y a la bolsa)

> **Para quién es.** Para el profesor y para Luis: una introducción corta, sin suponer
> física espacial, a los fenómenos que estudia el proyecto. Explica qué son las
> fulguraciones, las eyecciones de masa coronal y las tormentas geomagnéticas, qué mide el
> índice Dst, qué variables usamos y por qué. Al final hay un glosario y las referencias.
> Los datos se describen con detalle en
> [`datos/omni_tormentas/README.md`](../datos/omni_tormentas/README.md); el mecanismo
> económico, en [`borrador_proyecto.md`](borrador_proyecto.md).

---

## 1. La idea del proyecto en un párrafo

El Sol a veces lanza hacia la Tierra nubes de gas con carga eléctrica y campo magnético.
Cuando una de esas nubes choca con el campo magnético de la Tierra puede provocar una
**tormenta geomagnética**: un debilitamiento temporal del campo magnético terrestre que
puede afectar redes eléctricas, satélites, navegación por GPS y comunicaciones por radio
(NOAA SWPC, s. f.-a). Lo que nos interesa para Econometría es que el momento de la
tormenta lo decide el Sol, no los mercados. Por eso las tormentas funcionan como
**eventos externos** con los que se puede hacer un estudio de eventos. Para que la regla
sea objetiva, definimos el evento con un índice físico, el **Dst**.

## 2. La cadena causal

```mermaid
flowchart LR
    A["Sol: erupción<br/>(fulguración y/o CME)"] --> B["Viento solar lleva la nube<br/>de plasma y campo magnético"]
    B --> C["Llega a la Tierra:<br/>choque comprime la magnetosfera"]
    C --> D{"¿El campo de la nube<br/>apunta al sur? (Bz &lt; 0)"}
    D -- sí --> E["Entra energía:<br/>se intensifica la corriente de anillo"]
    D -- no --> F["Poca entrada de energía:<br/>tormenta débil o nula"]
    E --> G["Baja el campo en el suelo:<br/>Dst se vuelve muy negativo"]
    G --> H["Efectos tecnológicos:<br/>redes, satélites, GNSS, radio"]
```

*Diagrama propio, basado en Dungey (1961), Gonzalez et al. (1994) y la definición del Dst
del WDC de Kioto (s. f.).*

## 3. Dos cosas distintas que salen del Sol

Es común confundirlas, y producen efectos diferentes.

### 3.1 Fulguración solar (luz)

Una **fulguración** es un destello: una liberación súbita de radiación (luz, rayos X) en
una región del Sol que dura de minutos a horas. Viaja a la velocidad de la luz, así que
llega a la Tierra en unos 8.3 minutos (1 UA ÷ c ≈ 499 s; IAU, 2012). Su efecto principal
es ionizar la alta atmósfera del lado de día y bloquear la radio de onda corta (HF). NOAA
las clasifica por el brillo de rayos X que miden los satélites GOES en la banda de 0.1 a
0.8 nm (NOAA SWPC, s. f.-b):

| Clase | Flujo pico de rayos X (W/m²) | Escala R de NOAA (apagones de radio) |
|---|---|---|
| A | desde 10⁻⁸ | — |
| B | desde 10⁻⁷ | — |
| C | desde 10⁻⁶ | — |
| M | desde 10⁻⁵ | R1 desde M1; R2 desde M5 |
| X | desde 10⁻⁴ | R3 desde X1; R4 desde X10; R5 desde X20 |

Cada letra vale 10 veces la anterior y el número multiplica: una M5 equivale a
5 × 10⁻⁵ W/m² (NOAA SWPC, s. f.-a, s. f.-b).

### 3.2 Eyección de masa coronal

Una **eyección de masa coronal** (CME, por sus siglas en inglés; en español, EMC) es una
nube enorme de plasma (gas de partículas con carga) y campo magnético que el Sol expulsa
al espacio. Según NOAA, viajan desde menos de 250 km/s hasta cerca de 3000 km/s. Las más
rápidas pueden llegar a la Tierra en 15 a 18 horas y las más lentas tardan varios días
(NOAA SWPC, s. f.-c). **Las CME son la causa principal de las tormentas geomagnéticas
fuertes**. Por eso nuestra variable de evento, el Dst, mide el efecto de las CME y no el
de las fulguraciones.

Zhuang et al. (2022, Fig. 5, acceso abierto) muestran un buen esquema de cómo nace una CME
por reconexión magnética.

> **Para el estudio de eventos.** Una fulguración y una CME pueden salir de la misma
> erupción, pero llegan en momentos distintos (minutos frente a horas o días) y afectan
> cosas distintas (radio HF frente a campo magnético). NOAA las mide con escalas
> distintas: **R** para fulguraciones, **S** para radiación de partículas y **G** para
> tormentas geomagnéticas (§6).

### 3.3 Viento solar y regiones de interacción

El **viento solar** es el flujo continuo de plasma que sale del Sol. El viento lento viaja
a unos 400 km/s y el rápido, que sale de los **hoyos coronales**, a 500–800 km/s (NOAA
SWPC, s. f.-d). Cuando el viento rápido alcanza al lento se comprime el plasma y se forma
una **región de interacción corrotante** (CIR), que también puede producir tormentas,
casi siempre más débiles que las de una CME.

## 4. ¿Qué es una tormenta geomagnética?

La Tierra está envuelta por su propio campo magnético, la **magnetosfera**, que desvía
casi todo el viento solar. Si la nube que llega trae un campo magnético que apunta **al
sur** (componente **Bz negativa**), ese campo se "reconecta" con el de la Tierra y deja
entrar energía (Dungey, 1961). Con esa energía crece la **corriente de anillo**, una
corriente eléctrica de partículas que rodea a la Tierra a varios miles de kilómetros de
altura y que **debilita** el campo magnético medido en el suelo.

Gonzalez et al. (1994) definen una tormenta geomagnética como el intervalo en que un
campo eléctrico interplanetario intenso y sostenido energiza la magnetosfera lo bastante
para que la corriente de anillo supere un umbral del índice Dst.

### 4.1 Fases de una tormenta

| Fase | Qué pasa | Qué se ve en el Dst |
|---|---|---|
| Comienzo súbito (SSC) y fase inicial | Llega el choque de la nube y comprime la magnetosfera | Sube un poco, a veces por encima de 0 |
| Fase principal | Bz sur sostenido; se intensifica la corriente de anillo | Cae rápido hasta su mínimo (horas) |
| Fase de recuperación | La corriente de anillo se debilita | Regresa poco a poco a su nivel normal (horas a días) |

*Fuentes: WDC de Kioto (s. f.); Pennati et al. (2026, Fig. 1).*

![Esquema de las fases de una tormenta en el índice Dst](assets/figures/fases_tormenta_dst_pennati2026.jpg)

*Figura 1. Evolución típica del Dst durante una tormenta: fase inicial, principal y de
recuperación. Reproducida sin cambios de Pennati et al. (2026), Fig. 1, con licencia
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Los autores indican que la
adaptaron de Echer et al. (2011).*

Así se ve una tormenta real en nuestros datos:

![Tormenta del 10–11 de mayo de 2024 en los datos OMNI del proyecto](assets/figures/fig_mc_01_tormenta_mayo_2024.png)

*Figura 2. Tormenta del 10–11 de mayo de 2024. Elaboración propia con los datos OMNI del
proyecto (`codigo/figuras_marco_conceptual.py`). (a) BZ se vuelve muy negativo; (b) la
velocidad del viento solar salta de ~450 a ~700 km/s cuando llega la nube; (c) el Dst
cae a −406 nT a las 02 h UT del 11 de mayo y tarda días en recuperarse. Nota: BZ está en
coordenadas GSE (ver glosario); la literatura suele usar GSM.*

### 4.2 Qué tan fuerte: clasificación por Dst

| Dst mínimo | Nombre | Fuente |
|---|---|---|
| −30 a −50 nT | débil | Gonzalez et al. (1994) |
| −50 a −100 nT | moderada | Gonzalez et al. (1994) |
| ≤ −100 nT | intensa | Gonzalez et al. (1994) |
| −200 a −350 nT | severa | Loewe y Prölss (1997) |
| ≤ −250 nT | supertormenta | Echer et al. (2008) |
| < −350 nT | grande (*great*) | Loewe y Prölss (1997) |

**Regla del proyecto:** hay evento cuando el Dst horario llega a **−200 nT o menos**, el
límite inferior de las tormentas **severas** de Loewe y Prölss (1997). Con esa regla, de
las 250 560 horas de 1998–2026 solo 183 cumplen la condición (ver
`datos/omni_tormentas/README.md`). Son eventos raros.

> Las clasificaciones se mezclan seguido en la literatura. Por ejemplo, la tabla de
> umbrales de Pennati et al. (2026) atribuye a Gonzalez et al. (1994) categorías que
> vienen de otros trabajos. Aquí cada umbral se cita con su fuente original.

## 5. El índice Dst

**Qué mide.** El Dst (*Disturbance storm time*) mide, cada hora, cuánto se alteró la
componente **horizontal (H)** del campo magnético cerca del ecuador magnético. Se calcula
con cuatro observatorios de baja latitud: Hermanus (Sudáfrica), Kakioka (Japón), Honolulu
(EE. UU.) y San Juan (Puerto Rico). Están lejos de las corrientes de las zonas de auroras
y repartidos alrededor del planeta. Los valores negativos grandes vienen sobre todo de la
corriente de anillo; los positivos, de la compresión de la magnetosfera por el viento
solar (WDC de Kioto, s. f.).

**Unidad.** Nanoteslas (nT): 1 nT = 10⁻⁹ T. El campo magnético en el suelo es de decenas
de miles de nT, así que una tormenta de −400 nT es un cambio pequeño en proporción, pero
muy grande en lo que se refiere a sus efectos.

**Quién lo publica.** El World Data Center for Geomagnetism de Kioto. Hay tres versiones:
*quick look* (casi en tiempo real), *provisional* (revisada) y *final* (definitiva). OMNI
copia la versión disponible cuando se descarga. Por eso los valores de años recientes
todavía pueden cambiar (WDC de Kioto, s. f.).

![Componentes del campo magnético en un observatorio](assets/figures/fig_mc_02_componentes_campo.png)

*Figura 3. Componentes del campo magnético medidas en un observatorio: X (norte), Y
(este), Z (vertical), H (horizontal), F (total), D (declinación) e I (inclinación). El Dst
se construye con H. Elaboración propia con base en las definiciones de Campbell (2003).*

**Por qué Dst y no otro índice.** Es el índice estándar para medir la intensidad de una
tormenta (Gonzalez et al., 1994), es horario y tiene versión definitiva hasta 2020. Su
**limitación**: es un promedio global y **no dice dónde** pegó la tormenta. Para eso hay
que usar el AE o magnetómetros locales (§6).

## 6. Otros índices y escalas que aparecen en la literatura

| Índice o escala | Qué mide | Resolución | Fuente |
|---|---|---|---|
| **AE** (y AU, AL) | Intensidad de las corrientes en la zona de auroras (latitudes altas); AE = AU − AL | 1 min y 1 h | Davis y Sugiura (1966) |
| **SYM-H** | Casi lo mismo que el Dst, pero con otros observatorios | 1 min | WDC de Kioto |
| **Kp** (y ap) | Actividad geomagnética planetaria, escala de 0 a 9 | 3 h | Matzka et al. (2021) |
| **Escala G** (NOAA) | Tormentas geomagnéticas: G1 = Kp 5, G2 = Kp 6, G3 = Kp 7, G4 = Kp 8, G5 = Kp 9 | — | NOAA SWPC (s. f.-a) |
| **Escala S** (NOAA) | Tormentas de radiación: protones ≥ 10 MeV; S1 = 10 pfu hasta S5 = 10⁵ pfu | — | NOAA SWPC (s. f.-a) |
| **Escala R** (NOAA) | Apagones de radio por fulguraciones (tabla de §3.1) | — | NOAA SWPC (s. f.-a) |

**Importa para el proyecto:** cada escala capta un canal de impacto distinto. Las redes
eléctricas sufren sobre todo por las tormentas **G**: las variaciones rápidas del campo
inducen corrientes en líneas y transformadores (GIC). En las rutas polares, las
aerolíneas son sensibles a la radiación (**S**) y a los apagones de radio (**R**), además
de a la **G**. Como nuestro evento se define con Dst, **sólo capturamos el canal G**. Es
una limitación que hay que declarar en el reporte.

### 6.1 El AE como variable complementaria

El AE ya está en nuestros datos (OMNI horario, sin valores faltantes en 1998–2026). El
Dst mide la intensidad **global** de la tormenta, cerca del ecuador. El AE mide la
actividad en la **zona de auroras**, que es donde ocurren las variaciones rápidas del
campo que inducen corrientes en redes eléctricas y por donde pasan las rutas polares
(Davis y Sugiura, 1966). Por eso el AE está más cerca de una posible afectación en latitudes
altas.

En nuestros 21 eventos, los dos índices no ordenan igual las tormentas. Con el AE máximo
entre dos días antes y un día después de cada evento:

- mayo de 2024: Dst mínimo −406 nT, AE máximo 1966 nT;
- enero de 2026: Dst mínimo −236 nT, AE máximo 2597 nT, el más alto de los 21.

**Uso propuesto.** El Dst sigue definiendo los eventos. El AE se usa como medida
complementaria de intensidad (por ejemplo, el AE máximo del evento o las horas con
AE ≥ 1000 nT) para estudiar heterogeneidad, sobre todo en empresas con activos en
latitudes altas. El umbral se fija **antes** de ver los rendimientos.

**Limitaciones del AE:**

1. Es un índice que resume varias estaciones del hemisferio norte; no mide la perturbación
   en un sitio concreto.
2. El promedio horario de OMNI suaviza picos que duran minutos.
3. En nuestro periodo no tiene versión definitiva: según la documentación de OMNI es
   provisional de 1990 a 2020 y *quick look* desde 2021.
4. No mide radiación (escala S) ni apagones de radio (escala R).

## 7. Variables del proyecto

Todas vienen de NASA OMNIWeb (OMNI 2, promedios horarios; King y Papitashvili, 2005).
Detalle, unidades y valores faltantes en
[`datos/omni_tormentas/README.md`](../datos/omni_tormentas/README.md).

| Variable | Unidad | Qué representa | Papel en el proyecto |
|---|---|---|---|
| **Dst** | nT | Intensidad global de la tormenta | **Define el evento** (Dst ≤ −200 nT) |
| **AE** | nT | Actividad en la zona de auroras | Describe el efecto en latitudes altas (rutas polares) |
| **B** | nT | Magnitud del campo magnético del viento solar | Describe la nube que llega |
| **BX, BY, BZ** | nT (GSE) | Componentes de ese campo; **BZ < 0 = sur** | Muestra la causa: Bz sur abre la "puerta" |
| **V** | km/s | Velocidad del viento solar | Firma de la llegada de la CME |
| **N** | protones/cm³ | Densidad del viento solar | Firma de la llegada de la CME |
| **T** | K | Temperatura de los protones | Ayuda a reconocer la nube magnética |

## 8. Glosario

| Término | Definición breve |
|---|---|
| **AE (índice)** | Mide qué tan intensas son las corrientes eléctricas de la zona de auroras. Se construye con observatorios de latitud alta del hemisferio norte; AE = AU − AL (Davis y Sugiura, 1966). |
| **Aurora** | Luz en la alta atmósfera producida por partículas que entran por las zonas polares. En tormentas fuertes se ve mucho más cerca del ecuador de lo normal (NOAA SWPC, s. f.-a). |
| **Bz** | Componente norte-sur del campo magnético interplanetario. Negativa = apunta al sur, que es la orientación que deja entrar energía a la magnetosfera (Dungey, 1961). |
| **Ciclo solar** | Variación de la actividad del Sol (manchas, fulguraciones, CME) con un periodo de unos 11 años (NOAA SWPC, s. f.-a). |
| **CIR** | Región de interacción corrotante: zona donde el viento solar rápido alcanza al lento y lo comprime. |
| **CME / EMC** | Eyección de masa coronal: nube de plasma y campo magnético expulsada por el Sol; causa principal de las tormentas fuertes (NOAA SWPC, s. f.-c). |
| **Choque interplanetario / SSC** | Onda de choque delante de una CME rápida. Su llegada comprime la magnetosfera y produce un salto repentino del campo en el suelo, el comienzo súbito o SSC (WDC de Kioto, s. f.). |
| **Corriente de anillo** | Corriente de partículas cargadas alrededor de la Tierra. Al intensificarse en una tormenta debilita el campo en el suelo y vuelve negativo el Dst (WDC de Kioto, s. f.). |
| **Dst** | Índice horario de la intensidad de una tormenta geomagnética, en nT; más negativo = más fuerte (§5). |
| **Fulguración** | Destello de radiación en el Sol. Se clasifica A, B, C, M o X según su brillo en rayos X (NOAA SWPC, s. f.-b). |
| **GIC** | Corrientes geomagnéticamente inducidas: corrientes que las variaciones rápidas del campo inducen en líneas eléctricas y ductos; pueden dañar transformadores (NOAA SWPC, s. f.-a). |
| **GSE / GSM** | Sistemas de coordenadas centrados en la Tierra con el eje X hacia el Sol. En GSE, Z apunta al polo norte de la eclíptica; en GSM, el plano X-Z contiene el eje magnético de la Tierra. Pasar de uno a otro es una rotación alrededor de X (NASA SSCWeb, s. f.). |
| **Hoyo coronal** | Región del Sol de donde sale el viento solar rápido (NOAA SWPC, s. f.-d). |
| **IMF** | Campo magnético interplanetario: el campo magnético del Sol que el viento solar arrastra hasta la Tierra. |
| **Kp (índice)** | Índice planetario de actividad geomagnética cada 3 horas, de 0 a 9 (Matzka et al., 2021). Es la base de la escala G de NOAA. |
| **L1 (punto de Lagrange 1)** | Punto entre el Sol y la Tierra, a unos 1.5 millones de km de la Tierra, donde naves como ACE y Wind miden el viento solar antes de que llegue. |
| **Magnetosfera** | Región dominada por el campo magnético de la Tierra; su frontera con el viento solar es la **magnetopausa**. |
| **nT (nanotesla)** | Unidad de campo magnético: 10⁻⁹ tesla. |
| **OMNI** | Base de datos de NASA que junta las mediciones de varias naves en una sola serie del viento solar cerca de la Tierra (King y Papitashvili, 2005). |
| **pfu** | Unidad de flujo de partículas (protones) usada en la escala S de NOAA. |
| **Reconexión magnética** | Proceso en el que líneas de campo de sentidos opuestos se rompen y se vuelven a unir liberando energía; ocurre en el Sol y en la magnetopausa (Dungey, 1961; Zhuang et al., 2022). |
| **Tormenta de radiación solar (SEP)** | Aumento de protones energéticos (≥ 10 MeV) cerca de la Tierra. Es otro fenómeno, medido con la escala S (NOAA SWPC, s. f.-a). |
| **Tormenta geomagnética** | Perturbación del campo magnético de la Tierra causada por energía del viento solar; se mide con Dst o Kp (§4). |
| **UT** | Tiempo universal (hora de Greenwich). Todos los datos del proyecto están en UT. |
| **Viento solar** | Flujo continuo de plasma que sale del Sol: ~400 km/s el lento y 500–800 km/s el rápido (NOAA SWPC, s. f.-d). |

## 9. Créditos de figuras y nota sobre derechos de autor

| Figura | Origen | Licencia |
|---|---|---|
| Diagrama de §2 | Elaboración propia (Mermaid) | Del proyecto |
| Figura 1 | Pennati et al. (2026), Fig. 1, sin cambios; los autores la adaptaron de Echer et al. (2011) | CC BY 4.0 |
| Figura 2 | Elaboración propia con datos OMNI; código en `codigo/figuras_marco_conceptual.py` | Del proyecto. Datos: NASA OMNIWeb; Dst del WDC de Kioto, que pide uso no comercial |
| Figura 3 | Elaboración propia con base en Campbell (2003); mismo código | Del proyecto |

**Por qué no usamos figuras de tesis.** Las tesis de la UNAM llevan el aviso de la
Dirección General de Bibliotecas: derechos reservados y reproducción total o parcial
prohibida, salvo uso educativo con cita. Un repositorio público en GitHub redistribuye
los archivos a cualquiera, así que preferimos no copiar esas figuras. Muchas, además, son
de terceros (por ejemplo, de Campbell, 2003). Las tesis siguen siendo buenas lecturas y
se pueden citar en el texto.

## 10. Referencias

Campbell, W. H. (2003). *Introduction to geomagnetic fields* (2.ª ed.). Cambridge
University Press. ISBN 978-0-521-82206-0.

Davis, T. N., & Sugiura, M. (1966). Auroral electrojet activity index AE and its
universal time variations. *Journal of Geophysical Research, 71*(3), 785–801.
https://doi.org/10.1029/JZ071i003p00785

Dungey, J. W. (1961). Interplanetary magnetic field and the auroral zones. *Physical
Review Letters, 6*(2), 47–48. https://doi.org/10.1103/PhysRevLett.6.47

Echer, E., Gonzalez, W. D., & Tsurutani, B. T. (2008). Interplanetary conditions leading
to superintense geomagnetic storms (Dst ≤ −250 nT) during solar cycle 23. *Geophysical
Research Letters, 35*, L06S03. https://doi.org/10.1029/2007GL031755

Echer, E., Gonzalez, W. D., & Tsurutani, B. T. (2011). Statistical studies of
geomagnetic storms with peak Dst ≤ −50 nT from 1957 to 2008. *Journal of Atmospheric and
Solar-Terrestrial Physics, 73*(11), 1454–1459. https://doi.org/10.1016/j.jastp.2011.04.021

Gonzalez, W. D., Joselyn, J. A., Kamide, Y., Kroehl, H. W., Rostoker, G., Tsurutani,
B. T., & Vasyliunas, V. M. (1994). What is a geomagnetic storm? *Journal of Geophysical
Research, 99*(A4), 5771–5792. https://doi.org/10.1029/93JA02867

International Astronomical Union. (2012). *Resolution B2 on the re-definition of the
astronomical unit of length*. XXVIII General Assembly, Beijing.

King, J. H., & Papitashvili, N. E. (2005). Solar wind spatial scales in and comparisons
of hourly Wind and ACE plasma and magnetic field data. *Journal of Geophysical Research,
110*, A02104. https://doi.org/10.1029/2004JA010649

Loewe, C. A., & Prölss, G. W. (1997). Classification and mean behavior of magnetic
storms. *Journal of Geophysical Research, 102*(A7), 14209–14213.
https://doi.org/10.1029/96JA04020

Matzka, J., Stolle, C., Yamazaki, Y., Bronkalla, O., & Morschhauser, A. (2021). The
geomagnetic Kp index and derived indices of geomagnetic activity. *Space Weather, 19*(5),
e2020SW002641. https://doi.org/10.1029/2020SW002641

NASA Space Physics Data Facility. (s. f.). *Appendix C: Description of selected
coordinate systems used in SSC programs*. SSCWeb.
https://sscweb.gsfc.nasa.gov/users_guide/Appendix_C.shtml

NOAA Space Weather Prediction Center. (s. f.-a). *NOAA space weather scales*.
https://www.swpc.noaa.gov/noaa-scales-explanation

NOAA Space Weather Prediction Center. (s. f.-b). *Solar flares (radio blackouts)*.
https://www.swpc.noaa.gov/phenomena/solar-flares-radio-blackouts

NOAA Space Weather Prediction Center. (s. f.-c). *Coronal mass ejections*.
https://www.swpc.noaa.gov/phenomena/coronal-mass-ejections

NOAA Space Weather Prediction Center. (s. f.-d). *Solar wind*.
https://www.swpc.noaa.gov/phenomena/solar-wind

Pennati, L., Ekelund, J., Hu, A., Peng, I., & Markidis, S. (2026). Disturbance storm time
index prediction with interpretable machine learning. *Journal of Computational Science,
95*, Artículo 102821. https://doi.org/10.1016/j.jocs.2026.102821

World Data Center for Geomagnetism, Kyoto. (s. f.). *Dst index: Description*. Kyoto
University. https://wdc.kugi.kyoto-u.ac.jp/dstdir/dst2/onDstindex.html

Zhuang, B., Lugaz, N., Temmer, M., Gou, T., & Al-Haddad, N. (2022). Acceleration and
expansion of a coronal mass ejection in the high corona: Role of magnetic reconnection.
*The Astrophysical Journal, 933*(2), 169. https://doi.org/10.3847/1538-4357/ac75d4

**Lecturas de apoyo en español (tesis UNAM, para consulta; no se copian figuras):**

- Martínez Montiel, D. (2026). *Modulación solar de rayos cósmicos observada con un
  detector de muones en la Ciudad de México* [Tesis de maestría]. Universidad Nacional
  Autónoma de México.
- Morales Melquiades, A. (2026). *Monitoreo de las resonancias ionosféricas de Alfvén y
  su relación con eventos de clima espacial* [Tesis de maestría]. Universidad Nacional
  Autónoma de México.
- Ramos Corona, M. G. (2026). *Análisis de índices de actividad geomagnética registrados
  para el Observatorio geomagnético de Teoloyucan en junio de 2015* [Tesis de
  licenciatura]. Universidad Nacional Autónoma de México.

---

*Uso de IA: este documento se redactó con ayuda de Claude (Anthropic). Las referencias se
verificaron contra las páginas de los editores o de las instituciones, y las cifras sobre
los datos del proyecto salen de código del repositorio. El equipo revisó el texto.*
