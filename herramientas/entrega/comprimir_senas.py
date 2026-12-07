# -*- coding: utf-8 -*-
r"""Videos de lengua de señas (los de Lina, iPhone 15 Pro Max) a MP4 liviano para el aula (Gerencia judicial, 7 dic 2026).

La fuente es HEVC 10 bits 3840×2160 a 60 c/s, HDR (Dolby Vision 8.4 sobre HLG), girada 180° por metadato, ~65 Mb/s:
12,5 min pesan 6,2 GB. En el aula la intérprete va en una burbuja de ~36 % del alto del reproductor, junto a un video de
1080 en SDR, y el navegador no reproduce bien HEVC ni HDR. Sale:

- 1920×1080 (lanczos) a los mismos 60 c/s, con los tiempos de la fuente (`-fps_mode passthrough`): las manos no pierden
  fluidez y el audio no se corre;
- HDR → SDR Rec.709 con `tonemap=mobius` (probado contra hable, que la oscurece, y la conversión directa, que quema la
  pared y la cara: mobius es el que se ve como la grabación);
- H.264 High 4.2, x264 `medium`, CRF medido con VMAF (`prueba`), GOP de 2 s, `+faststart`; el giro se aplica a los píxeles;
- el audio (AAC mono 96 kb/s) se copia tal cual; los cinco flujos de metadatos de Apple no se copian.

    python comprimir_senas.py prueba <fuente> <carpeta>          20 s (200–220) a CRF 18/20/22/24, con peso y VMAF

La máquina no decodifica HEVC por hardware (GTX 970, i7-4790S): decodificar el 4K a 60 de 10 bits va a ~31 c/s y con
el tonemap y x264 `slow` bajaba a ~8 c/s (60 s de video en más de 7 min). Con `medium` queda en ~12 c/s. La prueba
codifica una sola vez la referencia sin pérdida (la misma cadena, x264 `-qp 0`) y los CRF salen de esa referencia, así
que el VMAF mide solo lo que quita la compresión.
    python comprimir_senas.py final <fuente> <salida.mp4> <crf>  el video entero; log en <salida>.log
    python comprimir_senas.py lote <fuentes> <salida> <crf> <paso Drive> <fuente.mov>...
                                                                 uno tras otro, «<nombre> (comprimido).mp4», con la
                                                                 cuenta de cuadros contra la fuente y la copia a Drive
"""
import glob
import json
import os
import subprocess
import sys
import time

FB = glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin')[0]
FF, FP = FB + '/ffmpeg.exe', FB + '/ffprobe.exe'
VF = ('scale=1920:1080:flags=lanczos,zscale=t=linear:npl=1000,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,'
      'zscale=t=bt709:m=bt709:r=tv,format=yuv420p')
X264 = ['-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'high', '-level:v', '4.2', '-pix_fmt', 'yuv420p',
        '-g', '120', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']


def codificar(fuente, salida, crf, ss=None, t=None, log=None):
    corte = (['-ss', str(ss)] if ss is not None else []) + (['-t', str(t)] if t is not None else [])
    cmd = [FF, '-hide_banner', '-nostats', '-y', *corte, '-i', fuente, '-map', '0:v:0', '-map', '0:a:0?', '-vf', VF,
           *X264, '-crf', str(crf), '-fps_mode', 'passthrough', '-c:a', 'copy', '-map_metadata', '-1',
           '-movflags', '+faststart', salida]
    return subprocess.run(cmd, capture_output=True, text=True, errors='replace')


if __name__ == '__main__':
    modo, fuente = sys.argv[1], sys.argv[2]
    if modo == 'prueba':
        car = sys.argv[3].rstrip('/\\') + '/'
        os.makedirs(car, exist_ok=True)
        log = open(car + 'prueba.log', 'a', encoding='utf-8')
        ref = car + 'ref_qp0.mkv'
        t0 = time.time()
        r = subprocess.run([FF, '-hide_banner', '-nostats', '-y', '-ss', '200', '-t', '20', '-i', fuente, '-map', '0:v:0',
                            '-vf', VF, '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-pix_fmt', 'yuv420p',
                            '-fps_mode', 'passthrough', ref], capture_output=True, text=True, errors='replace')
        print('ref', r.returncode, '%.0f s' % (time.time() - t0), r.stderr[-300:] if r.returncode else '', file=log, flush=True)
        for crf in (18, 20, 22, 24):
            t0 = time.time()
            out = car + 'prueba_crf%d.mp4' % crf
            r = subprocess.run([FF, '-hide_banner', '-nostats', '-y', '-i', ref, *X264, '-crf', str(crf),
                                '-fps_mode', 'passthrough', out], capture_output=True, text=True, errors='replace')
            if r.returncode:
                print('crf', crf, 'FALLO', r.stderr[-400:], file=log, flush=True); continue
            mb = os.path.getsize(out) / 1e6
            # log_path relativo (cwd = la carpeta): con «D:» adentro el filtro no se deja escapar en Windows
            g = '[0:v]setpts=PTS-STARTPTS[d];[1:v]setpts=PTS-STARTPTS[r];[d][r]libvmaf=log_fmt=json:log_path=vmaf_crf%d.json:n_threads=8' % crf
            r = subprocess.run([FF, '-hide_banner', '-nostats', '-i', out, '-i', ref, '-lavfi', g, '-f', 'null', '-'],
                               capture_output=True, text=True, errors='replace', cwd=car)
            if r.returncode:
                v = r.stderr[-300:]
            else:
                j = json.load(open(car + 'vmaf_crf%d.json' % crf))
                fr = sorted(f['metrics']['vmaf'] for f in j['frames'])
                v = 'media %.2f p1 %.2f min %.2f' % (j['pooled_metrics']['vmaf']['mean'], fr[len(fr) // 100], fr[0])
            print('crf', crf, '%.2f MB/20 s' % mb, '%.2f Mb/s' % (mb * 8 / 20), 'vmaf', v, '%.0f s' % (time.time() - t0),
                  file=log, flush=True)
        print('PRUEBA FIN', file=log, flush=True)
    elif modo == 'lote':
        # python comprimir_senas.py lote <carpeta de fuentes> <carpeta de salida> <crf> <paso Drive> <fuente.mov>...
        car, sal, crf, paso = sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
        car, sal, paso = (x.rstrip('/\\') + '/' for x in (car, sal, paso))
        os.makedirs(sal, exist_ok=True)
        log = open(sal + 'comprimir.log', 'a', encoding='utf-8')
        for nombre in sys.argv[6:]:
            fuente = car + nombre
            salida = sal + os.path.splitext(nombre)[0].strip() + ' (comprimido).mp4'
            t0 = time.time()
            print(time.strftime('%H:%M:%S'), 'arranca', nombre, 'crf', crf, file=log, flush=True)
            parcial = salida[:-4] + '.parcial.mp4'
            r = codificar(fuente, parcial, crf)
            if r.returncode:
                print('FALLO', nombre, r.stderr[-800:], file=log, flush=True); continue
            os.replace(parcial, salida)
            cuadros = lambda f: int(json.loads(subprocess.run(
                [FP, '-v', 'error', '-select_streams', 'v:0', '-count_packets', '-show_entries', 'stream=nb_read_packets',
                 '-of', 'json', f], capture_output=True, text=True).stdout)['streams'][0]['nb_read_packets'])
            dura = lambda f, t: float(json.loads(subprocess.run(
                [FP, '-v', 'error', '-select_streams', t, '-show_entries', 'stream=duration', '-of', 'json', f],
                capture_output=True, text=True).stdout)['streams'][0]['duration'])
            cs, cf = cuadros(salida), cuadros(fuente)
            print(time.strftime('%H:%M:%S'), 'LISTO', os.path.basename(salida), '%.1f MB' % (os.path.getsize(salida) / 1e6),
                  'de %.1f MB' % (os.path.getsize(fuente) / 1e6), '| cuadros', cs, '/', cf, 'OK' if cs == cf else 'DISTINTOS',
                  '| video %.3f s audio %.3f s' % (dura(salida, 'v:0'), dura(salida, 'a:0')), '| %.0f min' % ((time.time() - t0) / 60),
                  file=log, flush=True)
            # a la carpeta de paso de Drive: escrito como .parcial y renombrado al final, para que Drive no suba un
            # archivo a medias (cierre de la U5 de ED, 17 nov)
            destino = paso + os.path.basename(salida)
            with open(salida, 'rb') as a, open(destino + '.parcial', 'wb') as b:
                while True:
                    blo = a.read(8 << 20)
                    if not blo:
                        break
                    b.write(blo)
                b.flush(); os.fsync(b.fileno())
            os.replace(destino + '.parcial', destino)
            print(time.strftime('%H:%M:%S'), 'copiado', destino, os.path.getsize(destino), file=log, flush=True)
        print('LOTE FIN', file=log, flush=True)
    elif modo == 'final':
        salida, crf = sys.argv[3], int(sys.argv[4])
        log = open(salida + '.log', 'a', encoding='utf-8')
        t0 = time.time()
        parcial = salida[:-4] + '.parcial.mp4'
        r = codificar(fuente, parcial, crf)
        if r.returncode:
            print('FALLO', r.stderr[-800:], file=log, flush=True); sys.exit(1)
        os.replace(parcial, salida)
        p = json.loads(subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,nb_frames,width,height',
                                       '-of', 'json', salida], capture_output=True, text=True).stdout)
        q = json.loads(subprocess.run([FP, '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,nb_frames',
                                       '-of', 'json', fuente], capture_output=True, text=True).stdout)
        print('LISTO', os.path.getsize(salida), 'bytes', '%.0f s' % (time.time() - t0), 'salida', p, 'fuente', q,
              file=log, flush=True)
