"""Base sincronizada y geometría de X para B3, sin estimar rendimientos.

Los diagnósticos sólo reciben SPY e intensidades, nunca r_empresa_pct.
Todos sus productos numéricos se escriben en almacenamiento local ignorado.
"""
import hashlib
import json
import platform
import re
import subprocess
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.linalg import qr

import fisica_b3 as fb

RAIZ = Path(__file__).resolve().parents[1]
FIN = RAIZ / "datos/bursatiles/procesados_locales"
LOCAL = FIN / "conjunta_b3"
FIS = RAIZ / "resultados/fisica_b3/definitivo"
CONTRATO = RAIZ / "resultados/financiero/intervalos_elegibles_b3.csv"
CLAVES = fb.COLUMNAS_ENTRADA
TIEMPOS = CLAVES[2:]
PRINCIPAL_PROPUESTA = (100, 1000)
CONFIGURACIONES = [(d, a) for d in (50, 100, 200) for a in (500, 1000, 1500)]
REGRESORES = ["r_spy_pct", "z_dst", "z_ae"]
# Procedencia histórica, no una restricción sobre HEAD en reproducciones futuras.
COMMIT_BASE_INTERVENCION = "55bd84be89adad7ef83e120bd134fbdbf2a4802a"


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def canonizar(tabla):
    # Rechazar también fracciones textuales menores que un nanosegundo ANTES
    # del parser, cuya precisión finita podría convertirlas en segundos enteros.
    for col in TIEMPOS:
        if col in tabla:
            exigir(not any(isinstance(v, str) and
                    re.search(r"[T ]\d{2}:\d{2}:\d{2}[.,]\d*[1-9]", v)
                    for v in tabla[col]), f"{col}: precisión subsegundo no admitida; se exigen segundos enteros")
    salida = fb.validar_intervalos(tabla)
    for col in TIEMPOS:
        exigir(salida[col].eq(salida[col].dt.floor("s")).all(),
                f"{col}: precisión subsegundo no admitida; se exigen segundos enteros")
        salida[col] = salida[col].dt.strftime("%Y-%m-%dT%H:%M:%SZ")
    exigir(not salida[CLAVES].isna().any().any(), "Clave vacía")
    exigir(not salida.duplicated(CLAVES[:2]).any(), "Empresa–sesión duplicada")
    return salida


def unir_exacto(izquierda, derecha, claves):
    """La unión exterior detecta pérdidas en ambas direcciones; no oculta filas."""
    exigir(not izquierda.duplicated(claves).any(), "Duplicados a la izquierda")
    exigir(not derecha.duplicated(claves).any(), "Duplicados a la derecha")
    salida = izquierda.merge(derecha, on=claves, how="outer", validate="one_to_one",
                             indicator=True, sort=False)
    exigir(salida._merge.eq("both").all(),
            f"Claves sin correspondencia: {salida._merge.value_counts().to_dict()}")
    return salida.drop(columns="_merge")


def integrar(contrato, finanzas, fisica):
    exigir(list(contrato.columns) == CLAVES, "Contrato debe tener sólo cuatro columnas en orden")
    contrato, finanzas, fisica = map(canonizar, (contrato, finanzas, fisica))
    for tabla in (finanzas, fisica):
        unir_exacto(contrato, tabla[CLAVES], CLAVES)
    exigir(not (set(finanzas) & set(fisica) - set(CLAVES)), "Columnas no clave ambiguas")
    salida = unir_exacto(finanzas, fisica, CLAVES)
    return salida.sort_values(["id_candidato", "cierre_utc"]).reset_index(drop=True)


def validar_base(base, inventario):
    """Revalida unidades, ambos extremos, tramos, secuencia y consistencia común."""
    seleccion = inventario[inventario.decision_b3.str.startswith("Seleccionado", na=False)].set_index("id_candidato")
    exigir(set(base.id_candidato) == set(seleccion.index), "Universo empresarial discrepante")
    for instrumento in ("empresa", "spy"):
        previo, actual = (base[f"precio_adj_{s}{instrumento}"].to_numpy()
                          for s in ("anterior_", ""))
        exigir(np.isfinite(previo).all() and np.isfinite(actual).all()
                and (previo > 0).all() and (actual > 0).all(), "Precio inválido")
        esperado = 100 * (np.log(actual) - np.log(previo))
        exigir(np.allclose(esperado, base[f"r_{instrumento}_pct"], rtol=0, atol=1e-12),
                "Rendimiento no reproduce sus precios")
    duracion = (pd.to_datetime(base.cierre_utc, utc=True)
                - pd.to_datetime(base.cierre_anterior_utc, utc=True)).dt.total_seconds()/3600
    exigir(np.array_equal(duracion, base.duracion_horas), "Duración financiera discrepante")
    exigir(np.array_equal(duracion, base.duracion_h), "Duración física discrepante")
    for cid, grupo in base.groupby("id_candidato", sort=False):
        inicio, fin = seleccion.loc[cid, ["inicio_tramo_utilizable_b3", "fin_tramo_utilizable_b3"]]
        exigir(grupo.fecha_sesion_anterior.ge(inicio).all() and grupo.fecha_sesion.le(fin).all(),
                f"Extremo fuera del tramo: {cid}")
        exigir(grupo.inicio_tramo.eq(inicio).all() and grupo.fin_tramo.eq(fin).all(), "Metadatos de tramo discrepantes")
        exigir(grupo.cierre_utc.is_monotonic_increasing and grupo.posicion_sesion.is_monotonic_increasing,
                "Orden temporal inválido")
        pos = grupo.posicion_sesion.diff().dropna()
        exigir(pos.gt(0).all(), "Posiciones repetidas")
        contiguo = grupo.cierre_anterior_utc.eq(grupo.cierre_utc.shift())
        exigir(contiguo.iloc[1:].eq(pos.eq(1)).all(), "Hueco de calendario puenteado")
    for col in ["r_spy_pct", "precio_adj_anterior_spy", "precio_adj_spy",
                *[c for c in base if c.startswith(("dst_", "ae_", "x_", "horas_", "version_dst", "version_ae"))]]:
        exigir(base.groupby(TIEMPOS)[col].nunique(dropna=False).le(1).all(),
                f"Inconsistencia transversal: {col}")
    exigir(base.moneda.eq("USD").all(), "Moneda distinta de USD")
    exigir(np.allclose(base.x_dst_nt, -base.dst_min_nt, equal_nan=True), "Signo Dst")
    exigir(np.allclose(base.x_ae_nt, base.ae_max_nt, equal_nan=True), "Intensidad AE")
    for indice in ("dst", "ae"):
        exigir(base[f"cobertura_completa_{indice}"].eq(
            base.horas_completas_esperadas.gt(0) &
            base[f"horas_validas_{indice}"].eq(base.horas_completas_esperadas)).all(),
            "Indicador de cobertura inconsistente")


def agregar_alertas(base, clasificacion):
    """Señales existentes en cada extremo de empresa y SPY; no filtran filas."""
    cols = ["estado", "volumen_cero", "cierre_repetido", "posible_arrastre", "inconsistencia_ohlc"]
    exigir(not clasificacion.duplicated(["id_candidato", "fecha_sesion"]).any(), "Alertas duplicadas")
    salida = base.copy()
    for instrumento in ("empresa", "spy"):
        for extremo, fecha in (("actual", "fecha_sesion"), ("anterior", "fecha_sesion_anterior")):
            datos = clasificacion[["id_candidato", "fecha_sesion", *cols]].copy()
            if instrumento == "spy":
                datos = datos[datos.id_candidato.eq("SPY")].drop(columns="id_candidato")
                claves = [fecha]
            else:
                claves = ["id_candidato", fecha]
            datos = datos.rename(columns={"fecha_sesion": fecha,
                        **{c: f"{c}_{instrumento}_{extremo}" for c in cols}})
            salida = salida.merge(datos, on=claves, how="left", validate="many_to_one")
            exigir(salida[f"estado_{instrumento}_{extremo}"].notna().all(), "Faltan alertas de un extremo")
    return salida


def con_bisagras(tabla, c_dst, c_ae):
    salida = tabla.copy()
    salida["z_dst"] = fb.bisagra(salida.x_dst_nt, c_dst)
    salida["z_ae"] = fb.bisagra(salida.x_ae_nt, c_ae)
    salida["regimen"] = fb.regimen(salida.z_dst, salida.z_ae)
    return salida


def determinante_exacto(matriz):
    """Determinante racional de un menor pequeño; cero significa cero exacto."""
    a = [[Fraction(str(v)) for v in fila] for fila in matriz]
    det = Fraction(1)
    for j in range(len(a)):
        pivote = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivote is None:
            return Fraction(0)
        if pivote != j:
            a[j], a[pivote] = a[pivote], a[j]
            det = -det
        valor = a[j][j]
        det *= valor
        for i in range(j+1, len(a)):
            factor = a[i][j] / valor
            for k in range(j+1, len(a)):
                a[i][k] -= factor * a[j][k]
    return det


def rango_exacto(matriz):
    """Eliminación racional incremental, usada si el menor no certifica rango 4."""
    base = {}
    for fila in matriz:
        v = [Fraction(str(x)) for x in fila]
        for j, pivote in sorted(base.items()):
            factor = v[j]
            v = [a-factor*b for a,b in zip(v,pivote)]
        j = next((j for j,x in enumerate(v) if x), None)
        if j is not None:
            divisor = v[j]
            base[j] = [x/divisor for x in v]
            if len(base) == matriz.shape[1]: break
    return len(base)


def diagnosticar_diseno(regresores):
    """Geometría de X. La API exige exclusivamente las tres columnas de X.

    Escala comparable: centrar cada regresor y dividir por su RMS centrada
    (ddof=0). Constante igual a uno; las cuatro normas son sqrt(n).
    Proyecciones ortogonales por SVD: no se ajusta ninguna variable dependiente.
    """
    exigir(list(regresores.columns) == REGRESORES, "La geometría sólo admite SPY y dos bisagras")
    w = regresores.to_numpy(dtype=float)
    exigir(np.isfinite(w).all(), "Regresores faltantes: no se eliminan ni imputan")
    n = len(w)
    exigir(n >= 4, "Menos filas que columnas del diseño")
    medias, escalas = w.mean(axis=0), w.std(axis=0, ddof=0)
    seguro = np.where(escalas > 0, escalas, 1)
    x = np.column_stack([np.ones(n), w])
    comparable = np.column_stack([np.ones(n), (w-medias)/seguro])
    u, sing, _ = np.linalg.svd(comparable, full_matrices=False)
    tol = max(comparable.shape)*np.finfo(float).eps*sing[0]
    rango = int((sing > tol).sum())
    leverage = (u[:, :rango]**2).sum(axis=1)
    # Selección numérica de filas; certificado racional sobre el menor ORIGINAL.
    _, _, pivotes = qr(comparable.T, mode="economic", pivoting=True)
    filas = pivotes[:4]
    det = determinante_exacto(x[filas])
    # Si el certificado no demuestra rango 4, no confundirlo con rango deficiente.
    algebraico = 4 if det else rango_exacto(x)
    resumen = {"n": n, "rango_algebraico_certificado": algebraico,
               "menor_filas_posicionales": "|".join(map(str, filas)),
               "menor_determinante_racional": str(det), "rango_numerico": rango,
               "tolerancia_svd": tol, "condicion_comparable": sing[0]/sing[-1] if sing[-1] else np.inf,
               "condicion_unidades_originales": np.linalg.cond(x),
               "leverage_suma": leverage.sum(), "leverage_max": leverage.max(),
               "leverage_p99": np.quantile(leverage,.99),
               "n_leverage_sobre_2p_n": int((leverage > 2*rango/n).sum())}
    resumen.update({f"singular_{i+1}": s for i,s in enumerate(sing)})
    variacion, componentes = [], {}
    for j, nombre in enumerate(REGRESORES):
        otros = np.delete(comparable, j+1, axis=1)
        q, s, _ = np.linalg.svd(otros, full_matrices=False)
        r = int((s > max(otros.shape)*np.finfo(float).eps*s[0]).sum())
        v = w[:,j] - q[:,:r] @ (q[:,:r].T @ w[:,j])
        sst = np.sum((w[:,j]-medias[j])**2)
        ssr = float(v@v)
        fraccion = ssr/sst if sst else np.nan
        variacion.append({"regresor": nombre, "media_original": medias[j], "escala_rms_centrada": escalas[j],
                          "suma_cuadrados_centrada": sst, "suma_cuadrados_ortogonal": ssr,
                          "de_ortogonal_ddof1": np.sqrt(ssr/(n-1)),
                          "fraccion_variacion_ortogonal": fraccion,
                          "vif": 1/fraccion if fraccion > 0 else np.inf})
        componentes[nombre] = v*v
    correlaciones = regresores.corr().rename_axis("regresor_1").reset_index().melt(
        id_vars="regresor_1", var_name="regresor_2", value_name="pearson")
    return resumen, pd.DataFrame(variacion), correlaciones, leverage, componentes


def tabla_duracion(tabla, ambito, cid):
    filas = []
    for duracion, g in tabla.groupby("duracion_h"):
        for d,a in CONFIGURACIONES:
            t = con_bisagras(g,d,a)
            f = {"ambito": ambito, "id_candidato": cid, "duracion_h": duracion,
                 "c_dst_nt": d, "c_ae_nt": a, "n": len(g)}
            for indice in ("dst","ae"):
                x = t[f"x_{indice}_nt"]
                f.update({f"{indice}_p50_nt": x.median(), f"{indice}_p90_nt": x.quantile(.9),
                          f"{indice}_p99_nt": x.quantile(.99), f"{indice}_max_nt": x.max(),
                          f"{indice}_activos": int(t[f"z_{indice}"].gt(0).sum()),
                          f"{indice}_prop_activos": t[f"z_{indice}"].gt(0).mean()})
            filas.append(f)
    return pd.DataFrame(filas)


def comparar_provisional(contrato):
    viejo = canonizar(pd.read_csv(RAIZ / "resultados/fisica_b3/provisional/intervalos_provisionales_xnys.csv"))[CLAVES]
    diferencia = viejo.merge(contrato, on=CLAVES, how="outer", indicator=True)
    diferencia = diferencia[diferencia._merge.ne("both")].copy()
    diferencia["causa"] = np.where(
        diferencia.fecha_sesion.isin(["2005-06-01", "2005-06-02"]) & diferencia._merge.eq("left_only"),
        "Cierre SPY/AMEX 2005-06-01 no certificado; enlaces excluidos sin puentear",
        "Diferencia no explicada por la exclusión conocida: revisar")
    diferencia.to_csv(FIS / "diferencias_contrato_vs_provisional.csv",index=False)
    prev = pd.read_csv(RAIZ / "resultados/fisica_b3/provisional/b3p_intervalos_unicos_con_dst_ae.csv")
    nuevo = pd.read_csv(FIS / "b3d_intervalos_unicos_con_dst_ae.csv")
    for t in (prev,nuevo):
        for c in TIEMPOS:
            t[c] = pd.to_datetime(t[c],utc=True)
    comunes = prev.merge(nuevo,on=TIEMPOS,suffixes=("_provisional","_definitivo"),validate="one_to_one")
    filas=[]
    for c in ["duracion_h","horas_completas_esperadas","horas_validas_dst","horas_validas_ae","x_dst_nt","x_ae_nt",
              "dst_min_inicio_hora_utc","ae_max_inicio_hora_utc","version_dst_en_extremo","version_ae_en_extremo"]:
        antes,despues=comunes[f"{c}_provisional"],comunes[f"{c}_definitivo"]
        if "inicio_hora" in c:
            antes,despues=pd.to_datetime(antes,utc=True),pd.to_datetime(despues,utc=True)
        dif = antes.ne(despues)
        filas.append({"variable":c,"intervalos_comunes":len(comunes),"diferencias":int(dif.sum())})
    pd.DataFrame(filas).to_csv(FIS / "comparacion_fisica_intervalos_comunes.csv",index=False)
    # Comparación tabular reproducible de los diagnósticos históricos, sin tocarlos.
    for numero, nombre, claves in [
        (3,"distribucion_intensidades",["indice"]),
        (4,"regimenes_nueve_combinaciones",["c_dst_nt","c_ae_nt","ambito","id_candidato"]),
        (6,"bloques_activacion",["indice","c_dst_nt","c_ae_nt","tolerancia","ambito","id_candidato"]),
        (11,"episodios_representados_por_umbral",["umbral"])]:
        archivo=f"tabla_b3p_{numero:02d}_{nombre}.csv"
        p=pd.read_csv(RAIZ/"resultados/fisica_b3/provisional"/archivo)
        q=pd.read_csv(FIS/archivo.replace("b3p","b3d"))
        z=p.merge(q,on=claves,suffixes=("_antes","_ahora"),validate="one_to_one")
        cambios=[]
        for c in p.select_dtypes(include="number"):
            if c in claves: continue
            for _,r in z.iterrows():
                v,u=r[f"{c}_antes"],r[f"{c}_ahora"]
                if not (pd.isna(v) and pd.isna(u)) and v != u:
                    cambios.append({**{k:r[k] for k in claves},"variable":c,"antes":v,"ahora":u,"delta":u-v})
        pd.DataFrame(cambios, columns=[*claves,"variable","antes","ahora","delta"]).to_csv(
            FIS/f"comparacion_tabla_{numero:02d}.csv",index=False)
    return {"filas_antes":len(viejo),"filas_ahora":len(contrato),"diferencias_claves":len(diferencia),
            "intervalos_unicos_antes":len(prev),"intervalos_unicos_ahora":len(nuevo),
            "cambios_fisicos_en_comunes":sum(f["diferencias"] for f in filas)}


def figura_duracion(duraciones):
    import matplotlib.pyplot as plt
    t=duraciones.query("ambito == 'intervalos_unicos' and c_dst_nt == 100 and c_ae_nt == 1000")
    fig,axes=plt.subplots(1,2,figsize=(10,4),constrained_layout=True)
    for ax,indice,color in zip(axes,("dst","ae"),("#267b9b","#b66a25")):
        ax.scatter(t.duracion_h,100*t[f"{indice}_prop_activos"],s=20+8*np.log1p(t.n),color=color)
        for _,r in t.iterrows():
            if r.n>=100: ax.annotate(f"n={int(r.n)}",(r.duracion_h,100*r[f"{indice}_prop_activos"]),xytext=(3,5),textcoords="offset points",fontsize=8)
        ax.set(xlabel="Duración exacta del intervalo (h)",ylabel="Intervalos activos (%)",
               title=f"{indice.upper()} · D100/A1000 propuestos")
    fig.savefig(FIS/"fig_b3d_06_duracion_y_activacion.png",dpi=140)
    plt.close(fig)


def escribir_reporte_local(tablas,base,comparacion):
    """Reporte consolidado reproducible; sus cifras SPY nunca se versionan."""
    d=tablas["diseno"]; v=tablas["variacion_vif"]
    lineas=["# Diagnóstico conjunto B3 · resultados locales", "",
        "Ejecución del 21 de diciembre de 2026 (UTC−6). Sin modelos estimados.", "",
        f"Base: {len(base):,} empresa–intervalos; {len(base.drop_duplicates(TIEMPOS)):,} intervalos únicos; nueve tramos no balanceados.",
        f"Contrato SHA-256: `{sha256(CONTRATO)}`. Unión exterior validada uno a uno sobre las cuatro claves, sin pérdidas ni filas adicionales.",
        f"Comparación provisional: {json.dumps(comparacion,ensure_ascii=False)}.","",
        "## Identificabilidad y estabilidad numérica", "",
        f"{len(d)} diseños. Rangos algebraicos: {d.rango_algebraico_certificado.value_counts().to_dict()}; numéricos: {d.rango_numerico.value_counts().to_dict()}.",
        f"Condición con escalas comparables: {d.condicion_comparable.min():.6f}–{d.condicion_comparable.max():.6f}.",
        "El certificado racional sólo acredita rango de las columnas observadas. SVD usa centrado y RMS ddof=0; constante 1, todas las normas √n. Las filas/menores, cuatro valores singulares y tolerancia están en diseno.csv.",
        f"VIF (incluyendo SPY y constante): {v.vif.min():.6f}–{v.vif.max():.6f}. Variabilidad física ortogonal, proporción retenida y desviación ddof=1 están en variacion_vif.csv.",
        "Las proyecciones ortogonales son exclusivamente de X; no se obtuvieron coeficientes, residuos, valores p ni ajuste de rendimientos empresariales.","",
        "| Empresa | N | Condición propuesta | Leverage máximo |", "|---|---:|---:|---:|"]
    for _,r in d[d.principal_propuesta].iterrows():
        lineas.append(f"| {r.id_candidato} | {r.n} | {r.condicion_comparable:.4f} | {r.leverage_max:.4f} |")
    lineas += ["", "## Soporte específico RTX y EXC", "",
        "| Empresa | D / A | Regresor | Activos | Bloques tol0 | Top5 Z² | Top3 bloques Z² | Top5 variación ortogonal |",
        "|---|---|---|---:|---:|---:|---:|---:|"]
    c=tablas["concentracion"]
    for _,r in c[c.id_candidato.isin(["RTX","EXC"]) & c.tolerancia.eq(0)].iterrows():
        lineas.append(f"| {r.id_candidato} | {r.c_dst_nt}/{r.c_ae_nt} | {r.regresor} | {r.intervalos_activos} | {r.bloques} | {r.top5_fraccion_suma_z2:.3f} | {r.top3_bloques_fraccion_suma_z2:.3f} | {r.top5_fraccion_variacion_ortogonal:.3f} |")
    lineas += ["", "La suma de leverage coincide con el rango; h>2p/n sólo marca observaciones para revisión. observaciones.csv conserva todas las filas/configuraciones, leverage y contribuciones ortogonales. bloques.csv permite identificar periodos dominantes sin usar la dependiente.","",
        "## Diagnóstico físico definitivo", "",
        "Las once tablas y seis figuras físicas, la comparación de claves y la distribución exacta por duración están en resultados/fisica_b3/definitivo/. El reporte público docs/reporte_fisico_b3_definitivo.md explica cobertura, regímenes, bloques, calidad OMNI y representación documental.",
        "Se conservan las intensidades originales, horas esperadas/válidas/parciales, versiones de calidad, duración, adquisición/huellas y alertas financieras de los dos extremos. Cualquier NaN físico se conserva en la base y detiene la geometría; no se convierte en inactividad ni se elimina silenciosamente.","",
        "## Recomendaciones para revisión", "",
        "Mantener D100/A1000 como propuesta pendiente: no se detecta una imposibilidad algebraica, pero la concentración y los pocos bloques intensos de RTX/EXC limitan el soporte independiente. Umbrales altos pueden mantener rango con activaciones casi anidadas: eso no garantiza precisión. No se elige una configuración por condición mínima ni por rendimientos.",
        "Revisar antes de estimar: umbrales, regla descriptiva de bloques y dependencia temporal/transversal; HAC (ancho de banda y tratamiento de los huecos); familia principal y multiplicidad. Las nueve combinaciones diagnostican soporte; las sensibilidades posteriores siguen siendo cuatro cambios de un umbral a la vez.",
        "Suficiencia para inferencia queda abierta: requiere además supuestos sobre errores, dependencia y exogeneidad. No se calcularon residuos, potencia ni errores estándar de un modelo. Bloques no equivalen a tormentas independientes; las empresas comparten intervalos y SPY.","",
        "## Simplificaciones, motivos y alternativas", "",
        "- Se conserva el entorno instalado y el contrato certificado para evitar recalcular calendarios con versiones distintas; futura actualización requiere una nueva auditoría de horarios.",
        "- Duración sólo descriptiva, sin normalizar extremos: mantiene la especificación acordada, pero intervalos largos ofrecen más oportunidades de picos y difieren en composición temporal. Futuras sensibilidades podrían usar duración/dosis preespecificadas.",
        "- Bloques por activación/continuidad con tolerancias 0/1: reproducibles y sensibles a huecos, pero pueden unir o dividir tormentas; alternativa futura es delimitar episodios físicos independientes.",
        "- Extremos de índices globales y calidad histórica preservada: conservan trazabilidad y la muestra; no miden dosis local, duración de exposición ni calidad uniforme. Proxies locales o versiones revisadas exigirían insumos adicionales.",
        "- Rango exacto de decimales almacenados y condición estandarizada: separan dependencia algebraica y escala numérica; no prueban identificabilidad causal ni estabilidad de parámetros.",
        "- La base conserva todos los precios/rendimientos y alertas, sin imputación, winsorización ni balanceo. No se usa el rendimiento empresarial en los diagnósticos de configuración. No se modifican selección, recortes ni acciones corporativas.","",
        "Validación reproducible: codigo/test_conjunta_b3.py y manifiesto_validacion.json. Integridad histórica y repetición de productos: validacion_final.json; registro de ejecución de cuadernos: ejecuciones_notebooks.json. Ambos se escriben al concluir la validación externa.", ""]
    (LOCAL/"reporte_conjunto_b3.md").write_text("\n".join(lineas))


def ejecutar():
    LOCAL.mkdir(parents=True,exist_ok=True)
    manifiesto_fin = json.loads((RAIZ/"resultados/financiero/validacion_financiera_b3.json").read_text())
    exigir(sha256(CONTRATO) == manifiesto_fin["productos_compartibles_sha256"][CONTRATO.name], "Contrato alterado")
    exigir(sha256(FIN/"base_financiera_b3.csv") == manifiesto_fin["productos_locales_sha256"]["base_financiera_b3.csv"], "Base financiera alterada")
    fuentes = [CONTRATO, FIN/"base_financiera_b3.csv", FIN/"clasificacion_fechas.csv",
               FIS/"b3d_agregado_empresa_sesion.csv", RAIZ/"resultados/financiero/validacion_financiera_b3.json",
               RAIZ/"docs/investigacion_empresas_candidatas/empresas_candidatas.csv"]
    fuentes += sorted((RAIZ/"datos/omni_tormentas_continuo").glob("*"))
    fuentes += [Path(__file__), RAIZ/"codigo/fisica_b3.py", RAIZ/"codigo/omni.py",
                RAIZ/"codigo/05_diagnostico_conjunto_b3.ipynb",RAIZ/"codigo/04_diagnostico_fisico_b3.ipynb"]
    fuentes += [RAIZ/"resultados"/nombre for nombre in ["tabla_16_serie_continua_dst_ae.csv",
                "tabla_18_catalogo_episodios.csv","tabla_19_empresa_episodio_b3.csv"]]
    fuentes += sorted((RAIZ/"resultados/fisica_b3/provisional").glob("*.csv"))
    fuentes = [p for p in fuentes if p.is_file()]
    huellas_antes = {str(p.relative_to(RAIZ)):sha256(p) for p in fuentes}
    # Valida las 56 huellas de adquisición, sin ejecutar adquisición ni finanzas.
    for original in manifiesto_fin["originales"]:
        for ruta, huella in (("ruta_archivo","sha256"),("ruta_metadatos","sha256_metadatos")):
            exigir(sha256(RAIZ/original[ruta]) == original[huella], f"Original alterado: {original[ruta]}")
    contrato = pd.read_csv(CONTRATO)
    base = integrar(contrato, pd.read_csv(FIN/"base_financiera_b3.csv",float_precision="round_trip"),
                    pd.read_csv(FIS/"b3d_agregado_empresa_sesion.csv",float_precision="round_trip"))
    validar_base(base, pd.read_csv(fuentes[5]))
    base = agregar_alertas(base, pd.read_csv(FIN/"clasificacion_fechas.csv"))
    base["sha256_contrato"] = huellas_antes[str(CONTRATO.relative_to(RAIZ))]
    base["version_integracion"] = "b3-conjunta-1"
    base["elegible_fisica_completa"] = base.cobertura_completa_dst & base.cobertura_completa_ae
    # Conserva la totalidad de filas. No hay configuración definitiva almacenada.
    base.to_csv(LOCAL/"base_econometrica_b3.csv",index=False)
    comparacion = comparar_provisional(canonizar(contrato))
    comun = base.drop_duplicates(TIEMPOS).sort_values("cierre_utc")
    duraciones = [tabla_duracion(comun,"intervalos_unicos","todas")]
    duraciones += [tabla_duracion(g,"empresa",cid) for cid,g in base.groupby("id_candidato")]
    duraciones=pd.concat(duraciones)
    duraciones.to_csv(FIS/"distribucion_activacion_por_duracion.csv",index=False)
    figura_duracion(duraciones)
    resumenes, variaciones, correlaciones, observaciones, concentraciones, bloques_lista = [],[],[],[],[],[]
    for cid,g in base.groupby("id_candidato",sort=True):
        g = g.reset_index(drop=True)
        for d,a in CONFIGURACIONES:
            t=con_bisagras(g[[*CLAVES,"r_spy_pct","x_dst_nt","x_ae_nt"]],d,a)
            claves={"id_candidato":cid,"c_dst_nt":d,"c_ae_nt":a,
                    "principal_propuesta":(d,a)==PRINCIPAL_PROPUESTA}
            resumen,var,corr,h,componentes=diagnosticar_diseno(t[REGRESORES])
            resumenes.append({**claves,**resumen})
            variaciones.append(var.assign(**claves)); correlaciones.append(corr.assign(**claves))
            obs=t[CLAVES].assign(**claves,leverage=h)
            contiguo=t.cierre_anterior_utc.eq(t.cierre_utc.shift()).to_numpy()
            for nombre in ("z_dst","z_ae"):
                z=t[nombre].to_numpy()
                aporte=componentes[nombre]
                obs[f"aporte_ortogonal_{nombre}"]=aporte/aporte.sum()
                for tolerancia in (0,1):
                    etiquetas=fb.identificar_bloques(z>0,contiguo,tolerancia)
                    obs[f"bloque_{nombre}_tol{tolerancia}"]=etiquetas
                    marco=t[CLAVES].copy()
                    for col in TIEMPOS: marco[col]=pd.to_datetime(marco[col],utc=True)
                    marco["bloque"],marco["z"]=etiquetas,z
                    lista=fb.resumir_bloques(marco,"bloque","z")
                    lista["suma_z2"]=pd.Series(z*z).groupby(etiquetas).sum().reindex(lista.bloque).to_numpy()
                    lista["aporte_ortogonal"]=pd.Series(aporte).groupby(etiquetas).sum().reindex(lista.bloque).to_numpy()/aporte.sum()
                    bloques_lista.append(lista.assign(**claves,regresor=nombre,tolerancia=tolerancia))
                    activos=etiquetas>=0
                    def parte_top(v,k):
                        return np.sort(v)[-k:].sum()/v.sum() if v.sum() else np.nan
                    concentraciones.append({**claves,"regresor":nombre,"tolerancia":tolerancia,
                        "intervalos_activos":int(activos.sum()),"bloques":len(lista),
                        "top5_fraccion_suma_z":parte_top(z,5),"top5_fraccion_suma_z2":parte_top(z*z,5),
                        "top5_fraccion_variacion_ortogonal":parte_top(aporte,5),
                        "top3_bloques_fraccion_suma_z":parte_top(lista.suma_z.to_numpy(),3),
                        "top3_bloques_fraccion_suma_z2":parte_top(lista.suma_z2.to_numpy(),3),
                        "top3_bloques_fraccion_variacion_ortogonal":np.sort(lista.aporte_ortogonal.to_numpy())[-3:].sum(),
                        "fraccion_variacion_ortogonal_fuera_de_activos":aporte[~activos].sum()/aporte.sum()})
            observaciones.append(obs)
    tablas={"diseno":pd.DataFrame(resumenes),"variacion_vif":pd.concat(variaciones),
            "correlaciones":pd.concat(correlaciones),"observaciones":pd.concat(observaciones),
            "concentracion":pd.DataFrame(concentraciones),"bloques":pd.concat(bloques_lista)}
    for nombre,tabla in tablas.items(): tabla.to_csv(LOCAL/f"{nombre}.csv",index=False)
    escribir_reporte_local(tablas,base,comparacion)
    exigir(huellas_antes == {str(p.relative_to(RAIZ)):sha256(p) for p in fuentes},"Fuente cambió durante ejecución")
    entorno={p:version(p) for p in ["numpy","pandas","scipy","matplotlib","nbformat","nbclient","ipykernel","exchange_calendars"]}
    manifiesto={"esquema":2,"commit_base_intervencion":COMMIT_BASE_INTERVENCION,
        "commit_reproduccion":subprocess.check_output(["git","rev-parse","HEAD"],cwd=RAIZ,text=True).strip(),
        "python":platform.python_version(),"versiones":entorno,"fuentes_sha256":huellas_antes,
        "originales_verificados":56,"n_empresa_intervalo":len(base),"n_intervalos_unicos":len(comun),
        "comparacion_provisional":comparacion,"cobertura":base.problema_cobertura.value_counts().to_dict(),
        "filas_por_empresa":base.groupby("id_candidato").size().to_dict(),
        "configuraciones_diagnosticas":CONFIGURACIONES,"principal_solo_propuesta":PRINCIPAL_PROPUESTA,
        "umbral_definitivo":None,"hac":None,"multiplicidad":None,"modelos_estimados":[],
        "transformacion":"Constante=1; regresores centrados/RMS centrada ddof=0; SVD, tolerancia max(n,p)*eps*s1",
        "rango_algebraico":"Menor 4x4 de X original con determinante racional no nulo; aritmética Fraction sobre decimales guardados. Sólo certifica rango de la matriz observada.",
        "proyeccion":"Ortogonalización exclusiva de columnas X por SVD; no se calcula coeficiente ni residuo de rendimientos empresariales",
        "productos_sha256":{p.name:sha256(p) for p in sorted(LOCAL.iterdir()) if p.suffix in (".csv",".md")}}
    (LOCAL/"manifiesto_validacion.json").write_text(json.dumps(manifiesto,indent=2,ensure_ascii=False)+"\n")
    # Manifiesto público exclusivamente físico: ninguna estadística derivada de SPY.
    publicas={k:v for k,v in huellas_antes.items() if not k.startswith("datos/bursatiles/procesados_locales/")}
    publico={"python":platform.python_version(),"versiones":entorno,"sha256_contrato":sha256(CONTRATO),
             "fuentes_sha256":publicas,"comparacion_provisional":comparacion,
             "productos_sha256":{p.name:sha256(p) for p in sorted(FIS.iterdir()) if p.is_file() and p.name!="manifiesto_fisico.json"}}
    (FIS/"manifiesto_fisico.json").write_text(json.dumps(publico,indent=2,ensure_ascii=False)+"\n")
    return base,tablas,manifiesto


if __name__ == "__main__":
    base,tablas,manifiesto=ejecutar()
    print(f"Base local: {len(base)} filas; {len(tablas['diseno'])} diseños; sin estimación")
