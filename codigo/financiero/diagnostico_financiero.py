"""Exploración descriptiva, sin estimar B3 ni elegir muestra por resultados."""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

try:
    from .procesar_finanzas import LOCAL
except ImportError:
    from procesar_finanzas import LOCAL


def resumir(y):
    """Desviación muestral; asimetría y exceso de Fisher corregidos por pandas."""
    return {"n": y.count(), "media_pct": y.mean(), "desv_pct": y.std(ddof=1),
        "min_pct": y.min(), "p01_pct": y.quantile(.01), "p05_pct": y.quantile(.05),
        "mediana_pct": y.median(), "p95_pct": y.quantile(.95), "p99_pct": y.quantile(.99),
        "max_pct": y.max(), "asimetria": y.skew(), "curtosis_exceso": y.kurt(),
        "ceros": y.eq(0).sum()}


def autocorrelaciones(y, max_lag=20):
    """Pearson por pares a lag de SESIONES; no comprime huecos de elegibilidad.

    y se indexa por posición esperada. N de pares acompaña cada coeficiente.
    No se calculan pruebas de residuos ni bandas de inferencia.
    """
    y = y.reindex(range(int(y.index.min()), int(y.index.max())+1))
    out = []
    for transformacion, serie in [("rendimiento", y), ("cuadrado", y**2)]:
        for lag in range(1, max_lag+1):
            previo = serie.shift(lag)
            pares = serie.notna() & previo.notna()
            out.append({"transformacion": transformacion, "rezago_sesiones": lag,
                "autocorrelacion": serie.corr(previo) if pares.sum() >= 2 else np.nan,
                "n_pares": int(pares.sum())})
    return pd.DataFrame(out)


def diagnosticar():
    base = pd.read_csv(LOCAL / "base_financiera_b3.csv", float_precision="round_trip")
    spy = pd.read_csv(LOCAL / "serie_spy.csv", float_precision="round_trip")
    series = {cid: x.sort_values("posicion_sesion").copy() for cid, x in base.groupby("id_candidato")}
    series["SPY"] = spy
    resumen, acf, anual, bloques, extremos, temporal, relaciones = [], [], [], [], [], [], []
    for cid, x in series.items():
        y = x.set_index("posicion_sesion").r_empresa_pct
        resumen.append({"id_candidato": cid, **resumir(y)})
        a = autocorrelaciones(y)
        a.insert(0, "id_candidato", cid)
        acf.append(a)
        z = x.copy()
        z["anio"] = pd.to_datetime(z.fecha_sesion).dt.year
        # Bloques fijos de cinco años civiles, definidos antes de observar retornos.
        z["bloque_civil"] = (z.anio // 5)*5
        for clave, lista in [("anio", anual), ("bloque_civil", bloques)]:
            for periodo, q in z.groupby(clave):
                lista.append({"id_candidato": cid, clave: periodo,
                    "primera_sesion": q.fecha_sesion.min(), "ultima_sesion": q.fecha_sesion.max(),
                    **resumir(q.r_empresa_pct), "correlacion_spy": q.r_empresa_pct.corr(q.r_spy_pct)})
        # Todos los retornos simples |R|>25% (convención de auditoría) y diez mayores |log r|.
        # El cociente original evita clasificar como >25% un 25% exacto por
        # error de ida y vuelta log/exp; reproduce la convención de auditoría.
        simple = z.precio_adj_empresa / z.precio_adj_anterior_empresa - 1
        rango = z.r_empresa_pct.abs().rank(method="first", ascending=False)
        e = z.loc[(simple.abs() > .25) | rango.le(10)].copy()
        e["extremo_simple_25pct"] = simple.loc[e.index].abs().gt(.25)
        e["r_simple_pct"] = 100*simple.loc[e.index]
        e["criterio"] = "alerta descriptiva; conservado; causa no determinada sólo por magnitud"
        extremos.append(e)
        grid = z.set_index("posicion_sesion").reindex(range(int(y.index.min()), int(y.index.max())+1))
        r, m = grid.r_empresa_pct, grid.r_spy_pct
        t = pd.DataFrame({"fecha_sesion": grid.fecha_sesion,
            "volatilidad_21_sesiones_pct": r.rolling(21, min_periods=21).std(ddof=1),
            "volatilidad_63_sesiones_pct": r.rolling(63, min_periods=63).std(ddof=1),
            "media_252_sesiones_pct": r.rolling(252, min_periods=252).mean(),
            "correlacion_spy_252": r.rolling(252, min_periods=252).corr(m)})
        t.insert(0, "id_candidato", cid)
        temporal.append(t)
        relaciones.append({"id_candidato": cid, "n": len(z),
            "primera_sesion": z.fecha_sesion.min(), "ultima_sesion": z.fecha_sesion.max(),
            "pearson_spy": r.corr(m), "spearman_spy": r.corr(m, method="spearman"),
            "extremos_simples_25pct_conservados": int(simple.abs().gt(.25).sum())})
    destino = LOCAL / "diagnostico"
    destino.mkdir(exist_ok=True)
    tablas = {"descriptivos": pd.DataFrame(resumen), "autocorrelaciones": pd.concat(acf),
        "resumen_anual": pd.DataFrame(anual), "bloques_civiles": pd.DataFrame(bloques),
        "observaciones_extremas": pd.concat(extremos), "evolucion_temporal": pd.concat(temporal),
        "relacion_spy": pd.DataFrame(relaciones)}
    for nombre, tabla in tablas.items():
        tabla.to_csv(destino / f"{nombre}.csv", index=False)
    print(f"Diagnóstico local: {len(series)} series, {len(tablas)} tablas; sin estimación B3")
    return tablas


if __name__ == "__main__":
    argparse.ArgumentParser(description=__doc__).parse_args()
    diagnosticar()
