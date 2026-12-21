"""Diagnósticos descriptivos de residuos e influencia; nunca seleccionan muestra."""
import numpy as np
import pandas as pd
from scipy import stats

from estimacion_b3 import pares_sesion, posiciones_validas


def acf_sesiones(valores, posiciones, max_lag=20):
    y = np.asarray(valores, dtype=float)
    s = posiciones_validas(posiciones, len(y))
    filas = []
    for lag in range(1, max_lag+1):
        i, j = pares_sesion(s, lag)
        corr = np.corrcoef(y[i], y[j])[0, 1] if len(i) > 2 else np.nan
        filas.append({"rezago": lag, "pares": len(i), "pearson": corr})
    return pd.DataFrame(filas)


def rezagos_completos(valores, posiciones, orden=5):
    y = np.asarray(valores)
    s = posiciones_validas(posiciones, len(y))
    columnas, valido = [], np.ones(len(y), dtype=bool)
    for lag in range(1, orden+1):
        i, j = pares_sesion(s, lag)
        col = np.full(len(y), np.nan)
        col[i] = y[j]
        columnas.append(col)
        valido &= np.isfinite(col)
    return valido, np.column_stack(columnas)[valido]


def lm_auxiliar(y, x, gl):
    b = np.linalg.lstsq(x, y, rcond=None)[0]
    sst = np.sum((y-y.mean())**2)
    lm = len(y)*max(0., 1-np.sum((y-x@b)**2)/sst) if sst else 0.
    return {"estadistico": lm, "gl": gl, "p_diagnostico_asintotico": stats.chi2.sf(lm, gl),
            "n_auxiliar": len(y)}


def diagnosticar(a):
    e = a.residuos
    jb = stats.jarque_bera(e)
    pruebas = [{"prueba": "Jarque_Bera", "estadistico": jb.statistic, "gl": 2,
                "p_diagnostico_asintotico": jb.pvalue, "n_auxiliar": a.n}]
    pruebas.append({"prueba": "Koenker_BP", **lm_auxiliar(e*e, a.x, a.p-1)})
    valido, lags = rezagos_completos(e, a.posiciones)
    pruebas.append({"prueba": "BG5", **lm_auxiliar(e[valido],
                    np.column_stack([a.x[valido], lags]), 5)})
    valido, lags = rezagos_completos(e*e, a.posiciones)
    pruebas.append({"prueba": "ARCH5", **lm_auxiliar((e*e)[valido],
                    np.column_stack([np.ones(valido.sum()), lags]), 5)})
    resumen = {"n": a.n, "media": e.mean(), "de_ddof1": e.std(ddof=1),
               "asimetria": stats.skew(e, bias=False),
               "exceso_curtosis": stats.kurtosis(e, bias=False),
               **{f"q{int(q*100):02d}": np.quantile(e, q) for q in [.01, .05, .5, .95, .99]},
               "min": e.min(), "max": e.max()}
    acfs = pd.concat([acf_sesiones(e, a.posiciones).assign(serie="residuo"),
                      acf_sesiones(e*e, a.posiciones).assign(serie="residuo_cuadrado")])
    return resumen, pd.DataFrame(pruebas), acfs


def influencia(a, nombres):
    e, h = a.residuos, a.leverage
    mse = (e@e)/(a.n-a.p)
    uno = 1-h
    student_interno = e/np.sqrt(mse*uno)
    mse_eliminado = ((e@e)-e*e/uno)/(a.n-a.p-1)
    student_externo = e/np.sqrt(mse_eliminado*uno)
    delta = (a.x@a.bread)*(e/uno)[:, None]  # b_completo - b_sin_i
    dfbetas = delta/np.sqrt(mse_eliminado[:, None]*np.diag(a.bread))
    t = pd.DataFrame({"leverage": h, "residuo": e,
        "student_interno": student_interno, "student_externo": student_externo,
        "cook": student_interno**2*h/(a.p*uno),
        "dffits": student_externo*np.sqrt(h/uno),
        "marca_leverage_2p_n": h > 2*a.p/a.n,
        "marca_student_abs3": abs(student_externo) > 3})
    t["marca_cook_4_n"] = t.cook > 4/a.n
    t["marca_dffits"] = abs(t.dffits) > 2*np.sqrt(a.p/a.n)
    for j, nombre in enumerate(nombres):
        t[f"dfbeta_{nombre}"] = dfbetas[:, j]
    t["marca_dfbeta_2_raiz_n"] = (abs(dfbetas) > 2/np.sqrt(a.n)).any(axis=1)
    return t


def dependencia_contemporanea(residuos):
    wide = residuos.pivot(index="fecha_sesion", columns="id_candidato", values="residuo")
    filas = []
    for i, izquierda in enumerate(wide.columns):
        for derecha in wide.columns[i+1:]:
            comun = wide[[izquierda, derecha]].dropna()
            filas.append({"empresa_1": izquierda, "empresa_2": derecha, "n_comun": len(comun),
                          "correlacion_residuos": comun.corr().iloc[0, 1],
                          "correlacion_cuadrados": (comun*comun).corr().iloc[0, 1],
                          "primera_fecha_comun": comun.index.min(),
                          "ultima_fecha_comun": comun.index.max()})
    return pd.DataFrame(filas), wide.corr()
