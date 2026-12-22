"""Coteja textos y productos congelados, sin ejecutar análisis B3 ni usar red.

Escribe comprobantes nuevos bajo auditoria/integracion_estudiantil; no regenera
los manifiestos, mapas ni validaciones históricos de los PR #5 y #6.
"""
import ast
import csv
import hashlib
import importlib.util
import json
import math
import re
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

RAIZ = Path(__file__).resolve().parents[1]
AUD = RAIZ/'resultados/reporte_final/auditoria/integracion_estudiantil'
LOCAL = RAIZ/'resultados/entrega_final_local'
E = 'datos/bursatiles/procesados_locales/estimacion_b3/'
F = 'resultados/fisica_b3/definitivo/'
C = 'datos/bursatiles/procesados_locales/conjunta_b3/'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def leer(p):
    return json.loads((RAIZ/p).read_text())


def filas(p):
    with (RAIZ/p).open() as f:
        return list(csv.DictReader(f))


def guardar(nombre, valor):
    (AUD/nombre).write_text(json.dumps(valor, ensure_ascii=False, indent=2)+'\n')


def tabla(nombre, rows):
    with (AUD/nombre).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def prueba_preparacion():
    spec = importlib.util.spec_from_file_location('reproduccion', RAIZ/'codigo/reproducir_entrega_final.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    with tempfile.TemporaryDirectory(prefix='cierre-sintetico-') as tmp:
        root = Path(tmp)/'fuente'
        destino = Path(tmp)/'copia'
        m.RAIZ = root
        listado = root/'resultados/reporte_final/archivos_transferibles_privados.csv'
        listado.parent.mkdir(parents=True)
        permitidos = []
        for i in range(28):
            for sufijo in ['csv', 'json']:
                rel = f'datos/bursatiles/descargas_locales/empresas/sintetico_{i}.{sufijo}'
                p = root/rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text('dato sintetico\n')
                permitidos.append({'ruta_candidato': rel, 'sha256_candidato': sha(p)})
        with listado.open('w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(permitidos[0]))
            w.writeheader()
            w.writerows(permitidos)
        for base in [root, destino]:
            p = base/m.LOCAL/'producto.csv'
            p.parent.mkdir(parents=True)
            p.write_text('resultado sintetico\n')
            cache = base/'datos/bursatiles/descargas_locales/.cache_yfinance/cookies.db'
            cache.parent.mkdir(parents=True, exist_ok=True)
            cache.write_text('sesion sintetica\n')
        subprocess.run(['git', 'init', '-q', str(destino)], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        subprocess.run(['git', 'add', '--', str(m.LOCAL)], cwd=destino, check=True)
        fuente_antes = {str(p.relative_to(root)): sha(p) for p in root.rglob('*') if p.is_file()}
        copiados, retirados = m.preparar_originales_copia(destino)
        assert len(copiados) == 56 and len(retirados) == 1
        assert not (destino/m.LOCAL).exists()
        assert not subprocess.check_output(['git', 'ls-files', '--', str(m.LOCAL)], cwd=destino)
        assert not list(destino.rglob('*.db'))
        assert all(sha(root/p) == sha(destino/p) for p in copiados)
        assert fuente_antes == {str(p.relative_to(root)): sha(p) for p in root.rglob('*') if p.is_file()}
        (root/permitidos[0]['ruta_candidato']).write_text('discrepante\n')
        try:
            m.preparar_originales_copia(destino)
        except AssertionError:
            pass
        else:
            raise AssertionError('No rechazó una huella discrepante')
        assert all(sha(destino/p) == h for p, h in copiados.items())
        try:
            m.preparar_originales_copia(root)
        except ValueError:
            pass
        else:
            raise AssertionError('No rechazó destino dentro del origen')
    return {'originales_sinteticos_copiados': 56, 'fuente_preservada': True,
            'procesados_retirados_solo_de_copia': True, 'cache_omitida': True,
            'indice_copia_sin_procesados': True, 'commits_sinteticos': False,
            'hash_discrepante_rechazado_antes_de_limpiar': True,
            'destino_dentro_de_origen_rechazado': True,
            'cuadernos_estimacion_o_descargas_ejecutados': False}


def main():
    reporte = (RAIZ/'docs/reporte_final.pdf').read_text()
    readme = (RAIZ/'README.md').read_text()
    checks = []

    def comprobar(etiqueta, texto, valor, fuente, decimales=None):
        if decimales is None:
            assert str(valor) == str(texto), (etiqueta, texto, valor)
        else:
            actual = float(str(texto).replace('−', '-').replace(',', ''))
            assert math.isclose(actual, float(valor), rel_tol=0, abs_tol=0.500001*10**(-decimales)), (etiqueta, texto, valor)
        checks.append({'afirmacion': etiqueta, 'reportado': texto, 'valor_fuente': valor,
                       'fuente': fuente, 'decimales': decimales, 'estado': 'coincide'})

    # Los cinco cuadros estudiantiles: sólo lectura/selección de resultados.
    rows = [[x.strip() for x in l.strip('|').split('|')]
            for l in reporte.splitlines() if l.startswith('|')]
    coef = filas(E+'coeficientes_principales.csv')
    empresas = {x['id_candidato'] for x in coef}
    for r in rows:
        if len(r) == 5 and r[0] in empresas:
            for j, parametro in [(1, 'gamma_D'), (3, 'gamma_A')]:
                x = next(x for x in coef if x['id_candidato'] == r[0] and x['parametro'] == parametro)
                comprobar(f'Tabla 3 {r[0]} {parametro}', r[j], x['estimacion'], E+'coeficientes_principales.csv', 4)
                for k, t in zip(['ic95_inferior_marginal', 'ic95_superior_marginal'], r[j+1].strip('[]').split(',')):
                    comprobar(f'Tabla 3 {r[0]} {parametro} {k}', t.strip(), x[k], E+'coeficientes_principales.csv', 4)
        elif len(r) == 4 and r[0] in empresas and '[' not in r[2] and r[1].replace('.', '').isdigit():
            x = next(x for x in filas(E+'wald_conjunto_holm.csv') if x['id_candidato'] == r[0])
            for j, k in [(1, 'wald'), (2, 'p_original'), (3, 'p_holm')]:
                comprobar(f'Tabla 4 {r[0]} {k}', r[j], x[k], E+'wald_conjunto_holm.csv', len(r[j].split('.')[1]))
        elif len(r) == 4 and r[0] in empresas:
            x = next(x for x in filas('resultados/entrega_final_local/principal/tabla_01_muestra_empresa.csv') if x['id_candidato'] == r[0])
            comprobar(f'Tabla 1 {r[0]} N', int(r[3].replace(',', '')), int(x['intervalos_elegibles']), 'resultados/financiero/cobertura_b3.csv')
            # Primer cierre del intervalo, no primera sesión de rendimiento.
            with (RAIZ/'resultados/financiero/intervalos_elegibles_b3.csv').open() as f:
                intervalo = next(x for x in csv.DictReader(f) if x['id_candidato'] == r[0])
            comprobar(f'Tabla 1 {r[0]} primer cierre', r[2], intervalo['cierre_anterior_utc'][:10], 'resultados/financiero/intervalos_elegibles_b3.csv')
        elif len(r) == 4 and re.fullmatch(r'D\d+/A\d+', r[0]):
            config = r[0].replace('/', '_')
            for j, parametro in [(1, 'gamma_D'), (2, 'gamma_A')]:
                x = next(x for x in filas(E+'coeficientes_todos.csv') if x['id_candidato'] == 'EXC' and x['modelo'] == 'MDA' and x['configuracion'] == config and x['covarianza'] == 'HAC5' and x['parametro'] == parametro)
                comprobar(f'Tabla 5 {config} {parametro}', r[j], x['estimacion'], E+'coeficientes_todos.csv', 4)
            x = next(x for x in filas(E+'wald_complementarios.csv') if x['id_candidato'] == 'EXC' and x['configuracion'] == config and x['covarianza'] == 'HAC5')
            if r[3].startswith('<'):
                assert float(x['p_original']) < .00001
                checks.append({'afirmacion': f'Tabla 5 {config} p Wald', 'reportado': r[3], 'valor_fuente': x['p_original'], 'fuente': E+'wald_complementarios.csv', 'decimales': 5, 'estado': 'coincide'})
            else:
                comprobar(f'Tabla 5 {config} p Wald', r[3], x['p_original'], E+'wald_complementarios.csv', 5)
    regimen = next(x for x in filas(F+'tabla_b3d_04_regimenes_nueve_combinaciones.csv') if x['ambito'] == 'calendario_comun' and x['c_dst_nt'] == '100' and x['c_ae_nt'] == '1000')
    for nombre, col in [('Ninguno activo', 'ninguno'), ('Sólo Dst', 'solo_dst'), ('Sólo AE', 'solo_ae'), ('Ambos', 'ambos')]:
        r = next(x for x in rows if x[0] == nombre)
        comprobar('Tabla 2 '+col, int(r[1].replace(',', '')), int(regimen[col]), F+'tabla_b3d_04_regimenes_nueve_combinaciones.csv')
        comprobar('Tabla 2 porcentaje '+col, r[2].strip('%'), 100*float(regimen['prop_'+col]), F+'tabla_b3d_04_regimenes_nueve_combinaciones.csv', 2)
    afirm = leer('resultados/entrega_final_local/afirmaciones_cuantitativas.json')
    muestra = filas(E+'muestra_modelos.csv')
    comprobar('N total', 47220, sum(int(x['n']) for x in muestra if x['modelo'] == 'M0'), E+'muestra_modelos.csv')
    comprobar('Especificaciones', 72, len(muestra), E+'muestra_modelos.csv')
    comprobar('Intervalos únicos', 7185, int(regimen['n']), F+'tabla_b3d_04_regimenes_nueve_combinaciones.csv')
    for empresa in empresas:
        assert len({(x['n'], x['sha256_claves']) for x in muestra if x['id_candidato'] == empresa}) == 1
    for grupo, archivo, n, rechazos in [('individuales', 'contrastes_fisicos_holm.csv', 18, 0), ('conjuntos', 'wald_conjunto_holm.csv', 9, 1)]:
        data = filas(E+archivo)
        comprobar('Tamaño familia '+grupo, n, len(data), E+archivo)
        comprobar('Rechazos '+grupo, rechazos, sum(x['rechazo_holm_005'] == 'True' for x in data), E+archivo)
        assert afirm[grupo]['rechazos_holm_005'] == rechazos
    x = next(x for x in coef if x['id_candidato'] == 'EXC' and x['parametro'] == 'gamma_D')
    for valor, col in [('0.5202', 'estimacion'), ('0.1728', 'ic95_inferior_marginal'), ('0.8676', 'ic95_superior_marginal')]:
        assert valor in readme and valor in reporte
        comprobar('EXC repetición README/reporte '+col, valor, x[col], E+'coeficientes_principales.csv', 4)
    ajustes = filas('resultados/entrega_final_local/principal/tabla_06_ajuste_incremental.csv')
    for empresa, texto in [('EXC', '0.210'), ('TRMB', '0.073'), ('RTX', '0.068')]:
        x = next(x for x in ajustes if x['id_candidato'] == empresa and x['modelo'] == 'MDA')
        comprobar('Incremento R2 pp '+empresa, texto, 100*float(x['delta_r2_vs_M0']), 'resultados/entrega_final_local/principal/tabla_06_ajuste_incremental.csv', 3)
    for config, cov, texto in [('D100_A1000', 'HC1', '0.00341'), ('D100_A1000', 'HAC10', '0.00121'), ('D100_A1000', 'HAC20', '0.00100'), ('D50_A1000', 'HAC5', '0.94560')]:
        x = next(x for x in filas(E+'wald_complementarios.csv') if x['id_candidato'] == 'EXC' and x['configuracion'] == config and x['covarianza'] == cov)
        comprobar('EXC Wald '+config+' '+cov, texto, x['p_original'], E+'wald_complementarios.csv', 5)
    for parametro, limites in [('gamma_D', ['0.4947', '0.5680']), ('gamma_A', ['−0.0634', '−0.0318'])]:
        valores = [float(x['estimacion']) for x in filas(E+'exclusiones_bloques.csv') if x['id_candidato'] == 'EXC' and x['parametro'] == parametro]
        for etiqueta, valor, texto in zip(['mínimo', 'máximo'], [min(valores), max(valores)], limites):
            comprobar('EXC exclusión '+parametro+' '+etiqueta, texto, valor, E+'exclusiones_bloques.csv', 4)
    comprobar('Gammas con cambio de signo', 7, sum(int(x['cambios_signo_umbral']) > 0 for x in filas(E+'estabilidad.csv')), E+'estabilidad.csv')
    for prueba, n in [('Jarque_Bera', 9), ('Koenker_BP', 4), ('BG5', 4), ('ARCH5', 8)]:
        comprobar('Rechazos residuales '+prueba, n, sum(float(x['p_diagnostico_asintotico']) < .05 for x in filas(E+'pruebas_residuos.csv') if x['prueba'] == prueba), E+'pruebas_residuos.csv')
    x = next(x for x in filas(E+'dependencia_contemporanea.csv') if x['empresa_1'] == 'HAL' and x['empresa_2'] == 'SLB')
    comprobar('Correlación residuos HAL/SLB', '0.704', x['correlacion_residuos'], E+'dependencia_contemporanea.csv', 3)
    repro = leer('resultados/entrega_final_local/reproduccion_certificada/ejecucion.json')
    for k, n in [('productos_comparados', 97), ('iguales_sha256', 96)]:
        comprobar('Reproducción histórica '+k, n, repro[k], 'resultados/entrega_final_local/reproduccion_certificada/ejecucion.json')
    assert repro['flujo_definitivo_reproducido'] and not repro['instalacion_entorno_limpio']
    log_pruebas = (LOCAL/'reproduccion_certificada/continuacion_pruebas.log').read_text()
    comprobar('Pruebas históricas aprobadas', 102, sum(map(int, re.findall(r'Ran (\d+) tests', log_pruebas))), 'resultados/entrega_final_local/reproduccion_certificada/continuacion_pruebas.log')
    assert len(re.findall(r'^OK$', log_pruebas, re.M)) == 4
    verif = leer('resultados/entrega_final_local/auditoria/verificacion_independiente.json')
    comprobar('Máximo QR/SVD', '9.99e-15', verif['QR_SVD_max_absoluto'], 'resultados/entrega_final_local/auditoria/verificacion_independiente.json', 17)
    comprobar('Máximo HAC independiente', '1.55e-15', verif['HAC_independiente_muestras_reales_max'], 'resultados/entrega_final_local/auditoria/verificacion_independiente.json', 17)

    # Cifras físicas, de adquisición y de diagnóstico previo ya publicadas.
    for x in filas('resultados/tabla_16_serie_continua_dst_ae.csv'):
        for k, valor in [('horas_en_archivos', 250560), ('horas_que_faltan', 0), ('horas_duplicadas', 0), ('horas_con_codigo_de_faltante', 0)]:
            comprobar(x['variable']+' '+k, valor, int(x[k]), 'resultados/tabla_16_serie_continua_dst_ae.csv')
        comprobar(x['variable']+' fin UTC', '2026-08-01 23:00:00', x['hasta_ut'], 'resultados/tabla_16_serie_continua_dst_ae.csv')
    for evento, dst, ae in [('EV-2024-GAN', -406, 1966), ('EV-2022-02', -66, 1175), ('EV-1989-03', -589, 1884)]:
        fuente = 'resultados/tabla_07_resumen_omni_eventos.csv'
        data = filas(fuente)
        x = next(x for x in data if evento in x.values())
        # Los encabezados de esta tabla histórica se identifican por contenido.
        assert str(float(dst)) in x.values() and str(float(ae)) in x.values(), evento
        checks.append({'afirmacion': evento+' Dst/AE', 'reportado': f'{dst}/{ae}', 'valor_fuente': f'{dst}/{ae}', 'fuente': fuente, 'decimales': 0, 'estado': 'coincide'})
    x = next(x for x in filas(F+'tabla_b3d_08_correlaciones_regresores.csv') if x['ambito'] == 'calendario_comun' and x['c_dst_nt'] == '100' and x['c_ae_nt'] == '1000')
    comprobar('Pearson intensidades', '0.70', x['pearson_x'], F+'tabla_b3d_08_correlaciones_regresores.csv', 2)
    data = filas(C+'diseno.csv')
    comprobar('Diseños completos', 81, len(data), C+'diseno.csv')
    assert all(x['rango_numerico'] == x['rango_algebraico_certificado'] == '4' for x in data)
    for empresa in ['RTX', 'EXC']:
        x = next(x for x in data if x['id_candidato'] == empresa and x['c_dst_nt'] == '100' and x['c_ae_nt'] == '1000')
        comprobar('Leverage previo '+empresa, '0.39', x['leverage_max'], C+'diseno.csv', 2)
        for regresor, texto in [('z_dst', '72'), ('z_ae', '53' if empresa == 'RTX' else '50')]:
            x = next(x for x in filas(C+'concentracion.csv') if x['id_candidato'] == empresa and x['c_dst_nt'] == '100' and x['c_ae_nt'] == '1000' and x['regresor'] == regresor and x['tolerancia'] == '0')
            comprobar('Top3 % Z2 '+empresa+' '+regresor, texto, 100*float(x['top3_bloques_fraccion_suma_z2']), C+'concentracion.csv', 0)
            if regresor == 'z_dst':
                comprobar('Intervalos Dst '+empresa, 35, int(x['intervalos_activos']), C+'concentracion.csv')
                comprobar('Bloques Dst '+empresa, 26, int(x['bloques']), C+'concentracion.csv')
    for indice, umbral, n in [('dst', 100, 120), ('ae', 1000, 422)]:
        campo = 'c_dst_nt' if indice == 'dst' else 'c_ae_nt'
        x = next(x for x in filas(F+'tabla_b3d_06_bloques_activacion.csv') if x['indice'] == indice and x['ambito'] == 'calendario_comun' and x['tolerancia'] == '0' and float(x[campo]) == umbral)
        comprobar('Bloques calendario '+indice, n, int(x['bloques']), F+'tabla_b3d_06_bloques_activacion.csv')
    for umbral, n in [('Dst 50', 19), ('Dst 100', 18), ('Dst 200', 17), ('AE 500', 19), ('AE 1000', 19), ('AE 1500', 14)]:
        x = next(x for x in filas(F+'tabla_b3d_11_episodios_representados_por_umbral.csv') if x['umbral'] == umbral)
        comprobar('Cobertura documental '+umbral, n, int(x['episodios_doc']), F+'tabla_b3d_11_episodios_representados_por_umbral.csv')
    data = filas('resultados/tabla_19_empresa_episodio_b3.csv')
    cubiertos = [x for x in data if x['episodio_relevante_cubierto_b3'] == 'si']
    comprobar('Vínculos cubiertos', 82, len(cubiertos), 'resultados/tabla_19_empresa_episodio_b3.csv')
    comprobar('Episodios únicos cubiertos', 19, len({x['id_episodio'] for x in cubiertos}), 'resultados/tabla_19_empresa_episodio_b3.csv')
    comprobar('Candidatos', 28, len(filas('docs/investigacion_empresas_candidatas/empresas_candidatas.csv')), 'docs/investigacion_empresas_candidatas/empresas_candidatas.csv')
    comprobar('Registros documentales complementarios', 46, len(filas('docs/investigacion_empresas_candidatas/investigacion_complementaria/afectaciones_geomagneticas.csv')), 'docs/investigacion_empresas_candidatas/investigacion_complementaria/afectaciones_geomagneticas.csv')
    tabla('cotejo_cifras.csv', checks)

    # Procedencia de las tablas y figuras originales: nunca se regeneran.
    hashes = []
    for nombre, x in leer('resultados/entrega_final_local/principal/procedencia_tablas.json').items():
        for ruta, h in {x['ruta']: x['sha256'], **x['fuentes_sha256']}.items():
            assert sha(RAIZ/ruta) == h, ruta
            hashes.append(ruta)
    editorial = leer('resultados/reporte_final/figuras/manifiesto_figuras_reporte.json')
    for ruta, h in editorial['fuentes_originales_sha256'].items():
        assert sha(RAIZ/ruta) == h, ruta
        hashes.append(ruta)
    for nombre, h in editorial['productos_sha256'].items():
        assert sha(RAIZ/'resultados/reporte_final/figuras'/nombre) == h, nombre
    for nombre, x in leer('resultados/entrega_final_local/principal/figuras/procedencia_figuras.json').items():
        assert sha(RAIZ/x['origen']) == x['sha256']
        assert sha(LOCAL/'principal/figuras'/nombre) == x['sha256']
    paquete = leer('resultados/entrega_final_local/manifiesto_paquete_privado.json')
    for ruta, h in paquete['archivos_sha256'].items():
        assert sha(LOCAL/'paquete_privado'/ruta) == h, ruta
    permitidos = filas('resultados/reporte_final/archivos_transferibles_privados.csv')
    assert len(permitidos) == 716
    assert all(not any(a.startswith('.cache') for a in Path(x['ruta_candidato']).parts)
               and Path(x['ruta_candidato']).suffix not in {'.db', '.key', '.pem', '.pyc'} for x in permitidos)
    originales = [x for x in permitidos if x['ruta_candidato'].startswith('datos/bursatiles/descargas_locales/')]
    assert len(originales) == 56
    for x in originales:
        assert sha(RAIZ/x['ruta_candidato']) == x['sha256_candidato']
    assert leer('resultados/reporte_final/auditoria/integracion_estudiantil/consulta_visibilidad.json')['respuesta']['visibility'] == 'public'

    # Rutas desde cada documento; distinguir destinos privados de enlaces rotos.
    mapa = {x['destino_entrega']: x for x in filas('resultados/reporte_final/mapa_rutas_entrega.csv') if x['destino_entrega']}
    enlaces = []
    for nombre in ['README.md', 'docs/reporte_final.pdf', 'lista_de_verificacion.md', 'docs/cierre_entrega_estudiantes.md', 'docs/reproducibilidad_entrega_final.md']:
        texto = (RAIZ/nombre).read_text()
        for url in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', texto):
            if urlsplit(url).scheme or url.startswith('//'):
                continue
            ruta, _, anchor = unquote(url).partition('#')
            p = ((RAIZ/nombre).parent/ruta).resolve() if ruta else RAIZ/nombre
            rel = str(p.relative_to(RAIZ))
            if p.exists():
                estado = 'disponible local'
                if anchor and p.suffix == '.md':
                    titulos = [re.sub(r'[^\w\- ]', '', h.lower()).replace(' ', '-') for h in re.findall(r'^#+ (.*)$', p.read_text(), re.M)]
                    assert anchor in titulos, (nombre, url, 'ancla ausente')
            elif p.parent == AUD and p.name in {'rutas_verificadas.csv', 'verificacion_final.json'}:
                estado = 'comprobante generado por esta ejecución'
            else:
                assert rel in mapa, (nombre, url, 'sin correspondencia')
                origen = RAIZ/mapa[rel]['origen_local']
                assert origen.is_file() and sha(origen) == mapa[rel]['sha256_origen'], rel
                estado = 'pendiente de transferencia privada; origen y hash comprobados'
            enlaces.append({'documento': nombre, 'enlace': url, 'destino': rel, 'estado': estado})
    tabla('rutas_verificadas.csv', enlaces)
    lineas_cifras = []
    for nombre, texto in [('README.md', readme), ('docs/reporte_final.pdf', reporte)]:
        seccion = ''
        for n, linea in enumerate(texto.splitlines(), 1):
            if linea.startswith('#'):
                seccion = linea
            if not re.search(r'\d', linea):
                continue
            if '## 14.' in seccion:
                clase, fuentes = 'referencia bibliográfica; revisión humana confirmada, sin nueva consulta externa', 'Bibliografía estudiantil y registros documentales originales'
            elif re.match(r'###? [23]\.', seccion):
                clase, fuentes = 'física/documental; contraste de registros locales y confirmación bibliográfica humana', 'docs/marco_conceptual.md; resultados/tabla_07_resumen_omni_eventos.csv; resultados/tabla_16_serie_continua_dst_ae.csv; resultados/reporte_final/figuras/manifiesto_figuras_reporte.json; docs/investigacion_empresas_candidatas/investigacion_inicial/; docs/investigacion_empresas_candidatas/investigacion_complementaria/'
            else:
                clase, fuentes = 'resultados/diseño o metadatos del texto estudiantil', 'cotejo_cifras.csv; docs/evidencia_reporte_final.pdf; ficha_especificacion.md; texto estudiantil recibido'
            lineas_cifras.append({'documento': nombre, 'linea': n, 'seccion': seccion, 'texto': linea, 'clase_y_alcance': clase, 'fuentes': fuentes})
    tabla('inventario_lineas_con_cifras.csv', lineas_cifras)
    # Existencia/decodificación de figuras elegidas, incluso las aún privadas.
    from PIL import Image
    figuras = []
    for nombre, texto in [('README.md', readme), ('docs/reporte_final.pdf', reporte)]:
        for url in re.findall(r'!\[[^\]]*\]\(([^)]+)\)', texto):
            p = ((RAIZ/nombre).parent/url).resolve()
            rel = str(p.relative_to(RAIZ))
            if not p.exists():
                p = RAIZ/mapa[rel]['origen_local']
            if p.suffix == '.svg':
                xml = ET.parse(p)
                assert not any(e.tag.split('}')[-1] in {'script', 'foreignObject'} for e in xml.iter())
            else:
                with Image.open(p) as im:
                    im.verify()
            figuras.append(rel)

    antes = leer('resultados/reporte_final/auditoria/integracion_estudiantil/integridad_antes.json')
    modificados, faltantes = [], []
    for ruta, h in antes['archivos_sha256'].items():
        p = RAIZ/ruta
        if not p.is_file():
            faltantes.append(ruta)
        elif sha(p) != h:
            modificados.append(ruta)
    autorizados = {'.gitignore', 'README.md', 'docs/reporte_final.pdf', 'lista_de_verificacion.md',
                   'ficha_especificacion.md', 'codigo/reproducir_entrega_final.py',
                   'docs/bitacora_investigacion.md', 'docs/itinerario.md',
                   'docs/preparacion_reporte_final.pdf', 'docs/evidencia_reporte_final.pdf',
                   'docs/reproducibilidad_entrega_final.md', 'docs/cierre_academico.md',
                   'resultados/README_entrega_final.md'}
    assert not faltantes and set(modificados) <= autorizados, (faltantes, modificados)
    assert sha(RAIZ/'.git/index') == antes['index_sha256']
    assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=RAIZ, text=True).strip() == antes['base_git']
    for p in (RAIZ/'codigo').rglob('*.py'):
        ast.parse(p.read_text(), filename=str(p))
    subprocess.run(['git', 'diff', '--check'], cwd=RAIZ, check=True)
    sintetica = prueba_preparacion()
    guardar('prueba_preparacion_reproduccion.json', sintetica)
    resumen = {'fecha_utc': datetime.now(timezone.utc).isoformat(), 'base_git': antes['base_git'],
               'archivos_preexistentes_comprobados': len(antes['archivos_sha256']),
               'archivos_preexistentes_identicos': len(antes['archivos_sha256'])-len(modificados),
               'archivos_modificados_autorizados': modificados, 'archivos_faltantes': faltantes,
               'cotejos_cifras': len(checks), 'rutas_comprobadas': len(enlaces),
               'rutas_pendientes_privadas': sum('pendiente' in x['estado'] for x in enlaces),
               'figuras_comprobadas': sorted(set(figuras)),
               'fuentes_tablas_editoriales_comprobadas': len(set(hashes)),
               'archivos_candidato_historico_comprobados': len(paquete['archivos_sha256']),
               'archivos_transferibles': len(permitidos), 'visibilidad_confirmada': 'public',
               'transferencia_financiera_realizada': False, 'datos_o_resultados_modificados': False,
               'codigo_analitico_modificado': False, 'ajuste_preparacion_reproduccion': True,
               'reestimacion_o_analisis_nuevo': False, 'instalacion_maquina_limpia_comprobada': False,
               'index_identico': True, 'head_identico': True, 'commit': False, 'push': False}
    guardar('verificacion_final.json', resumen)
    print(json.dumps(resumen, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
