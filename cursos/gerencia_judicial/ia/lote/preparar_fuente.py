# -*- coding: utf-8 -*-
"""Gerencia judicial, VIDEOS IA (copia del de Estandares interamericanos, 8 dic 2026).
Arma 01 VIDEO/<nombre>_fuente.mp4 de una pieza a partir de sus renders de HeyGen (una parte: copia; varias: video pegado
sin recodificar y audio rehecho con el silencio de cada costura) y crea las carpetas de la pieza.
Uso: preparar_fuente.py <carpeta relativa a VIDEOS IA> <nombre> <render1.mp4> [render2.mp4 ...] [--rehacer]
Imprime JSON con duraciones (formato, video y audio de cada parte y de la fuente)."""
import glob, json, os, shutil, subprocess, sys
FB = glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin')[0]
VP = 'E:/DAE MASTER/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL/VIDEOS IA/'
RH = VP + '00 RENDERS HEYGEN/'
carpeta, nombre = sys.argv[1], sys.argv[2]
partes = [a for a in sys.argv[3:] if not a.startswith('--')]
R = VP + carpeta
for d in ('01 VIDEO', '02 CARTONES', '05 EXPORTS'):
    os.makedirs(R + '/' + d, exist_ok=True)


def durs(f):
    r = subprocess.run([FB + '/ffprobe.exe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,duration,nb_frames,r_frame_rate',
                        '-of', 'json', f], capture_output=True, text=True)
    j = json.loads(r.stdout)
    o = {'formato': float(j['format']['duration'])}
    for s in j['streams']:
        o[s['codec_type']] = float(s.get('duration', 0))
        if s['codec_type'] == 'video':
            o['cuadros'] = int(s.get('nb_frames', 0)); o['fps'] = s['r_frame_rate']
    return o


dst = R + '/01 VIDEO/' + nombre + '_fuente.mp4'
res = {'partes': [dict(durs(RH + p), archivo=p) for p in partes]}
if os.path.exists(dst) and '--rehacer' not in sys.argv:
    res['ya_estaba'] = True
elif len(partes) == 1:
    shutil.copyfile(RH + partes[0], dst + '.parcial.mp4'); os.replace(dst + '.parcial.mp4', dst)
else:
    # Video: concat sin recodificar. Audio: HeyGen lo deja ~0,8 s mas corto que el video; pegado tal cual, el audio de
    # la parte 2 queda con un hueco de marcas de tiempo que Resolve no respeta (se adelanta). Por eso el audio se
    # rehace: cada parte rellenada con silencio hasta el largo de SU video, pegadas y en AAC 320k.
    tmp = 'D:/DAE/_tmp/gj_ia/fuente_%s' % nombre
    os.makedirs(os.path.dirname(tmp), exist_ok=True)
    lista = tmp + '_concat.txt'
    open(lista, 'w', encoding='utf-8').write(''.join("file '%s'\n" % (RH + p).replace("'", "'\\''") for p in partes))
    r = subprocess.run([FB + '/ffmpeg.exe', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lista, '-map', '0:v',
                        '-c', 'copy', tmp + '_v.mp4'], capture_output=True, text=True)
    if r.returncode:
        print(json.dumps({'error': 'video ' + r.stderr[-800:]})); sys.exit(1)
    ins, fil = [], []
    for k, (p, d) in enumerate(zip(partes, res['partes'])):
        ins += ['-i', RH + p]
        fil.append('[%d:a]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS,apad=whole_dur=%.6f,atrim=duration=%.6f[a%d]'
                   % (k, d['video'], d['video'], k))
    fil.append(''.join('[a%d]' % k for k in range(len(partes))) + 'concat=n=%d:v=0:a=1[a]' % len(partes))
    r = subprocess.run([FB + '/ffmpeg.exe', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fil), '-map', '[a]',
                        '-c:a', 'aac', '-b:a', '320k', tmp + '_a.m4a'], capture_output=True, text=True)
    if r.returncode:
        print(json.dumps({'error': 'audio ' + r.stderr[-800:]})); sys.exit(1)
    r = subprocess.run([FB + '/ffmpeg.exe', '-y', '-v', 'error', '-i', tmp + '_v.mp4', '-i', tmp + '_a.m4a', '-map', '0:v',
                        '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', dst + '.parcial.mp4'], capture_output=True, text=True)
    if r.returncode:
        print(json.dumps({'error': 'mux ' + r.stderr[-800:]})); sys.exit(1)
    os.replace(dst + '.parcial.mp4', dst)
    for x in ('_v.mp4', '_a.m4a'):
        os.remove(tmp + x)
res['fuente'] = dict(durs(dst), archivo=dst)
print(json.dumps(res, ensure_ascii=True))
