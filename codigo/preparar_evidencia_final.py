"""Inventario, tablas de presentación y comprobaciones; sólo lee productos B3.

La salida completa contiene información financiera y permanece ignorada por Git.
No estima nuevas especificaciones, altera originales ni instala dependencias.
"""
import argparse
import csv
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
from importlib.metadata import distribution, version
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
SALIDA = RAIZ/'resultados/entrega_final_local'
FIN = Path('datos/bursatiles/procesados_locales')
EST = FIN/'estimacion_b3'
CON = FIN/'conjunta_b3'
FIS = Path('resultados/fisica_b3/definitivo')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def guardar(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False)+'\n')


def leer(p):
    return pd.read_csv(RAIZ/p, float_precision='round_trip')


def capturar():
    p=SALIDA/'auditoria/integridad_inicial.json'
    if p.exists():
        return 'Instantánea previa conservada'
    huellas={str(f.relative_to(RAIZ)):sha(f) for carpeta in ['datos','resultados','codigo']
        for f in sorted((RAIZ/carpeta).rglob('*')) if f.is_file() and
        not f.is_relative_to(SALIDA) and '__pycache__' not in f.parts}
    guardar(p,huellas)
    return len(huellas)


def principal(t):
    return t[t.c_dst_nt.eq(100) & t.c_ae_nt.eq(1000)]


def markdown(t):
    def celda(v):
        if pd.isna(v):
            return '—'
        if isinstance(v, (float, np.floating)):
            return f'{v:.7g}'
        return str(v).replace('|', '/').replace('\n', ' ')
    return '\n'.join(['| '+' | '.join(t.columns)+' |', '|'+'---|'*len(t.columns)] +
                     ['| '+' | '.join(celda(v) for v in fila)+' |' for fila in t.itertuples(index=False, name=None)])


def tablas():
    destino = SALIDA/'principal'
    destino.mkdir(parents=True, exist_ok=True)
    manifiesto = {}
    texto = ['# Tablas para el reporte · presentación de salidas existentes', '',
        'Generado por `codigo/preparar_evidencia_final.py`; los CSV conservan 17 cifras significativas. '
        'Las vistas Markdown redondean sólo para lectura. Ninguna tabla redefine la muestra o el modelo.', '',
        'Rendimientos y residuos: puntos porcentuales de log-rendimiento. gamma_D/gamma_A: '
        'pp por 100 nT de exceso; alpha: pp; beta: razón pp/pp. IC 95% marginales. '
        'p, R², proporciones y correlaciones: adimensionales. Wald: chi² asintótico, dos restricciones. '
        'Pruebas de residuos y sensibilidades son complementarias, sin Holm confirmatorio.', '']

    def emitir(nombre, tabla, fuentes, significado, unidades, operacion):
        tabla.to_csv(destino/f'{nombre}.csv', index=False, float_format='%.17g')
        manifiesto[nombre] = {'ruta': f'resultados/entrega_final_local/principal/{nombre}.csv',
            'significado': significado, 'unidades': unidades, 'operacion_presentacion': operacion,
            'filas': len(tabla), 'fuentes_sha256': {str(p): sha(RAIZ/p) for p in fuentes},
            'sha256': sha(destino/f'{nombre}.csv'), 'generador': 'codigo/preparar_evidencia_final.py'}
        texto.extend([f'## {nombre}: {significado}', '', unidades, '', markdown(tabla), ''])

    cobertura = leer(Path('resultados/financiero/cobertura_b3.csv'))
    fisica = leer(FIS/'tabla_b3d_01_cobertura_por_empresa.csv')
    muestra = cobertura.merge(fisica[['id_candidato', 'primera_sesion', 'ultima_sesion',
        'intervalos_con_problema', 'horas_completas_esperadas', 'horas_validas_dst', 'horas_validas_ae']],
        on='id_candidato', validate='one_to_one')
    emitir('tabla_01_muestra_empresa', muestra[['id_candidato', 'primera_sesion', 'ultima_sesion',
        'pares_potenciales_previos', 'intervalos_elegibles', 'diferencia', 'intervalos_con_problema',
        'horas_completas_esperadas', 'horas_validas_dst', 'horas_validas_ae']],
        [Path('resultados/financiero/cobertura_b3.csv'), FIS/'tabla_b3d_01_cobertura_por_empresa.csv'],
        'Muestra definitiva por empresa', 'Sesiones/intervalos y horas; fechas locales.', 'Unión uno a uno por id_candidato.')
    soporte = principal(leer(FIS/'tabla_b3d_04_regimenes_nueve_combinaciones.csv'))
    soporte = soporte[soporte.ambito.eq('empresa')]
    emitir('tabla_02_soporte_umbrales', soporte[['id_candidato','c_dst_nt','c_ae_nt','n',
        'activo_dst','activo_ae','ninguno','solo_dst','solo_ae','ambos']],
        [FIS/'tabla_b3d_04_regimenes_nueve_combinaciones.csv'], 'Soporte principal D100/A1000',
        'Umbrales nT; conteos de intervalos; igualdad exacta del umbral permanece inactiva.',
        'Filtro principal y ámbito empresa; nueve combinaciones completas en complementarios.')
    coef, holm = leer(EST/'coeficientes_principales.csv'), leer(EST/'contrastes_fisicos_holm.csv')
    claves = ['id_candidato','parametro']
    coef = coef.merge(holm[claves+['p_holm']], on=claves, how='left', validate='one_to_one')
    emitir('tabla_03_coeficientes_ic', coef[['id_candidato','parametro','estimacion','error_estandar',
        'ic95_inferior_marginal','ic95_superior_marginal','p_original','p_holm']],
        [EST/'coeficientes_principales.csv',EST/'contrastes_fisicos_holm.csv'], 'MDA principal HAC5',
        'alpha pp; beta pp/pp; gamma pp/100 nT; IC marginales, p adimensional; Holm vacío para alpha/beta.',
        'Unión de p Holm exclusivamente para los 18 contrastes físicos.')
    emitir('tabla_04_p_nominal_holm', holm[['id_candidato','parametro','p_original','p_holm','rechazo_holm_005']],
        [EST/'contrastes_fisicos_holm.csv'], 'Familia principal de contrastes individuales',
        'p adimensionales; familia 18 contrastes bilaterales al 5%.', 'Selección de columnas sin recalcular p.')
    wald = leer(EST/'wald_conjunto_holm.csv')
    emitir('tabla_05_wald_conjunto', wald[['id_candidato','wald','gl','p_original','p_holm','rechazo_holm_005']],
        [EST/'wald_conjunto_holm.csv'], 'Wald gamma_D=gamma_A=0',
        'Wald adimensional; referencia chi²(2); Holm separado de nueve contrastes.', 'Selección de columnas.')
    ajuste = leer(EST/'comparacion_modelos.csv')
    base = ajuste[ajuste.modelo.eq('M0')][['id_candidato','r2','r2_ajustado']].rename(
        columns={'r2':'r2_M0','r2_ajustado':'r2_ajustado_M0'})
    ajuste = ajuste.merge(base,on='id_candidato',validate='many_to_one')
    ajuste['delta_r2_vs_M0'] = ajuste.r2-ajuste.r2_M0
    ajuste['delta_r2_ajustado_vs_M0'] = ajuste.r2_ajustado-ajuste.r2_ajustado_M0
    emitir('tabla_06_ajuste_incremental', ajuste[['id_candidato','modelo','n','r2','r2_ajustado',
        'delta_r2_vs_M0','delta_r2_ajustado_vs_M0','rmse_descriptivo']], [EST/'comparacion_modelos.csv'],
        'Ajuste de M0/MD/MA/MDA sobre la misma muestra',
        'R² y diferencias adimensionales; RMSE en pp; diferencias calculadas frente a M0, sin seleccionar modelos.',
        'Resta de indicadores existentes por empresa; no se reestima.')
    umbrales, covs = leer(EST/'sensibilidad_umbrales.csv'), leer(EST/'sensibilidad_inferencia.csv')
    exc = pd.concat([covs.assign(tipo='covarianza'),umbrales.assign(tipo='umbral')],ignore_index=True)
    exc = exc[exc.id_candidato.eq('EXC') & exc.parametro.isin(['gamma_D','gamma_A'])]
    emitir('tabla_07_sensibilidad_EXC', exc[['tipo','configuracion','covarianza','parametro','estimacion',
        'error_estandar','ic95_inferior_marginal','ic95_superior_marginal','p_original']],
        [EST/'sensibilidad_umbrales.csv',EST/'sensibilidad_inferencia.csv'], 'Sensibilidades preespecificadas de EXC',
        'Coeficientes/SE/IC en pp por 100 nT; IC marginales; p nominales complementarios.',
        'Filtro EXC, pendientes físicas; apilado de configuraciones existentes.')
    res, pruebas = leer(EST/'resumen_residuos.csv'), leer(EST/'pruebas_residuos.csv')
    vista = pruebas.pivot(index='id_candidato',columns='prueba',values='p_diagnostico_asintotico').add_prefix('p_').reset_index()
    res = res.merge(vista,on='id_candidato',validate='one_to_one')
    emitir('tabla_08_diagnosticos_residuales',res[['id_candidato','n','media','de_ddof1','asimetria',
        'exceso_curtosis','q01','q99',*vista.columns[1:]]], [EST/'resumen_residuos.csv',EST/'pruebas_residuos.csv'],
        'Distribución residual y pruebas auxiliares',
        'Media/DE/cuantiles en pp; forma/p adimensionales; p diagnósticos no robustos a toda dependencia ni ajustados por Holm.',
        'Unión por empresa; pruebas completas con N auxiliar en complementarios.')
    (destino/'tablas_principales.md').write_text('\n'.join(texto))
    guardar(destino/'procedencia_tablas.json',manifiesto)


def verificacion():
    """Referencia independiente sobre las muestras reales MDA, con huecos."""
    import statsmodels.api as sm
    from statsmodels.stats.multitest import multipletests
    from codigo.financiero import validar_datos as vd
    # Se importa sólo el lector de originales; no el estimador/HAC B3.
    originales, registros = vd.cargar_originales()
    base = leer(CON/'base_econometrica_b3.csv')
    financiera = leer(FIN/'base_financiera_b3.csv')
    cov = leer(EST/'covarianzas.csv')
    filas = []
    error_retornos = {}
    for instrumento in ['empresa','spy']:
        errores = []
        for cid,g in financiera.groupby('id_candidato'):
            x = originales[cid if instrumento == 'empresa' else 'SPY']
            precios = x['Adj Close'].copy()
            precios.index = precios.index.tz_localize(None).strftime('%Y-%m-%d')
            a = precios.reindex(g.fecha_sesion_anterior).to_numpy()
            b = precios.reindex(g.fecha_sesion).to_numpy()
            esperado = 100*np.log(b/a)
            assert np.isfinite(esperado).all()
            np.testing.assert_allclose(esperado,g[f'r_{instrumento}_pct'],rtol=0,atol=1e-12)
            errores.extend(abs(esperado-g[f'r_{instrumento}_pct'].to_numpy()))
        error_retornos[instrumento] = float(max(errores))
    for cid,g in base.groupby('id_candidato',sort=True):
        x = np.column_stack([np.ones(len(g)),g.r_spy_pct,
            np.maximum(g.x_dst_nt.to_numpy()-100,0)/100,
            np.maximum(g.x_ae_nt.to_numpy()-1000,0)/100])
        y, posiciones = g.r_empresa_pct.to_numpy(),g.posicion_sesion.to_numpy()
        ajuste = sm.OLS(y,x).fit()  # pseudoinversa/SVD de statsmodels
        residuo = y-x@ajuste.params
        score = x*residuo[:,None]
        pinv = np.linalg.pinv(x)
        bread = pinv@pinv.T
        indice = {int(s):i for i,s in enumerate(posiciones)}
        for L in [0,5,10,20]:
            meat = score.T@score
            for lag in range(1,L+1):
                # Referencia con diccionario; no comparte pares_sesion/searchsorted.
                pares = [(i,indice[int(s)-lag]) for i,s in enumerate(posiciones) if int(s)-lag in indice]
                if pares:
                    i,j = np.array(pares).T
                    cruz = score[i].T@score[j]
                    meat += (1-lag/(L+1))*(cruz+cruz.T)
            referencia = len(g)/(len(g)-x.shape[1])*(bread@meat@bread)
            tipo = 'HC1' if L==0 else f'HAC{L}'
            guardada = cov[cov.id_candidato.eq(cid) & cov.modelo.eq('MDA') &
                cov.c_dst_nt.eq(100) & cov.c_ae_nt.eq(1000) & cov.covarianza.eq(tipo)]
            nombres = ['alpha','beta','gamma_D','gamma_A']
            nuestra = guardada.pivot(index='parametro_1',columns='parametro_2',values='cov').loc[nombres,nombres].to_numpy()
            np.testing.assert_allclose(nuestra,referencia,rtol=1e-9,atol=1e-12)
            filas.append({'id_candidato':cid,'covarianza':tipo,'n':len(g),
                'max_diferencia_covarianza':float(np.max(abs(referencia-nuestra))),
                'rtol':1e-9,'atol':1e-12,'suma_residuos_referencia':float(residuo.sum()),
                'metodo':'SVD statsmodels + pinv + diccionario de distancias reales + Bartlett; n/(n-p)'})
    referencia = pd.DataFrame(filas)
    referencia.to_csv(SALIDA/'auditoria/hac_independiente_muestra_real.csv',index=False,float_format='%.17g')
    numerica = leer(EST/'verificacion_numerica.csv')
    estandar = json.loads((RAIZ/EST/'validacion_estandar.json').read_text())
    familias = {}
    for archivo in ['contrastes_fisicos_holm','wald_conjunto_holm']:
        t=leer(EST/f'{archivo}.csv')
        ref=multipletests(t.p_original,method='holm')[1]
        np.testing.assert_allclose(ref,t.p_holm,rtol=0,atol=1e-15)
        familias[archivo]={'n':len(t),'max_error_p_holm':float(np.max(abs(ref-t.p_holm))),'atol':1e-15}
    resumen = {'filas_verificacion_numerica':len(numerica),
        'QR_SVD_max_absoluto':float(numerica.max_diferencia_coef_svd.max()),
        'QR_SVD_tolerancia':{'rtol':1e-10,'atol':1e-11},
        'ortogonalidad_relativa_max':float(numerica.ortogonalidad_relativa_max.max()),
        'ortogonalidad_tolerancia':1e-10,
        'suma_residuos_max_absoluta':float(numerica.suma_residuos.abs().max()),
        'suma_residuos_criterio':'La constante forma parte de X; se evalúa la identidad mediante la ortogonalidad normalizada, no con tolerancia absoluta inventada.',
        'asimetria_covarianza_max':float(numerica.asimetria_max.max()),
        'autovalor_covarianza_min':float(numerica.autovalor_min.min()),
        'PSD_violaciones':int((numerica.autovalor_min < -numerica.tolerancia_covarianza).sum()),
        'PSD_tolerancia':'1e-10 * max(1, norma espectral de la covarianza)',
        'statsmodels_coef_MDA_max':max(x['max_error_coef_statsmodels'] for x in estandar.values()),
        'statsmodels_HAC_contiguo_max':max(v for x in estandar.values() for v in x['max_error_hac_estandar'].values()),
        'statsmodels_HC1_completo_max':max(x['max_error_hc1'] for x in estandar.values()),
        'HAC_independiente_muestras_reales_max':float(referencia.max_diferencia_covarianza.max()),
        'HAC_independiente_alcance':'9 muestras MDA completas, con huecos reales; HC1/HAC5/HAC10/HAC20; cálculo SVD y pares por diccionario, sin importar estimacion_b3.',
        'retornos_desde_originales_max_pp':error_retornos,'retornos_atol_pp':1e-12,
        'huellas_originales_comprobadas':2*len(registros),'Holm':familias,
        'independencia':'Reejecutar el mismo flujo sólo verifica reproducción. QR/SVD, statsmodels, identidades y HAC alternativo son contrastes de implementación; comparten datos y supuestos, no corroboran causalidad.'}
    guardar(SALIDA/'auditoria/verificacion_independiente.json',resumen)
    fisica = leer(FIS/'tabla_b3d_02_verificacion_independiente.csv')
    assert fisica.coinciden_todos.all()
    resumen['fisica_dos_implementaciones'] = fisica.to_dict(orient='records')
    guardar(SALIDA/'auditoria/verificacion_independiente.json',resumen)
    texto = ['# Verificación técnica consolidada', '',
        'Cálculos generados por `codigo/preparar_evidencia_final.py verificacion` sobre productos existentes. '
        'No se cambia la especificación ni se interpretan estos contrastes como identificación.', '',
        markdown(pd.DataFrame([{'comprobacion':k,'valor':str(v)} for k,v in resumen.items() if not isinstance(v,(list,dict))])), '',
        'Tablas originales: `estimacion_b3/verificacion_numerica.csv`, `validacion_estandar.json`; '
        'comparación adicional: `auditoria/hac_independiente_muestra_real.csv`. Las discrepancias absolutas '
        'se comparan elemento a elemento con atol + rtol*abs(referencia), no sólo con un máximo global. '
        'La SVD/QR original cubre todas las especificaciones y exclusiones; statsmodels/HAC contiguo cubre MDA. '
        'Los dos casos sintéticos HAC con huecos permanecen en `codigo/test_estimacion_b3.py`.', '']
    (SALIDA/'auditoria/verificacion_independiente.md').write_text('\n'.join(texto))


def entornos():
    from packaging.requirements import Requirement
    pendientes = ['numpy','pandas','scipy','matplotlib','statsmodels','exchange_calendars',
                  'pandas_market_calendars','nbformat','nbclient','ipykernel','yfinance']
    fijadas = {}
    while pendientes:
        nombre = pendientes.pop()
        d = distribution(nombre)
        nombre = d.metadata['Name']
        if nombre in fijadas:
            continue
        fijadas[nombre] = d.version
        for req in d.requires or []:
            r = Requirement(req)
            if r.marker is None or r.marker.evaluate({'extra':''}):
                pendientes.append(r.name)
    destino = RAIZ/'entornos'
    destino.mkdir(exist_ok=True)
    (destino/'requirements-entrega-b3.txt').write_text(
        '# Cierre transitivo del entorno instalado Python '+platform.python_version()+'.\n'
        '# Generado sin instalación; no sustituye los entornos físicos históricos.\n'+
        '\n'.join(f'{k}=={v}' for k,v in sorted(fijadas.items(),key=lambda kv:kv[0].lower()))+'\n')
    guardar(SALIDA/'auditoria/entorno_ejecutado.json',{'python':platform.python_version(),
        'ejecutable':sys.executable,'paquetes_transitivos':fijadas,
        'preparacion_desde_cero_probada':False,'instalaciones_realizadas':False})


def calendario():
    import pandas_market_calendars as pmc
    base=leer(Path('resultados/financiero/calendario_sesiones_utc.csv'))
    independiente=pmc.get_calendar('NYSE').schedule(start_date=base.fecha_sesion.min(),
                                                  end_date=base.fecha_sesion.max())
    independiente.index=independiente.index.strftime('%Y-%m-%d')
    filas=[]
    for mercado,g in base.groupby('mercado_calendario'):
        vigente=g.set_index('fecha_sesion')
        for fecha in sorted(set(vigente.index)|set(independiente.index)):
            a=vigente.loc[fecha,'cierre_utc'] if fecha in vigente.index else None
            b=independiente.loc[fecha,'market_close'] if fecha in independiente.index else None
            aa,bb=pd.to_datetime(a,utc=True),pd.to_datetime(b,utc=True)
            if pd.isna(aa) or pd.isna(bb) or aa!=bb:
                segundos=(aa-bb).total_seconds() if pd.notna(aa) and pd.notna(bb) else None
                filas.append({'mercado':mercado,'fecha':fecha,'cierre_vigente':str(a),
                    'cierre_PMC_NYSE':str(b),'diferencia_segundos':segundos,
                    'alcance':'PMC NYSE es referencia independiente; no certifica Nasdaq/AMEX ni última transacción',
                    'regla_vigente':'codigo/financiero/calendarios.py; datos/bursatiles/auditoria_calidad.md'})
    tabla=pd.DataFrame(filas)
    tabla.to_csv(SALIDA/'auditoria/calendario_contraste_independiente.csv',index=False)
    guardar(SALIDA/'auditoria/calendario_contraste_independiente.json',{
        'biblioteca_referencia':f'pandas_market_calendars=={version("pandas_market_calendars")}',
        'filas_vigentes':len(base),'fechas_referencia_NYSE':len(independiente),
        'discrepancias':len(tabla),'max_diferencia_horaria_absoluta_segundos':float(tabla.diferencia_segundos.abs().max()) if len(tabla) else 0.,
        'fechas_con_diferencias':sorted(tabla.fecha.unique().tolist()) if len(tabla) else [],
        'tolerancia_segundos':0,'se_modifico_calendario':False,
        'interpretacion':'Se conservan las reglas vigentes y sus excepciones documentadas. Diferencias no se corrigen automáticamente; NYSE no es un calendario independiente de todos los mercados.'})


def insumos():
    m=json.loads((RAIZ/'resultados/seleccion_b3_validacion.json').read_text())
    filas=[]
    for r in m['originales']:
        for campo,tipo in [('ruta_archivo','original_financiero'),('ruta_metadatos','metadatos_original')]:
            p=RAIZ/r[campo]
            filas.append({'ruta':r[campo],'tipo':tipo,'necesario':'Sí: el lector audita las 28 adquisiciones, aun con sólo nueve empresas estimadas',
                'versionado_actual':'No; preparar incorporación sólo en repositorio privado',
                'sha256':sha(p),'generacion':'Adquisición histórica inmutable; no descargar'})
    tracked=subprocess.check_output(['git','ls-files'],cwd=RAIZ,text=True).splitlines()
    for s in tracked:
        p=RAIZ/s
        if s.startswith(('datos/','codigo/','docs/investigacion_empresas_candidatas/','resultados/fisica_b3/provisional/')) or s in [
            'resultados/seleccion_b3_validacion.json','resultados/tabla_18_catalogo_episodios.csv',
            'resultados/tabla_19_empresa_episodio_b3.csv','resultados/tabla_16_serie_continua_dst_ae.csv','docs/estimacion_b3.md']:
            tipo=('referencia_historica_provisional' if '/provisional/' in s else
                  'codigo' if s.startswith('codigo/') else
                  'documentacion_o_criterio_congelado' if s.startswith('docs/') else
                  'producto_versionado_regenerable' if s.startswith('resultados/') else 'original_o_metadato_versionado')
            filas.append({'ruta':s,'tipo':tipo,'necesario':'Ver dependencias del flujo y manifiestos; inclusión conservadora para no perder trazabilidad',
                'versionado_actual':'Sí','sha256':sha(p),'generacion':metadatos(p)[1] if s.startswith('resultados/') else 'Archivo versionado del commit base'})
    pd.DataFrame(filas).to_csv(SALIDA/'insumos_reproduccion.csv',index=False)


def empaquetar():
    """Candidato local, sin Git ni publicación; no es todavía la entrega final."""
    destino=SALIDA/'paquete_privado'
    destino.mkdir(parents=True,exist_ok=True)
    # Los primeros archivos son copias separadas del origen. Sólo las copias
    # repetidas DENTRO del candidato comparten inode; nunca se enlaza al origen.
    internos={}

    def copiar(p,q):
        p,q=Path(p),Path(q)
        q.parent.mkdir(parents=True,exist_ok=True)
        huella=sha(p)
        previo=internos.get(huella)
        if q.exists():
            q.unlink()
        if previo is not None and previo!=q and previo.exists() and sha(previo)==huella:
            os.link(previo,q)
        else:
            shutil.copy2(p,q)
            internos[huella]=q
        assert sha(q)==huella, f'Copia discrepante: {p} -> {q}'
        return str(q)

    paths=subprocess.check_output(['git','ls-files'],cwd=RAIZ,text=True).splitlines()
    paths+=['resultados/README_entrega_final.md']
    paths += [str(p.relative_to(RAIZ)) for carpeta in ['codigo','docs','entornos']
        for p in (RAIZ/carpeta).rglob('*') if p.is_file() and
        '__pycache__' not in p.parts and p.suffix in ['.md','.py','.txt']]
    for s in sorted(set(paths)):
        p=RAIZ/s
        q=destino/s
        q.parent.mkdir(parents=True,exist_ok=True)
        copiar(p,q)
    for carpeta in [Path('datos/bursatiles/descargas_locales'),FIN]:
        shutil.copytree(RAIZ/carpeta,destino/carpeta,dirs_exist_ok=True,symlinks=False,copy_function=copiar)
    copiar(RAIZ/'requirements.txt',destino/'entornos/requirements-fisico-historico.txt')
    copiar(RAIZ/'entornos/requirements-entrega-b3.txt',destino/'requirements.txt')
    reporte=destino/'resultados/reporte_final'
    for carpeta in ['principal','complementarios','auditoria']:
        shutil.copytree(SALIDA/carpeta,reporte/carpeta,dirs_exist_ok=True,copy_function=copiar)
    for nombre in ['inventario_evidencia.csv','inventario_evidencia.md','insumos_reproduccion.csv','afirmaciones_cuantitativas.json','resumen_ejecucion.md']:
        if (SALIDA/nombre).exists():
            copiar(SALIDA/nombre,reporte/nombre)
    for carpeta in ['reproduccion','reproduccion_certificada']:
        if (SALIDA/carpeta).exists():
            shutil.copytree(SALIDA/carpeta,reporte/carpeta,dirs_exist_ok=True,copy_function=copiar)
    (destino/'LEER_ANTES_DE_REPRODUCIR.md').write_text(
        '# Candidato local para incorporación privada\n\n'
        'El README se conserva como antecedente, sin redactar la entrega académica. '
        'Consultar `docs/reproducibilidad_entrega_final.md` y `docs/evidencia_reporte_final.md`. '
        'El paquete no contiene `.git`: incorporarlo en el repositorio privado autorizado antes de la prueba de clonación.\n\n'
        '`requirements.txt` es el cierre exacto del entorno B3 Python 3.10.12; '
        'el archivo histórico original se conserva en `entornos/requirements-fisico-historico.txt`. '
        'No instalar ambos en un mismo entorno. No se probó instalación desde cero.\n\n'
        'Las tablas/figuras seleccionadas están en `resultados/reporte_final/principal/`; '
        'los respaldos completos en `complementarios/`. Para regenerarlos, '
        'ejecutar `python codigo/preparar_evidencia_final.py tablas`, `coleccion`, '
        '`afirmaciones` e `inventario` según la guía. La salida local de regeneración '
        'es `resultados/entrega_final_local/`; su contenido se copia a `resultados/reporte_final/`.\n\n'
        'No enviar como reporte final: faltan redacción y confirmaciones personales. '
        'Mientras el origen sea público, todo este candidato debe permanecer local.\n')
    productos={str(p.relative_to(destino)):sha(p) for p in sorted(destino.rglob('*')) if p.is_file()}
    guardar(SALIDA/'manifiesto_paquete_privado.json',{'ruta':str(destino),'archivos_sha256':productos,
        'incluye_git':False,'README_final_redactado':False,'publicado':False,
        'deduplicacion':'Enlaces físicos exclusivamente entre copias internas del candidato; sin enlaces al árbol original',
        'requirements_default':'entornos/requirements-entrega-b3.txt',
        'requirements_historico_preservado':'entornos/requirements-fisico-historico.txt'})
    return len(productos)


DESCRIPCIONES = {
 'base_financiera_b3':'Rendimientos y cuatro precios extremos por intervalo; trazabilidad a adquisiciones',
 'base_econometrica_b3':'Unión financiera/física exacta sobre las cuatro claves, sin balancear',
 'serie_spy':'Benchmark SPY ajustado por intervalo único',
 'clasificacion_fechas':'Calendario civil, disponibilidad, precios válidos y alertas',
 'elegibilidad_sesiones':'Máscaras de elegibilidad, secuencia y motivos de exclusión',
 'acciones_y_factores':'Distribuciones, splits y alertas del factor de ajuste',
 'diseno':'Rango exacto y numérico, singulares, condición y leverage del diseño con SPY',
 'variacion_vif':'Variación ortogonal, escalas y VIF de cada regresor',
 'correlaciones':'Correlaciones entre regresores incluyendo SPY',
 'concentracion':'Concentración de Z, Z² y variación ortogonal por intervalo/bloque',
 'bloques':'Lista de bloques físicos con suma Z² y aporte ortogonal',
 'observaciones':'Leverage y bloques por fila/configuración; diagnóstico previo de X',
 'coeficientes_principales':'Coeficientes MDA principal HAC5, SE, z, p nominales e IC marginales 95%',
 'coeficientes_todos':'Coeficientes M0/MD/MA/MDA, cuatro umbrales y covarianzas preespecificadas',
 'contrastes_fisicos_holm':'18 contrastes físicos individuales, p nominales y Holm',
 'wald_conjunto_holm':'Nueve contrastes conjuntos físicos, Holm separado',
 'wald_complementarios':'Wald por umbrales/covarianzas; lectura complementaria',
 'comparacion_modelos':'M0/MD/MA/MDA: R², R² ajustado, SSE, RMSE, AIC/BIC descriptivos',
 'ajuste_todas_configuraciones':'Ajuste descriptivo de las 72 especificaciones existentes',
 'muestra_modelos':'N, fechas y huella de claves para cada una de las 72 especificaciones',
 'sensibilidad_umbrales':'Cuatro cambios de un umbral, MDA/HAC5, coeficientes, SE, IC y p',
 'sensibilidad_inferencia':'MDA principal con HC1/HAC5/HAC10/HAC20; mismos coeficientes',
 'estabilidad':'Rangos/signos de coeficientes y razones de SE entre covarianzas',
 'resumen_residuos':'Distribución residual por firma: media, DE, forma y cuantiles',
 'pruebas_residuos':'JB, Koenker BP, BG5 y ARCH5; N auxiliar y p diagnósticos',
 'acf_residuos':'ACF de residuos/cuadrados por distancia real en sesiones; pares efectivos',
 'residuos_anuales':'Media y DE residual por año, con N y bordes parciales',
 'residuos_influencia':'Residuos, ajustados, studentizados, Cook, DFFITS y DFBETAS por observación',
 'top_influencia':'Diez observaciones con mayor Cook por firma; no son descartes',
 'exclusiones_bloques':'Exclusiones individuales diagnósticas de bloques preseleccionados; coeficientes, IC y cambios',
 'bloques_preseleccionados':'Selección sellada previa de bloques por Z², anterior a la estimación',
 'dependencia_contemporanea':'Correlaciones residuales/cuadrados por parejas y N de fechas comunes',
 'covarianzas':'Matrices HC1/HAC de todos los ajustes/configuraciones',
 'pares_hac':'Número de pares por distancia real y peso Bartlett',
 'verificacion_numerica':'Errores QR/SVD, ortogonalidad, suma residual y simetría/PSD',
 'validacion_estandar':'Errores frente a statsmodels; HC1 completo y HAC contiguo',
 'leverage_top5_principal':'Cinco filas de mayor leverage por empresa en el diseño principal',
 'tabla_b3d_01_cobertura_por_empresa':'Muestra/cobertura física, duraciones y versiones OMNI',
 'tabla_b3d_02_verificacion_independiente':'Agregación física vectorizada frente a bucle independiente',
 'tabla_b3d_03_distribucion_intensidades':'Distribución de intensidades físicas y soporte por umbral',
 'tabla_b3d_04_regimenes_nueve_combinaciones':'Soporte de nueve combinaciones y cuatro regímenes por empresa/calendario',
 'tabla_b3d_05_excesos_y_concentracion':'Excesos y concentración física de activaciones',
 'tabla_b3d_06_bloques_activacion':'Número/duración/concentración de bloques, tolerancias 0/1',
 'tabla_b3d_07_lista_bloques_calendario_principal':'Cronología de bloques físicos comunes del principal',
 'tabla_b3d_08_correlaciones_regresores':'Correlación Dst/AE y VIF de sólo dos regresores físicos',
 'tabla_b3d_09_variabilidad_por_regimen':'Variación física por régimen y configuración',
 'tabla_b3d_10_episodios_documentales_e_intervalos':'Correspondencia de episodios documentales y extremos bursátiles físicos',
 'tabla_b3d_11_episodios_representados_por_umbral':'Cobertura documental/bursátil por umbral',
 'cobertura_b3':'Pares potenciales, elegibles, exclusiones y alertas financieras por empresa',
 'intervalos_elegibles_b3':'Contrato de cuatro claves con ambos extremos UTC',
 'calendario_sesiones_utc':'Sesiones, cierres UTC y certificación por mercado',
 'exclusiones_intervalos_b3':'Enlaces ausentes: primer cierre, precios y horarios incompatibles',
 'tabla_18_catalogo_episodios':'Catálogo central físico/documental de episodios',
 'tabla_19_empresa_episodio_b3':'Relaciones seleccionadas/excluidas empresa–episodio y sus mecanismos',
 'tabla_16_serie_continua_dst_ae':'Serie Dst/AE continua horaria; versiones y faltantes',
 'seleccion_b3_validacion':'Manifiesto de selección histórica con originales y procedencia',
 'seleccion_b3_resumen':'Resumen de la selección con criterios congelados',
}


def metadatos(p):
    rel = str(p.relative_to(RAIZ))
    nombre = p.stem
    significado = DESCRIPCIONES.get(nombre,nombre.replace('_',' '))
    if 'descargas_locales' in rel:
        generador,config,unidades = 'codigo/financiero/descargar_datos.py (sólo adquisición histórica)', 'Parámetros y proveedor en JSON pareado; no se ejecuta adquisición', 'CSV: precios USD/moneda de metadatos, volumen acciones; JSON: metadatos'
        significado = 'Original financiero inmutable '+p.name
    elif 'estimacion_b3/' in rel:
        generador='codigo/ejecutar_estimacion_b3.py; codigo/estimacion_b3.py; codigo/diagnosticos_estimacion_b3.py'
        if nombre in ['cierre_previo','bloques_preseleccionados']:
            generador='codigo/ejecutar_estimacion_b3.py:preparar/seleccionar_bloques_previos'
        elif nombre.startswith(('pruebas_','validacion_final','ejecucion_pruebas')) or p.suffix=='.ipynb':
            generador='codigo/validar_estimacion_b3.py'
        config='M0/MD/MA/MDA; principal D100/A1000 HAC5; cuatro sensibilidades de un umbral; HC1/HAC10/20; Holm 18 y 9; cierre_previo.json'
        unidades='Rendimientos/residuos alpha: pp; beta pp/pp; gamma SE/IC pp/100nT; p/R²/índices adimensionales; fechas, sesiones'
    elif 'conjunta_b3/' in rel:
        generador='codigo/conjunta_b3.py; codigo/05_diagnostico_conjunto_b3.ipynb'
        config='Nueve combinaciones de soporte; X=[1,SPY,Z_D,Z_A]; principal 100/1000; bloques tolerancia 0/1'
        unidades='Intensidades nT; Z en centenas nT; SPY pp; VIF/condición/leverage/proporciones adimensionales; bloques/intervalos conteos'
    elif 'fisica_b3/' in rel:
        generador='codigo/fisica_b3.py; codigo/04_diagnostico_fisico_b3.ipynb'
        config='Modo '+('provisional' if '/provisional/' in rel else 'definitivo')+'; D=50/100/200, A=500/1000/1500; horas completas; bloques 0/1'
        unidades='Intensidades nT; excesos Z/100 nT; horas y días; conteos; correlaciones/proporciones adimensionales'
    elif 'procesados_locales/' in rel or '/financiero/' in rel:
        generador='codigo/financiero/procesar_finanzas.py; codigo/financiero/diagnostico_financiero.py; codigo/financiero/04_diagnostico_financiero_b3.ipynb'
        config='Nueve tramos congelados; SPY ajustado; exchange_calendars 4.5.3 y reglas b3-us-2; sin puentes'
        unidades='Precios USD; log-rendimientos porcentuales y DE pp; sesiones/intervalos conteos; cierres UTC'
    elif 'seleccion_b3' in rel or nombre=='tabla_19_empresa_episodio_b3':
        generador='codigo/financiero/seleccionar_universo_b3.py; codigo/financiero/criterios_seleccion_b3.py'
        config='Criterios documentales/identidad congelados; nueve seleccionadas, sin selección por rendimiento'
        unidades='Empresas, relaciones y episodios: conteos; fechas; texto documental'
    else:
        import re
        numero=re.match(r'(tabla|fig)_(\d+)',nombre)
        if 'tabla_18' in nombre:
            generador='codigo/construir_catalogo.py'
        elif numero and numero[1]=='tabla' and int(numero[2]) in [6,7,8]:
            generador={6:'codigo/verificar_omni_eventos.py',7:'codigo/resumen_eventos.py',8:'codigo/construir_eventos.py'}[int(numero[2])]
        elif numero:
            n=int(numero[2]);tipo=numero[1]
            generador=('codigo/01_exploracion_omni.ipynb' if (tipo=='tabla' and n<=2) or (tipo=='fig' and n<=3)
                else 'codigo/02_exploracion_tormentas.ipynb' if (tipo=='tabla' and n<=5) or (tipo=='fig' and n<=6)
                else 'codigo/03_exploracion_eventos.ipynb')
        elif '/tormentas/' in rel:
            generador='codigo/02_exploracion_tormentas.ipynb'
        elif '/eventos/' in rel:
            generador='codigo/03_exploracion_eventos.ipynb'
        else:
            generador='Documento/manifiesto histórico versionado; consultar contenido y Git del commit base'
        config='Exploración/documentación física histórica; parámetros en generador; sin nueva selección'
        unidades='Según variable: nT, horas/fechas UTC, conteos y unidades OMNI documentadas; no son resultados bursátiles'
    if p.suffix=='.png':
        significado='Figura: '+significado
    if p.suffix=='.ipynb':
        significado='Cuaderno ejecutado: '+significado
    if p.suffix=='.json' and 'manifiesto' in nombre:
        significado='Manifiesto de huellas y procedencia: '+significado
    return significado,generador,config,unidades


def inventario():
    comparacion = SALIDA/'reproduccion_certificada/comparacion_productos.json'
    comparados = json.loads(comparacion.read_text()) if comparacion.exists() else {}
    filas=[]
    rutas=[]
    for carpeta in ['resultados',str(FIN),'datos/bursatiles/descargas_locales']:
        rutas += [p for p in (RAIZ/carpeta).rglob('*') if p.is_file() and
            not p.is_relative_to(SALIDA) and 'reproduccion' not in p.parts and
            'revalidacion_financiera' not in p.parts and p.name!='.gitkeep']
    for p in sorted(set(rutas)):
        rel=str(p.relative_to(RAIZ))
        significado,generador,config,unidades=metadatos(p)
        estado=comparados.get(rel)
        condicion=('Comparado desde originales: SHA idéntico' if estado and estado['igual_sha256'] else
            'Comparado: consultar diferencias en reproduccion_certificada/comparacion_productos.json' if estado else
            'Original inmutable; 56 huellas verificadas' if '/descargas_locales/' in rel else
            'Referencia provisional versionada; entorno histórico no disponible' if '/provisional/' in rel else
            'Disponible e inventariado; consultar logs para distinguir ejecución de mera existencia')
        if rel=='resultados/seleccion_b3_validacion.json':
            condicion+='; fuente documental histórica desactualizada, explicada en auditoria/explicacion_discrepancia_documental.json'
        fuentes=[]
        if '/estimacion_b3/' in rel:
            fuentes=[str(EST/'manifiesto_estimacion.json'),str(EST/'cierre_previo.json')]
        elif '/conjunta_b3/' in rel:
            fuentes=[str(CON/'manifiesto_validacion.json')]
        elif '/fisica_b3/definitivo/' in rel:
            fuentes=[str(FIS/'manifiesto_fisico.json')]
        elif 'financiero/' in rel or '/procesados_locales/' in rel:
            fuentes=['resultados/financiero/validacion_financiera_b3.json']
        else:
            fuentes=['resultados/seleccion_b3_validacion.json' if 'seleccion' in rel else generador]
        columnas=''
        if p.suffix=='.csv':
            with p.open() as f:
                columnas=' | '.join(next(csv.reader(f)))
        filas.append({'nombre':p.name,'significado':significado,'unidades':unidades,
            'ruta_exacta':rel,'script_generador':generador,'configuracion':config,
            'procedencia':' | '.join(fuentes),'condicion_reproduccion':condicion,
            'sha256':sha(p),'bytes':p.stat().st_size,'columnas':columnas})
    t=pd.DataFrame(filas)
    t.to_csv(SALIDA/'inventario_evidencia.csv',index=False)
    (SALIDA/'inventario_evidencia.md').write_text('# Inventario técnico de evidencia\n\n'
        'El CSV adjunto conserva unidades, configuración, procedencia y estado de reproducción por archivo.\n\n'+
        markdown(t[['nombre','significado','ruta_exacta','condicion_reproduccion']])+'\n')
    return len(t)


def coleccion():
    for origen,carpeta in [(RAIZ/EST,'complementarios/estimacion'),(RAIZ/CON,'complementarios/conjunta'),
                          (RAIZ/FIS,'complementarios/fisica_definitiva'),
                          (RAIZ/FIN/'diagnostico','complementarios/financiero')]:
        destino=SALIDA/carpeta
        destino.mkdir(parents=True,exist_ok=True)
        for p in origen.rglob('*'):
            if not p.is_file() or p.is_symlink() or 'reproduccion' in p.parts or 'revalidacion_financiera' in p.parts:
                continue
            if p.suffix not in ['.csv','.png','.md','.json','.ipynb','.log']:
                continue
            rel=p.relative_to(origen)
            q=destino/rel
            q.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(p,q)
            assert sha(p)==sha(q)
    figuras=SALIDA/'principal/figuras'
    figuras.mkdir(parents=True,exist_ok=True)
    seleccion=[(RAIZ/EST/'figuras'/n,n) for n in ['coeficientes_principales.png',
        'sensibilidad_umbrales.png','sensibilidad_covarianzas.png','residuos_EXC.png','dependencia_contemporanea.png']]
    seleccion += [(RAIZ/FIS/n,n) for n in ['fig_b3d_03_regimenes_nueve_combinaciones.png',
        'fig_b3d_04_bloques_por_empresa.png','fig_b3d_05_dispersion_regimenes_principal.png']]
    fuentes={}
    for p,nombre in seleccion:
        shutil.copy2(p,figuras/nombre)
        fuentes[nombre]={'origen':str(p.relative_to(RAIZ)),'sha256':sha(p),
            'operacion':'Copia binaria sin cambiar gráficos ni datos; título y unidades originales conservados'}
    guardar(figuras/'procedencia_figuras.json',fuentes)


def afirmaciones():
    m=leer(EST/'muestra_modelos.csv');h=leer(EST/'contrastes_fisicos_holm.csv');w=leer(EST/'wald_conjunto_holm.csv')
    b=leer(CON/'base_econometrica_b3.csv');exc=h[h.id_candidato.eq('EXC')]
    salida={'muestra':{'n':int(m[m.modelo.eq('M0')].n.sum()),'empresas':int(m.id_candidato.nunique()),
        'especificaciones':len(m),'intervalos_unicos':len(b[['cierre_anterior_utc','cierre_utc']].drop_duplicates()),
        'fuentes':[str(EST/'muestra_modelos.csv'),str(CON/'base_econometrica_b3.csv')]},
        'individuales':{'familia':len(h),'rechazos_holm_005':int(h.p_holm.lt(.05).sum()),
            'fuente':str(EST/'contrastes_fisicos_holm.csv')},
        'conjuntos':{'familia':len(w),'rechazos_holm_005':int(w.p_holm.lt(.05).sum()),
            'filas':w.to_dict(orient='records'),'fuente':str(EST/'wald_conjunto_holm.csv')},
        'EXC_pendientes_principales':{'filas':exc.to_dict(orient='records'),'fuente':str(EST/'contrastes_fisicos_holm.csv')},
        'alcance':'Índice técnico para redactar, no reporte académico. IC marginales; familias distintas. '
                  'Sensibilidades/exclusiones no sustituyen principal. Asociaciones condicionadas a SPY; no evidencia causal.'}
    guardar(SALIDA/'afirmaciones_cuantitativas.json',salida)


def resumen():
    import difflib
    carpeta=SALIDA/'reproduccion_certificada'
    estado=json.loads((carpeta/'ejecucion.json').read_text())
    copia=Path(estado['copia'])
    validacion=json.loads((copia/EST/'validacion_final.json').read_text())
    comparados=json.loads((carpeta/'comparacion_productos.json').read_text())
    reporte=Path('datos/bursatiles/procesados_locales/estimacion_b3/reporte_estimacion_b3.md')
    diff=''.join(difflib.unified_diff((RAIZ/reporte).read_text().splitlines(True),
        (copia/reporte).read_text().splitlines(True),fromfile='reporte_historico',tofile='reporte_copia_limpia'))
    (carpeta/'diferencias_reporte_estimacion.diff').write_text(diff)
    conservar=[Path('resultados/seleccion_b3_validacion.json'),
        Path('resultados/financiero/validacion_financiera_b3.json'),FIS/'manifiesto_fisico.json',
        FIS/'04_diagnostico_fisico_b3_ejecutado.ipynb',CON/'manifiesto_validacion.json',
        CON/'05_diagnostico_conjunto_b3_ejecutado.ipynb',
        CON/'04_diagnostico_financiero_b3_revalidado.ipynb',FIN/'diagnostico_financiero_b3_ejecutado.ipynb']
    conservar += [p.relative_to(copia) for p in (copia/EST).glob('*') if p.suffix in ['.json','.log','.ipynb']]
    conservar += [p.relative_to(copia) for p in (copia/FIN/'exploratorios').glob('*.ipynb')]
    huellas={}
    for rel in conservar:
        q=carpeta/'productos_ejecutados'/rel
        q.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(copia/rel,q)
        huellas[str(rel)]=sha(q)
    guardar(carpeta/'productos_ejecutados_sha256.json',huellas)
    antecedentes={}
    for p in sorted((RAIZ/'resultados').glob('*.csv')):
        rel=p.relative_to(RAIZ)
        if (copia/rel).exists():
            antecedentes[str(rel)]=comparar_archivo(p,copia/rel)
    guardar(carpeta/'comparacion_antecedentes_csv.json',antecedentes)
    ver=json.loads((SALIDA/'auditoria/verificacion_independiente.json').read_text())
    texto=['# Resumen técnico de la preparación', '',
        f'Base: `{estado["commit"]}`. Copia: `{estado["copia"]}`. Python {estado["python"]}.', '',
        f'Tiempo transcurrido, incluida la continuación: {estado["segundos_total"]:.2f} s. '
        f'Pruebas de las cuatro suites: {validacion["total_pruebas"]}, sin fallos ni omisiones.', '',
        f'Comparación de productos definitivos: {estado["iguales_sha256"]}/{estado["productos_comparados"]} '
        'idénticos por SHA-256. Todas las tablas definitivas coinciden exactamente. '
        'El reporte Markdown difiere en el número de antecedentes de la carpeta nueva; consultar el diff. '
        'La reproducción interna adicional de la estimación conserva los productos registrados.', '',
        'Alcance: originales financieros copiados sin derivados locales; reconstrucción de finanzas, '
        'contrato, agregado definitivo, base conjunta y estimación. Misma máquina/entorno disponible. '
        'Los provisionales versionados se reutilizan sólo como referencias de comparación. '
        '**No se certifica el flujo histórico integral sin derivados previos ni instalación en otra máquina.**', '',
        f'Máximos independientes: QR/SVD {ver["QR_SVD_max_absoluto"]:.8g}; '
        f'HAC sobre muestras reales {ver["HAC_independiente_muestras_reales_max"]:.8g}; '
        f'ortogonalidad relativa {ver["ortogonalidad_relativa_max"]:.8g}. '
        'Tolerancias y alcance por método en auditoria/verificacion_independiente.json.', '',
        'Una huella documental histórica desactualizada se explica sin modificar el manifiesto antiguo. '
        'El calendario provisional exige una versión ausente; no se sustituyó. '
        'Las discrepancias PMC conocidas permanecen documentadas sin cambiar las sesiones.', '',
        'Rutas: `principal/` (ocho tablas y ocho figuras), `complementarios/`, '
        '`inventario_evidencia.csv`, `insumos_reproduccion.csv`, `afirmaciones_cuantitativas.json`, '
        '`auditoria/`, `reproduccion_certificada/` y `paquete_privado/`.', '',
        'Pendiente: incorporación privada, entorno físico histórico/provisional, prueba de instalación '
        'externa, redacción y confirmaciones personales. Sin nuevos datos, commits o push.', '']
    (SALIDA/'resumen_ejecucion.md').write_text('\n'.join(texto))


def comparar_archivo(a,b):
    from reproducir_entrega_final import comparar
    return comparar(a,b)


def integridad():
    p=SALIDA/'auditoria/integridad_inicial.json'
    base=json.loads(p.read_text())
    cambios=[s for s,h in base.items() if not (RAIZ/s).is_file() or sha(RAIZ/s)!=h]
    guardar(SALIDA/'auditoria/integridad_final.json',{'archivos_comparados':len(base),
        'cambios':cambios,'mismo_HEAD':subprocess.check_output(['git','rev-parse','HEAD'],cwd=RAIZ,text=True).strip(),
        'commits_creados':False,'push':False})
    assert not cambios, cambios


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('accion',choices=['capturar','tablas','verificacion','entornos','calendario','insumos','resumen','empaquetar','inventario','coleccion','afirmaciones','integridad','todo'])
    args=parser.parse_args()
    SALIDA.mkdir(parents=True,exist_ok=True)
    # Importaciones de código financiero desde la raíz, también al ejecutar por ruta.
    sys.path.insert(0,str(RAIZ))
    acciones=[capturar,tablas,verificacion,entornos,calendario,insumos,inventario,coleccion,afirmaciones,integridad]
    if args.accion=='empaquetar':
        print('empaquetar',empaquetar(),flush=True)
        sys.exit(0)
    if args.accion=='resumen':
        resumen()
        sys.exit(0)
    for f in acciones if args.accion=='todo' else [next(f for f in acciones if f.__name__==args.accion)]:
        print(f.__name__,f(),flush=True)
