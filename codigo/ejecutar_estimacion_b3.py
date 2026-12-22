"""Etapa B3 sin red: reutiliza la base sincronizada y preserva sus antecedentes."""
import argparse
import hashlib
import json
import platform
import subprocess
from datetime import datetime, timezone, timedelta
from importlib.metadata import version
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

import conjunta_b3 as cb
import estimacion_b3 as eb
import diagnosticos_estimacion_b3 as db

RAIZ = Path(__file__).resolve().parents[1]
LOCAL = RAIZ / "datos/bursatiles/procesados_locales/estimacion_b3"
BASE = cb.LOCAL / "base_econometrica_b3.csv"


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def guardar_json(path, valor):
    Path(path).write_text(json.dumps(valor, ensure_ascii=False, indent=2, allow_nan=False)+"\n")


def seleccionar_bloques_previos():
    b = pd.read_csv(cb.LOCAL/"bloques.csv")
    return b[(b.c_dst_nt == 100) & (b.c_ae_nt == 1000) & (b.tolerancia == 0)].sort_values(
        ["id_candidato", "regresor", "suma_z2", "inicio_utc", "bloque"],
        ascending=[True, True, False, True, True]).groupby(
            ["id_candidato", "regresor"], sort=False).head(3)


def preparar():
    """Crea el cierre sólo si no existe; nunca reemplaza una preespecificación.

    Permite reproducir desde los insumos sincronizados autorizados en otra copia.
    En esta intervención el cierre ya se creó antes de la primera estimación.
    """
    if (LOCAL/"cierre_previo.json").exists():
        verificar_previo()
        return
    LOCAL.mkdir(parents=True, exist_ok=True)
    eb.exigir(not list(LOCAL.iterdir()), "La carpeta ya contiene productos sin un cierre previo")
    protegidos = {str(p.relative_to(RAIZ)): sha(p) for carpeta in ["datos", "resultados"]
                  for p in sorted((RAIZ/carpeta).rglob("*"))
                  if p.is_file() and not p.is_relative_to(LOCAL)}
    seleccionar_bloques_previos().to_csv(LOCAL/"bloques_preseleccionados.csv", index=False)
    guardar_json(LOCAL/"cierre_previo.json", {
        "fecha_cierre": datetime.now(timezone(timedelta(hours=-6))).isoformat(),
        "commit_base": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=RAIZ, text=True).strip(),
        "git_status_inicial": subprocess.check_output(["git", "status", "--short"], cwd=RAIZ, text=True),
        "principal": list(eb.PRINCIPAL), "sensibilidades": [list(c) for c in eb.SENSIBILIDADES],
        "modelos": list(eb.MODELOS), "hac_principal": 5, "hac_sensibilidades": [10, 20],
        "kernel": "Bartlett; 1-l/(L+1)", "correccion": "n/(n-p)",
        "referencia": "normal y chi2 asintoticas; IC marginales 95%",
        "holm_familias": {"principal": 18, "secundaria": 9}, "filas": 47220,
        "empresas": ["DE", "EXC", "GSAT", "HAL", "IRDM", "PEG", "RTX", "SLB", "TRMB"],
        "metodologia_sha256": sha(RAIZ/"docs/estimacion_b3.md"),
        "bloques_preseleccionados_sha256": sha(LOCAL/"bloques_preseleccionados.csv"),
        "protegidos_sha256": protegidos, "creado_antes_de_estimar": True})
    verificar_previo()


def verificar_previo():
    cierre = json.loads((LOCAL/"cierre_previo.json").read_text())
    eb.exigir(cierre["principal"] == list(eb.PRINCIPAL)
               and cierre["sensibilidades"] == [list(c) for c in eb.SENSIBILIDADES]
               and cierre["hac_principal"] == 5 and cierre["holm_familias"] ==
               {"principal": 18, "secundaria": 9}, "Configuración difiere del cierre previo")
    eb.exigir(sha(RAIZ/"docs/estimacion_b3.md") == cierre["metodologia_sha256"],
               "Cambió el procedimiento congelado")
    eb.exigir(sha(LOCAL/"bloques_preseleccionados.csv") == cierre["bloques_preseleccionados_sha256"],
               "Cambió la selección previa de bloques")
    cambios = [p for p, h in cierre["protegidos_sha256"].items()
               if not (RAIZ/p).is_file() or sha(RAIZ/p) != h]
    eb.exigir(not cambios, f"Antecedentes modificados: {cambios}")
    # Fuentes y productos de los dos manifiestos previos, sin regenerarlos.
    comprobadas = 0
    for path, carpeta in [(cb.LOCAL/"manifiesto_validacion.json", cb.LOCAL),
                          (cb.FIS/"manifiesto_fisico.json", cb.FIS)]:
        m = json.loads(path.read_text())
        for campo, origen in [("fuentes_sha256", RAIZ), ("productos_sha256", carpeta)]:
            for p, h in m[campo].items():
                eb.exigir(sha(origen/p) == h, "Huella histórica discrepante: "+p)
                comprobadas += 1
    base = pd.read_csv(BASE, float_precision="round_trip")
    eb.exigir(len(base) == cierre["filas"] and set(base.id_candidato) == set(cierre["empresas"]),
               "Muestra difiere del cierre")
    contrato = cb.canonizar(pd.read_csv(cb.CONTRATO))
    cb.unir_exacto(contrato, cb.canonizar(base)[cb.CLAVES], cb.CLAVES)
    cb.validar_base(base, pd.read_csv(RAIZ/"docs/investigacion_empresas_candidatas/empresas_candidatas.csv"))
    seleccion = pd.read_csv(LOCAL/"bloques_preseleccionados.csv")
    previo = seleccionar_bloques_previos()
    pd.testing.assert_frame_equal(seleccion.reset_index(drop=True), previo.reset_index(drop=True))
    return base, seleccion, {"archivos_previos_intactos": len(cierre["protegidos_sha256"]),
                             "huellas_manifiestos_previos": comprobadas}


def contrastar_estandar(a):
    """statsmodels sólo en segmentos contiguos, donde su HAC ordinario es válido."""
    import statsmodels.api as sm
    from statsmodels.stats.sandwich_covariance import cov_hac_simple, cov_hc1
    sm_full = sm.OLS(a.y, a.x).fit()
    np.testing.assert_allclose(a.coef, sm_full.params, rtol=1e-10, atol=1e-11)
    hc1, _, _ = eb.covarianza(a, 0)
    np.testing.assert_allclose(hc1, cov_hc1(sm_full), rtol=1e-9, atol=1e-12)
    segmentos = np.split(np.arange(a.n), np.flatnonzero(np.diff(a.posiciones) != 1)+1)
    idx = max(segmentos, key=len)
    ref = eb.mco(a.x[idx], a.y[idx], a.posiciones[idx])
    otro = sm.OLS(ref.y, ref.x).fit()
    diferencias = {}
    for ancho in [5, 10, 20]:
        nuestra, _, _ = eb.covarianza(ref, ancho)
        referencia = cov_hac_simple(otro, nlags=ancho, use_correction=True)
        np.testing.assert_allclose(nuestra, referencia, rtol=1e-9, atol=1e-12)
        diferencias[str(ancho)] = float(np.max(abs(nuestra-referencia)))
    return {"n_contiguo": len(idx), "primera_posicion": int(ref.posiciones[0]),
            "ultima_posicion": int(ref.posiciones[-1]), "max_error_hac_estandar": diferencias,
            "max_error_hc1": float(np.max(abs(hc1-cov_hc1(sm_full)))),
            "max_error_coef_statsmodels": float(np.max(abs(a.coef-sm_full.params)))}


def escribir_tablas(tablas, out):
    productos = []
    for nombre, tabla in tablas.items():
        path = out/f"{nombre}.csv"
        tabla.to_csv(path, index=False, float_format="%.17g")
        productos.append(path)
    return productos


def inventariar_productos(out, rutas):
    """Sólo archivos registrados por esta ejecución, nunca un barrido de carpetas."""
    productos = {}
    for path in sorted(rutas):
        nombre = str(path.relative_to(out))
        eb.exigir(nombre not in productos and path.is_file(),
                   "Producto duplicado o ausente: "+nombre)
        productos[nombre] = sha(path)
    return productos


def figuras(tablas, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    figdir = out/"figuras"
    figdir.mkdir(exist_ok=True)
    productos = []

    def guardar_figura(fig, nombre, dpi):
        path = figdir/nombre
        fig.savefig(path, dpi=dpi)
        productos.append(path)

    plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False})
    principal = tablas["contrastes_fisicos_holm"]
    empresas = sorted(principal.id_candidato.unique())
    fig, axes = plt.subplots(1, 2, figsize=(11, 5), sharey=True)
    for ax, par in zip(axes, ["gamma_D", "gamma_A"]):
        t = principal[principal.parametro == par].set_index("id_candidato").loc[empresas]
        ax.errorbar(t.estimacion, np.arange(9), xerr=stats.norm.ppf(.975)*t.error_estandar,
                    fmt="o", capsize=3)
        ax.axvline(0, color="gray", lw=1); ax.set_title(par+" · MDA HAC5")
        ax.set_xlabel("pp de log-rendimiento / 100 nT de exceso")
    axes[0].set_yticks(np.arange(9), empresas)
    fig.suptitle("IC marginales 95%; Holm se aplica a los valores p, no a estos intervalos")
    fig.tight_layout(); guardar_figura(fig, "coeficientes_principales.png", dpi=160); plt.close(fig)

    for tipo, tabla in [("umbrales", tablas["sensibilidad_umbrales"]),
                        ("covarianzas", tablas["sensibilidad_inferencia"])]:
        fis = tabla[tabla.parametro.isin(["gamma_D", "gamma_A"])]
        if tipo == "umbrales":
            fis = pd.concat([principal.assign(configuracion="D100_A1000"), fis], ignore_index=True)
        else:
            fis = fis.assign(configuracion=fis.covarianza)
        configs = list(fis.configuracion.unique())
        fig, axes = plt.subplots(1, 2, figsize=(13, 6), sharey=True)
        for ax, par in zip(axes, ["gamma_D", "gamma_A"]):
            for k, config in enumerate(configs):
                t = fis[(fis.parametro == par) & (fis.configuracion == config)].set_index(
                    "id_candidato").loc[empresas]
                ax.errorbar(t.estimacion, np.arange(9)+(k-(len(configs)-1)/2)*.13,
                            xerr=stats.norm.ppf(.975)*t.error_estandar, fmt=".",
                            capsize=2, label=config, alpha=.8)
            ax.axvline(0, color="gray", lw=1); ax.set_title(par)
            ax.set_xlabel("pp / 100 nT de exceso")
        axes[0].set_yticks(np.arange(9), empresas); axes[-1].legend(fontsize=8)
        fig.suptitle("Sensibilidad descriptiva de "+tipo+" · IC marginales 95%")
        fig.tight_layout(); guardar_figura(fig, f"sensibilidad_{tipo}.png", dpi=160); plt.close(fig)

    r = tablas["residuos_influencia"]
    for cid, t in r.groupby("id_candidato"):
        fecha = pd.to_datetime(t.fecha_sesion)
        e = t.residuo.to_numpy()
        fig, axes = plt.subplots(3, 2, figsize=(12, 9))
        axes[0, 0].plot(fecha, e, lw=.4); axes[0, 0].set_title("Residuos · pp")
        axes[0, 1].hist(e, bins=80, density=True); axes[0, 1].set_title("Distribución")
        stats.probplot(e, dist="norm", plot=axes[1, 0]); axes[1, 0].set_title("QQ normal descriptivo")
        a = tablas["acf_residuos"]
        for serie, g in a[a.id_candidato == cid].groupby("serie"):
            axes[1, 1].plot(g.rezago, g.pearson, marker=".", label=serie)
        axes[1, 1].axhline(0, color="gray", lw=.5)
        axes[1, 1].set_title("ACF por distancia real en sesiones"); axes[1, 1].legend()
        an = tablas["residuos_anuales"]
        an = an[an.id_candidato == cid]
        axes[2, 0].plot(an.anio, an.de_residuo_ddof1, "o-")
        axes[2, 0].set_title("DE de residuos por año · bordes parciales")
        axes[2, 1].scatter(t.leverage, t.student_externo, s=5, alpha=.5)
        axes[2, 1].axhline(3, color="gray", lw=.5); axes[2, 1].axhline(-3, color="gray", lw=.5)
        axes[2, 1].set_xlabel("Leverage"); axes[2, 1].set_ylabel("Residuo studentizado externo")
        axes[2, 1].set_title("Influencia · escalas clásicas descriptivas")
        fig.suptitle(cid+" · MDA principal")
        fig.tight_layout(); guardar_figura(fig, f"residuos_{cid}.png", dpi=130); plt.close(fig)

    matriz = tablas["dependencia_contemporanea"].pivot(index="empresa_1", columns="empresa_2",
                                                       values="correlacion_residuos")
    matriz = matriz.reindex(index=empresas, columns=empresas)
    matriz = matriz.combine_first(matriz.T)
    np.fill_diagonal(matriz.values, 1.)
    fig, ax = plt.subplots(figsize=(7, 6))
    im = ax.imshow(matriz, vmin=-1, vmax=1, cmap="coolwarm")
    ax.set_xticks(np.arange(9), empresas, rotation=45); ax.set_yticks(np.arange(9), empresas)
    for i in range(9):
        for j in range(9):
            ax.text(j, i, f"{matriz.iloc[i,j]:.2f}", ha="center", va="center", fontsize=8)
    ax.set_title("Correlación contemporánea residual · fechas comunes por pareja")
    fig.colorbar(im, ax=ax); fig.tight_layout()
    guardar_figura(fig, "dependencia_contemporanea.png", dpi=160); plt.close(fig)
    return productos


def tabla_md(t, columnas):
    """Markdown sin dependencia opcional de tabulate."""
    filas = ["| "+" | ".join(columnas)+" |", "|"+"---|"*len(columnas)]
    for _, r in t.iterrows():
        filas.append("| "+" | ".join(f"{r[c]:.5g}" if isinstance(r[c], (float, np.floating))
                                     else str(r[c]) for c in columnas)+" |")
    return "\n".join(filas)


def reporte(tablas, validacion, out):
    f, w = tablas["contrastes_fisicos_holm"], tablas["wald_conjunto_holm"]
    signos = tablas["estabilidad"]
    dep = tablas["dependencia_contemporanea"]
    influencia = tablas["exclusiones_bloques"]
    fis = influencia[influencia.parametro.isin(["gamma_D", "gamma_A"])]
    diagnosticos = tablas["pruebas_residuos"]
    con_signo = signos[signos.cambios_signo_umbral > 0]
    nombres_cambian = ", ".join(con_signo.id_candidato+"/"+con_signo.parametro)
    rechazos = ", ".join(w.loc[w.p_holm < .05, "id_candidato"]) or "ninguna empresa"
    ex = f[(f.id_candidato == "EXC") & (f.parametro == "gamma_D")].iloc[0]
    rangos_coef = fis.groupby(["id_candidato", "parametro"]).estimacion.agg(["min", "max"]).reset_index()
    conteos_pruebas = diagnosticos.assign(marca=diagnosticos.p_diagnostico_asintotico < .05).groupby("prueba").marca.sum()
    texto = f"""# Estimación B3 · reporte consolidado local

21 de diciembre de 2026 (UTC−6). Base existente: 47,220 filas, nueve empresas,
7,185 intervalos únicos, muestra no balanceada. SPY ajustado único, rendimientos
logarítmicos porcentuales. Sin nuevas descargas ni reconstrucción de insumos.
Configuración congelada antes de estimar en cierre_previo.json y en el
procedimiento versionable docs/estimacion_b3.md; bloques elegidos sólo por Z².

## Resultado principal

MDA D100/A1000, MCO y HAC Bartlett L=5, corrección n/(n-p), distancias reales
de sesiones. Gamma en puntos porcentuales por 100 nT adicionales de exceso.
Son asociaciones condicionadas a SPY y a la otra bisagra. Los IC son marginales
95%, no intervalos simultáneos ajustados por Holm. Referencias asintóticas,
sin t/F ni normalidad exactas en muestras finitas.

{tabla_md(f, ['id_candidato','parametro','estimacion','error_estandar','ic95_inferior_marginal','ic95_superior_marginal','p_original','p_holm'])}

De los 18 contrastes físicos, {(f.p_original < .05).sum()} tienen p original <0.05
y {(f.p_holm < .05).sum()} rechazan tras Holm familiar 5%.

{tabla_md(w, ['id_candidato','wald','gl','p_original','p_holm'])}

La familia secundaria contiene nueve Wald conjuntos; {(w.p_holm < .05).sum()}
rechazan tras su ajuste Holm separado. No se cuentan empresas como tormentas
independientes. Holm permite dependencia entre pruebas bajo validez de cada p;
la aproximación HAC sigue dependiendo del soporte temporal efectivo.

La señal secundaria corresponde a {rechazos}. EXC/gamma_D estima
{ex.estimacion:.4f} pp por 100 nT, SE {ex.error_estandar:.4f}, IC marginal
[{ex.ic95_inferior_marginal:.4f}, {ex.ic95_superior_marginal:.4f}], p original
{ex.p_original:.5f} y p Holm individual {ex.p_holm:.5f}. Un rechazo conjunto con
dos parámetros puede coexistir con la ausencia de rechazos individuales bajo
una corrección de 18 pruebas: son hipótesis y familias diferentes. No permite
declarar retrospectivamente una de las pendientes como hallazgo confirmatorio.

Los coeficientes alpha/beta y físicos completos están en coeficientes_principales.csv.
Para una intensidad de 100 nT adicionales por encima del umbral, la diferencia
condicional estimada en pp es exactamente gamma (no exp(gamma)-1). Los valores,
su incertidumbre y la escala de residuos se presentan separadamente; no se fija
retrospectivamente un margen de equivalencia o relevancia económica.

## Muestra y ajuste descriptivo

{tabla_md(tablas['comparacion_modelos'], ['id_candidato','modelo','n','p','r2','r2_ajustado','rmse_descriptivo'])}

Cada modelo y sensibilidad conserva las mismas claves por empresa; muestra_modelos.csv
guarda N, fechas y huella de claves. R², RMSE y criterios gaussianos AIC/BIC son
descriptivos: su pseudoverosimilitud no modela la dependencia/heterocedasticidad.
No se selecciona un modelo por estos indicadores. MD/MA son complementarios.

## Estabilidad preespecificada

{tabla_md(signos, ['id_candidato','parametro','estimacion_principal','umbral_min','umbral_max','cambios_signo_umbral','se_hac5','razon_se_hac10','razon_se_hac20','razon_se_hc1'])}

La tabla de umbrales incluye coeficientes, SE, IC y p para los cuatro cambios de
un umbral, HAC5. sensibilidad_inferencia.csv contiene HC1/HAC5/HAC10/HAC20 para
MDA principal. Razones de SE no implican estabilidad sustantiva: deben leerse
junto con cambios de magnitud e intervalos. Todos son complementarios;
no se convierten los mejores resultados en hipótesis confirmatorias.

Cambian de signo frente al principal, en al menos un umbral: {nombres_cambian}.
La magnitud y precisión varían aun donde se conserva el signo.
Las razones SE(HAC10)/SE(HAC5) abarcan
{signos.razon_se_hac10.min():.3f}–{signos.razon_se_hac10.max():.3f}; HAC20/HAC5,
{signos.razon_se_hac20.min():.3f}–{signos.razon_se_hac20.max():.3f}; HC1/HAC5,
{signos.razon_se_hc1.min():.3f}–{signos.razon_se_hc1.max():.3f}. El ancho de banda
cambia SE/IC/p, sin cambiar los coeficientes MCO.

## Residuos e influencia

{tabla_md(tablas['resumen_residuos'], ['id_candidato','n','de_ddof1','asimetria','exceso_curtosis','q01','q99'])}

pruebas_residuos.csv informa Jarque–Bera, Koenker–BP, BG5 y ARCH5, con N auxiliar.
Las referencias chi² son aproximaciones diagnósticas con supuestos propios,
no pruebas robustas frente a toda dependencia. BG/ARCH exigen los cinco rezagos
observados. acf_residuos.csv guarda correlaciones de residuos y cuadrados a
distancia real 1–20 y conteos de pares. residuos_anuales.csv y las nueve figuras
presentan evolución/distribución, QQ, volatilidad y leverage-residuos.
residuos_influencia.csv conserva las 47,220 filas, ajustes, Cook, DFFITS y DFBETAS;
top_influencia.csv reúne diez observaciones por firma según Cook.
Los umbrales de influencia son marcas descriptivas con escalas clásicas,
sin justificar descartes. No se cambió ninguna observación principal.

Como señales auxiliares sin corrección múltiple, a 5%: Jarque–Bera marca
{conteos_pruebas['Jarque_Bera']}/9 empresas, Koenker–BP
{conteos_pruebas['Koenker_BP']}/9, BG5 {conteos_pruebas['BG5']}/9 y ARCH5
{conteos_pruebas['ARCH5']}/9. Las colas pesadas son generalizadas; el agrupamiento
de volatilidad y la dependencia temporal varían por empresa. Los gráficos anuales
y ACF complementan estas señales, sin convertirlas en hipótesis confirmatorias.

Correlaciones residuales contemporáneas entre empresas: rango
{dep.correlacion_residuos.min():.4f}–{dep.correlacion_residuos.max():.4f}, con
{dep.n_comun.min()}–{dep.n_comun.max()} fechas por pareja. La tabla y el mapa usan
fechas comunes por pareja, sin balancear. Esta dependencia limita cualquier
lectura de resultados como réplicas independientes; HAC por ecuación no estima
la covarianza transversal de todos los coeficientes.

Se hicieron {fis[['id_candidato','bloque_diagnostico']].drop_duplicates().shape[0]}
exclusiones individuales de bloques previamente seleccionados (54 selecciones,
unificadas cuando ambos índices identifican el mismo intervalo). La muestra
principal permanece completa. exclusiones_bloques.csv conserva coeficientes,
SE, IC, cambios y N; nunca se acumulan exclusiones.

{tabla_md(fis[fis.id_candidato.isin(['RTX','EXC'])], ['id_candidato','bloque_diagnostico','parametro','filas_excluidas','estimacion','delta_coef','error_estandar'])}

Rangos de coeficientes al excluir un bloque individual:

{tabla_md(rangos_coef, ['id_candidato','parametro','min','max'])}

RTX/EXC: 35 activaciones Dst, 26 bloques y sólo ocho Dst aisladas cada una;
AE 99/114 activaciones. Tres bloques acumulan ~72% de Z_D² y ~53%/~50% de
Z_A²; leverage previo máximo ~0.39. Con D200 sólo seis bloques y A1500 siete.
Todas sus observaciones físicas son recientes/provisionales/quick look. Mucho
rango algebraico y muchas sesiones inactivas no aportan más episodios físicos
independientes. Leer con especial cuidado signos, amplitud de IC y exclusiones.

## Interpretación, simplificaciones y alternativas

Ausencia de significancia no demuestra ausencia de efecto ni equivalencia.
Significancia no prueba causalidad, daño operativo o exogeneidad. HAC no corrige
endogeneidad, variables omitidas, quiebres, dependencia transversal de todos los
estimadores ni escasez de episodios independientes. Los residuos tampoco
validan exogeneidad ni imponen una especificación alternativa.

Se mantiene una proyección global con parámetros constantes por economía de
parámetros; puede ocultar cambios tecnológicos y financieros. SPY controla
parte del mercado y puede absorber respuesta geomagnética común. Dst/AE globales
y sus extremos omiten exposición local, secuencia y dosis; los intervalos largos
ofrecen más oportunidad de picos. Se conservan ajustes del proveedor y reservas
de calidad, recortes y selección documental; no se generaliza a empresas excluidas.
El registro de decisiones del HTML explica motivación, supuesto, alcance y costo
de futuras alternativas: índices locales/exposición, dosis/duración, dinámica,
factores sectoriales, subperiodos o modelos de cambio, sistemas/paneles e
identificación causal. Requerirían nuevos datos, soporte y reglas previas.

## Auditoría y reproducción

verificacion_numerica.csv documenta QR vs SVD, ortogonalidad de residuos,
simetría/PSD de cada covarianza y huellas de muestra. validacion_estandar.json
contrasta statsmodels sobre segmentos contiguos y HC1 sobre las muestras completas.
Las pruebas sintéticas independientes comparan HAC con suma doble de pares
irregulares y verifican que comprimir huecos cambia los pesos/resultados.
manifiesto_estimacion.json registra entorno, Git efectivo, fuentes y productos.
Permanecen íntegros {validacion['archivos_previos_intactos']} archivos preexistentes
y se contrastan {validacion['huellas_manifiestos_previos']} huellas de manifiestos anteriores.
Las 56 huellas de adquisición también son verificadas por las pruebas existentes.
La ejecución/validación final está en validacion_final.json y el notebook local.

Código: codigo/estimacion_b3.py, diagnosticos_estimacion_b3.py,
ejecutar_estimacion_b3.py y validar_estimacion_b3.py; plantilla:
codigo/06_estimacion_b3.ipynb. Véase docs/estimacion_b3.md para fórmulas completas.
El cierre previo y bloques se preservan entre reproducciones. No hay commits ni push.
"""
    path = out/"reporte_estimacion_b3.md"
    path.write_text(texto)
    return path


def ejecutar(destino=LOCAL):
    out = Path(destino)
    out.mkdir(parents=True, exist_ok=True)
    base, seleccion, previo = verificar_previo()
    coefs, ajustes, conjuntos, controles, muestras, covs, pares = [], [], [], [], [], [], []
    residuos, resumen, pruebas, acfs, exclusiones = [], [], [], [], []
    estandar = {}
    for cid, t in base.groupby("id_candidato", sort=True):
        t = t.reset_index(drop=True)
        clave = sha_bytes(t[cb.CLAVES].to_csv(index=False).encode())
        principal = None
        configuraciones = [(modelo, 100, 1000) for modelo in eb.MODELOS]
        configuraciones += [("MDA", d, a) for d, a in eb.SENSIBILIDADES]
        for modelo, d, a in configuraciones:
            etiqueta = f"D{d}_A{a}"
            info = {"id_candidato": cid, "modelo": modelo, "c_dst_nt": d, "c_ae_nt": a,
                    "configuracion": etiqueta}
            x, nombres = eb.diseno(t, modelo, d, a)
            fit = eb.mco(x, t.r_empresa_pct.to_numpy(), t.posicion_sesion.to_numpy())
            muestra = {**info, "n": len(t), "fecha_inicio": t.fecha_sesion.iloc[0],
                       "fecha_fin": t.fecha_sesion.iloc[-1], "sha256_claves": clave}
            muestras.append(muestra)
            ajustes.append({**info, **eb.ajuste_descriptivo(fit)})
            anchos = [5, 10, 20, 0] if modelo == "MDA" and (d, a) == eb.PRINCIPAL else [5]
            for ancho in anchos:
                nombre_cov = "HC1" if ancho == 0 else f"HAC{ancho}"
                meta = {**info, "covarianza": nombre_cov}
                v, control, pp = eb.covarianza(fit, ancho)
                coefs.extend([{**meta, **fila} for fila in eb.inferencia(fit.coef, v, nombres)])
                controles.append({**meta, **fit.validacion, **control})
                pares.extend([{**meta, **fila} for fila in pp])
                for i, ni in enumerate(nombres):
                    for j, nj in enumerate(nombres):
                        covs.append({**meta, "parametro_1": ni, "parametro_2": nj, "cov": v[i, j]})
                if modelo == "MDA":
                    conjuntos.append({**meta, **eb.wald(fit.coef, v)})
            if modelo == "MDA" and (d, a) == eb.PRINCIPAL:
                principal = fit
                estandar[cid] = contrastar_estandar(fit)
        nombres = eb.MODELOS["MDA"]
        rr = db.influencia(principal, nombres)
        rr.insert(0, "id_candidato", cid)
        rr.insert(1, "fecha_sesion", t.fecha_sesion)
        rr.insert(2, "posicion_sesion", t.posicion_sesion)
        rr["ajustado"] = principal.x@principal.coef
        residuos.append(rr)
        res, test, acf = db.diagnosticar(principal)
        resumen.append({"id_candidato": cid, **res})
        pruebas.append(test.assign(id_candidato=cid))
        acfs.append(acf.assign(id_candidato=cid))
        # Selección exclusivamente de X, sellada antes de estimar.
        bloques = seleccion[seleccion.id_candidato == cid]
        cierres = pd.to_datetime(t.cierre_utc, utc=True)
        for k, ((inicio, fin), g) in enumerate(bloques.groupby(["inicio_utc", "fin_utc"], sort=True)):
            retirar = (cierres > pd.Timestamp(inicio)) & (cierres <= pd.Timestamp(fin))
            eb.exigir(retirar.sum() == g.intervalos_activos.iloc[0], "Bloque no corresponde a sus filas")
            x = principal.x[~retirar]
            fit = eb.mco(x, principal.y[~retirar], principal.posiciones[~retirar])
            v, control, pp = eb.covarianza(fit, 5)
            meta = {"id_candidato": cid, "bloque_diagnostico": k, "inicio_utc": inicio,
                    "fin_utc": fin, "seleccionado_por": "|".join(sorted(g.regresor.unique())),
                    "filas_excluidas": int(retirar.sum()), "n_diagnostico": fit.n}
            for j, fila in enumerate(eb.inferencia(fit.coef, v, nombres)):
                exclusiones.append({**meta, **fila, "estimacion_principal": principal.coef[j],
                                    "delta_coef": fit.coef[j]-principal.coef[j]})
            controles.append({**meta, "modelo": "MDA_exclusion_diagnostica", "covarianza": "HAC5",
                              **fit.validacion, **control})
        print(f"{cid}: {len(t)} filas; ocho especificaciones y diagnósticos completados", flush=True)

    coefs = pd.DataFrame(coefs)
    mascara_principal = (coefs.modelo == "MDA") & (coefs.c_dst_nt == 100) & (coefs.c_ae_nt == 1000)
    principal = coefs[mascara_principal & (coefs.covarianza == "HAC5")].copy()
    fisicos = principal[principal.parametro.isin(["gamma_D", "gamma_A"])].copy()
    eb.exigir(len(fisicos) == 18, "Familia principal incompleta")
    fisicos["p_holm"] = eb.holm(fisicos.p_original)
    fisicos["rechazo_holm_005"] = fisicos.p_holm < .05
    conjuntos = pd.DataFrame(conjuntos)
    w = conjuntos[(conjuntos.c_dst_nt == 100) & (conjuntos.c_ae_nt == 1000)
                  & (conjuntos.covarianza == "HAC5")].copy()
    eb.exigir(len(w) == 9, "Familia secundaria incompleta")
    w["p_holm"] = eb.holm(w.p_original)
    w["rechazo_holm_005"] = w.p_holm < .05
    ajustes, muestras = pd.DataFrame(ajustes), pd.DataFrame(muestras)
    eb.exigir(muestras.groupby("id_candidato").sha256_claves.nunique().eq(1).all(), "Muestras distintas")
    rr = pd.concat(residuos, ignore_index=True)
    dep, _ = db.dependencia_contemporanea(rr)
    anuales = rr.assign(anio=pd.to_datetime(rr.fecha_sesion).dt.year).groupby(
        ["id_candidato", "anio"]).agg(n=("residuo", "size"), media_residuo=("residuo", "mean"),
                                      de_residuo_ddof1=("residuo", "std")).reset_index()
    umbrales = coefs[(coefs.modelo == "MDA") & ~mascara_principal].copy()
    sensibilidad = coefs[mascara_principal].copy()
    estabilidad = []
    for _, fila in fisicos.iterrows():
        u = umbrales[(umbrales.id_candidato == fila.id_candidato) & (umbrales.parametro == fila.parametro)]
        s = sensibilidad[(sensibilidad.id_candidato == fila.id_candidato)
                         & (sensibilidad.parametro == fila.parametro)].set_index("covarianza")
        estabilidad.append({"id_candidato": fila.id_candidato, "parametro": fila.parametro,
            "estimacion_principal": fila.estimacion, "umbral_min": u.estimacion.min(),
            "umbral_max": u.estimacion.max(),
            "cambios_signo_umbral": int((np.sign(u.estimacion) != np.sign(fila.estimacion)).sum()),
            "umbrales_ic_incluyen_cero": int(((u.ic95_inferior_marginal <= 0)
                                              & (u.ic95_superior_marginal >= 0)).sum()),
            "se_hac5": fila.error_estandar,
            **{f"razon_se_{c.lower()}": s.loc[c, "error_estandar"]/fila.error_estandar
               for c in ["HAC10", "HAC20", "HC1"]}})
    tablas = {"coeficientes_principales": principal, "contrastes_fisicos_holm": fisicos,
        "wald_conjunto_holm": w, "coeficientes_todos": coefs, "wald_complementarios": conjuntos,
        "comparacion_modelos": ajustes[(ajustes.c_dst_nt == 100) & (ajustes.c_ae_nt == 1000)],
        "ajuste_todas_configuraciones": ajustes, "muestra_modelos": muestras,
        "sensibilidad_umbrales": umbrales, "sensibilidad_inferencia": sensibilidad,
        "estabilidad": pd.DataFrame(estabilidad), "residuos_influencia": rr,
        "resumen_residuos": pd.DataFrame(resumen), "pruebas_residuos": pd.concat(pruebas),
        "acf_residuos": pd.concat(acfs), "residuos_anuales": anuales,
        "dependencia_contemporanea": dep, "exclusiones_bloques": pd.DataFrame(exclusiones),
        "top_influencia": rr.sort_values(["id_candidato", "cook"], ascending=[True, False]).groupby(
            "id_candidato", sort=False).head(10), "covarianzas": pd.DataFrame(covs),
        "pares_hac": pd.DataFrame(pares), "verificacion_numerica": pd.DataFrame(controles)}
    rutas_productos = escribir_tablas(tablas, out)
    guardar_json(out/"validacion_estandar.json", estandar)
    rutas_productos.extend(figuras(tablas, out))
    rutas_productos.append(reporte(tablas, previo, out))
    # Conservar el contrato histórico del manifiesto principal: esta selección
    # previa se audita también como fuente y no pertenece a las reproducciones.
    if out.resolve() == LOCAL.resolve():
        rutas_productos.append(out/"bloques_preseleccionados.csv")
    # Verificar conservación al finalizar, sin reconstruir ningún producto anterior.
    _, _, final = verificar_previo()
    fuentes = [Path(__file__), RAIZ/"codigo/estimacion_b3.py", RAIZ/"codigo/diagnosticos_estimacion_b3.py",
               RAIZ/"codigo/validar_estimacion_b3.py", RAIZ/"codigo/test_estimacion_b3.py",
               RAIZ/"codigo/06_estimacion_b3.ipynb", RAIZ/"entornos/requirements-estimacion-b3.txt",
               RAIZ/"docs/estimacion_b3.md", BASE, LOCAL/"cierre_previo.json",
               LOCAL/"bloques_preseleccionados.csv"]
    productos = inventariar_productos(out, rutas_productos)
    guardar_json(out/"manifiesto_estimacion.json", {
        "esquema": 1, "fecha": "2026-12-21 UTC-06:00",
        "commit_reproduccion": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=RAIZ, text=True).strip(),
        "git_status_efectivo": subprocess.check_output(["git", "status", "--short"], cwd=RAIZ, text=True),
        "python": platform.python_version(), "versiones": {m: version(m) for m in
            ["numpy", "scipy", "pandas", "matplotlib", "statsmodels", "nbformat", "nbclient"]},
        "fuentes_sha256": {str(p.relative_to(RAIZ)): sha(p) for p in fuentes},
        "productos_sha256": productos, "n": len(base), "n_empresas": 9,
        "ajustes_especificaciones": len(muestras), "familia_principal": 18,
        "familia_secundaria": 9, "modelos": list(eb.MODELOS), "principal": list(eb.PRINCIPAL),
        "sensibilidades": [list(c) for c in eb.SENSIBILIDADES], "hac": [5, 10, 20],
        "referencia_sin_autocorrelacion": "HC1", "distancia": "posicion_sesion original",
        "comparacion_estandar": estandar, "integridad_final": final,
        "descargas": False, "preprocesamientos_reconstruidos": False,
        "commits_creados": False, "push": False})
    print(f"Productos B3 en {out}", flush=True)
    return tablas


def sha_bytes(valor):
    return hashlib.sha256(valor).hexdigest()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--salida", type=Path, default=LOCAL)
    ejecutar(parser.parse_args().salida)
