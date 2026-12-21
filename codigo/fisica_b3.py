"""Agregación física B3: Dst y AE horarios de OMNI sobre intervalos financieros.

Etapa: física B3 (diagnóstico de umbrales). Este módulo no usa precios ni
rendimientos. Recibe una tabla de intervalos «cierre a cierre» en UTC y devuelve,
para cada intervalo, el mínimo de Dst, el máximo de AE y su cobertura horaria.

Convención temporal (comprobada en la documentación de OMNI 2, ow_data.html,
https://omniweb.gsfc.nasa.gov/html/ow_data.html, consultada el 20 dic 2026):
el registro horario con hora HR es el promedio de HR:00 a HR+1:00 («average for
"1" is from 01:00 to 02:00»). Por eso aquí cada hora se identifica por su
INICIO y ocupa el intervalo semiabierto [HR, HR+1h).

Regla de inclusión (docs/especificacion_metodologica_final.html): una hora
entra en el intervalo (cierre_anterior, cierre] sólo si TODO su intervalo
horario está contenido entre los dos cierres:

    inicio_hora >= cierre_anterior_utc   y   inicio_hora + 1 h <= cierre_utc

Así ninguna hora que termine después del cierre actual se usa (no hay
información posterior al cierre). Las horas que cruzan un borde son «horas
parciales»: no se usan y se registran.

Contrato de entrada (columnas obligatorias; se conservan todas las columnas):
    id_candidato         identificador empresarial del inventario
    fecha_sesion         fecha local de la sesión que termina el intervalo (AAAA-MM-DD)
    cierre_anterior_utc  marca ISO 8601 con zona UTC (p. ej. 1998-01-02T21:00:00Z)
    cierre_utc           marca ISO 8601 con zona UTC

Reglas de calidad:
- No se imputa nada. Si a un intervalo le falta alguna hora completa esperada
  de un índice, el extremo de ese índice queda NaN (no «inactivo») y la causa
  queda en ``problema_cobertura``. El extremo sobre las horas disponibles se
  conserva aparte, sólo para diagnóstico.
- Empates: el extremo se fecha en la PRIMERA hora (la más temprana) que lo alcanza.
- Las versiones de calidad (final / provisional / quick look) se toman de
  ``omni.version_dst`` y ``omni.version_ae``.

Uso de IA: código escrito con asistencia de Claude (Anthropic), revisado por el equipo.
"""

from pathlib import Path

import numpy as np
import pandas as pd

from omni import RELLENOS, leer_omni, marcar_rellenos, version_ae, version_dst

COLUMNAS_ENTRADA = ["id_candidato", "fecha_sesion", "cierre_anterior_utc", "cierre_utc"]
NS_POR_HORA = 3_600 * 10**9
UNA_HORA = pd.Timedelta(hours=1)
SIN_PROBLEMA = "ninguno"
REGIMENES = ["ninguno", "solo_dst", "solo_ae", "ambos"]


# ---------------------------------------------------------------------------
# 1. Serie horaria
# ---------------------------------------------------------------------------
def cargar_serie_horaria(carpeta: Path) -> pd.DataFrame:
    """Serie continua OMNI con Dst y AE en nT, faltantes como NaN y versiones.

    El índice ``inicio_hora_utc`` es el inicio de cada hora, con zona UTC.
    """
    crudo = leer_omni(carpeta)
    limpio = marcar_rellenos(crudo, RELLENOS)
    tiempo_ut = limpio.index
    serie = pd.DataFrame(
        {
            "dst_nt": limpio["Dst"].astype(float).to_numpy(),
            "ae_nt": limpio["AE"].astype(float).to_numpy(),
            "version_dst": version_dst(tiempo_ut).to_numpy(),
            "version_ae": version_ae(tiempo_ut).to_numpy(),
        },
        index=pd.DatetimeIndex(tiempo_ut).tz_localize("UTC"),
    )
    serie.index.name = "inicio_hora_utc"
    validar_serie_horaria(serie)
    return serie


def validar_serie_horaria(serie: pd.DataFrame) -> None:
    """Exige índice UTC, ordenado, sin duplicados y con paso exacto de 1 h."""
    for columna in ["dst_nt", "ae_nt", "version_dst", "version_ae"]:
        if columna not in serie.columns:
            raise ValueError(f"La serie horaria no tiene la columna {columna!r}.")
    indice = serie.index
    if not isinstance(indice, pd.DatetimeIndex) or str(indice.tz) != "UTC":
        raise ValueError("El índice de la serie horaria debe ser DatetimeIndex con zona UTC.")
    if indice.has_duplicates:
        raise ValueError("La serie horaria tiene horas duplicadas.")
    if not indice.is_monotonic_increasing:
        raise ValueError("La serie horaria no está ordenada en el tiempo.")
    if (indice.asi8 % NS_POR_HORA != 0).any():
        raise ValueError("Hay horas de la serie que no empiezan en minuto 0.")
    pasos = np.diff(indice.asi8)
    if len(pasos) and not (pasos == NS_POR_HORA).all():
        raise ValueError("La serie horaria tiene huecos: el paso no es siempre 1 h.")


# ---------------------------------------------------------------------------
# 2. Contrato de entrada
# ---------------------------------------------------------------------------
def _a_utc(valores: pd.Series, columna: str) -> pd.DatetimeIndex:
    """Convierte marcas ISO 8601 a UTC; rechaza marcas sin zona o con zona distinta de UTC."""
    if isinstance(valores.dtype, pd.DatetimeTZDtype):
        if str(valores.dt.tz) != "UTC":
            raise ValueError(f"{columna}: la zona debe ser UTC, no {valores.dt.tz}.")
        return pd.DatetimeIndex(valores)
    marcas = []
    for posicion, valor in enumerate(valores):
        if not isinstance(valor, str):
            raise ValueError(f"{columna}, fila {posicion}: se esperaba texto ISO 8601, llegó {valor!r}.")
        marca = pd.Timestamp(valor)
        if marca.tzinfo is None:
            raise ValueError(f"{columna}, fila {posicion}: {valor!r} no declara zona (se exige UTC).")
        if marca.utcoffset() != pd.Timedelta(0):
            raise ValueError(f"{columna}, fila {posicion}: {valor!r} no está en UTC.")
        marcas.append(marca.tz_convert("UTC"))
    return pd.DatetimeIndex(marcas)


def validar_intervalos(intervalos: pd.DataFrame) -> pd.DataFrame:
    """Copia de la entrada con los cierres como marcas UTC; falla ante cualquier violación."""
    faltan = [c for c in COLUMNAS_ENTRADA if c not in intervalos.columns]
    if faltan:
        raise ValueError(f"Faltan columnas del contrato de entrada: {faltan}.")
    if intervalos.empty:
        raise ValueError("La tabla de intervalos está vacía.")
    salida = intervalos.copy()
    salida["cierre_anterior_utc"] = _a_utc(intervalos["cierre_anterior_utc"], "cierre_anterior_utc")
    salida["cierre_utc"] = _a_utc(intervalos["cierre_utc"], "cierre_utc")
    fechas = pd.to_datetime(intervalos["fecha_sesion"], format="%Y-%m-%d")
    if fechas.isna().any():
        raise ValueError("fecha_sesion tiene valores vacíos.")
    if intervalos["id_candidato"].isna().any():
        raise ValueError("id_candidato tiene valores vacíos.")
    mal_orden = salida["cierre_anterior_utc"] >= salida["cierre_utc"]
    if mal_orden.any():
        raise ValueError(f"{int(mal_orden.sum())} intervalos con cierre_anterior_utc >= cierre_utc.")
    duplicados = salida.duplicated(["id_candidato", "cierre_utc"])
    if duplicados.any():
        raise ValueError(f"{int(duplicados.sum())} intervalos repetidos (id_candidato, cierre_utc).")
    return salida


def diagnosticar_secuencia(intervalos: pd.DataFrame) -> pd.DataFrame:
    """Sincronización: cada intervalo frente al anterior de la misma empresa.

    Agrega a una copia validada:
    - ``relacion_con_anterior``: primero / contiguo / hueco / solapamiento.
    - ``dias_cierre_utc_menos_fecha_sesion``: fecha UTC del cierre menos la fecha
      local de la sesión. No se fija qué valor es correcto (depende del mercado);
      se reporta para detectar desalineaciones.
    """
    salida = validar_intervalos(intervalos)
    orden = salida.sort_values(["id_candidato", "cierre_utc"]).index
    ordenada = salida.loc[orden]
    cierre_previo = ordenada.groupby("id_candidato")["cierre_utc"].shift(1)
    relacion = np.select(
        [
            cierre_previo.isna(),
            ordenada["cierre_anterior_utc"] == cierre_previo,
            ordenada["cierre_anterior_utc"] > cierre_previo,
        ],
        ["primero", "contiguo", "hueco"],
        default="solapamiento",
    )
    salida.loc[orden, "relacion_con_anterior"] = relacion
    fecha_cierre_utc = salida["cierre_utc"].dt.tz_localize(None).dt.normalize()
    salida["dias_cierre_utc_menos_fecha_sesion"] = (
        fecha_cierre_utc - pd.to_datetime(salida["fecha_sesion"], format="%Y-%m-%d")
    ).dt.days
    return salida


# ---------------------------------------------------------------------------
# 3. Agregación (implementación principal: búsqueda binaria sobre el índice)
# ---------------------------------------------------------------------------
def _cobertura_teorica(anterior_ns: np.ndarray, cierre_ns: np.ndarray):
    """Horas completas esperadas y horas parciales en los bordes (aritmética entera)."""
    primera_hora_completa = -(-anterior_ns // NS_POR_HORA)  # techo
    ultima_frontera = cierre_ns // NS_POR_HORA               # piso
    esperadas = np.maximum(ultima_frontera - primera_hora_completa, 0)
    parcial_inicio = anterior_ns % NS_POR_HORA != 0
    parcial_fin = cierre_ns % NS_POR_HORA != 0
    misma_hora = (anterior_ns // NS_POR_HORA) == (cierre_ns // NS_POR_HORA)
    parciales = parcial_inicio.astype(int) + parcial_fin.astype(int)
    parciales = np.where(misma_hora & parcial_inicio & parcial_fin, 1, parciales)
    return esperadas, parciales


def _extremo(valores: np.ndarray, horas: np.ndarray, buscar_minimo: bool):
    """Extremo ignorando NaN; empate -> primera hora. Devuelve (valor, hora, posición)."""
    validos = ~np.isnan(valores)
    if not validos.any():
        return np.nan, pd.NaT, -1
    candidatos = np.where(validos, valores, np.inf if buscar_minimo else -np.inf)
    posicion = int(np.argmin(candidatos) if buscar_minimo else np.argmax(candidatos))
    return float(valores[posicion]), horas[posicion], posicion


def agregar_dst_ae(intervalos: pd.DataFrame, serie: pd.DataFrame) -> pd.DataFrame:
    """Mínimo de Dst y máximo de AE por intervalo, con cobertura y calidad.

    Conserva las columnas de entrada y agrega columnas con nombres explícitos
    (ver docs/fisica_b3_agregacion.md).
    """
    validar_serie_horaria(serie)
    entrada = validar_intervalos(intervalos)
    inicio_ns = serie.index.asi8
    horas = serie.index
    dst = serie["dst_nt"].to_numpy(dtype=float)
    ae = serie["ae_nt"].to_numpy(dtype=float)
    ver_dst = serie["version_dst"].to_numpy()
    ver_ae = serie["version_ae"].to_numpy()

    unicos = entrada[["cierre_anterior_utc", "cierre_utc"]].drop_duplicates()
    anterior_ns = pd.DatetimeIndex(unicos["cierre_anterior_utc"]).asi8
    cierre_ns = pd.DatetimeIndex(unicos["cierre_utc"]).asi8
    esperadas, parciales = _cobertura_teorica(anterior_ns, cierre_ns)
    i0 = np.searchsorted(inicio_ns, anterior_ns, side="left")
    i1 = np.maximum(np.searchsorted(inicio_ns + NS_POR_HORA, cierre_ns, side="right"), i0)

    filas = []
    for k in range(len(unicos)):
        tramo = slice(i0[k], i1[k])
        d, a, h = dst[tramo], ae[tramo], horas[tramo]
        dst_min, dst_hora, dst_pos = _extremo(d, h, buscar_minimo=True)
        ae_max, ae_hora, ae_pos = _extremo(a, h, buscar_minimo=False)
        en_serie = int(i1[k] - i0[k])
        validas_dst = int((~np.isnan(d)).sum())
        validas_ae = int((~np.isnan(a)).sum())
        completo_dst = esperadas[k] > 0 and validas_dst == esperadas[k]
        completo_ae = esperadas[k] > 0 and validas_ae == esperadas[k]

        problemas = []
        if esperadas[k] == 0:
            problemas.append("sin_horas_completas")
        if parciales[k] > 0:
            problemas.append("horas_parciales_en_borde")
        if en_serie < esperadas[k]:
            problemas.append("horas_fuera_de_serie_omni")
        if validas_dst < en_serie:
            problemas.append("dst_faltante")
        if validas_ae < en_serie:
            problemas.append("ae_faltante")

        versiones_dst = sorted(set(ver_dst[tramo]))
        versiones_ae = sorted(set(ver_ae[tramo]))
        filas.append(
            {
                "duracion_h": (cierre_ns[k] - anterior_ns[k]) / NS_POR_HORA,
                "horas_completas_esperadas": int(esperadas[k]),
                "horas_parciales_borde": int(parciales[k]),
                "horas_en_serie": en_serie,
                "horas_validas_dst": validas_dst,
                "horas_validas_ae": validas_ae,
                "cobertura_completa_dst": bool(completo_dst),
                "cobertura_completa_ae": bool(completo_ae),
                "dst_min_disponible_nt": dst_min,
                "ae_max_disponible_nt": ae_max,
                "dst_min_nt": dst_min if completo_dst else np.nan,
                "ae_max_nt": ae_max if completo_ae else np.nan,
                "dst_min_inicio_hora_utc": dst_hora if completo_dst else pd.NaT,
                "ae_max_inicio_hora_utc": ae_hora if completo_ae else pd.NaT,
                "version_dst_en_extremo": ver_dst[i0[k] + dst_pos] if completo_dst else None,
                "version_ae_en_extremo": ver_ae[i0[k] + ae_pos] if completo_ae else None,
                "versiones_dst_en_intervalo": "|".join(versiones_dst),
                "versiones_ae_en_intervalo": "|".join(versiones_ae),
                "mezcla_versiones": len(versiones_dst) > 1 or len(versiones_ae) > 1,
                "problema_cobertura": ";".join(problemas) if problemas else SIN_PROBLEMA,
            }
        )
    calculado = pd.concat([unicos.reset_index(drop=True), pd.DataFrame(filas)], axis=1)
    salida = entrada.merge(calculado, on=["cierre_anterior_utc", "cierre_utc"], how="left",
                           validate="many_to_one")
    assert len(salida) == len(entrada)
    salida["x_dst_nt"] = -salida["dst_min_nt"]
    salida["x_ae_nt"] = salida["ae_max_nt"]
    return salida


# ---------------------------------------------------------------------------
# 3b. Implementación de referencia (verificación independiente)
# ---------------------------------------------------------------------------
def agregar_dst_ae_referencia(intervalos: pd.DataFrame, serie: pd.DataFrame) -> pd.DataFrame:
    """Segunda implementación, a propósito ingenua: recorre hora por hora.

    Usa comparaciones de marcas de tiempo (no búsqueda binaria ni aritmética
    entera) y bucles de Python. Sólo calcula lo necesario para contrastar:
    horas esperadas, válidas, extremos y la hora de cada extremo.
    """
    entrada = validar_intervalos(intervalos)
    # Diccionario hora -> (Dst, AE): se consulta por marca de tiempo, sin posiciones.
    registros = dict(zip(serie.index, zip(serie["dst_nt"], serie["ae_nt"])))
    resultado = []
    for anterior, cierre in zip(entrada["cierre_anterior_utc"], entrada["cierre_utc"]):
        # Candidatas: todas las horas en punto desde la anterior al cierre previo.
        candidatas = []
        hora = anterior.floor("h")
        while hora < cierre:
            candidatas.append(hora)
            hora += UNA_HORA
        completas = [h for h in candidatas if h >= anterior and h + UNA_HORA <= cierre]
        esperadas = len(completas)
        dst_min = np.nan
        dst_hora = pd.NaT
        ae_max = np.nan
        ae_hora = pd.NaT
        validas_dst = 0
        validas_ae = 0
        for inicio in completas:
            if inicio not in registros:
                continue
            valor_dst, valor_ae = registros[inicio]
            if not np.isnan(valor_dst):
                validas_dst += 1
                if np.isnan(dst_min) or valor_dst < dst_min:
                    dst_min, dst_hora = valor_dst, inicio
            if not np.isnan(valor_ae):
                validas_ae += 1
                if np.isnan(ae_max) or valor_ae > ae_max:
                    ae_max, ae_hora = valor_ae, inicio
        completo_dst = esperadas > 0 and validas_dst == esperadas
        completo_ae = esperadas > 0 and validas_ae == esperadas
        resultado.append(
            {
                "horas_completas_esperadas": esperadas,
                "horas_validas_dst": validas_dst,
                "horas_validas_ae": validas_ae,
                "dst_min_nt": dst_min if completo_dst else np.nan,
                "ae_max_nt": ae_max if completo_ae else np.nan,
                "dst_min_inicio_hora_utc": dst_hora if completo_dst else pd.NaT,
                "ae_max_inicio_hora_utc": ae_hora if completo_ae else pd.NaT,
            }
        )
    return pd.DataFrame(resultado, index=entrada.index)


# ---------------------------------------------------------------------------
# 4. Regresores, regímenes y bloques
# ---------------------------------------------------------------------------
def bisagra(x_nt: pd.Series, umbral_nt: float) -> pd.Series:
    """Z = max(0, X − c) / 100, en unidades de 100 nT de exceso. NaN se conserva.

    En igualdad exacta X = c la bisagra vale 0 (inactiva), como fija la ficha.
    """
    if not np.isfinite(umbral_nt) or umbral_nt <= 0:
        raise ValueError(f"El umbral debe ser positivo en escala de intensidad; llegó {umbral_nt}.")
    exceso = x_nt - umbral_nt
    return exceso.clip(lower=0) / 100.0


def regimen(z_dst: pd.Series, z_ae: pd.Series) -> pd.Series:
    """ninguno / solo_dst / solo_ae / ambos; NaN si falta cualquiera de los dos."""
    activo_d = z_dst > 0
    activo_a = z_ae > 0
    etiqueta = np.select(
        [~activo_d & ~activo_a, activo_d & ~activo_a, ~activo_d & activo_a],
        ["ninguno", "solo_dst", "solo_ae"],
        default="ambos",
    )
    salida = pd.Series(etiqueta, index=z_dst.index, dtype=object)
    salida[z_dst.isna() | z_ae.isna()] = np.nan
    return salida


def identificar_bloques(activo: np.ndarray, contiguo: np.ndarray, tolerancia_inactivos: int) -> np.ndarray:
    """Etiqueta bloques de activación en una secuencia ordenada de intervalos.

    Regla: un bloque es una sucesión de intervalos activos en la que, entre dos
    activos, hay a lo sumo ``tolerancia_inactivos`` intervalos inactivos y
    ningún hueco de secuencia (``contiguo`` falso corta el bloque).
    Devuelve el número de bloque (0, 1, ...) para cada intervalo activo y −1
    para los inactivos (aunque queden dentro de un bloque unido).
    """
    activo = np.asarray(activo)
    contiguo = np.asarray(contiguo)
    if activo.dtype != bool or contiguo.dtype != bool:
        raise TypeError("activo y contiguo deben ser arreglos booleanos (sin NaN).")
    if activo.shape != contiguo.shape:
        raise ValueError("activo y contiguo deben tener la misma longitud.")
    if tolerancia_inactivos < 0:
        raise ValueError("tolerancia_inactivos debe ser >= 0.")
    bloques = np.full(len(activo), -1, dtype=int)
    bloque_actual = -1
    inactivos_seguidos = 0
    hubo_hueco = True
    for i in range(len(activo)):
        if i > 0 and not contiguo[i]:
            hubo_hueco = True
        if activo[i]:
            if hubo_hueco or inactivos_seguidos > tolerancia_inactivos:
                bloque_actual += 1  # el primero pasa de −1 a 0
            bloques[i] = bloque_actual
            inactivos_seguidos = 0
            hubo_hueco = False
        else:
            inactivos_seguidos += 1
    return bloques


def resumir_bloques(tabla: pd.DataFrame, columna_bloque: str, columna_z: str) -> pd.DataFrame:
    """Un renglón por bloque: inicio, fin, tamaño, duración, intensidad y separación.

    ``tabla`` debe estar ordenada y contener cierre_anterior_utc y cierre_utc de
    una sola secuencia (una empresa o el calendario común).
    """
    activos = tabla[tabla[columna_bloque] >= 0]
    if activos.empty:
        return pd.DataFrame(columns=["bloque", "inicio_utc", "fin_utc", "intervalos_activos",
                                     "duracion_h", "suma_z", "z_max", "separacion_previa_h"])
    resumen = activos.groupby(columna_bloque).agg(
        inicio_utc=("cierre_anterior_utc", "min"),
        fin_utc=("cierre_utc", "max"),
        intervalos_activos=(columna_z, "size"),
        suma_z=(columna_z, "sum"),
        z_max=(columna_z, "max"),
    ).reset_index().rename(columns={columna_bloque: "bloque"})
    resumen["duracion_h"] = (resumen["fin_utc"] - resumen["inicio_utc"]) / UNA_HORA
    resumen["separacion_previa_h"] = (resumen["inicio_utc"] - resumen["fin_utc"].shift(1)) / UNA_HORA
    return resumen
