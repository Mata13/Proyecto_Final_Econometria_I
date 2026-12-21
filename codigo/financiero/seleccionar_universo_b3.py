"""Selección documental B3 y conteos locales, sin red, precios exportados ni retornos.

Amplía las 18 columnas originales del inventario sin cambiar sus valores. Las
valoraciones humanas están en criterios_seleccion_b3.py. El catálogo es sólo lectura.
"""
import argparse
import csv
import hashlib
import json
import platform
import re
from pathlib import Path

import numpy as np
import pandas as pd

try:
    from . import descargar_datos as d
    from .criterios_seleccion_b3 import EVALUACION
except ImportError:
    import descargar_datos as d
    from criterios_seleccion_b3 import EVALUACION

RAIZ = Path(__file__).resolve().parents[2]
INVENTARIO = RAIZ / 'docs/investigacion_empresas_candidatas/empresas_candidatas.csv'
CATALOGO = RAIZ / 'resultados/tabla_18_catalogo_episodios.csv'
CRUCE = RAIZ / 'resultados/tabla_19_empresa_episodio_b3.csv'
MANIFIESTO = RAIZ / 'resultados/seleccion_b3_validacion.json'
RESUMEN = RAIZ / 'resultados/seleccion_b3_resumen.md'
CLASES = {'1': 'Afectación, medición o mitigación propia documentada (incluye filial/producto; no implica pérdida)',
          '2': 'Exposición potencial respaldada documentalmente',
          '3': 'Exposición indirecta o proxy económico',
          '4': 'Exposición insuficientemente justificada'}
RED = set('EV-1989-03 E01 E03 E04 E07 EV-2001-11-06 EV-2003-HAL E09 E10 E11 EV-2023-04 EV-2024-GAN E13'.split())
GNSS = set('E02 E03 E04 E05 E07 EV-2003-HAL E08 E09 E10 E11 EV-2024-GAN E12 E13 E14 E15'.split())
LEO = set('EV-2000-07 EV-2022-02 EV-2024-GAN E13'.split())
DUCTO = set('E06 E07 E08 E09'.split())
HF = set('EV-2003-HAL EV-2005-01 EV-2012-01 EV-2012-03 E14'.split())
# Analogías de mecanismo, nunca afirmaciones de daño simultáneo de otra empresa.
GRUPOS = {'red': RED, 'campo': RED | {'E08'}, 'gnss': GNSS, 'leo': LEO,
          'geo': {'EV-1994-01', 'EV-2003-HAL'}, 'ducto': DUCTO,
          'aviacion': GNSS | HF, 'contrato': GNSS,
          'accionista': set(), 'mision': {'E14'}}
PROPIOS = {'PEG': {'EV-1989-03'}, 'DE': {'EV-2024-GAN'},
           'TSAT': {'EV-1994-01'}, 'UAL-HIST': {'EV-2003-HAL', 'EV-2005-01'},
           'DAL': {'EV-2012-01', 'EV-2012-03'}, 'CMP98': {'E01'},
           'NSI98': {'E01'}, 'NSH99': {'E03'}, 'CTP00': {'E04'},
           'EAS': {'E07', 'E09', 'E10'}}
MECANISMOS = {'red': 'GIC en redes/transformadores y medidas preventivas',
              'campo': 'Perturbación del campo externo y declinación para MWD',
              'gnss': 'Perturbación ionosférica y dependencia de productos GNSS',
              'leo': 'Calentamiento termosférico y arrastre LEO',
              'geo': 'Carga/anomalías electrónicas satelitales; canal Dst/AE incierto',
              'ducto': 'GIC y potencial tubería-suelo/protección catódica',
              'aviacion': 'Dependencia GNSS/HF y radiación; separar canales G/R/S',
              'contrato': 'Exposición económica del proveedor de WAAS',
              'accionista': 'Participación histórica en Gasum; GIC del operador',
              'mision': 'Relación contractual ESCAPADE; aplazamiento ajeno y fenómeno mixto'}
ALIASES = {'EV-2003-UA24': ['EV-2003-HAL'], 'EV-2003-HF': ['EV-2003-HAL'],
           'EV-2003-SE': ['EV-2003-HAL'], 'EV-2024-DE': ['EV-2024-GAN'],
           'EV-2024-NZ': ['EV-2024-GAN'], 'EV-2012-01/03': ['EV-2012-01', 'EV-2012-03']}
EXTRAS = '''instrumento_b3 ticker_b3 mercado_b3 moneda_b3 clase_exposicion_b3
pertinencia_dst_b3 pertinencia_ae_b3 calidad_documental_b3 inicio_cobertura_local_identidad
fin_cobertura_local_identidad inicio_tramo_utilizable_b3 fin_tramo_utilizable_b3
primer_par_potencial_b3 ultimo_par_potencial_b3 compatibilidad_spy_b3
sesiones_cierres_validos_b3 pares_consecutivos_potenciales_b3
cierres_coincidentes_spy_diagnostico pares_spy_diagnostico
numero_episodios_relevantes_cubiertos_b3 episodios_propios_catalogo_b3
numero_episodios_propios_cubiertos_b3 numero_episodios_vinculos_previos_cubiertos_b3
numero_episodios_analogias_adicionales_b3
episodios_propios_sin_fecha_b3 episodios_adicionales_potenciales_b3
problemas_pendientes_b3 costo_utilizacion_b3 decision_b3 justificacion_b3
referencias_seleccion_b3'''.split()


def leer(ruta):
    return d.vd.leer_csv(ruta)


def escribir_csv(ruta, filas, campos):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with ruta.open('w', encoding='utf-8', newline='') as archivo:
        w = csv.DictWriter(archivo, fieldnames=campos, lineterminator='\n')
        w.writeheader()
        w.writerows(filas)


def resumen_fechas(indice):
    return (indice.min().date().isoformat(), indice.max().date().isoformat()) if len(indice) else ('', '')


def precios_validos(x):
    """Necesidad de positividad, sin analizar tamaño, signo o cambio de precios."""
    return (np.isfinite(x[['Close', 'Adj Close']]).all(axis=1)
            & x[['Close', 'Adj Close']].gt(0).all(axis=1))


def pares_disponibles(x, spy, inicio, fin):
    """No puentea una sesión SPY sin precio ni cruza el inicio de un tramo.

    Devuelve únicamente fechas, sin niveles. La fecha civil local no es una hora
    de cierre. La compatibilidad de horarios se toma de la auditoría para US.
    """
    nodos = precios_validos(x).reindex(spy.index, fill_value=False) & precios_validos(spy)
    nodos &= (spy.index >= pd.Timestamp(inicio)) & (spy.index <= pd.Timestamp(fin))
    pares = nodos & nodos.shift(1, fill_value=False)
    return spy.index[nodos], spy.index[pares]


def episodios_originales(candidato, catalogo):
    ids = re.findall(r'EV-\d{4}-[A-Z0-9]+(?:/03)?|\bE\d{2}\b', candidato['eventos_documentados'])
    return {destino for identificador in ids for destino in ALIASES.get(identificador, [identificador])
            if destino in catalogo}


def dentro_identidad(ep, instrumento):
    a, b = ep['ventana_inicio_ut'][:10], ep['ventana_fin_ut'][:10]
    if instrumento.get('inicio_identidad') and b < instrumento['inicio_identidad']:
        return 'Fuera: anterior al instrumento'
    if instrumento.get('fin_identidad') and a > instrumento['fin_identidad']:
        return 'Fuera: posterior al instrumento'
    if ((instrumento.get('inicio_identidad') and a < instrumento['inicio_identidad'])
            or (instrumento.get('fin_identidad') and b > instrumento['fin_identidad'])):
        return 'Intersección parcial con identidad'
    return 'Sin contradicción con límites documentales (no certifica exposición)'


def contar_en_ventana(pares, spy_fechas, ep):
    """Ambos cierres del par dentro del soporte documental ya existente."""
    a, b = pd.Timestamp(ep['ventana_inicio_ut']), pd.Timestamp(ep['ventana_fin_ut'])
    posiciones = spy_fechas.get_indexer(pares)
    assert (posiciones > 0).all()
    anteriores = spy_fechas[posiciones - 1]
    return pares[(anteriores >= a) & (pares <= b)]


def ejecutar(salida_inventario=INVENTARIO, salida_cruce=CRUCE,
             salida_manifiesto=MANIFIESTO, salida_resumen=RESUMEN):
    candidatos = leer(INVENTARIO)
    # Las columnas previas se preservan, incluso al regenerar por segunda vez.
    base_campos = [k for k in candidatos[0] if k not in EXTRAS]
    base = [{k: c[k] for k in base_campos} for c in candidatos]
    assert len(base_campos) == 18 and len(base) == 28
    assert {c['id_candidato'] for c in base} == set(EVALUACION)
    cat = {e['id_episodio']: e for e in leer(CATALOGO)}
    assert len(cat) == 28
    mapa = {c['id_candidato']: c for c in leer(d.vd.MAPA) if c['consultar'] == 'si'}
    for c in leer(d.vd.MAPA):
        mapa.setdefault(c['id_candidato'], c)
    # Una adquisición puede aparecer reutilizada: no sumarla dos veces.
    adquisiciones = {f['id_adquisicion']: f for f in leer(d.REGISTRO) if f['ruta_archivo']}
    assert len(adquisiciones) == 28
    originales, registros = {}, {}
    for f in adquisiciones.values():
        datos = d.leer_original(f)  # huellas de CSV y JSON antes de cada uso
        datos.index = datos.index.tz_localize(None).normalize()
        assert datos.index.is_unique and datos.index.is_monotonic_increasing
        llave = f['id_candidato'] or f['id_referencia']
        assert llave not in originales
        originales[llave], registros[llave] = datos, f
    spy = originales['SPY']
    assert len(spy) == 7441 and precios_validos(spy).all()
    fisica = leer(RAIZ / 'resultados/tabla_16_serie_continua_dst_ae.csv')
    assert {f['variable'] for f in fisica} == {'Dst', 'AE'}
    inicio_fisico = max(f['desde_ut'][:10] for f in fisica)
    fin_fisico = min(f['hasta_ut'][:10] for f in fisica)
    filas, relaciones = [], []
    for c in base:
        cid = c['id_candidato']
        grupo, clase, dst, ae, calidad, decision, recorte, costo, motivo, pendientes = EVALUACION[cid]
        inst = mapa[cid]
        seleccionado = decision.startswith('Seleccionado')
        compatible = inst['moneda'] == 'USD' and inst['mercado'] in {
            'NYSE', 'Nasdaq', 'Nasdaq (antes NYSE American)', 'Nasdaq (antes NYSE)'}
        x = originales.get(cid)
        local_inicio = local_fin = inicio = fin = primero = ultimo = ''
        nodos = pares = nodos_diag = pares_diag = pd.DatetimeIndex([])
        if x is not None:
            local = x.loc[inst['inicio_identidad'] or '1997-01-01':inst['fin_identidad'] or '2026-08-01']
            local_inicio, local_fin = resumen_fechas(local.index[precios_validos(local)])
            nodos_diag, pares_diag = pares_disponibles(x, spy, local_inicio, local_fin)
            if seleccionado:
                assert compatible and registros[cid]['estado_identidad'] == 'verificada_preliminarmente'
                inicio = max(local_inicio, inicio_fisico, recorte or inicio_fisico)
                fin = min(local_fin, fin_fisico)
                nodos, pares = pares_disponibles(x, spy, inicio, fin)
                inicio, fin = resumen_fechas(nodos)
                primero, ultimo = resumen_fechas(pares)
                assert len(pares) == len(nodos) - 1 > 0
        elif seleccionado:
            raise ValueError(f'Seleccionado sin original: {cid}')
        originales_ids = episodios_originales(c, cat)
        candidatos_ep = originales_ids | GRUPOS[grupo]
        assert candidatos_ep <= cat.keys()
        cubiertos, adicionales = [], []
        propios = PROPIOS.get(cid, set())
        for eid, ep in cat.items():
            if eid not in candidatos_ep:
                continue
            propia = eid in propios
            pertinencia = 'Indirecta pertinente al canal G; sin dosis local ni efecto empresarial acreditado'
            if grupo in {'geo', 'aviacion', 'mision'}:
                pertinencia = 'Insuficiente o incierta: requiere separar partículas, R/S y vínculo específico'
            tipo = ('1: registro propio/filial/producto; no implica pérdida' if propia else
                    '3: vínculo económico indirecto' if grupo in {'contrato', 'accionista', 'mision'} else
                    '2: exposición potencial por mecanismo similar; no afectación propia')
            origen = 'Relación en inventario documental' if eid in originales_ids else 'Analogía de mecanismo; selección B3 2026-12-20'
            if not propia:
                adicionales.append(eid)
            diagnostico = contar_en_ventana(pares_diag, spy.index, ep)
            b3 = contar_en_ventana(pares, spy.index, ep)
            en_fisica = ep['ventana_fin_ut'][:10] >= inicio_fisico and ep['ventana_inicio_ut'][:10] <= fin_fisico
            identidad = dentro_identidad(ep, inst)
            cubierto = bool(seleccionado and len(b3) and not identidad.startswith('Fuera') and
                            en_fisica and not pertinencia.startswith('Insuficiente'))
            if cubierto:
                cubiertos.append(eid)
            if x is None:
                cobertura = 'Sin original local; no comprobable'
            elif not len(diagnostico):
                cobertura = 'Sin par financiero en soporte documental y tramo de identidad'
            elif not compatible:
                cobertura = 'Coincidencia de fechas; mercado/moneda no admitidos en B3'
            else:
                cobertura = 'Pares locales positivos consecutivos con SPY'
            inicio_par, fin_par = resumen_fechas(b3)
            if not seleccionado:
                estado_tramo = 'Candidato excluido de B3'
            elif len(b3):
                estado_tramo = 'Con pares dentro del tramo seleccionado'
            elif ep['ventana_fin_ut'][:10] < inicio or ep['ventana_inicio_ut'][:10] > fin:
                estado_tramo = 'Fuera del tramo seleccionado (identidad, recorte o cobertura física)'
            else:
                estado_tramo = 'Sin dos cierres consecutivos dentro del soporte documental'
            relaciones.append(dict(id_candidato=cid, id_episodio=eid,
                fecha_evento_ut=ep['fecha_evento_ut'], fecha_documentada=ep['fecha_documentada'],
                soporte_inicio_ut=ep['ventana_inicio_ut'], soporte_fin_ut=ep['ventana_fin_ut'],
                mecanismo=MECANISMOS[grupo], tipo_evidencia_empresa_episodio=tipo,
                origen_relacion=origen, pertinencia_dst_ae=pertinencia,
                estado_identidad=identidad, cobertura_fisica_continua='Interseca' if en_fisica else 'Fuera',
                cobertura_financiera=cobertura, estado_tramo_b3=estado_tramo,
                pares_spy_diagnostico_en_soporte=len(diagnostico),
                pares_potenciales_b3_en_soporte=len(b3), primer_par_b3_en_soporte=inicio_par,
                ultimo_par_b3_en_soporte=fin_par, episodio_relevante_cubierto_b3='si' if cubierto else 'no',
                limitacion=pendientes, referencias=f'empresas_candidatas.csv#{cid}; tabla_18_catalogo_episodios.csv#{eid}; docs/seleccion_universo_b3.md; grupos explícitos en seleccionar_universo_b3.py'))
        fila = dict(c)
        fila.update(dict(zip(EXTRAS, [
            inst['instrumento'], inst['ticker_proveedor'], inst['mercado'], inst['moneda'],
            CLASES[clase], dst, ae, calidad, local_inicio, local_fin, inicio, fin, primero, ultimo,
            'US/USD; sesiones comunes según auditoría; cierre UTC pendiente de construir' if compatible else
            'No admitido: mercado/moneda o instrumento histórico sin validar',
            len(nodos) if seleccionado else '', len(pares) if seleccionado else '',
            len(nodos_diag) if x is not None else '', len(pares_diag) if x is not None else '',
            len(cubiertos), ' | '.join(eid for eid in cat if eid in propios),
            len(set(cubiertos) & propios), len(set(cubiertos) & originales_ids),
            len(set(cubiertos) - originales_ids),
            'Caso SAGD propio sin fecha, fuera del catálogo' if cid == 'HAL' else '',
            ' | '.join(adicionales), pendientes, costo, decision, motivo,
            c['referencias_documentales'] + ' | datos/bursatiles/auditoria_calidad.md | '
            'docs/criterios_tratamiento_datos_financieros.md | codigo/financiero/instrumentos_proveedores.csv#' +
            inst['id_registro'] + ' | datos/bursatiles/inventario_disponibilidad.csv | '
            'datos/bursatiles/registro_descargas.csv' +
            (f"#adquisicion={registros[cid]['id_adquisicion']}" if cid in registros else '#sin_adquisicion') +
            ' | resultados/tabla_19_empresa_episodio_b3.csv#' + cid])))
        assert set(fila) == set(base_campos + EXTRAS)
        filas.append(fila)
    assert len({(r['id_candidato'], r['id_episodio']) for r in relaciones}) == len(relaciones)
    assert all({k: f[k] for k in base_campos} == c for f, c in zip(filas, base))
    elegidos = [f for f in filas if f['decision_b3'].startswith('Seleccionado')]
    assert len(elegidos) == 9
    assert all(not r['id_episodio'].startswith('CTRL') for r in relaciones)
    # Verifica otra vez que no se alteraron los 56 originales durante el procedimiento.
    for f in adquisiciones.values():
        assert d.huella(d.resolver(f['ruta_archivo'])) == f['sha256']
        assert d.huella(d.resolver(f['ruta_metadatos'])) == f['sha256_metadatos']
    escribir_csv(Path(salida_inventario), filas, base_campos + EXTRAS)
    escribir_csv(Path(salida_cruce), relaciones, list(relaciones[0]))
    fuentes = [CATALOGO, RAIZ / 'resultados/tabla_18_catalogo_episodios.md',
               RAIZ / 'resultados/tabla_16_serie_continua_dst_ae.csv', d.REGISTRO, d.vd.MAPA,
               d.REFERENCIAS, RAIZ / 'datos/bursatiles/inventario_disponibilidad.csv',
               RAIZ / 'datos/bursatiles/auditoria_calidad.md',
               RAIZ / 'docs/criterios_tratamiento_datos_financieros.md', Path(__file__),
               Path(__file__).with_name('criterios_seleccion_b3.py')]
    fuentes += sorted((RAIZ / 'docs/investigacion_empresas_candidatas/investigacion_inicial').glob('*.*'))
    fuentes += sorted((RAIZ / 'docs/investigacion_empresas_candidatas/investigacion_complementaria').glob('*.*'))
    manifiesto = dict(fecha_revision='2026-12-20',
        entorno=dict(python=platform.python_version(), pandas=pd.__version__, numpy=np.__version__),
        candidatos=len(filas), seleccionados=len(elegidos), excluidos=len(filas)-len(elegidos),
        relaciones_empresa_episodio=len(relaciones), pares_candidatos_catalogo_examinados=len(filas)*len(cat),
        adquisiciones_verificadas=len(adquisiciones), originales_csv_json_verificados=2*len(adquisiciones),
        sesiones_spy=len(spy), desde_fisica=inicio_fisico, hasta_fisica=fin_fisico,
        fuente_calendario='Fechas SPY local, auditoría de sesiones US contra exchange_calendars 4.13.1; sin nueva dependencia',
        inventario_base_sha256=hashlib.sha256(json.dumps(base, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
        fuentes_sha256={p.relative_to(RAIZ).as_posix(): d.huella(p) for p in fuentes},
        originales=[{k: f[k] for k in ('id_adquisicion', 'id_instrumento', 'ruta_archivo', 'sha256',
                                      'ruta_metadatos', 'sha256_metadatos')} for f in adquisiciones.values()],
        seleccionados_resumen=[{k: f[k] for k in ('id_candidato', 'inicio_tramo_utilizable_b3',
            'fin_tramo_utilizable_b3', 'sesiones_cierres_validos_b3', 'pares_consecutivos_potenciales_b3',
            'numero_episodios_relevantes_cubiertos_b3')} for f in elegidos])
    Path(salida_manifiesto).write_text(json.dumps(manifiesto, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    md = ['# Selección B3: resumen reproducible', '',
          'Generado por `codigo/financiero/seleccionar_universo_b3.py`. Evaluación: 2026-12-20.', '',
          f'{len(filas)} candidatos evaluados; {len(elegidos)} seleccionados; {len(filas)-len(elegidos)} excluidos.', '',
          '| Empresa (ID) | Tramo de cierres | Cierres válidos | Pares consecutivos potenciales | Episodios: vínculo previo + analogía adicional | Propios cubiertos | Costo |',
          '|---|---|---:|---:|---:|---:|---|']
    for f in elegidos:
        md.append(f"| {f['empresa']} ({f['id_candidato']}) | {f['inicio_tramo_utilizable_b3']}–{f['fin_tramo_utilizable_b3']} | {f['sesiones_cierres_validos_b3']} | {f['pares_consecutivos_potenciales_b3']} | {f['numero_episodios_vinculos_previos_cubiertos_b3']} + {f['numero_episodios_analogias_adicionales_b3']} | {f['numero_episodios_propios_cubiertos_b3']} | {f['costo_utilizacion_b3']} |")
    md += ['', 'Los pares requieren cuatro cierres positivos (empresa y SPY en dos sesiones consecutivas),',
           'identidad y ambos extremos dentro del tramo. No son rendimientos ni observaciones sincronizadas.',
           'La cobertura de episodios exige ambos cierres dentro del soporte documental existente;',
           'los soportes no definen ventanas econométricas. No se cuentan controles sin mecanismo documentado.', '',
           '| Excluido | Costo | Justificación |', '|---|---|---|']
    md += [f"| {f['id_candidato']} | {f['costo_utilizacion_b3']} | {f['justificacion_b3']} |"
           for f in filas if f['decision_b3'] == 'Excluido']
    Path(salida_resumen).write_text('\n'.join(md)+'\n', encoding='utf-8')
    return manifiesto


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directorio-salida', type=Path,
                        help='Escribe los cuatro resultados en otra carpeta; conserva inventario vigente')
    args = parser.parse_args()
    if args.directorio_salida:
        args.directorio_salida.mkdir(parents=True, exist_ok=True)
        out = args.directorio_salida
        resultado = ejecutar(out / INVENTARIO.name, out / CRUCE.name,
                             out / MANIFIESTO.name, out / RESUMEN.name)
    else:
        resultado = ejecutar()
    print(json.dumps({k: resultado[k] for k in ('candidatos', 'seleccionados', 'excluidos',
        'relaciones_empresa_episodio', 'originales_csv_json_verificados')}, ensure_ascii=False))
