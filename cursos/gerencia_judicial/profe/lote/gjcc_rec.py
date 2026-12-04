# -*- coding: utf-8 -*-
"""Gerencia judicial, cierre del curso (4 dic 2026): espera el _fuente (ffmpeg ya lanzado, escribe .parcial.mp4),
lo comprueba y lo renombra; despues recorta al profe sobre FONDO 4 V2 en cuatro tramos a la vez y los pega sin
recodificar con el sonido del _fuente. Lo que ya existe no se rehace. Log: D:/DAE/_tmp/gjcc/gjcc.log"""
import os, subprocess, sys, threading, time
from glob import glob
PY = sys.executable
FB = glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin')[0]
REC = 'D:/DAE/_repo/herramientas/video/recorta_cuadro.py'
T = 'D:/DAE/_tmp/gjcc/'
R = 'E:/DAE MASTER/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL/VIDEOS PROFE/'
FONDO = R + '00 FONDOS/FONDO 4 V2.png'
D = R + 'CURSO/CIERRE/01 VIDEO/'
FU = D + 'gj_curso_cierre_fuente.mp4'
CI = D + 'gj_curso_cierre_recortado.mp4'
PARTES = D + '_partes/'
log = open(T + 'gjcc.log', 'a', encoding='utf-8')
lock = threading.Lock()
env = {k: v for k, v in os.environ.items() if not k.startswith('PYTHON')}


def w(*a):
    with lock:
        print(time.strftime('%H:%M:%S'), *a, file=log, flush=True)


def cuadros(p):
    r = subprocess.run([FB + '/ffprobe.exe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                        'stream=nb_read_packets', '-of', 'csv=p=0', p], capture_output=True, text=True)
    return int((r.stdout.strip().split(',')[0] or '0'))


def vivo(pid):
    r = subprocess.run(['tasklist', '/FI', 'PID eq %d' % pid, '/NH'], capture_output=True, text=True)
    return (' %d ' % pid) in r.stdout


w('gjcc_rec: arranca')
if not os.path.exists(FU):
    pid = int(open(T + 'fuente.pid').read().strip())
    while vivo(pid):
        time.sleep(15)
    n = cuadros(FU + '.parcial.mp4')
    w('fuente terminada', n, 'cuadros')
    if n < 42000:
        w('FUENTE FALLA'); sys.exit(1)
    os.replace(FU + '.parcial.mp4', FU)
N = cuadros(FU)
w('fuente', N, 'cuadros')
CORTES = [round(N * i / 4) for i in range(5)]
os.makedirs(PARTES, exist_ok=True)
res = {}


def parte(i):
    k0, k1 = CORTES[i], CORTES[i + 1]
    sa = PARTES + 'gj_cc_parte%d.mp4' % (i + 1)
    if os.path.exists(sa) and cuadros(sa) == k1 - k0:
        w('ya estaba parte', i + 1); res[i] = True; return
    extra = ['--cuadros', str(k1 - k0)] + (['--desde', '%.4f' % (k0 / 30 - 0.005)] if k0 else [])
    t = time.time(); w('empieza parte', i + 1, k0, k1)
    with open(T + 'rec_p%d.out' % (i + 1), 'w', encoding='utf-8') as out:
        rc = subprocess.run([PY, '-X', 'utf8', REC, FU, FONDO, sa, '--escala', '0.85', '--cx', '1220'] + extra, stdout=out,
                            stderr=subprocess.STDOUT, env=env).returncode
    s = open(T + 'rec_p%d.out' % (i + 1), encoding='utf-8', errors='replace').read()
    b = cuadros(sa) if rc == 0 and os.path.exists(sa) else 0
    res[i] = rc == 0 and 'LISTO' in s and b == k1 - k0
    w('RECORTE parte', i + 1, 'OK' if res[i] else 'FALLA', 'cuadros', k1 - k0, b, '%.0f min' % ((time.time() - t) / 60), ' '.join(s.split())[-120:])


if not os.path.exists(CI):
    h = [threading.Thread(target=parte, args=(i,)) for i in range(4)]
    for x in h: x.start()
    for x in h: x.join()
    if not all(res.get(i) for i in range(4)):
        w('RECORTE FALLA'); sys.exit(1)
    for suf in ('', '_mate'):
        lst = PARTES + 'lista%s.txt' % suf
        filas = ["file '" + PARTES + 'gj_cc_parte%d%s.mp4' % (i + 1, suf) + "'" for i in range(4)]
        open(lst, 'w', encoding='utf-8').write('\n'.join(filas) + '\n')
        dst = CI.replace('.mp4', suf + '.mp4')
        cmd = [FB + '/ffmpeg.exe', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst]
        cmd += (['-i', FU, '-map', '0:v', '-map', '1:a'] if not suf else ['-map', '0:v'])
        cmd += ['-c', 'copy', '-movflags', '+faststart', dst + '.parcial.mp4']
        r = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
        if r.returncode:
            w('PEGAR FALLA', suf, r.stderr[-300:]); sys.exit(1)
        os.replace(dst + '.parcial.mp4', dst)
n = cuadros(CI)
w('RECORTE LISTO' if n == N else 'RECORTE FALLA', 'cuadros', n, N)
