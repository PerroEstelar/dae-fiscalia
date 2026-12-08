# -*- coding: utf-8 -*-
"""Gerencia judicial, VIDEOS IA (HeyGen, 7 dic 2026; copia del de Estandares interamericanos) (28 nov 2026): subtitulos de cada entrega en cuanto sale.
Sigue cola.txt (termina con FIN): por cada plan espera su MP4 en 05 EXPORTS, le pasa Scribe (stt_final.py), arma el
.srt y el .vtt (srt_de_stt.py con subtitulos/correcciones.json) y deja el .srt al lado del MP4.
Log: D:/DAE/_tmp/gj_ia/subs/subtitular.log"""
import importlib, json, os, shutil, subprocess, sys, time
PY = sys.executable
SUBT = 'D:/DAE/_repo/herramientas/subtitulos/'
CUR = 'D:/DAE/_repo/cursos/gerencia_judicial/'
sys.path.insert(0, CUR + 'ia')
T = 'D:/DAE/_tmp/gj_ia/'
S = T + 'subs/'
MAN = CUR + 'subtitulos/manifiesto.json'
log = open(S + 'subtitular.log', 'a', encoding='utf-8')


def w(*a):
    print(time.strftime('%H:%M:%S'), *a, file=log, flush=True)


def cola():
    try:
        return [l.strip() for l in open(T + 'cola.txt', encoding='utf-8') if l.strip()]
    except OSError:
        return []


def uno(p):
    P = importlib.import_module(p)
    clave = p.replace('plan_', '')
    nombre = P.EXPORT % getattr(P, 'VERSION', 1)
    mp4 = '%s/05 EXPORTS/%s.mp4' % (P.R, nombre)
    srt = mp4[:-4] + '.srt'
    if os.path.exists(srt):
        w('ya tiene srt', p); return True
    if not os.path.exists(mp4):
        return False
    if time.time() - os.path.getmtime(mp4) < 20:
        return False
    man = json.load(open(MAN, encoding='utf-8'))
    if clave not in [m['clave'] for m in man]:
        man.append({'clave': clave, 'video': mp4, 'nombre': nombre, 'carpeta': ''})
        json.dump(man, open(MAN, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    r = subprocess.run([PY, '-X', 'utf8', SUBT + 'stt_final.py', MAN, S[:-1], clave], capture_output=True, text=True, errors='replace')
    if not os.path.exists(S + clave + '.json'):
        w('STT FALLO', p, r.stdout[-300:], r.stderr[-300:]); return True
    r = subprocess.run([PY, '-X', 'utf8', SUBT + 'srt_de_stt.py', MAN, S[:-1], S + 'srt', CUR + 'subtitulos/correcciones.json', clave],
                       capture_output=True, text=True, errors='replace')
    f = S + 'srt/' + nombre + '.srt'
    if not os.path.exists(f):
        w('SRT FALLO', p, r.stdout[-300:], r.stderr[-300:]); return True
    shutil.copyfile(f, srt)
    w('srt', p, '|', ' '.join(r.stdout.split())[-250:])
    return True


hechos = []
w('subtitular: arranca')
t0 = time.time()
while time.time() - t0 < 10 * 3600:
    c = cola()
    pend = [p for p in c if p != 'FIN' and p not in hechos]
    for p in pend:
        try:
            if uno(p):
                hechos.append(p)
        except Exception as e:
            w('EXCEPCION', p, repr(e)[:300]); hechos.append(p)
    if 'FIN' in c and not [p for p in c if p != 'FIN' and p not in hechos]:
        break
    time.sleep(20)
w('SUBTITULOS LISTOS')
