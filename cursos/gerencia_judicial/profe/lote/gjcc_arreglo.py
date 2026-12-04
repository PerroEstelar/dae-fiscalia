# -*- coding: utf-8 -*-
"""Gerencia judicial, cierre del curso (4 dic 2026, 15:45): el recortado salio con huecos de tiempo. Cada parte de
recorta_cuadro.py trae el audio de la fuente desde su --desde HASTA EL FINAL (sin -shortest), y el concat de -c copy
usa la duracion de cada archivo (la del audio): la parte 2 quedo en 1407 s en vez de 352 s, etc. (3518 s en total para
42.225 cuadros). El compuesto y la entrega v1 salieron de 54 min con cuadros congelados.
Arreglo: partes solo-video, concat, sonido del _fuente; lo malo va a _descartes (no se borra nada)."""
import os, shutil, subprocess, sys, time
from glob import glob
FB = glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin')[0]
R = 'E:/DAE MASTER/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL/VIDEOS PROFE/CURSO/CIERRE/'
D = R + '01 VIDEO/'
P = D + '_partes/'
FU = D + 'gj_curso_cierre_fuente.mp4'
CI = D + 'gj_curso_cierre_recortado.mp4'
log = open('D:/DAE/_tmp/gjcc/gjcc.log', 'a', encoding='utf-8')


def w(*a):
    print(time.strftime('%H:%M:%S'), *a, file=log, flush=True)


def probe(p, q):
    return subprocess.run([FB + '/ffprobe.exe', '-v', 'error'] + q + ['-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip()


def descartar(f, sub):
    if os.path.exists(f):
        d = os.path.join(os.path.dirname(f), '_descartes')
        os.makedirs(d, exist_ok=True)
        b, e = os.path.splitext(os.path.basename(f))
        shutil.move(f, os.path.join(d, '%s_MALO_4dic_%s%s' % (b, sub, e)))


w('ARREGLO: recortado con huecos; se rehace')
for i in range(1, 5):
    src, dst = P + 'gj_cc_parte%d.mp4' % i, P + 'gj_cc_parte%d_v.mp4' % i
    subprocess.run([FB + '/ffmpeg.exe', '-y', '-v', 'error', '-i', src, '-map', '0:v', '-c', 'copy', dst], check=True)
lst = P + 'lista_v.txt'
open(lst, 'w', encoding='utf-8').write(''.join("file '%sgj_cc_parte%d_v.mp4'\n" % (P, i) for i in range(1, 5)))
tmp = D + 'gj_curso_cierre_recortado_nuevo.mp4'
subprocess.run([FB + '/ffmpeg.exe', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', FU, '-map', '0:v', '-map', '1:a',
                '-c', 'copy', '-movflags', '+faststart', tmp], check=True)
dur = float(probe(tmp, ['-show_entries', 'format=duration']))
vd = probe(tmp, ['-select_streams', 'v:0', '-show_entries', 'stream=duration'])
n = int(probe(tmp, ['-count_packets', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_packets']).split(',')[0])
w('recortado nuevo: %d cuadros, formato %.3f s, video %s s' % (n, dur, vd))
if n != 42225 or abs(dur - 1407.5) > 1.0:
    w('ARREGLO FALLA'); sys.exit(1)
md = float(probe(D + 'gj_curso_cierre_recortado_mate.mp4', ['-show_entries', 'format=duration']))
w('mate: %.3f s' % md)
descartar(CI, 'recortado')
os.replace(tmp, CI)
descartar(D + 'GJCC_compuesto_v1.mp4', 'compuesto')
for e in ('.mp4', '.srt'):
    descartar(R + '05 EXPORTS/gerenciajudicial - CURSO - CIERRE-v1' + e, 'entrega')
for f in ('D:/DAE/_tmp/gj_p/stt_final/gjcc.json',):
    descartar(f, 'stt')
w('ARREGLO LISTO')
