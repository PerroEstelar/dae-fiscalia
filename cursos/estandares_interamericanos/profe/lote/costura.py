# -*- coding: utf-8 -*-
"""Tira de cuadros alrededor de la costura y del regreso al plano abierto en una entrega de pieza en dos partes.
Uso: costura.py <plan> -> _HEYGEN/05 QA/costura_<clave>.jpg e imprime los tiempos y las palabras de Scribe alrededor."""
import glob, importlib, json, os, subprocess, sys
sys.path.insert(0, 'D:/DAE/_repo/cursos/estandares_interamericanos/profe')
FB = glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin')[0]
p = sys.argv[1]; P = importlib.import_module(p); k = p.replace('plan_', '')
FPS = 24000 / 1001
mp4 = '%s/05 EXPORTS/%s.mp4' % (P.R, P.EXPORT % 1)
tr = P.TRAMOS
t0 = P.CLIP0 / FPS
seam = t0 + (tr[0][1] - tr[0][0])
abre = seam + (tr[1][1] - tr[1][0])
ts = [seam - 0.30, seam - 0.05, seam + 0.08, seam + 0.40, abre - 0.10, abre + 0.10]
tmp = 'D:/DAE/_tmp/ei_p/costura_%s_%%d.jpg' % k
for i, t in enumerate(ts):
    subprocess.run([FB + '/ffmpeg.exe', '-y', '-v', 'error', '-ss', '%.3f' % t, '-i', mp4, '-frames:v', '1', '-vf', 'scale=640:-2', tmp % i])
out = 'E:/DAE MASTER/PRIORIDAD 03/CURSO - ESTANDARES INTERAMERICANOS/VIDEOS/VIDEOS PROFE/_HEYGEN/05 QA/costura_%s.jpg' % k
ins = sum([['-i', tmp % i] for i in range(len(ts))], [])
subprocess.run([FB + '/ffmpeg.exe', '-y', '-v', 'error'] + ins + ['-filter_complex', ''.join('[%d:v]' % i for i in range(len(ts))) + 'hstack=inputs=%d' % len(ts), out])
res = {'costura_s': round(seam, 2), 'abre_s': round(abre, 2), 'cuadros_s': [round(t, 2) for t in ts]}
js = 'D:/DAE/_tmp/ei_p/subs/%s.json' % k
if os.path.exists(js):
    w = [x for x in json.load(open(js, encoding='utf-8'))['words'] if x['type'] == 'word']
    res['palabras_costura'] = [(x['text'], round(x['start'], 2), round(x['end'], 2)) for x in w if seam - 3 < x['start'] < seam + 3]
    res['palabras_abre'] = [(x['text'], round(x['start'], 2), round(x['end'], 2)) for x in w if abre - 1.5 < x['start'] < abre + 1.5]
print(json.dumps(res, ensure_ascii=False))
