# -*- coding: utf-8 -*-
r"""Gerencia judicial · bienvenida v2 (5 dic 2026): arma la fuente editada con `edl_gjci2.PIEZAS`.

    python gjci2_editar.py audio      el audio (parches, piezas, voz clonada sobre tono de sala) -> edit/edit_audio.wav
    python gjci2_editar.py cartones   los cuatro cartones a pantalla completa -> edit/card_<nombre>.mp4
    python gjci2_editar.py video      las piezas de video en orden (x264 CRF 12) y el audio -> 01 VIDEO/…_edit_v2.mp4
    python gjci2_editar.py todo       los tres pasos

Log en D:/DAE/_tmp/gjci2/edit/editar.log (el puente corta a los 60 s: se lanza con Popen).

- **Audio**: S es el audio de la grabación (VIDEO 1), mono 48 kHz. Los parches cambian un tramo por otro del mismo
  largo (la «u o» de «lado u otro»; «dirección funcional», estirado con rubberband al largo de «discreción
  funcional»), igualados en nivel y con fundidos de 6 ms. Cada pieza toma 1600 muestras por cuadro desde `a`; donde
  dos piezas no son contiguas en su fuente, fundido de 10 ms a cada lado. La voz clonada va sobre un tono de sala
  sacado de una pausa de S, con la ganancia de `CLON_GANANCIA_DB` (nivel de habla del profe).
- **Cartones a pantalla completa**: el estilo del cartón de título de la serie (fondo blanco, «Aprende con la DAE»
  arriba a la derecha copiado del cartón de título, barra amarilla, Montserrat azul noche). Los de lista muestran
  cada renglón cuando el profe lo nombra (fundido de 8 cuadros subiendo 12 px).
- **Video**: ffmpeg con `trim` por número de cuadro de cada fuente y `concat`; la pieza fuera de orden («La tercera
  unidad») sale de un segundo decodificador de S abierto con `-ss`.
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
import edl_gjci2 as L  # noqa: E402

FF = sorted(glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe'))[-1]
FP = FF.replace('ffmpeg.exe', 'ffprobe.exe')
R = 'E:/DAE MASTER/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL/VIDEOS PROFE/'
S_VID = R + 'CURSO/INICIO/01 VIDEO/gj_curso_inicio_recortado.mp4'
S_AUD = R + 'CURSO/INICIO/01 VIDEO/VIDEO 1 GERENCIA JUDICIAL TOMA1.mp4'
V3 = R + '00 FUENTES/VIDEO 3 GERENCIA JUDICIAL TOMA- unidades guienes de apertura y cierre.mp4'
VID = {'U3': R + 'UNIDAD 3/INICIO/01 VIDEO/gj_u3i_recortado.mp4', 'U4': R + 'UNIDAD 4/INICIO/01 VIDEO/gj_u4i_recortado.mp4'}
OUT = R + 'CURSO/INICIO/01 VIDEO/gj_curso_inicio_edit_v2.mp4'
T = 'D:/DAE/_tmp/gjci2/edit/'
TOMAS = 'D:/DAE/_tmp/gjci2/tomas/'
TITULO_PNG = 'D:/DAE/_tmp/gjci2/titulo_full.png'
SR = 48000
SPF = SR // L.FQ            # 1600 muestras por cuadro
X3_SS = 990.0
os.makedirs(T, exist_ok=True)
LOG = open(T + 'editar.log', 'a', encoding='utf-8')


def w(*a):
    print(time.strftime('%H:%M:%S'), *a, file=LOG, flush=True)


def leer(f, a=None, d=None):
    cmd = [FF, '-v', 'error']
    if a is not None:
        cmd += ['-ss', '%.6f' % a]
    cmd += ['-i', f]
    if d is not None:
        cmd += ['-t', '%.6f' % d]
    cmd += ['-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def rms(x):
    return float(np.sqrt(np.mean(x.astype(np.float64) ** 2)) + 1e-12)


def rampa(n):
    return 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n))


def parchar(s):
    for p in L.PARCHES:
        b0, b1 = int(round(p['blanco'][0] * SR)), int(round(p['blanco'][1] * SR))
        d0, d1 = int(round(p['donante'][0] * SR)), int(round(p['donante'][1] * SR))
        don = s[d0:d1].copy()
        if p.get('estirar'):
            tmp_i, tmp_o = T + 'donante_in.wav', T + 'donante_out.raw'
            subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', tmp_i],
                           input=don.tobytes(), check=True)
            tempo = (d1 - d0) / float(b1 - b0)
            filtros = subprocess.run([FF, '-hide_banner', '-filters'], capture_output=True, text=True).stdout
            af = ('rubberband=tempo=%.5f' % tempo) if 'rubberband' in filtros else ('atempo=%.5f' % tempo)
            subprocess.run([FF, '-y', '-v', 'error', '-i', tmp_i, '-af', af, '-f', 'f32le', tmp_o], check=True)
            don = np.fromfile(tmp_o, np.float32)
            w('parche estirado', p['nota'], af)
        n = b1 - b0
        don = np.pad(don, (0, max(0, n - len(don))))[:n]
        don *= rms(s[b0:b1]) / rms(don)
        f = int(0.006 * SR)
        r = rampa(f)
        nuevo = don.copy()
        nuevo[:f] = s[b0:b0 + f] * (1 - r) + don[:f] * r
        nuevo[-f:] = don[-f:] * (1 - r) + s[b1 - f:b1] * r
        s[b0:b1] = nuevo
        w('parche', p['nota'], 'blanco %.3f-%.3f donante %.3f-%.3f' % (p['blanco'] + p['donante']))
    return s


def sala(s, n):
    a, b = int(L.SALA[0] * SR), int(L.SALA[1] * SR)
    base = s[a:b].copy()
    f = int(0.05 * SR)
    r = rampa(f)
    out = np.zeros(0, np.float32)
    while len(out) < n:
        if len(out) == 0:
            out = base.copy()
        else:
            cola = out[-f:] * (1 - r) + base[:f] * r
            out = np.concatenate([out[:-f], cola, base[f:]])
    return out[:n].astype(np.float32)


def audio():
    s = parchar(leer(S_AUD))
    w('S leído y parchado: %.1f s' % (len(s) / SR))
    piezas = L.tabla()
    pistas = []
    for i, q in enumerate(piezas):
        n = q['n'] * SPF
        if q['v'] in ('S', 'X3') or (q['v'] == 'CARD' and q['audio'] == 'S'):
            a = int(round(q['a'] * SR))
            x = s[a:a + n].copy()
        elif q['v'] in ('U3', 'U4'):
            x = leer(V3, q['a'], q['n'] / L.FQ + 0.2)[:n]
            x *= 1.0
        else:                                   # cartón con la voz clonada
            archivo, _largo = L.CLON[q['card']]
            v = leer(TOMAS + archivo) * (10 ** (L.CLON_GANANCIA_DB[q['card']] / 20.0))
            x = sala(s, n)
            k = int(round(q['lead'] * SR))
            m = min(len(v), n - k)
            x[k:k + m] += v[:m]
        x = np.pad(x, (0, max(0, n - len(x))))[:n]
        pistas.append(x)
    # fundidos donde dos piezas no son contiguas en su fuente
    f = int(0.010 * SR)
    r = rampa(f)
    for i in range(len(piezas)):
        q = piezas[i]
        contigua_antes = i > 0 and _contiguas(piezas[i - 1], q)
        contigua_despues = i < len(piezas) - 1 and _contiguas(q, piezas[i + 1])
        if not contigua_antes:
            pistas[i][:f] *= r
        if not contigua_despues:
            pistas[i][-f:] *= r[::-1]
    y = np.concatenate(pistas)
    pico = float(np.abs(y).max())
    if pico > 0.98:
        y *= 0.98 / pico
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le',
                    T + 'edit_audio.wav'], input=y.astype(np.float32).tobytes(), check=True)
    w('AUDIO LISTO %.3f s (%d cuadros), pico %.3f' % (len(y) / SR, len(y) // SPF, pico))


def _contiguas(p, q):
    if p['v'] != q['v'] or p['v'] not in ('S', 'U3', 'U4'):
        return False
    return abs(p['a'] + p['n'] / L.FQ - q['a']) < 0.002


# ---------------------------------------------------------------- cartones a pantalla completa
AZUL = (1, 48, 72)
AMARILLO = (252, 204, 24)
X_TEXTO, X_BARRA, ANCHO_BARRA = 298, 192, 20
MAX_ANCHO = 1040


def fuentes():
    from PIL import ImageFont
    def f(nombre, px):
        c = (glob.glob('C:/Windows/Fonts/' + nombre) + glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/Windows/Fonts/' + nombre))
        return ImageFont.truetype(c[0], px)
    return {'tit': f('Montserrat-Bold.ttf', 46), 'txt': f('Montserrat-Medium.ttf', 38),
            'item': f('Montserrat-Medium.ttf', 36), 'nota': f('Montserrat-Medium.ttf', 32)}


def partir(texto, font, ancho):
    from PIL import Image, ImageDraw
    d = ImageDraw.Draw(Image.new('RGB', (10, 10)))
    out, cur = [], ''
    for pal in texto.split():
        prueba = (cur + ' ' + pal).strip()
        if d.textlength(prueba, font=font) <= ancho or not cur:
            cur = prueba
        else:
            out.append(cur)
            cur = pal
    if cur:
        out.append(cur)
    return out


def fondo():
    from PIL import Image
    im = Image.new('RGB', (1920, 1080), (255, 255, 255))
    t = Image.open(TITULO_PNG).convert('RGB')
    caja = (1280, 90, 1820, 450)                 # «Aprende con la DAE» del cartón de título
    im.paste(t.crop(caja), caja[:2])
    return im


def bloques(spec, F):
    """Lista de bloques (tipo, renglones, fuente, alto de renglón, sangría, t_entrada) y el alto total."""
    bl = [('tit', partir(spec['titulo'], F['tit'], MAX_ANCHO), F['tit'], 60, 0, None)]
    if 'texto' in spec:
        bl.append(('txt', partir(spec['texto'], F['txt'], MAX_ANCHO), F['txt'], 55, 0, None))
    for t, it in spec.get('items', []):
        bl.append(('item', partir(it, F['item'], MAX_ANCHO - 34), F['item'], 50, 34, t))
    if 'nota' in spec:
        t, it = spec['nota']
        bl.append(('nota', partir(it, F['nota'], MAX_ANCHO), F['nota'], 45, 0, t))
    gaps = {'tit': 0, 'txt': 30, 'item': 18, 'nota': 30}
    alto = sum(len(b[1]) * b[3] for b in bl) + sum(gaps[b[0]] for b in bl[1:])
    return bl, gaps, alto


def preparar_card(nombre, q):
    """Fondo con barra, y por bloque: máscara del texto, máscara de la viñeta, cuadro de entrada y tipo."""
    from PIL import Image, ImageDraw
    F = fuentes()
    spec = L.CARDS[nombre]
    bl, gaps, alto = bloques(spec, F)
    y0 = int((1080 - alto) / 2) + 10
    base = fondo()
    d = ImageDraw.Draw(base)
    d.rectangle([X_BARRA, y0 - 18, X_BARRA + ANCHO_BARRA - 1, y0 + alto + 12], fill=AMARILLO)
    capas, y = [], y0
    for i, (tipo, rs, font, lh, sang, t) in enumerate(bl):
        if i:
            y += gaps[tipo]
        img = Image.new('L', (1920, 1080), 0)
        di = ImageDraw.Draw(img)
        for k, r in enumerate(rs):
            di.text((X_TEXTO + sang, y + k * lh + lh * 0.78), r, font=font, fill=255, anchor='ls')
        vi = None
        if tipo == 'item':
            vi = Image.new('L', (1920, 1080), 0)
            ImageDraw.Draw(vi).rectangle([X_TEXTO, y + int(lh * 0.40), X_TEXTO + 13, y + int(lh * 0.40) + 13], fill=255)
        ent = 0 if t is None else int(round((t - q['a']) * L.FQ))
        capas.append((img, vi, ent, tipo))
        y += len(rs) * lh
    return base, capas


def cuadro_card(base, capas, fr):
    from PIL import Image
    azul = Image.new('RGB', (1920, 1080), AZUL)
    amar = Image.new('RGB', (1920, 1080), AMARILLO)
    im = base.copy()
    for img, vi, ent, tipo in capas:
        a = min(1.0, max(0.0, (fr - ent) / 8.0))
        if a <= 0:
            continue
        dy = int(round(12 * (1 - a))) if tipo in ('item', 'nota') else 0
        for mask, color in ((img, azul), (vi, amar)):
            if mask is None:
                continue
            m = mask.point(lambda v, a=a: int(v * a))
            if dy:
                m = m.transform(m.size, Image.AFFINE, (1, 0, 0, 0, 1, -dy))
            im.paste(color, (0, 0), m)
    return im


def render_card(nombre, q):
    base, capas = preparar_card(nombre, q)
    n = q['n']
    out = T + 'card_%s.mp4' % nombre
    p = subprocess.Popen([FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', '30',
                          '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
                          '-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-colorspace', 'bt709',
                          '-color_primaries', 'bt709', '-color_trc', 'bt709', out + '.parcial.mp4'], stdin=subprocess.PIPE)
    ultimo, datos = None, None
    for fr in range(n):
        estado = tuple(min(1.0, max(0.0, (fr - c[2]) / 8.0)) for c in capas)
        if estado != ultimo:
            datos = cuadro_card(base, capas, fr).tobytes()
            ultimo = estado
        p.stdin.write(datos)
    p.stdin.close()
    if p.wait():
        raise SystemExit('ffmpeg falló en ' + nombre)
    os.replace(out + '.parcial.mp4', out)
    w('cartón', nombre, n, 'cuadros')


def muestras():
    """Un PNG del último cuadro de cada cartón (para revisarlos antes de rendir)."""
    for q in L.tabla():
        if q['v'] == 'CARD':
            base, capas = preparar_card(q['card'], q)
            cuadro_card(base, capas, q['n'] - 1).save(T + 'muestra_%s.png' % q['card'])
    w('MUESTRAS LISTAS')


def cartones():
    for q in L.tabla():
        if q['v'] == 'CARD':
            render_card(q['card'], q)
    w('CARTONES LISTOS')


# ---------------------------------------------------------------- video
ENC = ['-c:v', 'libx264', '-crf', '12', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30',
       '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-an']


def contar(f):
    r = subprocess.run([FP, '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                        'stream=nb_read_packets', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.split()
    return int(r[0]) if r else -1


def video():
    """Una pieza por archivo (todas con el mismo x264) y después concat sin recodificar. Con un solo grafo de
    ffmpeg (56 `trim` de la misma fuente y `concat`) se caía: mientras pasa un cartón de 30 s, el decodificador de
    la grabación sigue y guarda en memoria los cuadros de la pieza siguiente."""
    piezas = L.tabla()
    tot = sum(q['n'] for q in piezas)
    os.makedirs(T + 'piezas', exist_ok=True)
    lista = []
    for i, q in enumerate(piezas):
        seg = T + 'piezas/p%02d.mp4' % i
        lista.append(seg)
        if os.path.exists(seg) and contar(seg) == q['n']:
            continue
        if q['v'] == 'CARD':
            src, ss, k = T + 'card_%s.mp4' % q['card'], None, 0
        else:
            src = {'S': S_VID, 'X3': S_VID, 'U3': VID['U3'], 'U4': VID['U4']}[q['v']]
            f0 = q['f0']
            if f0 >= 16:
                ss, k = (f0 - 15.5) / L.FQ, 15
            else:
                ss, k = None, f0
        cmd = [FF, '-y', '-v', 'error'] + (['-ss', '%.6f' % ss] if ss is not None else []) + ['-i', src,
               '-vf', 'trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p' % (k, k + q['n'])] + ENC
        subprocess.run(cmd + [seg + '.parcial.mp4'], check=True)
        os.replace(seg + '.parcial.mp4', seg)
        n = contar(seg)
        w('pieza %02d %-4s %s n %d -> %d %s' % (i, q['v'], q.get('card', ''), q['n'], n, 'OK' if n == q['n'] else 'FALLA'))
        if n != q['n']:
            raise SystemExit('pieza %d con %d cuadros (esperados %d)' % (i, n, q['n']))
    with open(T + 'piezas/lista.txt', 'w', encoding='utf-8') as f:
        for seg in lista:
            f.write("file '%s'\n" % seg)
    tmpv = T + 'edit_video.mp4'
    subprocess.run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', T + 'piezas/lista.txt', '-c', 'copy',
                    tmpv + '.parcial.mp4'], check=True)
    os.replace(tmpv + '.parcial.mp4', tmpv)
    subprocess.run([FF, '-y', '-v', 'error', '-i', tmpv, '-i', T + 'edit_audio.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-movflags', '+faststart',
                    OUT + '.parcial.mp4'], check=True)
    os.replace(OUT + '.parcial.mp4', OUT)
    r = subprocess.run([FP, '-v', 'error', '-count_packets', '-show_entries', 'stream=codec_type,nb_read_packets,duration',
                        '-of', 'json', OUT], capture_output=True, text=True).stdout
    j = json.loads(r)['streams']
    nv = int([s for s in j if s['codec_type'] == 'video'][0]['nb_read_packets'])
    da = float([s for s in j if s['codec_type'] == 'audio'][0]['duration'])
    w('EDIT LISTO %s cuadros %d (esperados %d) %s, audio %.3f s (video %.3f s)' % (
        os.path.basename(OUT), nv, tot, 'OK' if nv == tot else 'FALLA', da, tot / 30.0))


if __name__ == '__main__':
    pasos = sys.argv[1:] or ['todo']
    if 'todo' in pasos:
        pasos = ['audio', 'cartones', 'video']
    try:
        for p in pasos:
            {'audio': audio, 'cartones': cartones, 'video': video, 'muestras': muestras}[p]()
        w('FIN', ' '.join(pasos))
    except Exception as e:
        import traceback
        w('ERROR', repr(e), traceback.format_exc()[-1500:])
        raise
