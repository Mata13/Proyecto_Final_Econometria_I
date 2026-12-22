"""Prueba local sin red; originales como único aporte financiero a una copia nueva.

No instala paquetes, cambia modelos ni escribe en los antecedentes de origen.
Las referencias provisionales versionadas son insumos históricos de comparación:
si no se dispone de su entorno, se registra esa limitación y no se certifica el
flujo histórico completo. El flujo definitivo se contrasta archivo por archivo.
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
import time
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
LOCAL = Path('datos/bursatiles/procesados_locales')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def guardar(p, valor):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(valor, ensure_ascii=False, indent=2, allow_nan=False)+'\n')


def preparar_originales_copia(destino):
    """Prepara sólo una copia recién clonada; nunca modifica el árbol fuente.

    El plan del PR #6 es una lista cerrada de originales CSV/JSON, sin cachés.
    Un clon privado puede heredar procesados: se retiran sólo en la copia.
    """
    destino = destino.resolve()
    if destino == RAIZ or destino.is_relative_to(RAIZ):
        raise ValueError('La copia de prueba debe quedar fuera del repositorio')
    prefijo = 'datos/bursatiles/descargas_locales/'
    with (RAIZ/'resultados/reporte_final/archivos_transferibles_privados.csv').open() as f:
        fuentes = [x for x in csv.DictReader(f) if x['ruta_candidato'].startswith(prefijo)]
    for x in fuentes:
        rel = Path(x['ruta_candidato'])
        assert rel.parts[:3] == ('datos', 'bursatiles', 'descargas_locales')
        assert '..' not in rel.parts and not any(a.startswith('.') for a in rel.parts)
        assert rel.suffix in {'.csv', '.json'}
        assert sha(RAIZ/rel) == x['sha256_candidato'], f'Original discrepante: {rel}'
    rutas = [Path(x['ruta_candidato']) for x in fuentes]
    assert len(set(rutas)) == 56 and len(rutas) == 56, 'Se requieren los 56 originales autorizados'
    assert sum(p.suffix == '.csv' for p in rutas) == 28
    assert {p.with_suffix('') for p in rutas if p.suffix == '.csv'} == {
        p.with_suffix('') for p in rutas if p.suffix == '.json'}
    retirados = {str(p.relative_to(destino)): sha(p)
                 for p in sorted((destino/LOCAL).rglob('*')) if p.is_file()}
    # Los validadores heredados exigen procesados ignorados. Retirar su
    # seguimiento sólo del índice de la copia; el índice fuente no se toca.
    if (destino/'.git').exists():
        subprocess.run(['git', 'rm', '-r', '--cached', '--ignore-unmatch', '--', str(LOCAL)],
                       cwd=destino, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    for carpeta in [destino/LOCAL, destino/prefijo]:
        if carpeta.exists():
            shutil.rmtree(carpeta)
    copiados = {}
    for x in fuentes:
        rel = Path(x['ruta_candidato'])
        q = destino/rel
        q.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(RAIZ/rel, q)
        assert sha(q) == x['sha256_candidato']
        copiados[str(rel)] = sha(q)
    assert not (destino/LOCAL).exists(), 'Derivados locales presentes antes de ejecutar'
    return copiados, retirados


def notebook(origen, destino, raiz):
    import nbformat
    from nbclient import NotebookClient
    n = nbformat.read(origen, as_version=4)
    NotebookClient(n, timeout=900, kernel_name='python3',
                   resources={'metadata': {'path': str(raiz)}}).execute()
    destino.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(n, destino)


def comparar(a, b):
    import numpy as np
    import pandas as pd
    registro = {'sha256_origen': sha(a), 'sha256_copia': sha(b),
                'igual_sha256': sha(a) == sha(b)}
    if a.suffix != '.csv' or registro['igual_sha256']:
        return registro
    x = pd.read_csv(a, float_precision='round_trip')
    y = pd.read_csv(b, float_precision='round_trip')
    registro.update(filas_origen=len(x), filas_copia=len(y),
                    mismas_columnas=list(x) == list(y))
    if x.shape != y.shape or list(x) != list(y):
        registro['igual_contenido'] = False
        return registro
    diferencias = {}
    for c in x:
        if pd.api.types.is_numeric_dtype(x[c]) and pd.api.types.is_numeric_dtype(y[c]):
            aa, bb = x[c].to_numpy(dtype=float), y[c].to_numpy(dtype=float)
            finitos = np.isfinite(aa) & np.isfinite(bb)
            error = float(np.max(np.abs(aa[finitos]-bb[finitos]))) if finitos.any() else 0.
            iguales = bool(np.array_equal(aa, bb, equal_nan=True))
            if not iguales:
                diferencias[c] = {'max_absoluto': error,
                    'coincide_a_tolerancia': bool(np.allclose(aa, bb, rtol=1e-10, atol=1e-12, equal_nan=True))}
        else:
            iguales = x[c].fillna('<NA>').equals(y[c].fillna('<NA>'))
            if not iguales:
                diferencias[c] = {'celdas_distintas': int((x[c].fillna('<NA>') != y[c].fillna('<NA>')).sum())}
    registro['diferencias_columnas'] = diferencias
    registro['igual_contenido'] = not diferencias
    return registro


def comparar_productos(destino, salida, estado):
    comparaciones = {}
    grupos = [('finanzas', Path('resultados/financiero'), '*.csv'),
              ('finanzas_locales', LOCAL, '*.csv'),
              ('diagnostico_financiero', LOCAL/'diagnostico', '*.csv'),
              ('fisica_definitiva', Path('resultados/fisica_b3/definitivo'), '*.csv'),
              ('conjunta', LOCAL/'conjunta_b3', '*.csv'),
              ('estimacion', LOCAL/'estimacion_b3', '*.csv'),
              ('fisica_figuras', Path('resultados/fisica_b3/definitivo'), '*.png'),
              ('conjunta_figuras', LOCAL/'conjunta_b3/figuras', '*.png'),
              ('finanzas_figuras', LOCAL/'diagnostico/figuras', '*.png'),
              ('referencia_estandar',LOCAL/'estimacion_b3','validacion_estandar.json')]
    for grupo, carpeta, patron in grupos:
        for p in sorted((RAIZ/carpeta).glob(patron)):
            rel = p.relative_to(RAIZ)
            comparaciones[str(rel)] = {'grupo': grupo, **comparar(p, destino/rel)}
    m = json.loads((RAIZ/LOCAL/'estimacion_b3/manifiesto_estimacion.json').read_text())
    for p in m['productos_sha256']:
        rel = LOCAL/'estimacion_b3'/p
        if str(rel) not in comparaciones:
            comparaciones[str(rel)] = {'grupo': 'estimacion', **comparar(RAIZ/rel, destino/rel)}
    guardar(salida/'comparacion_productos.json', comparaciones)
    estado['productos_comparados'] = len(comparaciones)
    estado['iguales_sha256'] = sum(x['igual_sha256'] for x in comparaciones.values())
    estado['diferencias_sha256'] = [p for p,x in comparaciones.items() if not x['igual_sha256']]
    estado['tablas_definitivas_identicas'] = all(x.get('igual_contenido', x['igual_sha256'])
        for p,x in comparaciones.items() if p.endswith('.csv'))
    estado['flujo_definitivo_reproducido'] = estado['tablas_definitivas_identicas']
    estado['alcance'] = ('Copia nueva, mismo Python instalado; originales financieros sin procesados locales. '
        'Provisionales versionados reutilizados como referencias de comparación, no como datos de estimación. '
        'No certifica máquina/entorno instalado desde cero ni reproducción del entorno físico histórico.')


def continuar(destino, salida):
    """Completa una prueba interrumpida después de estimar, sin repetir entradas."""
    destino, salida = destino.resolve(), salida.resolve()
    estado = json.loads((salida/'ejecucion.json').read_text())
    assert str(destino) == estado['copia']
    assert estado['sin_derivados_financieros_al_inicio']
    assert any(e['etapa']=='estimacion_notebook' and e['retorno']==0 for e in estado['etapas'])
    assert not estado.get('fin_utc'), 'La prueba ya terminó; no se sobreescribe'
    for p,h in estado['originales_copiados_sha256'].items():
        assert sha(destino/p)==h
    estado['continuacion'] = {'motivo':'Ejecución anterior interrumpida sin registro final; se repiten las pruebas para registrar su retorno y se completan comparación/validación.',
        'inicio_utc':datetime.now(timezone.utc).isoformat()}
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
               MPLBACKEND='Agg', MPLCONFIGDIR=str(salida/'matplotlib'))
    try:
        for accion in ['pruebas','reproducir','validar']:
            t = time.monotonic()
            log = salida/f'continuacion_{accion}.log'
            args = [sys.executable,'codigo/validar_estimacion_b3.py',accion]
            with log.open('w') as f:
                r = subprocess.run(args,cwd=destino,env=env,stdout=f,stderr=subprocess.STDOUT)
            estado['etapas'].append({'etapa':f'estimacion_{accion}','comando':args,
                'cwd':str(destino),'segundos':time.monotonic()-t,'retorno':r.returncode,
                'log':str(log),'sha256_log':sha(log)})
            guardar(salida/'ejecucion.json',estado)
            print(accion,r.returncode,round(time.monotonic()-t,2),flush=True)
            assert r.returncode==0, f'Consultar {log}'
        comparar_productos(destino,salida,estado)
    except Exception as e:
        estado['error']=f'{type(e).__name__}: {e}'
        raise
    finally:
        estado['fin_utc']=datetime.now(timezone.utc).isoformat()
        estado['segundos_total']=(datetime.now(timezone.utc)-datetime.fromisoformat(estado['inicio_utc'])).total_seconds()
        estado['segundos_etapas_registradas']=sum(e['segundos'] for e in estado['etapas'])
        guardar(salida/'ejecucion.json',estado)


def ejecutar(destino, salida):
    destino, salida = destino.resolve(), salida.resolve()
    if destino.exists():
        raise ValueError('La carpeta de prueba debe ser nueva; no se borra una copia existente')
    if destino.is_relative_to(RAIZ):
        raise ValueError('La copia limpia debe quedar fuera del repositorio de origen')
    inicio = time.monotonic()
    if salida.exists():
        raise ValueError('La carpeta de salida debe ser nueva; no se sobrescriben comprobantes')
    salida.mkdir(parents=True)
    estado = {'inicio_utc': datetime.now(timezone.utc).isoformat(), 'copia': str(destino),
              'python': platform.python_version(), 'ejecutable': sys.executable,
              'versiones': {p: version(p) for p in ['numpy', 'pandas', 'scipy', 'matplotlib',
                 'statsmodels', 'exchange_calendars', 'nbformat', 'nbclient', 'ipykernel',
                 'pytz', 'tzdata', 'pandas_market_calendars']},
              'etapas': [], 'descargas': False, 'instalacion_entorno_limpio': False,
              'misma_maquina': True, 'financieros_procesados_copiados': [],
              'flujo_historico_completo_reproducido': False}
    env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
               MPLBACKEND='Agg', MPLCONFIGDIR=str(salida/'matplotlib'))

    def correr(nombre, args, obligatorio=True):
        t = time.monotonic()
        log = salida/f'{len(estado["etapas"]):02d}_{nombre}.log'
        with log.open('w') as f:
            r = subprocess.run(args, cwd=destino if destino.exists() else RAIZ,
                               env=env, stdout=f, stderr=subprocess.STDOUT)
        estado['etapas'].append({'etapa': nombre, 'comando': args,
            'cwd': str(destino if destino.exists() else RAIZ),
            'segundos': time.monotonic()-t, 'retorno': r.returncode,
            'log': str(log), 'sha256_log': sha(log)})
        guardar(salida/'ejecucion.json', estado)
        print(nombre, r.returncode, round(time.monotonic()-t, 2), flush=True)
        if obligatorio and r.returncode:
            raise RuntimeError(f'Etapa fallida: {nombre}; consultar {log}')
        return r.returncode == 0

    try:
        revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=RAIZ, text=True).strip()
        correr('clon_local', ['git', 'clone', '--no-hardlinks', '--no-checkout', str(RAIZ), str(destino)])
        correr('revision_origen', ['git', 'checkout', '--detach', revision])
        estado['commit'] = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=destino, text=True).strip()
        # Conserva la versión del ejecutor invocada desde el árbol fuente.
        shutil.copy2(Path(__file__), destino/'codigo/reproducir_entrega_final.py')
        originales, retirados = preparar_originales_copia(destino)
        estado['originales_copiados_sha256'] = originales
        estado['derivados_retirados_solo_de_copia_sha256'] = retirados
        estado['sin_derivados_financieros_al_inicio'] = True
        # Elimina todo producto definitivo heredado de Git. Conserva los
        # provisionales históricos sólo para el contraste que exige conjunta_b3.
        referencias = destino/'resultados/fisica_b3/provisional'
        estado['referencias_provisionales_versionadas_sha256'] = {
            str(p.relative_to(destino)): sha(p) for p in sorted(referencias.rglob('*')) if p.is_file()}
        for carpeta in ['resultados/financiero', 'resultados/fisica_b3/definitivo']:
            shutil.rmtree(destino/carpeta)
        for nombre in ['verificar_omni_eventos', 'resumen_eventos', 'construir_eventos']:
            correr(nombre, [sys.executable, f'codigo/{nombre}.py'])
        exploratorios = []
        for n in ['01_exploracion_omni', '02_exploracion_tormentas', '03_exploracion_eventos']:
            exploratorios.append(correr(n, [sys.executable, 'codigo/reproducir_entrega_final.py',
                'notebook', f'codigo/{n}.ipynb', str(LOCAL/f'exploratorios/{n}_ejecutado.ipynb')], False))
        estado['exploratorios_ejecutados'] = all(exploratorios)
        correr('catalogo', [sys.executable, 'codigo/construir_catalogo.py'])
        correr('seleccion_con_criterios_congelados', [sys.executable, '-m', 'codigo.financiero.seleccionar_universo_b3'])
        inventario = Path('docs/investigacion_empresas_candidatas/empresas_candidatas.csv')
        estado['seleccion_empresarial_identica'] = sha(RAIZ/inventario) == sha(destino/inventario)
        assert estado['seleccion_empresarial_identica'], 'Selección empresarial discrepante'
        # Esta comprobación debe fallar si falta el calendario certificado.
        estado['calendario_provisional_regenerado'] = correr('calendario_provisional_certificado',
            [sys.executable, 'codigo/calendario_provisional_b3.py'], False)
        correr('finanzas_desde_originales', [sys.executable, '-m', 'codigo.financiero.procesar_finanzas'])
        correr('cuaderno_financiero', [sys.executable, '-m', 'codigo.financiero.ejecutar_notebook'])
        for tipo in ['fisico', 'conjunto', 'financiero']:
            correr(f'cuaderno_{tipo}', [sys.executable, 'codigo/ejecutar_diagnosticos_b3.py', tipo])
        for accion in ['preparar', 'notebook', 'pruebas', 'reproducir', 'validar']:
            correr(f'estimacion_{accion}', [sys.executable, 'codigo/validar_estimacion_b3.py', accion])
        comparar_productos(destino,salida,estado)
    except Exception as e:
        estado['error'] = f'{type(e).__name__}: {e}'
        raise
    finally:
        estado['segundos_total'] = time.monotonic()-inicio
        estado['fin_utc'] = datetime.now(timezone.utc).isoformat()
        guardar(salida/'ejecucion.json', estado)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='accion', required=True)
    p = sub.add_parser('probar')
    p.add_argument('--destino', type=Path, required=True)
    p.add_argument('--salida', type=Path, required=True)
    c = sub.add_parser('continuar')
    c.add_argument('--destino',type=Path,required=True)
    c.add_argument('--salida',type=Path,required=True)
    k = sub.add_parser('comparar')
    k.add_argument('--destino',type=Path,required=True)
    k.add_argument('--salida',type=Path,required=True)
    n = sub.add_parser('notebook')
    n.add_argument('origen', type=Path)
    n.add_argument('destino', type=Path)
    args = parser.parse_args()
    if args.accion == 'probar':
        ejecutar(args.destino, args.salida)
    elif args.accion == 'continuar':
        continuar(args.destino,args.salida)
    elif args.accion == 'comparar':
        estado=json.loads((args.salida/'ejecucion.json').read_text())
        comparar_productos(args.destino.resolve(),args.salida.resolve(),estado)
        estado['comparacion_ejecutor_sha256']=sha(Path(__file__))
        guardar(args.salida/'ejecucion.json',estado)
    else:
        notebook(args.origen, args.destino, Path.cwd())
