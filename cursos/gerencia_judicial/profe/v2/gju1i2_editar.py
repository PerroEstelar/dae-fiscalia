# -*- coding: utf-8 -*-
r"""Gerencia judicial · inicio de la U1 v2 (5 dic 2026): arma la fuente editada con `edl_gju1i2.PIEZAS`.

    python gju1i2_editar.py recorte    saca de VIDEO 3 el tramo del tercer tema y recorta al profe sobre FONDO 4 V2
    python gju1i2_editar.py audio      audio de F con el parche de «estratégico» + el de VIDEO 3 -> edit/edit_audio.wav
    python gju1i2_editar.py video      una pieza por archivo (x264 CRF 12), concat sin recodificar y el audio
    python gju1i2_editar.py todo

Mismo método que `gjci2_editar.py` (ver allí). Log: D:/DAE/_tmp/gju1i2/editar.log
"""
import glob
import json
import os
import subprocess
import sys
import time

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import edl_gju1i2 as L  # noqa: E402

FF = sorted(glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe'))[-1]
FP = FF.replace('ffmpeg.exe', 'ffprobe.exe')
R = 'E:/DAE MASTER/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL/VIDEOS PROFE/'
D = R + 'UNIDAD 1/INICIO/01 VIDEO/'
F_VID = D + 'gj_u1i_recortado.mp4'
F_AUD = D + 'gj_u1i_fuente.mp4'
V3 = R + '00 FUENTES/VIDEO 3 GERENCIA JUDICIAL TOMA- unidades guienes de apertura y cierre.mp4'
V3R_FU = D + 'gj_u1i_v3t3_fuente.mp4'
V3R = D + 'gj_u1i_v3t3_recortado.mp4'
FONDO = R + '00 FONDOS/FONDO 4 V2.png'
REC = 'D:/DAE/_repo/herramientas/video/recorta_cuadro.py'
OUT = D + 'gj_u1i_edit_v2.mp4'
T = 'D:/DAE/_tmp/gju1i2/edit/'
SR = 48000
SPF = SR // L.FQ
os.makedirs(T, exist_ok=True)
LOG = open(T + 'editar.log', 'a', encoding='utf-8')
ENC = ['-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709']


def w(*a):
    print(time.strftime('%H:%M:%S'), *a, file=LOG, flush=True)


def contar(f):
    r = subprocess.run([FP, '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                        'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.split()
    return int(r[0]) if r else -1


def recorte():
    if not os.path.exists(V3R_FU):
        k0 = L.V3R_CUADRO0
        vf = 'trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS' % (k0, k0 + L.V3R_CUADROS)
        af = 'atrim=start=%.6f:end=%.6f,asetpts=PTS-STARTPTS' % (k0 / 30.0, (k0 + L.V3R_CUADROS) / 30.0)
        subprocess.run([FF, '-y', '-v', 'error', '-i', V3, '-filter_complex', '[0:v]%s[v];[0:a]%s[a]' % (vf, af),
                        '-map', '[v]', '-map', '[a]', '-r', '30'] + ENC + ['-c:a', 'aac', '-b:a', '320k', '-ar', '48000',
                        '-movflags', '+faststart', V3R_FU + '.parcial.mp4'], check=True)
        os.replace(V3R_FU + '.parcial.mp4', V3R_FU)
        w('fuente del tercer tema', contar(V3R_FU), 'cuadros')
    if not os.path.exists(V3R):
        env = {k: v for k, v in os.environ.items() if not k.startswith('PYTHON')}
        r = subprocess.run([sys.executable, '-X', 'utf8', REC, V3R_FU, FONDO, V3R, '--escala', '0.85', '--cx', '1220'],
                           capture_output=True, text=True, errors='replace', env=env)
        w('recorte rc', r.returncode, ' '.join(r.stdout.split())[-200:], r.stderr[-300:])
    n = contar(V3R)
    w('RECORTE', 'OK' if n == L.V3R_CUADROS else 'FALLA', n)


def leer(f, a=None, d=None):
    cmd = [FF, '-v', 'error'] + (['-ss', '%.6f' % a] if a is not None else []) + ['-i', f]
    cmd += (['-t', '%.6f' % d] if d is not None else []) + ['-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def rampa(n):
    return 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n))


def audio():
    s = leer(F_AUD)
    p = L.PARCHE
    b0, b1 = int(round(p['blanco'][0] * SR)), int(round(p['blanco'][1] * SR))
    don = leer(V3, p['donante'][0], p['donante'][1] - p['donante'][0] + 0.05)[:b1 - b0]
    don = np.pad(don, (0, max(0, (b1 - b0) - len(don))))
    f = int(0.004 * SR)
    r = rampa(f)
    don[:f] = s[b0:b0 + f] * (1 - r) + don[:f] * r
    don[-f:] = don[-f:] * (1 - r) + s[b1 - f:b1] * r
    s[b0:b1] = don
    w('parche', p['nota'], '%.3f-%.3f' % p['blanco'])
    v3 = leer(V3, 89.0, 17.0)                           # VIDEO 3 desde 89 s, para la pieza V3R
    pistas, tab = [], L.tabla()
    for q in tab:
        n = q['n'] * SPF
        if q['v'] == 'F':
            a = int(round(q['a'] * SR))
            x = s[a:a + n].copy()
        else:
            a = int(round((q['a'] - 89.0) * SR))
            x = v3[a:a + n].copy()
        pistas.append(np.pad(x, (0, max(0, n - len(x))))[:n])
    f = int(0.010 * SR)
    r = rampa(f)
    for i in range(len(tab)):
        cont_a = i > 0 and tab[i - 1]['v'] == tab[i]['v'] == 'F' and abs(tab[i - 1]['b'] - tab[i]['a']) < 0.002
        cont_d = i < len(tab) - 1 and tab[i]['v'] == tab[i + 1]['v'] == 'F' and abs(tab[i]['b'] - tab[i + 1]['a']) < 0.002
        if not cont_a:
            pistas[i][:f] *= r
        if not cont_d:
            pistas[i][-f:] *= r[::-1]
    y = np.concatenate(pistas)
    pico = float(np.abs(y).max())
    if pico > 0.98:
        y *= 0.98 / pico
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le',
                    T + 'edit_audio.wav'], input=y.astype(np.float32).tobytes(), check=True)
    w('AUDIO LISTO %.3f s, pico %.3f' % (len(y) / SR, pico))


def video():
    tab = L.tabla()
    tot = sum(q['n'] for q in tab)
    os.makedirs(T + 'piezas', exist_ok=True)
    lista = []
    for i, q in enumerate(tab):
        seg = T + 'piezas/p%02d.mp4' % i
        lista.append(seg)
        if os.path.exists(seg) and contar(seg) == q['n']:
            continue
        src, f0 = (F_VID, q['f0']) if q['v'] == 'F' else (V3R, q['f0'])
        ss, k = ((f0 - 15.5) / L.FQ, 15) if f0 >= 16 else (None, f0)
        cmd = [FF, '-y', '-v', 'error'] + (['-ss', '%.6f' % ss] if ss is not None else []) + ['-i', src, '-vf',
               'trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p' % (k, k + q['n'])] + ENC + ['-an']
        subprocess.run(cmd + [seg + '.parcial.mp4'], check=True)
        os.replace(seg + '.parcial.mp4', seg)
        n = contar(seg)
        w('pieza %d %s n %d -> %d %s' % (i, q['v'], q['n'], n, 'OK' if n == q['n'] else 'FALLA'))
        if n != q['n']:
            raise SystemExit('pieza %d con %d cuadros' % (i, n))
    with open(T + 'piezas/lista.txt', 'w', encoding='utf-8') as fh:
        for seg in lista:
            fh.write("file '%s'\n" % seg)
    tmpv = T + 'edit_video.mp4'
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', T + 'piezas/lista.txt', '-c', 'copy',
                    tmpv + '.parcial.mp4'], check=True)
    os.replace(tmpv + '.parcial.mp4', tmpv)
    subprocess.run([FF, '-y', '-v', 'error', '-i', tmpv, '-i', T + 'edit_audio.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart',
                    OUT + '.parcial.mp4'], check=True)
    os.replace(OUT + '.parcial.mp4', OUT)
    j = json.loads(subprocess.run([FP, '-v', 'error', '-count_packets', '-show_entries',
                                   'stream=codec_type,nb_read_packets,duration', '-of', 'json', OUT],
                                  capture_output=True, text=True).stdout)['streams']
    nv = int([s for s in j if s['codec_type'] == 'video'][0]['nb_read_packets'])
    da = float([s for s in j if s['codec_type'] == 'audio'][0]['duration'])
    w('EDIT LISTO cuadros %d (esperados %d) %s, audio %.3f s (video %.3f s)' % (nv, tot, 'OK' if nv == tot else 'FALLA',
                                                                                 da, tot / 30.0))


if __name__ == '__main__':
    pasos = sys.argv[1:] or ['todo']
    if 'todo' in pasos:
        pasos = ['recorte', 'audio', 'video']
    try:
        for p in pasos:
            {'recorte': recorte, 'audio': audio, 'video': video}[p]()
        w('FIN', ' '.join(pasos))
    except Exception as e:
        import traceback
        w('ERROR', repr(e), traceback.format_exc()[-1500:])
        raise
