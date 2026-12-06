# -*- coding: utf-8 -*-
r"""Criptoactivos (6 dic 2026): las grabaciones de StreamYard de Alejandro Gómez Jaramillo sin el logo «streamyard».

Superpone, quieto y en todos los cuadros, el parche de `parche_sy.py` (`00 FUENTES/_parches/parche_<clave>.png`, RGBA de
1280×720: lo que hay detrás del logo en la foto del fondo, con el color igualado y la raya vertical del fondo repuesta).
La imagen se codifica en x264 CRF 14 con las marcas de tiempo de la fuente (`-fps_mode passthrough`: los tramos de los
planes se cuentan por cuadro) y sin etiqueta de color, como la fuente (BT.601); el audio se copia. Sale
`00 FUENTES/<clave>_limpia.mp4`, que es la `ORIGINAL` de los planes.

    python limpia_sy.py [clave ...]        (por defecto, las cinco)
Comprobación: cuadros de la limpia = cuadros de la fuente y la tira `D:/DAE/_tmp/cr_p/limpia_<clave>.jpg` (esquina de
arriba a la derecha, fuente y limpia, al principio, a la mitad y al final).
"""
import glob
import json
import os
import subprocess
import sys
import time

FF = sorted(glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe'))[-1]
FP = FF.replace('ffmpeg.exe', 'ffprobe.exe')
D = 'E:/DAE MASTER/PRIORIDAD 03/CURSO CRIPTOACTIVOS - VIDEOS PROFE/00 FUENTES/'
T = 'D:/DAE/_tmp/cr_p/'
CLAVES = ['curso_inicio_y_cierre', 'u1_inicio', 'u1_cierre', 'u3_inicio', 'u3_cierre']
log = open(T + 'limpia.log', 'a', encoding='utf-8')


def w(*a):
    print(time.strftime('%H:%M:%S'), *a, file=log, flush=True)


def cuadros(f):
    r = subprocess.run([FP, '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                        'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.split()
    return int(r[0]) if r else -1


def dur(f):
    return float(subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                                capture_output=True, text=True).stdout)


def uno(k):
    src, png, out = D + k + '.mp4', D + '_parches/parche_%s.png' % k, D + k + '_limpia.mp4'
    if not os.path.exists(out):
        r = subprocess.run([FF, '-y', '-v', 'error', '-i', src, '-loop', '1', '-i', png, '-filter_complex',
                            '[1:v]format=rgba[p];[0:v][p]overlay=0:0:format=auto:shortest=1,format=yuv420p[v]',
                            '-map', '[v]', '-map', '0:a', '-fps_mode', 'passthrough', '-c:v', 'libx264', '-crf', '14',
                            '-preset', 'veryfast', '-c:a', 'copy', '-movflags', '+faststart', out + '.parcial.mp4'],
                           capture_output=True, text=True, errors='replace')
        if r.returncode:
            w('FALLA', k, r.stderr[-500:]); return False
        os.replace(out + '.parcial.mp4', out)
    a, b = cuadros(src), cuadros(out)
    w(k, 'cuadros fuente %d limpia %d %s, %.2f / %.2f s' % (a, b, 'OK' if a == b else 'FALLA', dur(src), dur(out)))
    tira = []
    for i, t in enumerate([5.0, dur(src) / 2, dur(src) - 5.0]):
        for j, f in enumerate([src, out]):
            p = T + '_tira_%s_%d_%d.png' % (k, i, j)
            subprocess.run([FF, '-y', '-v', 'error', '-ss', '%.2f' % t, '-i', f, '-frames:v', '1', '-vf',
                            'crop=320:180:960:0,scale=640:360', p])
            tira.append(p)
    args = []
    for p in tira:
        args += ['-i', p]
    subprocess.run([FF, '-y', '-v', 'error'] + args + ['-filter_complex', 'xstack=inputs=6:grid=2x3',
                                                        T + 'limpia_%s.jpg' % k])
    for p in tira:
        if os.path.exists(p):
            os.remove(p)
    return a == b


if __name__ == '__main__':
    ok = all([uno(k) for k in (sys.argv[1:] or CLAVES)])
    w('LIMPIA LISTA' if ok else 'LIMPIA FALLO')
