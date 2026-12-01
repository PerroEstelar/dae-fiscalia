# -*- coding: utf-8 -*-
r"""Parche de la VOZ del profe (y del video que la acompana) en los cierres de U4 y U5 de Enfoque diferencial (1 dic 2026).

**Pedido.** Nota de revision de la Fiscalia sobre el audio de los videos: en el cierre de U4 el profe dice «Directiva
cero doce» y tiene que decir «Directiva 0005 de 2021» («cero cero cero cinco de dos mil veintiuno»); en el cierre de U5
dice «articulo ciento cuatro» y tiene que decir «articulo ciento cuatro A» (el articulo 104A del Codigo Penal). La
transcripcion (srt) y el carton de U4 tambien tenian que cambiar.

**Voz.** No hay forma de volver a grabarlo: con el visto bueno de Sebastian se clono la voz del profe en ElevenLabs
(Instant Voice Clone, solo con audio de sus propios videos; id en `voz_profe.json`) y se pidieron tomas de la frase
completa (`ed_profe_tomas.py`, con el texto vecino como contexto). De la toma elegida solo se usa el tramo minimo: en U5
«cuatro A del» (entre el cierre de la «c» de «cuatro» y el de la «c» de «Codigo») y en U4 «tiva cero cero cero cinco de
dos mil veintiuno» (desde el cierre de «direc|tiva» hasta la pausa que sigue). Todo lo demas es la voz del profe de la
entrega, muestra por muestra.

**Empalme de audio** (`audio`): los cortes caen en cierres de consonante o en pausas (minimos de energia de 10 ms), la
toma se lleva al nivel de las palabras que la preceden en la entrega (`rms_voz`), se limita al pico de la entrega y se
funde 8 ms en los bordes. La toma dice mas de lo que dice el profe, asi que el audio de la entrega queda `n` cuadros
(`n` * 2002 muestras) mas largo: el segundo corte se calcula para que la diferencia sea EXACTAMENTE esa.

**Video** (`video`): para que labios y voz no se desfasen, se alargan `n` cuadros reciclando el gesto del propio profe
(ping-pong: la ventana de `n`/2 + 1 cuadros se repite hacia atras y hacia adelante) en un tramo donde el carton esta quieto
y la cara casi quieta en los dos puntos de reflexion (la ventana se busca sola). Se recodifica solo desde el cuadro
clave anterior hasta el siguiente (receta de entrega, `mp4_entrega.VIDEO`); lo demas se copia paquete a paquete; todo
lo que viene despues se corre `n` cuadros, igual que el audio y los subtitulos. Es la misma estrategia de
`reparchar.py`, con la imagen sacada de la propia entrega y no de Resolve.

**Subtitulos** (`srt`): el texto del cue cambia y los tiempos desde el corte se corren `n` cuadros.

**Verificacion** (`verifica`): cuadros = viejos + n; pts seguidos; cuadro clave en los empalmes; copiado identico paquete
a paquete; mismos SPS/PPS; decodificacion completa sin errores; audio: mismo desfase y misma energia fuera del parche
(re-codificacion AAC), mismo sonido (LUFS/pico) y lo que dice la voz en el parche segun una transcripcion nueva.

    python ed_profe_parche.py U5 todo          (audio, video, mux, srt, verifica, hoja; `resto` = sin el audio)
    python ed_profe_parche.py U5 audio|video|srt|verifica|hoja|entrega

Log: `<TRABAJO>/<u>/log.txt`. No borra la entrega vieja: `entrega` la deja en `_descartes`.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time
import wave

import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'montaje'))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, 'textos'))
import mp4_entrega as M  # noqa: E402

SR = 48000
FPS = 24000 / 1001.0
FR = 2002                       # muestras de audio por cuadro de video: 48000 * 1001 / 24000
FB = glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin')[0]
FF, FP = FB + '/ffmpeg.exe', FB + '/ffprobe.exe'
TRABAJO = 'D:/DAE/_tmp/ed/profe_parche'
RAIZ = 'D:/DAE MASTER/PRIORIDAD 2/CURSO - ENFOQUE DIFERENCIAL/VIDEOS PROFE'
AAC = ['-c:a', 'aac', '-b:a', '256k', '-ar', '48000']

CASOS = {
    'U4': dict(
        unidad=4, entrada='v4', salida='v4', audio_de='v4', srt_de='v3', srt_a='v4',
        toma='U4_k3',
        antes=(1538.38, 1539.33), antes_toma=(0.04, 0.99),     # palabras que preceden al corte: «de acuerdo con la direc»
        c1s=(1539.38, 1539.52), c1t=(1.03, 1.10),              # cierre de «direc|tiva»: entrega y toma
        c2t=(3.70, 3.82),                                      # silencio de la toma despues de «2021»
        c2s_rango=(1540.42, 1541.15),                          # la pausa de la entrega entre «doce» y «Pero»
        n=38, e_entre=(1539.95, 1540.25),                      # cuadros de mas; donde buscar el ultimo cuadro de la ventana
        srt_viejo='Directiva 012.', srt_nuevo='Directiva 0005 de 2021.',
        dice='de acuerdo con la directiva 0005 de 2021', sigue='Pero',
    ),
    'U5': dict(
        unidad=5, entrada='v3', salida='v4', audio_de='v3', srt_de='v3', srt_a='v4',
        toma='U5_k2',
        antes=(1247.34, 1250.24), antes_toma=(0.10, 2.60),     # «el feminicidio esta definido en el articulo ciento»
        c1s=(1250.285, 1250.325), c1t=(2.83, 2.87),            # cierre de la «c» de «cuatro»
        c2t=(3.66, 3.73),                                      # cierre de la «c» de «Codigo»
        c2s_rango=(1250.71, 1250.80),
        n=10, e_entre=(1250.38, 1250.64),
        srt_viejo='el art\u00edculo 104 del', srt_nuevo='el art\u00edculo 104A del',
        dice='articulo 104 a del codigo penal', sigue='como',
    ),
}


# ---------------------------------------------------------------- utilidades
def run(c, **k):
    r = subprocess.run(c, capture_output=True, text=True, errors='replace', **k)
    if r.returncode:
        p('ERR', ' '.join(str(x) for x in c)[:240], r.stderr[-500:])
    return r


class _Log:
    f = None


def p(*a):
    s = ' '.join(str(x) for x in a)
    print(s.encode('ascii', 'replace').decode(), flush=True)
    if _Log.f:
        _Log.f.write(s + '\n')
        _Log.f.flush()


def falla(m):
    p('FALLO: ' + m)
    raise SystemExit(1)


def S(t):
    return int(round(t * SR))


def rutas(u):
    c = CASOS[u]
    d = '%s/UNIDAD %d/CONTENIDO/05 EXPORTS' % (RAIZ, c['unidad'])
    nom = 'enfoquediferencial - U%d - CONTENIDO' % c['unidad']
    srt = 'enfoquediferencial - U%d - CIERRE' % c['unidad']
    T = '%s/%s' % (TRABAJO, u.lower())
    os.makedirs(T, exist_ok=True)
    return dict(d=d, T=T, entrada='%s/%s-%s.mp4' % (d, nom, c['entrada']), audio_de='%s/%s-%s.mp4' % (d, nom, c['audio_de']),
                salida='%s/%s-%s.mp4' % (d, nom, c['salida']), srt_de='%s/%s-%s.srt' % (d, srt, c['srt_de']),
                srt_a='%s/%s-%s.srt' % (d, srt, c['srt_a']), nom=nom, srt=srt)


def lee_tramo(f, t0, t1):
    o = subprocess.run([FF, '-v', 'error', '-ss', '%.3f' % t0, '-t', '%.3f' % (t1 - t0), '-i', f, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).reshape(-1, 2).copy()


def lee(f):
    o = subprocess.run([FF, '-v', 'error', '-i', f, '-vn', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).reshape(-1, 2).copy()


def lee16(f):
    o = subprocess.run([FF, '-v', 'error', '-i', f, '-vn', '-ac', '2', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, '<i2').reshape(-1, 2).copy()


def escribe16(f, x):
    w = wave.open(f, 'wb')
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(np.ascontiguousarray(x, dtype='<i2').tobytes())
    w.close()


def db_10ms(m):
    h = int(0.010 * SR)
    n = len(m) // h
    return 20 * np.log10(np.sqrt((m[:n * h].reshape(n, h) ** 2).mean(axis=1)) + 1e-9), h


def pico_db(x, t0, t1):
    db, _ = db_10ms(x[S(t0):S(t1)].mean(axis=1))
    return float(db.max())


def rms_voz(x, umbral):
    m = x.mean(axis=1)
    db, h = db_10ms(m)
    n = len(db)
    t = m[:n * h].reshape(n, h)[db > umbral]
    return float(np.sqrt((t ** 2).mean()))


def limitar(x, techo, ms=5.0):
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    a = int(SR * ms / 1000)
    pk = np.abs(x).max(axis=1)
    g = np.minimum(1.0, techo / np.maximum(pk, 1e-9))
    g = uniform_filter1d(minimum_filter1d(g, size=2 * a + 1), size=a + 1)
    return (x * g[:, None]).astype(np.float32), float(g.min())


def corte(x, t0, t1, tarde):
    """Tiempo (s) de un tramo de 10 ms de minima energia dentro de [t0, t1): el ultimo de los casi minimos si `tarde`,
    el primero si no. Devuelve (tiempo, dB del tramo)."""
    a = S(t0)
    db, h = db_10ms(x[a:S(t1)].mean(axis=1))
    cand = np.where(db <= db.min() + 3.0)[0]
    k = cand[-1] if tarde else cand[0]
    return (a + k * h + h // 2) / SR, float(db[k])


# ---------------------------------------------------------------- 1. audio
def audio(u):
    c, R = CASOS[u], rutas(u)
    p('== audio', u)
    full = lee16(R['audio_de'])
    n0 = len(full)
    p('audio de', os.path.basename(R['audio_de']), 'muestras', n0, 'duracion %.3f s' % (n0 / SR))
    take = lee('%s/tomas2/%s.mp3' % (TRABAJO, c['toma']))
    # trabajamos sobre un tramo de la entrega en float
    a0 = S(c['antes'][0]) - 2 * SR
    a1 = S(c['c2s_rango'][1]) + 4 * SR
    src = full[a0:a1].astype(np.float32) / 32768.0
    off = a0 / SR                                              # tiempo de la entrega en la muestra 0 de `src`
    tiempo = lambda t: t - off                                 # noqa: E731
    pico = pico_db(src, tiempo(c['antes'][0]), tiempo(c['c2s_rango'][1]))
    um = pico - 38
    un = pico_db(take, 0, len(take) / SR) - 38
    # cortes
    c1s, d1s = corte(src, tiempo(c['c1s'][0]), tiempo(c['c1s'][1]), False)
    c1t, d1t = corte(take, c['c1t'][0], c['c1t'][1], False)
    c2t, d2t = corte(take, c['c2t'][0], c['c2t'][1], False)
    for nom, dd in (('c1s', d1s), ('c1t', d1t), ('c2t', d2t)):
        p('  %s: tramo de %.1f dB (pico de la entrega %.1f dB)' % (nom, dd, pico))
        if dd > pico - 22:
            falla('%s no cae en un silencio claro' % nom)
    L = S(c2t) - S(c1t)                                        # largo del tramo de la toma (muestras)
    n = c['n']
    i1 = S(c1s)
    i2 = i1 + L - n * FR                                       # fin del tramo reemplazado, para que la suma sea exacta
    c2s = i2 / SR
    p('  c1s %.3f  c1t %.3f  c2t %.3f  tramo de la toma %.3f s  ->  c2s %.3f (entrega %.3f)' % (c1s, c1t, c2t, L / SR, c2s, c2s + off))
    if not (c['c2s_rango'][0] <= c2s + off <= c['c2s_rango'][1]):
        falla('c2s cae en %.3f, fuera de %s: cambiar n o los cortes' % (c2s + off, c['c2s_rango']))
    d2 = float(db_10ms(src[i2 - 240:i2 + 240].mean(axis=1))[0].min())
    p('  c2s: %.1f dB' % d2)
    if d2 > pico - 18:
        falla('c2s no cae en un silencio')
    # el tramo: de la toma, al nivel de las palabras que preceden en la entrega
    ref = src[S(tiempo(c['antes'][0])):S(tiempo(c['antes'][1]))]
    reft = take[S(c['antes_toma'][0]):S(c['antes_toma'][1])]
    g = rms_voz(ref, um) / max(1e-9, rms_voz(reft, un))
    seg = take[S(c1t):S(c2t)].copy() * g
    techo = float(np.abs(src[S(tiempo(c['antes'][0])):i2 + 2 * SR]).max())
    seg, gmin = limitar(seg, techo)
    f = int(0.008 * SR)
    rampa = np.linspace(0, 1, f, dtype=np.float32)[:, None]
    seg[:f] *= rampa
    seg[-f:] *= rampa[::-1]
    p('  ganancia %.2f dB; limitador %.2f dB; techo %.1f dBFS' % (20 * np.log10(g), 20 * np.log10(gmin), 20 * np.log10(techo)))
    nuevo = np.concatenate([src[:i1], seg, src[i2:]])
    ii = np.clip(np.round(nuevo * 32768.0), -32768, 32767).astype('<i2')
    full_n = np.concatenate([full[:a0], ii, full[a1:]])
    assert len(full_n) == n0 + n * FR, (len(full_n), n0 + n * FR)
    wav = R['T'] + '/audio_parchado.wav'
    escribe16(wav, full_n)
    # cuanto sonido mas fuerte hay en el tramo nuevo contra las palabras vecinas
    rn = rms_voz(seg, un + 20 * np.log10(g))
    p('  voz del tramo %.1f dBFS rms contra %.1f de las palabras previas' % (20 * np.log10(rn), 20 * np.log10(rms_voz(ref, um))))
    info = dict(unidad=u, c1s=c1s + off, c2s_entrega=c2s + off, c1t=c1t, c2t=c2t, n=n, delta_s=n * FR / SR, delta_muestras=n * FR,
                muestras_viejas=n0, muestras_nuevas=len(full_n), ganancia_db=float(20 * np.log10(g)), wav=wav, c1s_muestra=a0 + i1,
                c2s_muestra=a0 + i2, toma=c['toma'])
    json.dump(info, open(R['T'] + '/audio_info.json', 'w'), indent=1)
    p('audio listo:', wav, '| delta %.4f s = %d cuadros' % (n * FR / SR, n))
    return info


# ---------------------------------------------------------------- 2. video
def paquetes(f):
    r = run([FP, '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=time_base', '-of', 'csv=p=0', f]).stdout.split()
    num, den = (int(x) for x in r[0].split('/'))
    r = run([FP, '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=pts,flags', '-of', 'csv=p=0', f]).stdout
    out = []
    for ln in r.split():
        c = ln.split(',')
        if len(c) >= 2 and c[0].lstrip('-').isdigit():
            out.append((int(c[0]) * num * 24000 / (den * 1001.0), 'K' in c[1]))
    return out


def md5_paquetes(f):
    r = run([FF, '-v', 'error', '-i', f, '-map', '0:v:0', '-c', 'copy', '-f', 'framemd5', '-']).stdout
    den, out = 24000, {}
    for ln in r.splitlines():
        if ln.startswith('#tb'):
            den = int(ln.split('/')[-1])
        elif ln and not ln.startswith('#'):
            c = [x.strip() for x in ln.split(',')]
            out[int(round(int(c[2]) * 24000 / (den * 1001.0)))] = (c[4], c[5])
    return out


def extradata(f):
    r = run([FP, '-v', 'error', '-select_streams', 'v:0', '-show_entries',
             'stream=profile,level,pix_fmt,r_frame_rate,has_b_frames,color_space,extradata_hash', '-show_data_hash', 'md5',
             '-of', 'json', f]).stdout
    return json.loads(r)['streams'][0]


def grises(f, k0, n):
    o = subprocess.run([FF, '-v', 'error', '-ss', '%.4f' % (k0 / FPS - 0.004), '-i', f, '-an', '-frames:v', str(n), '-vf', 'scale=960:540',
                        '-pix_fmt', 'gray', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(o, np.uint8).reshape(-1, 540, 960).astype(np.float32)


def elige_ventana(f, c):
    """La ventana de L cuadros que termina en `e`: carton quieto en toda ella y la cara casi quieta en los dos puntos
    de reflexion (ultimo y primer cuadro)."""
    L = c['n'] // 2 + 1
    e0, e1 = int(round(c['e_entre'][0] * FPS)), int(round(c['e_entre'][1] * FPS))
    ka = e0 - L - 4
    g = grises(f, ka, e1 - ka + 6)
    d = lambda reg: np.concatenate([[0.0], [np.abs(reg(g[i]) - reg(g[i - 1])).mean() for i in range(1, len(g))]])   # noqa: E731
    cara = d(lambda x: x[150:540, 330:760])
    car = d(lambda x: x[150:400, 0:300])
    mejor = None
    for e in range(e0, e1 + 1):
        s = e - L + 1
        # carton quieto: de un cuadro al siguiente casi no cambia (el cuadro clave `pestanea` hasta 0,7) y en toda la ventana
        # sigue siendo el mismo (sin entrar ni salir)
        if max(car[s - ka - 1:e - ka + 2]) > 0.90:
            continue
        ref = g[s - ka - 1, 150:400, 0:300]
        if max(np.abs(g[j, 150:400, 0:300] - ref).mean() for j in range(s - ka, e - ka + 2)) > 1.2:
            continue
        sc = cara[e - ka] + cara[e - ka + 1] + cara[s - ka] + cara[s - ka + 1]
        if mejor is None or sc < mejor[0]:
            mejor = (sc, s, e)
    if not mejor:
        falla('no hay ventana de %d cuadros con el carton quieto entre %s' % (L, c['e_entre']))
    p('  ventana: cuadros %d..%d (%.3f..%.3f s), movimiento de cara en los extremos %.2f' % (mejor[1], mejor[2], mejor[1] / FPS, mejor[2] / FPS, mejor[0]))
    return mejor[1], mejor[2], L


def video(u):
    c, R = CASOS[u], rutas(u)
    T = R['T'] + '/video/'
    os.makedirs(T, exist_ok=True)
    p('== video', u)
    vieja = R['entrada']
    pk = paquetes(vieja)
    largo = len(pk)
    idr = sorted(int(round(a)) for a, b in pk if b)
    s, e, L = elige_ventana(vieja, c)
    n = 2 * (L - 1)
    assert n == c['n']
    ai = json.load(open(R['T'] + '/audio_info.json'))
    if e / FPS > ai['c2s_entrega'] - 0.02:
        falla('el alargue del video (cuadro %d, %.3f s) cae despues del segundo corte del audio (%.3f s)' % (e, e / FPS, ai['c2s_entrega']))
    k_a = max(k for k in idr if k <= s)
    k_b = min(k for k in idr if k > e)
    p('  cuadros de la entrega', largo, '| IDR antes', k_a, 'y despues', k_b, '| tramo a recodificar', k_b - k_a, '+', n)
    # el tramo, decodificado
    nreg = k_b - k_a
    o = subprocess.run([FF, '-v', 'error', '-ss', '%.4f' % (k_a / FPS - 0.004), '-i', vieja, '-an', '-frames:v', str(nreg), '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'],
                       capture_output=True, check=True).stdout
    tam = 1920 * 1080 * 3 // 2
    assert len(o) == nreg * tam, (len(o), nreg * tam)
    mv = memoryview(o)
    fr = [mv[i * tam:(i + 1) * tam] for i in range(nreg)]
    seq = list(range(k_a, e + 1)) + list(range(e - 1, s - 1, -1)) + list(range(s + 1, e + 1)) + list(range(e + 1, k_b))
    assert len(seq) == nreg + n
    tramo = T + 'tramo.mp4'
    if os.path.exists(tramo):
        os.remove(tramo)
    # las etiquetas de color van como opciones de ENTRADA y con SAR 1:1: asi el SPS/PPS sale igual al de la entrega
    cmd = [FF, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', '1920x1080', '-framerate', '24000/1001',
           '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-i', '-',
           '-vf', 'setsar=1'] + M.VIDEO + ['-an', '-f', 'mp4', tramo]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    for k in seq:
        pr.stdin.write(fr[k - k_a])
    pr.stdin.close()
    err = pr.stderr.read().decode('utf-8', 'replace')
    pr.wait()
    if pr.returncode:
        falla('x264 fallo: ' + err[-400:])
    ntr = M.cuadros(tramo)
    p('  tramo recodificado: %d cuadros (esperaba %d)' % (ntr, len(seq)))
    if ntr != len(seq):
        falla('el tramo mide %d y tenia que medir %d' % (ntr, len(seq)))
    # el resto, copiado
    partes = []
    if k_a > 0:
        f0 = T + 'copia0.mp4'
        if os.path.exists(f0):
            os.remove(f0)
        run([FF, '-y', '-v', 'error', '-i', vieja, '-an', '-c:v', 'copy', '-frames:v', str(k_a), '-f', 'mp4', f0])
        partes.append((f0, k_a))
    partes.append((tramo, len(seq)))
    f1 = T + 'copia1.mp4'
    if os.path.exists(f1):
        os.remove(f1)
    run([FF, '-y', '-v', 'error', '-ss', '%.6f' % (k_b / FPS + 0.004), '-i', vieja, '-an', '-c:v', 'copy', '-frames:v', str(largo - k_b),
         '-bsf:v', 'setts=pts=PTS-STARTPTS:dts=DTS-STARTPTS', '-f', 'mp4', f1])
    partes.append((f1, largo - k_b))
    for f_, n_ in partes:
        if M.cuadros(f_) != n_:
            falla('%s mide %d y tenia que medir %d' % (os.path.basename(f_), M.cuadros(f_), n_))
    ex = [extradata(f_) for f_, _n in partes] + [extradata(vieja)]
    p('  SPS/PPS', sorted({x.get('extradata_hash') for x in ex}), ex[0].get('profile'), ex[0].get('level'))
    if len({json.dumps(x, sort_keys=True) for x in ex}) != 1:
        falla('las partes no tienen los mismos parametros: %s' % ex)
    with open(T + 'lista.txt', 'w', encoding='utf-8') as fl:
        for j, (f_, n_) in enumerate(partes):
            fl.write("file '%s'\n" % f_)
            if j < len(partes) - 1:
                fl.write('duration %.6f\n' % (n_ / FPS))
    img = T + 'imagen.mp4'
    run([FF, '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-auto_convert', '0', '-i', T + 'lista.txt', '-c', 'copy', '-f', 'mp4', img])
    info = dict(s=s, e=e, L=L, n=n, k_a=k_a, k_b=k_b, largo_viejo=largo, largo_nuevo=largo + n, imagen=img)
    json.dump(info, open(R['T'] + '/video_info.json', 'w'), indent=1)
    p('video listo:', img, '| cuadros', M.cuadros(img), '(%d + %d)' % (largo, n))
    return info


# ---------------------------------------------------------------- 3. mux y srt
def mux(u):
    c, R = CASOS[u], rutas(u)
    ai = json.load(open(R['T'] + '/audio_info.json'))
    vi = json.load(open(R['T'] + '/video_info.json'))
    tmp = R['T'] + '/' + os.path.basename(R['salida']) + '.parcial'
    r = run([FF, '-y', '-v', 'error', '-i', vi['imagen'], '-i', ai['wav'], '-map', '0:v', '-map', '1:a', '-c:v', 'copy'] + AAC +
            ['-movflags', '+faststart', '-f', 'mp4', tmp])
    if r.returncode:
        falla('el mux fallo')
    p('mux listo:', tmp, '%d MB' % (os.path.getsize(tmp) >> 20))
    return tmp


def srt(u):
    c, R = CASOS[u], rutas(u)
    ai = json.load(open(R['T'] + '/audio_info.json'))
    t_ins, dl = ai['c1s'], ai['delta_s']
    t = open(R['srt_de'], 'rb').read().decode('utf-8')
    if t.count(c['srt_viejo']) != 1:
        falla('el srt no tiene exactamente una vez %r' % c['srt_viejo'])
    t = t.replace(c['srt_viejo'], c['srt_nuevo'])

    def seg(h, m, s_, ms):
        return int(h) * 3600 + int(m) * 60 + int(s_) + int(ms) / 1000.0

    def fmt(x):
        x = int(round(x * 1000))
        return '%02d:%02d:%02d,%03d' % (x // 3600000, x // 60000 % 60, x // 1000 % 60, x % 1000)
    cuenta = [0, 0]

    def f(m):
        a, b = seg(*m.groups()[:4]), seg(*m.groups()[4:])
        if a >= t_ins:
            a, b = a + dl, b + dl
            cuenta[0] += 1
        elif b > t_ins:
            b += dl
            cuenta[1] += 1
        return '%s --> %s' % (fmt(a), fmt(b))
    t = re.sub(r'(\d\d):(\d\d):(\d\d),(\d\d\d) --> (\d\d):(\d\d):(\d\d),(\d\d\d)', f, t)
    tmp = R['srt_a'] + '.parcial'
    open(tmp, 'wb').write(t.encode('utf-8'))
    p('srt listo:', os.path.basename(R['srt_a']), '| cues corridos', cuenta[0], '| cue que se alarga', cuenta[1], '| delta %.4f s desde %.3f' % (dl, t_ins))
    return tmp


# ---------------------------------------------------------------- 4. verificacion
def verifica(u, nuevo=None):
    c, R = CASOS[u], rutas(u)
    ai = json.load(open(R['T'] + '/audio_info.json'))
    vi = json.load(open(R['T'] + '/video_info.json'))
    nuevo = nuevo or (R['T'] + '/' + os.path.basename(R['salida']) + '.parcial')
    vieja = R['entrada']
    ok = True
    p('== verificacion', u, os.path.basename(nuevo))
    pv, pn = paquetes(vieja), paquetes(nuevo)
    largo, n = len(pv), vi['n']
    ok_n = len(pn) == largo + n
    orden = sorted(a for a, _b in pn)
    k0 = min(a for a, _b in pv)
    ok_pts = bool(orden) and all(abs(a - (k0 + i)) < 1e-3 for i, a in enumerate(orden))
    claves = {int(round(a)) for a, b in pn if b}
    emp = [vi['k_a'], vi['k_b'] + n]
    ok_emp = all(k in claves for k in emp)
    p('cuadros', len(pn), '/ esperados', largo + n, 'OK' if ok_n else 'FALLA', '| pts seguidos', ok_pts, '| cuadro clave en los empalmes', ok_emp, emp)
    a_, b_ = md5_paquetes(vieja), md5_paquetes(nuevo)
    ok_copia = all(a_.get(k) == b_.get(k) for k in range(vi['k_a'])) and all(a_.get(k) == b_.get(k + n) for k in range(vi['k_b'], largo))
    p('lo copiado, identico paquete a paquete (%d cuadros):' % (vi['k_a'] + largo - vi['k_b']), ok_copia)
    ok_ex = extradata(vieja) == extradata(nuevo)
    p('SPS/PPS iguales a los de la entrega:', ok_ex)
    r = subprocess.run([FF, '-v', 'error', '-xerror', '-i', nuevo, '-f', 'null', '-'], capture_output=True, text=True, errors='replace')
    ok_dec = r.returncode == 0 and not r.stderr.strip()
    p('decodificacion completa: rc', r.returncode, 'errores', len(r.stderr.strip().splitlines()), r.stderr[-200:])
    ok = ok_n and ok_pts and ok_emp and ok_copia and ok_ex and ok_dec
    # audio: desfase y energia fuera del parche
    an = lee16(nuevo)
    av = lee16(R['audio_de'])
    p('muestras de audio: nuevo %d, esperado %d (viejo %d), video nuevo %.3f s' % (len(an), ai['muestras_nuevas'], len(av), (largo + n) / FPS))
    w = wave.open(ai['wav'], 'rb')
    esp = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2)
    w.close()

    def snr(x, y):
        x, y = x.astype(np.float64), y.astype(np.float64)
        return 10 * np.log10((x ** 2).sum() / (((x - y) ** 2).sum() + 1e-9))

    def mejor_lag(x, y, m=SR * 6):
        best = None
        for lag in range(-3000, 3001, 1):
            xx = x[m:m + SR * 4, 0].astype(np.float64)
            yy = y[m + lag:m + lag + SR * 4, 0].astype(np.float64)
            if len(yy) < len(xx):
                continue
            v = (xx * yy).sum()
            if best is None or v > best[0]:
                best = (v, lag)
        return best[1]
    lag_a = mejor_lag(esp, an)
    lag_b = mejor_lag(esp[ai['c2s_muestra'] + SR * 3:], an[ai['c2s_muestra'] + SR * 3:], SR)
    p('desfase del audio nuevo contra lo esperado: antes del parche %d muestras, despues %d' % (lag_a, lag_b))
    m0 = min(len(an), len(esp))
    s_antes = snr(esp[SR * 5:ai['c1s_muestra'] - SR * 2], an[SR * 5:ai['c1s_muestra'] - SR * 2])
    s_desp = snr(esp[ai['c2s_muestra'] + n * FR + SR * 2:m0 - SR * 2], an[ai['c2s_muestra'] + n * FR + SR * 2:m0 - SR * 2])
    s_par = snr(esp[ai['c1s_muestra']:ai['c2s_muestra'] + n * FR], an[ai['c1s_muestra']:ai['c2s_muestra'] + n * FR])
    p('SNR del audio AAC contra el empalme: antes %.1f dB | parche %.1f dB | despues %.1f dB' % (s_antes, s_par, s_desp))
    # contra la entrega vieja: antes igual, despues corrido n cuadros
    d = n * FR
    s_v1 = snr(av[SR * 5:ai['c1s_muestra'] - SR * 2], an[SR * 5:ai['c1s_muestra'] - SR * 2])
    s_v2 = snr(av[ai['c2s_muestra'] + SR * 3:len(av) - SR * 3], an[ai['c2s_muestra'] + SR * 3 + d:len(av) - SR * 3 + d])
    p('SNR contra la entrega vieja: antes del parche %.1f dB | despues (corrido %d muestras) %.1f dB' % (s_v1, d, s_v2))
    ok_aud = abs(lag_a) <= 2 and abs(lag_b) <= 2 and s_antes > 20 and s_desp > 20 and s_v1 > 20 and s_v2 > 20
    ok = ok and ok_aud and len(an) >= ai['muestras_nuevas'] - 3000 and len(an) <= ai['muestras_nuevas'] + 3000
    mo, mn = M.medir(R['audio_de']), M.medir(nuevo)
    p('sonido viejo', mo, '| nuevo', mn)
    # lo que dice la voz en el parche
    import stt_ed
    t0 = ai['c1s'] - 5.0
    t1 = ai['c2s_entrega'] + ai['delta_s'] + 5.5
    wav = R['T'] + '/parche_nuevo_16k.wav'
    run([FF, '-y', '-v', 'error', '-ss', '%.3f' % t0, '-t', '%.3f' % (t1 - t0), '-i', nuevo, '-vn', '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', wav])
    d_ = stt_ed.stt(wav)
    ps = [(x['text'], x['start'] + t0, x['end'] + t0) for x in d_['words'] if x['type'] == 'word']
    p('transcripcion del parche:', ' '.join('%s[%.2f]' % (a, b) for a, b, _c in ps))
    texto = re.sub(r'[^a-z0-9 ]', '', ' '.join(a for a, _b, _c in ps).lower().replace('\u00e1', 'a').replace('\u00e9', 'e').replace('\u00ed', 'i')
                   .replace('\u00f3', 'o').replace('\u00fa', 'u'))
    ok_stt = c['dice'].replace(' ', '') in texto.replace(' ', '')
    sig = [b for a, b, _c in ps if a.lower().strip('.,').startswith(c['sigue'].lower()) and b > ai['c1s'] + 0.5]
    p('dice «%s»: %s' % (c['dice'], ok_stt), '| «%s» arranca en %s' % (c['sigue'], ['%.3f' % x for x in sig[:2]]))
    ok = ok and ok_stt
    p('VERIFICACION', 'OK' if ok else 'FALLA')
    return ok


# ---------------------------------------------------------------- 5. hoja y entrega
def hoja(u, nuevo=None):
    R = rutas(u)
    vi = json.load(open(R['T'] + '/video_info.json'))
    nuevo = nuevo or (R['T'] + '/' + os.path.basename(R['salida']) + '.parcial')
    k0 = vi['s'] - 6
    n = vi['n'] + (vi['e'] - vi['s']) + 14
    f = 'select=not(mod(n\\,2)),scale=320:180,tile=8x%d' % ((n // 2 + 7) // 8)
    out = R['T'] + '/hoja_empalme.png'
    run([FF, '-y', '-v', 'error', '-ss', '%.4f' % (k0 / FPS - 0.004), '-i', nuevo, '-an', '-vf', f, '-frames:v', '1', out])
    p('hoja:', out)
    return out


def entrega(u):
    c, R = CASOS[u], rutas(u)
    tmp = R['T'] + '/' + os.path.basename(R['salida']) + '.parcial'
    tmps = R['srt_a'] + '.parcial'
    assert os.path.exists(tmp) and os.path.exists(tmps)
    desc = R['d'] + '/_descartes'
    os.makedirs(desc, exist_ok=True)

    def aparta(f, etiqueta):
        if not os.path.exists(f):
            return
        base, ext = os.path.splitext(os.path.basename(f))
        dst, k = '%s/%s (%s)%s' % (desc, base, etiqueta, ext), 1
        while os.path.exists(dst):
            k += 1
            dst = '%s/%s (%s) %d%s' % (desc, base, etiqueta, k, ext)
        shutil.move(f, dst)
        p('  a _descartes:', os.path.basename(dst))
    if os.path.exists(R['salida']):
        aparta(R['salida'], 'solo carton' if u == 'U4' else 'antes de rehacer')
    if os.path.exists(R['srt_a']):
        aparta(R['srt_a'], 'antes de rehacer')
    # las versiones que quedan atras
    for v in ('v3',):
        a = '%s/%s-%s.mp4' % (R['d'], R['nom'], v)
        if os.path.exists(a) and a != R['salida']:
            aparta(a, 'antes de la correccion del audio')
        s_ = '%s/%s-%s.srt' % (R['d'], R['srt'], v)
        if os.path.exists(s_) and s_ != R['srt_a']:
            aparta(s_, 'antes de la correccion del audio')
    shutil.move(tmp, R['salida'])
    os.replace(tmps, R['srt_a'])
    p('ENTREGADO', os.path.basename(R['salida']), os.path.basename(R['srt_a']))


def main():
    u, paso = sys.argv[1], sys.argv[2]
    R = rutas(u)
    _Log.f = open(R['T'] + '/log.txt', 'a', encoding='utf-8')
    p('--- %s %s %s' % (time.strftime('%Y-%m-%d %H:%M:%S'), u, paso))
    pasos = {'audio': audio, 'video': video, 'mux': mux, 'srt': srt, 'hoja': hoja, 'entrega': entrega}
    if paso == 'todo':
        audio(u)
        video(u)
        mux(u)
        srt(u)
        ok = verifica(u)
        hoja(u)
        p('TODO LISTO' if ok else 'FALLO: la verificacion no paso')
    elif paso == 'resto':
        video(u)
        mux(u)
        srt(u)
        ok = verifica(u)
        hoja(u)
        p('TODO LISTO' if ok else 'FALLO: la verificacion no paso')
    elif paso == 'verifica':
        verifica(u)
    else:
        pasos[paso](u)


if __name__ == '__main__':
    main()
