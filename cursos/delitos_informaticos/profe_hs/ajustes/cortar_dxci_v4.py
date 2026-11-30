# -*- coding: utf-8 -*-
"""Delitos informaticos, inicio del curso (30/11/2026): quita dos tropiezos del profesor de la entrega vigente (24NOV-v3) y saca la v4.
Corta de la entrega ya compuesta (1080p, 23,976 cps): mismos cuadros, mismo sonido, sin los tramos quitados. Cortes directos (son menores de 1 s);
el sonido lleva un fundido de 12 ms en cada borde. No borra ni pisa nada: la v3 queda donde esta."""
import os, json, subprocess, time
D = 'D:/DAE/_tmp/virt/vid_di'
B = 'E:/DAE MASTER/PRIORIDAD 03/CURSO DELITOS INFORMATICOS - VIDEOS PROFE HS/CURSO/INICIO/05 EXPORTS/'
SRC = B + 'delitosinformaticos - CURSO - INICIO - 24NOV-v3.mp4'
DST = B + 'delitosinformaticos - CURSO - INICIO - 24NOV-v4.mp4'
FPS_N, FPS_D = 24000, 1001
CORTES = [(102.395, 102.745, 'actuales de, [de] de la ciberdelincuencia'), (191.16, 191.77, 'de ci-- de cierre: queda "de" + "cierre"')]
def probe(f, campos, sel='v:0'):
    return subprocess.run(['ffprobe', '-v', 'error', '-select_streams', sel, '-show_entries', campos, '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.split()[0].strip(',')
log = open(D + '/cortar_di.log', 'w', encoding='utf-8')
def p(*a): log.write(time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a) + '\n'); log.flush()
try:
    assert not os.path.exists(DST), 'ya existe ' + DST
    nf = int(probe(SRC, 'stream=nb_frames'))
    cuad = lambda t: int(round(t * FPS_N / FPS_D)); seg = lambda f: f * FPS_D / float(FPS_N)
    R = [(cuad(a), cuad(b)) for a, b, _ in CORTES]
    K = []; ini = 0
    for fa, fb in R: K.append((ini, fa)); ini = fb
    K.append((ini, nf))
    F = []
    for i, (s0, s1) in enumerate(K):
        F.append('[0:v]trim=start_frame=%d:end_frame=%d,setpts=PTS-STARTPTS[v%d]' % (s0, s1, i))
        af = 'atrim=start=%.6f:end=%.6f,asetpts=PTS-STARTPTS' % (seg(s0), seg(s1)); L = seg(s1 - s0)
        if i > 0: af += ',afade=t=in:st=0:d=0.012'
        if i < len(R): af += ',afade=t=out:st=%.6f:d=0.012' % (L - 0.012)
        F.append('[0:a]%s[a%d]' % (af, i))
    F.append(''.join('[v%d]' % i for i in range(len(K))) + 'concat=n=%d:v=1:a=0,format=yuv420p[vg]' % len(K))
    F.append(''.join('[a%d]' % i for i in range(len(K))) + 'concat=n=%d:v=0:a=1[ag]' % len(K))
    esperado = nf - sum(fb - fa for fa, fb in R)
    color = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
    tmp = DST + '.haciendo.mp4'
    cmd = ['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-filter_complex', ';'.join(F), '-map', '[vg]', '-map', '[ag]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-g', '48'] + color + ['-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', tmp]
    for (fa, fb), (a, b, n) in zip(R, CORTES): p('corte', '%.3f' % seg(fa), '%.3f' % seg(fb), 'quita %.3f s' % seg(fb - fa), n)
    p('cuadros', nf, '->', esperado); t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True, errors='replace')
    if r.returncode: p('ERR ffmpeg', r.stderr[-900:]); raise SystemExit('ffmpeg')
    n2 = int(probe(tmp, 'stream=nb_frames')); da = float(probe(tmp, 'stream=duration', 'a:0'))
    assert n2 == esperado, (n2, esperado); assert abs(da - seg(esperado)) < 0.06, (da, seg(esperado))
    os.replace(tmp, DST)
    json.dump(dict(origen=os.path.basename(SRC), entrega=os.path.basename(DST), cuadros_antes=nf, cuadros=esperado, dura=round(seg(esperado), 3), cortes=[dict(a=round(seg(fa), 4), b=round(seg(fb), 4), fa=fa, fb=fb, que=n) for (fa, fb), (_, _, n) in zip(R, CORTES)], bytes=os.path.getsize(DST)), open(D + '/cortar_di.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    p('LISTO en %.0f s' % (time.time() - t0), os.path.getsize(DST))
except SystemExit as e:
    p('FALLO:', e)
except Exception:
    import traceback; p('FALLO:', traceback.format_exc()[-900:])
