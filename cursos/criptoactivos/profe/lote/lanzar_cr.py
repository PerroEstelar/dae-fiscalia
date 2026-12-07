# -*- coding: utf-8 -*-
r"""Criptoactivos, videos de profe (6 dic 2026): la tanda entera, de las fuentes a los subtítulos.

1. `limpia_sy.py`: las cinco grabaciones de StreamYard sin el logo (las de Yefrin no se tocan).
2. `profe_cadena.py` de cada plan, uno tras otro, con prioridad baja: `componer titulo cartones` (Alejandro) o
   `componer cartones` (Yefrin, `SIN_TITULO`).
3. `entrega_ffmpeg.py` al mismo tiempo, con `cola.txt` = los planes y FIN: espera el «LOTE LISTO» de cada uno, arma la
   línea de Resolve, saca el MP4 de la línea, lo copia a `G:\My Drive\_MA subidas` y hace la hoja de revisión.
4. Por cada entrega buena: Scribe sobre el video entregado (`stt_final.py`) y el `.srt` (`srt_de_stt.py`, con
   `subtitulos/correcciones.json`), copiado junto al video en 05 EXPORTS y a la carpeta de paso.

Con el entorno completo (la entrega necesita el módulo de Resolve). Log: D:/DAE/_tmp/cr_p/lanzar.log

    python lanzar_cr.py                 todo
    python lanzar_cr.py subtitulos [plan_x …]   solo el paso 4 (para las entregas que ya estén)
    python lanzar_cr.py solo plan_x …   los pasos 2 a 4 de esos planes, sin la limpieza
"""
import importlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time

PY = sys.executable
AQUI = os.path.dirname(os.path.abspath(__file__))
PROFE = os.path.dirname(AQUI)
sys.path.insert(0, PROFE)
M = 'D:/DAE/_repo/herramientas/montaje/'
H = 'D:/DAE/_repo/herramientas/subtitulos/'
S = 'D:/DAE/_repo/cursos/criptoactivos/subtitulos/'
T = 'D:/DAE/_tmp/cr_p/'
PASO = 'G:/My Drive/_MA subidas/'
PLANES = ['plan_cru1i', 'plan_cru2i', 'plan_cru1c', 'plan_cru4i', 'plan_cru3i', 'plan_cru4c', 'plan_cru3c', 'plan_crcc',
          'plan_crci', 'plan_cru2c']
BAJA = 0x00000008 | 0x00000200
log = open(T + 'lanzar.log', 'a', encoding='utf-8')


def w(*a):
    print(time.strftime('%H:%M:%S'), *a, file=log, flush=True)


def limpia():
    r = subprocess.run([PY, '-X', 'utf8', AQUI + '/limpia_sy.py'], capture_output=True, text=True, errors='replace')
    s = open(T + 'limpia.log', encoding='utf-8').read()
    w('limpia rc', r.returncode, r.stderr[-300:] if r.returncode else '')
    return s.rstrip().endswith('LIMPIA LISTA')


def cadenas():
    env = dict(os.environ, PYTHONUTF8='1')
    for p in PLANES:
        P = importlib.import_module(p)
        pasos = ['componer', 'cartones'] if getattr(P, 'SIN_TITULO', False) else ['componer', 'titulo', 'cartones']
        t = time.time()
        r = subprocess.run([PY, '-X', 'utf8', M + 'profe_cadena.py', p] + pasos, capture_output=True, text=True,
                           errors='replace', env=env, creationflags=0x00004000)
        s = open(P.TMP + '/cadena.log', encoding='utf-8', errors='replace').read() if os.path.exists(P.TMP + '/cadena.log') else ''
        w('cadena', p, 'rc', r.returncode, '%.0f s' % (time.time() - t), 'LISTO' if 'LOTE LISTO' in s else 'FALLO')


def manifiesto():
    if os.path.exists(S + 'manifiesto.json'):
        man = json.load(open(S + 'manifiesto.json', encoding='utf-8'))
    else:
        man = []
    claves = {m['clave'] for m in man}
    for p in PLANES:
        P = importlib.import_module(p)
        k = P.PREFIJO.lower()
        if k not in claves:
            nombre = P.EXPORT % getattr(P, 'VERSION', 1)
            man.append({'clave': k, 'video': '%s/05 EXPORTS/%s.mp4' % (P.R, nombre), 'nombre': nombre,
                        'carpeta': '1ep4JgkQp3lSX7SzjF8VdyJG2Y7HdONIH'})
    open(S + 'manifiesto.json', 'w', encoding='utf-8', newline='\n').write(json.dumps(man, ensure_ascii=False, indent=1))
    return man


def _entrega_log():
    return open(T + 'lote_entrega.log', encoding='utf-8', errors='replace').read() if os.path.exists(T + 'lote_entrega.log') else ''


def subtitulos(esperar=True, arranques=0):
    """`arranques`: cuántos «entrega_ffmpeg: arranca» había en el log ANTES de lanzar esta entrega. Hasta que no aparece
    uno más, el log es el de la tanda anterior (con su «ENTREGAS LISTAS»): el 6 dic, en el modo `solo`, rehízo los nueve
    .srt de la tanda vieja y terminó sin esperar al nuevo. Solo se miran los `PLANES` de esta corrida."""
    man = [m for m in manifiesto() if 'plan_' + m['clave'] in PLANES]
    hechos = set()
    while True:
        s = _entrega_log()
        if esperar and s.count('entrega_ffmpeg: arranca') <= arranques:
            time.sleep(10)
            continue
        s = s[s.rfind('entrega_ffmpeg: arranca'):] if 'entrega_ffmpeg: arranca' in s else s
        for m in man:
            p = 'plan_' + m['clave']
            if m['clave'] in hechos or not os.path.exists(m['video']):
                continue
            if esperar and ('entrega %s rc 0 True' % p) not in s:
                continue
            srt = '%ssrt/%s.srt' % (T, m['nombre'])
            if not os.path.exists('%sstt_final/%s.json' % (T, m['clave'])):
                r = subprocess.run([PY, H + 'stt_final.py', S + 'manifiesto.json', T + 'stt_final', m['clave']],
                                   capture_output=True, text=True, errors='replace')
                if r.returncode:
                    w('STT FALLO', m['clave'], r.stderr[-300:]); hechos.add(m['clave']); continue
            r = subprocess.run([PY, H + 'srt_de_stt.py', S + 'manifiesto.json', T + 'stt_final', T + 'srt',
                                S + 'correcciones.json', m['clave']], capture_output=True, text=True, errors='replace')
            w('srt', m['clave'], r.returncode, r.stdout.strip()[-300:], r.stderr[-300:] if r.returncode else '')
            if os.path.exists(srt):
                shutil.copyfile(srt, os.path.dirname(m['video']) + '/' + m['nombre'] + '.srt')
                shutil.copyfile(srt, PASO + m['nombre'] + '.srt.parcial')
                os.replace(PASO + m['nombre'] + '.srt.parcial', PASO + m['nombre'] + '.srt')
            hechos.add(m['clave'])
        fin = 'ENTREGAS LISTAS' in s
        if not esperar or fin or len(hechos) == len(man):
            break
        time.sleep(30)
    w('SUBTITULOS LISTOS', len(hechos), 'de', len(man))


if __name__ == '__main__':
    if sys.argv[1:2] == ['subtitulos']:
        PLANES = sys.argv[2:] or PLANES
        subtitulos(esperar=False)
        sys.exit(0)
    if sys.argv[1:2] == ['solo']:
        # `python lanzar_cr.py solo plan_cru2c …`: solo esos planes, sin la limpieza (el cierre de la U2, 6 dic)
        PLANES = sys.argv[2:]
        w('solo', PLANES)
    elif not limpia():
        w('LIMPIA FALLO: no sigo'); sys.exit(1)
    open(T + 'cola.txt', 'w', encoding='utf-8').write('\n'.join(PLANES) + '\nFIN\n')
    hilo = threading.Thread(target=cadenas)
    hilo.start()
    time.sleep(5)
    antes = _entrega_log().count('entrega_ffmpeg: arranca')
    subprocess.Popen([PY, '-X', 'utf8', AQUI + '/entrega_ffmpeg.py'], stdout=open(T + 'entrega.out', 'w'),
                     stderr=subprocess.STDOUT, env=dict(os.environ), creationflags=BAJA)
    subtitulos(arranques=antes)
    hilo.join()
    w('LANZAR FIN')
