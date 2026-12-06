# -*- coding: utf-8 -*-
"""Gerencia judicial, bienvenida v2 (5 dic 2026): espera la fuente editada («EDIT LISTO … OK» en edit/editar.log) y lanza
la cadena (componer y cartones de plan_gjci2), la entrega (entrega_ffmpeg: línea de Resolve + MP4) y, cuando la entrega
queda bien, los subtítulos: entrada `gjci2` en el manifiesto, las correcciones de `gjci` copiadas a `gjci2`, Scribe
sobre el video entregado (stt_final.py) y el .srt (srt_de_stt.py), que se copia junto al video en 05 EXPORTS.
Con el entorno completo (la entrega necesita el módulo de Resolve). Log: D:/DAE/_tmp/gjci2/gjci2.log"""
import json
import os
import shutil
import subprocess
import sys
import time

T = 'D:/DAE/_tmp/gjci2/'
GP = 'D:/DAE/_tmp/gj_p/'
H = 'D:/DAE/_repo/herramientas/subtitulos/'
S = 'D:/DAE/_repo/cursos/gerencia_judicial/subtitulos/'
R = 'E:/DAE MASTER/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL/VIDEOS PROFE/CURSO/INICIO/05 EXPORTS/'
NOMBRE = 'gerenciajudicial - CURSO - INICIO-v2'
F = 0x00000008 | 0x00000200
log = open(T + 'gjci2.log', 'a', encoding='utf-8')


def w(*a):
    print(time.strftime('%H:%M:%S'), *a, file=log, flush=True)


def esperar_edit():
    while True:
        s = open(T + 'edit/editar.log', encoding='utf-8', errors='replace').read()
        if 'EDIT LISTO' in s:
            return 'OK' in s[s.rfind('EDIT LISTO'):].split('\n')[0]
        if 'ERROR' in s[s.rfind('pieza 00'):]:
            return False
        time.sleep(10)


def lanzar():
    if not esperar_edit():
        w('EDIT FALLO: no sigo'); sys.exit(1)
    w('edit listo: lanzo cadena y entrega')
    open(GP + 'cola.txt', 'w', encoding='utf-8').write('plan_gjci2\nFIN\n')
    desde = os.path.getsize(GP + 'lote_entrega.log')    # solo lo que escriba esta entrega
    env = dict(os.environ)
    subprocess.Popen([sys.executable, '-X', 'utf8', 'D:/DAE/_repo/herramientas/montaje/profe_cadena.py', 'plan_gjci2',
                      'componer', 'cartones'], stdout=open(T + 'cadena.out', 'w'), stderr=subprocess.STDOUT, env=env,
                     creationflags=F)
    time.sleep(5)
    subprocess.Popen([sys.executable, '-X', 'utf8', 'D:/DAE/_repo/cursos/gerencia_judicial/profe/lote/entrega_ffmpeg.py'],
                     stdout=open(T + 'entrega.out', 'w'), stderr=subprocess.STDOUT, env=env, creationflags=F)
    subtitulos(desde)


def subtitulos(desde=0):
    while True:
        with open(GP + 'lote_entrega.log', 'rb') as f:
            f.seek(desde)
            s = f.read().decode('utf-8', 'replace')
        if 'entrega_ffmpeg: arranca' not in s:
            time.sleep(10)
            continue
        s = s[s.rfind('entrega_ffmpeg: arranca'):]
        if 'entrega plan_gjci2 rc 0 True' in s and os.path.exists(R + NOMBRE + '.mp4'):
            break
        if any(x in s for x in ('entrega plan_gjci2 rc 0 False', 'FALLO plan_gjci2', 'SIN CADENA plan_gjci2',
                                'EXCEPCION plan_gjci2', 'ENTREGAS LISTAS')):
            w('ENTREGA FALLO: no sigo'); sys.exit(1)
        time.sleep(30)
    w('entrega lista', os.path.getsize(R + NOMBRE + '.mp4'))
    man = json.load(open(S + 'manifiesto.json', encoding='utf-8'))
    if not any(m['clave'] == 'gjci2' for m in man):
        man.append({'clave': 'gjci2', 'video': R + NOMBRE + '.mp4', 'nombre': NOMBRE,
                    'carpeta': '1Is3yRM6apr3Q6G9bhDFRghKy8B82YQuZ'})
        open(S + 'manifiesto.json', 'w', encoding='utf-8', newline='\n').write(json.dumps(man, ensure_ascii=False, indent=1))
        w('manifiesto: gjci2 agregado')
    cor = json.load(open(S + 'correcciones.json', encoding='utf-8'))
    if 'gjci2' not in cor and 'gjci' in cor:
        cor['gjci2'] = cor['gjci']
        open(S + 'correcciones.json', 'w', encoding='utf-8', newline='\n').write(json.dumps(cor, ensure_ascii=False, indent=1))
        w('correcciones: gjci copiadas a gjci2')
    JS, SRT = GP + 'stt_final', GP + 'srt'
    if not os.path.exists(JS + '/gjci2.json'):
        r = subprocess.run([sys.executable, H + 'stt_final.py', S + 'manifiesto.json', JS, 'gjci2'], capture_output=True,
                           text=True, errors='replace')
        if r.returncode or not os.path.exists(JS + '/gjci2.json'):
            w('STT FALLO', r.stderr[-400:]); sys.exit(1)
    w('stt listo')
    r = subprocess.run([sys.executable, H + 'srt_de_stt.py', S + 'manifiesto.json', JS, SRT, S + 'correcciones.json',
                        'gjci2'], capture_output=True, text=True, errors='replace')
    w('srt', r.returncode, r.stdout.strip()[-300:], r.stderr[-300:] if r.returncode else '')
    f = '%s/%s.srt' % (SRT, NOMBRE)
    if r.returncode or not os.path.exists(f):
        sys.exit(1)
    shutil.copyfile(f, R + NOMBRE + '.srt')
    w('GJCI2 FIN LISTO')


if __name__ == '__main__':
    if sys.argv[1:2] == ['subtitulos']:
        subtitulos(int(sys.argv[2]) if len(sys.argv) > 2 else 0)
    else:
        lanzar()
