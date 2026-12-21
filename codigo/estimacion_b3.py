"""MCO, HAC sobre sesiones originales e inferencia asintótica B3.

Funciones puras: importar no escribe ni consulta la red. No elimina filas.
"""
from dataclasses import dataclass

import numpy as np
from scipy import linalg, stats

PRINCIPAL = (100, 1000)
SENSIBILIDADES = ((50, 1000), (200, 1000), (100, 500), (100, 1500))
MODELOS = {"M0": ("alpha", "beta"), "MD": ("alpha", "beta", "gamma_D"),
           "MA": ("alpha", "beta", "gamma_A"),
           "MDA": ("alpha", "beta", "gamma_D", "gamma_A")}


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def posiciones_validas(posiciones, n):
    s = np.asarray(posiciones)
    exigir(s.ndim == 1 and len(s) == n and np.isfinite(s).all(), "Posiciones inválidas")
    exigir(np.equal(s, np.floor(s)).all() and (np.diff(s) > 0).all(),
            "Posiciones deben ser enteras, únicas y crecientes")
    return s.astype(np.int64)


def pares_sesion(posiciones, lag):
    """Índices (posterior, anterior) a distancia exacta lag; sin comprimir huecos."""
    s = posiciones_validas(posiciones, len(posiciones))
    exigir(isinstance(lag, (int, np.integer)) and lag > 0, "Rezago entero positivo")
    anterior = np.searchsorted(s, s-lag)
    coincide = s[anterior] == s-lag
    return np.flatnonzero(coincide), anterior[coincide]


def diseno(tabla, modelo="MDA", c_dst=100, c_ae=1000):
    exigir(modelo in MODELOS, "Modelo desconocido")
    exigir(c_dst > 0 and c_ae > 0, "Umbrales positivos")
    w = tabla[["r_spy_pct", "x_dst_nt", "x_ae_nt"]].to_numpy(dtype=float)
    exigir(np.isfinite(w).all(), "Regresores faltantes/no finitos; no se eliminan filas")
    columnas = {"alpha": np.ones(len(tabla)), "beta": w[:, 0],
                "gamma_D": np.maximum(0, w[:, 1]-c_dst)/100,
                "gamma_A": np.maximum(0, w[:, 2]-c_ae)/100}
    nombres = MODELOS[modelo]
    return np.column_stack([columnas[n] for n in nombres]), nombres


@dataclass
class Ajuste:
    x: np.ndarray
    y: np.ndarray
    posiciones: np.ndarray
    coef: np.ndarray
    residuos: np.ndarray
    bread: np.ndarray
    leverage: np.ndarray
    validacion: dict

    @property
    def n(self):
        return len(self.y)

    @property
    def p(self):
        return self.x.shape[1]


def mco(x, y, posiciones):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    exigir(x.ndim == 2 and y.ndim == 1 and len(x) == len(y), "Dimensiones MCO")
    exigir(np.isfinite(x).all() and np.isfinite(y).all(), "Valores no finitos MCO")
    n, p = x.shape
    exigir(n > p and p > 0, "Grados de libertad insuficientes")
    s = posiciones_validas(posiciones, n)
    exigir(np.linalg.matrix_rank(x) == p, "Diseño sin rango completo")
    q, r = np.linalg.qr(x, mode="reduced")
    coef = linalg.solve_triangular(r, q.T @ y)
    # GELSD utiliza SVD, independiente de QR y de las ecuaciones normales.
    otro, _, rango, _ = linalg.lstsq(x, y, lapack_driver="gelsd")
    exigir(rango == p and np.allclose(coef, otro, rtol=1e-10, atol=1e-11),
            "MCO no coincide con solución SVD")
    residuos = y-x@coef
    escala = np.linalg.norm(x, axis=0)*max(np.linalg.norm(residuos), 1)
    ortogonalidad = float(np.max(np.abs(x.T@residuos)/escala))
    exigir(ortogonalidad < 1e-10, "Residuos no ortogonales al diseño")
    inversa_r = linalg.solve_triangular(r, np.eye(p))
    bread = inversa_r@inversa_r.T
    return Ajuste(x, y, s, coef, residuos, bread, np.sum(q*q, axis=1),
                  {"max_diferencia_coef_svd": float(np.max(np.abs(coef-otro))),
                   "ortogonalidad_relativa_max": ortogonalidad,
                   "suma_residuos": float(residuos.sum()), "rango": p})


def verificar_covarianza(v):
    v = np.asarray(v, dtype=float)
    exigir(v.ndim == 2 and v.shape[0] == v.shape[1] and np.isfinite(v).all(),
            "Covarianza no finita/cuadrada")
    escala = max(1., np.linalg.norm(v, ord=2))
    asimetria = float(np.max(np.abs(v-v.T)))
    minimo = float(np.linalg.eigvalsh((v+v.T)/2).min())
    exigir(asimetria <= 1e-10*escala and minimo >= -1e-10*escala,
            "Covarianza no simétrica/semidefinida positiva")
    return {"asimetria_max": asimetria, "autovalor_min": minimo,
            "tolerancia_covarianza": 1e-10*escala}


def covarianza(ajuste, ancho=5):
    """Bartlett con corrección n/(n-p). ancho=0 es HC1, sin término serial."""
    exigir(isinstance(ancho, (int, np.integer)) and ancho >= 0, "Ancho entero no negativo")
    g = ajuste.x*ajuste.residuos[:, None]
    meat = g.T@g
    pares = []
    for lag in range(1, ancho+1):
        i, j = pares_sesion(ajuste.posiciones, lag)
        cruzado = g[i].T@g[j]
        meat += (1-lag/(ancho+1))*(cruzado+cruzado.T)
        pares.append({"rezago": lag, "pares": len(i), "peso": 1-lag/(ancho+1)})
    v = ajuste.n/(ajuste.n-ajuste.p)*(ajuste.bread@meat@ajuste.bread)
    control = verificar_covarianza(v)
    # El producto matricial puede introducir asimetría de redondeo.
    return (v+v.T)/2, control, pares


def inferencia(coef, v, nombres):
    exigir((np.diag(v) > 0).all(), "Varianza no positiva para inferencia")
    se = np.sqrt(np.diag(v))
    z = coef/se
    critico = stats.norm.ppf(.975)
    return [{"parametro": nombre, "estimacion": float(b), "error_estandar": float(e),
             "z": float(t), "p_original": float(2*stats.norm.sf(abs(t))),
             "ic95_inferior_marginal": float(b-critico*e),
             "ic95_superior_marginal": float(b+critico*e)}
            for nombre, b, e, t in zip(nombres, coef, se, z)]


def wald(coef, v, indices=(2, 3)):
    b, c = coef[list(indices)], v[np.ix_(indices, indices)]
    exigir(np.linalg.matrix_rank(c) == len(indices), "Covarianza Wald singular")
    w = float(b@np.linalg.solve(c, b))
    exigir(w >= -1e-10, "Wald negativo")
    return {"wald": max(0., w), "gl": len(indices),
            "p_original": float(stats.chi2.sf(max(0., w), len(indices)))}


def holm(valores_p):
    p = np.asarray(valores_p, dtype=float)
    exigir(p.ndim == 1 and len(p) > 0 and np.isfinite(p).all()
            and ((p >= 0) & (p <= 1)).all(), "Valores p inválidos")
    orden = np.argsort(p, kind="stable")
    ajustados = np.minimum(1, np.maximum.accumulate((len(p)-np.arange(len(p)))*p[orden]))
    salida = np.empty_like(p)
    salida[orden] = ajustados
    return salida


def ajuste_descriptivo(a):
    sse = float(a.residuos@a.residuos)
    sst = float(np.sum((a.y-a.y.mean())**2))
    r2 = 1-sse/sst if sst > 0 else np.nan
    ll = -.5*a.n*(np.log(2*np.pi)+1+np.log(sse/a.n))
    return {"n": a.n, "p": a.p, "sse": sse, "r2": r2,
            "r2_ajustado": 1-(1-r2)*(a.n-1)/(a.n-a.p),
            "rmse_descriptivo": np.sqrt(sse/a.n),
            "aic_gaussiano_descriptivo": -2*ll+2*(a.p+1),
            "bic_gaussiano_descriptivo": -2*ll+np.log(a.n)*(a.p+1)}
