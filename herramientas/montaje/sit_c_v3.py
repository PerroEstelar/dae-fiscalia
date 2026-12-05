# -*- coding: utf-8 -*-
r"""Situacion C v3 (4 dic 2026): el cierre aprobado por la Fiscalia.

POR QUE UN MODULO APARTE Y NO `sit_pieza.py C montar`
    `sit_pieza.construye` borra del pool todo clip cuyo nombre de archivo
    coincida con lo que la linea nueva necesita y lo vuelve a importar. Con la
    v2 de la C viva -que Sebastian ajusto a mano y es canon- eso le arrancaria
    a la v2 sus ranuras, sus cartones, la voz y la cama. Aqui NO se borra nada
    del pool: lo que ya esta importado se reusa por ruta, y solo se importa lo
    nuevo, con nombres propios de la v3:

        03 VOCES/SIT_C_NARRADOR_v3.wav            (la v2 sigue en SIT_C_NARRADOR.wav)
        08 MUSICA/SIT_C_MUSICA_cama_v3.wav
        02 CARTONES/SIT_C_v3_pNN_carton.mov       (cartones_sit.SUFIJO)
        10 TIMELINE SEBASTIAN/RESPIRO/SIT_C_respiro_v3_v48.mp4

LO QUE SE COPIA DE LA v2 A MANO DE SEBASTIAN
    Leida la v2 en Resolve: r01-r09, V2, V3 r01/r06, cartones p01-p05, marca y
    lower third estan exactamente donde los pone el plan. Sus dos ajustes eran
    el detalle de r10 duplicado (sale con el analista) y el fundido a negro del
    respiro antes del carton de cierre (luma 66 -> 16 en 9 cuadros). Ese
    fundido se hornea en el respiro de la v3 para que la v3 se vea igual.

    python sit_c_v3.py respiro musica        (fuera de Resolve)
    import sit_c_v3; sit_c_v3.montar(resolve) (dentro: script_plugin run_inline)
    python sit_c_v3.py componer entregas verificar
"""
import json
import os
import subprocess
import sys
import time

H = r'D:\DAE\_repo\herramientas'
for sub in ('montaje', 'prompts', 'cartones', 'musica', os.path.join('voz', 'textos')):
    sys.path.insert(0, os.path.join(H, sub))

import rutas_sit as R                                   # noqa: E402
import sit_pieza as SP                                  # noqa: E402

L = 'C'
SP.VERSION = 3
NOMBRE = SP.nombre_linea(L)                  # 'SIT C EL PLAZO DE 24 HORAS v3'
VOZ = os.path.join(R.voces(L), 'SIT_C_NARRADOR_v3.wav')
CAMA = os.path.join(R.sub(L, '08 MUSICA'), 'SIT_C_MUSICA_cama_v3.wav')
TL = R.sub(L, '10 TIMELINE SEBASTIAN')
RESPIRO_V2 = os.path.join(TL, 'RESPIRO', 'SIT_C_respiro_v48.mp4')
RESPIRO = os.path.join(TL, 'RESPIRO', 'SIT_C_respiro_v3_v48.mp4')
FUNDE = 9                                    # cuadros del fundido a negro


def respiro():
    SP.aparta(RESPIRO, 'rehecho_%s' % time.strftime('%H%M%S'))
    ini = SP.N_RESPIRO - FUNDE
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', RESPIRO_V2, '-vf',
                    'fade=t=out:s=%d:n=%d' % (ini, FUNDE), '-frames:v', str(SP.N_RESPIRO),
                    '-c:v', 'libx264', '-crf', '14', '-preset', 'slow',
                    '-pix_fmt', 'yuv420p', '-an', RESPIRO], check=True)
    SP.w('respiro v3 %d cuadros, fundido desde %d' % (SP.cuadros(RESPIRO), ini))


def musica():
    rej = json.load(open(os.path.join(R.voces(L), 'SIT_C_rejilla.json'), encoding='utf-8'))
    off = SP.CABEZA / SP.FPS_N
    voz = [[round(off + t['entra'], 3), round(off + t['sale'], 3)] for t in rej['tramos']]
    SP.aparta(CAMA, 'rehecha_%s' % time.strftime('%H%M%S'))
    spec = [{'pista': SP.PISTA_MUSICA_FUENTE, 'salida': CAMA,
             'dur': round(SP.pieza(L) / SP.FPS_N, 3), 'voz': voz, 'objetivo': -26.0}]
    sp = os.path.join(SP.TMP, 'spec_musica_sit_C_v3.json')
    json.dump(spec, open(sp, 'w', encoding='utf-8'), indent=1)
    r = subprocess.run([sys.executable, os.path.join(H, 'musica', 'cama_musica.py'), sp],
                       capture_output=True, text=True)
    SP.w(r.stdout.strip()[-600:], r.stderr.strip()[-400:])


def plan():
    """Las listas de la v3: (pista, [(pos, largo, ruta)]) y el largo total."""
    v1, v4, v6, voz, mus, ini, dur, tot = SP.plan(L)
    v1 = [(p, n, RESPIRO if os.path.basename(r) == 'SIT_C_respiro_v48.mp4' else r)
          for p, n, r in v1]
    v2, v3, v8, faltan = SP.capas(L)
    assert not faltan, faltan
    assert tot == SP.pieza(L), (tot, SP.pieza(L))
    a1 = [(ini, dur, VOZ)]
    a4 = [(0, SP.N_INTRO, SP.INTRO), (tot - SP.N_INTRO, SP.N_INTRO, SP.INTRO)]
    a5 = [(0, tot, CAMA)]
    return {('video', 1): v1, ('video', 2): v2, ('video', 3): v3, ('video', 4): v4,
            ('video', 6): v6, ('video', 8): v8, ('audio', 1): a1, ('audio', 4): a4,
            ('audio', 5): a5}, tot


def montar(resolve):
    pr = resolve.GetProjectManager().GetCurrentProject()
    mp = pr.GetMediaPool()
    pistas, tot = plan()
    todos = sorted({r for lista in pistas.values() for _, _, r in lista})
    falta = [r for r in todos if not os.path.exists(r)]
    assert not falta, falta

    raiz = mp.GetRootFolder()

    def hijo(f, n):
        for x in f.GetSubFolderList():
            if x.GetName() == n:
                return x
        return None

    def baja(f, partes):
        for q in partes:
            if q:
                f = hijo(f, q) or mp.AddSubFolder(f, q)
        return f

    carp = baja(raiz, os.path.relpath(R.carpeta(L), r'E:\DAE MASTER').split(os.sep))

    def todos_los_clips(f):
        for c in f.GetClipList():
            yield c
        for s in f.GetSubFolderList():
            yield from todos_los_clips(s)

    def por_ruta():
        d = {}
        for f in [carp] + [x for x in raiz.GetSubFolderList() if x.GetName().strip() == '00 COMUNES']:
            for c in todos_los_clips(f):
                p = (c.GetClipProperty('File Path') or '').replace('/', os.sep).lower()
                if p:
                    d[p] = c
        return d

    pool = por_ruta()
    nuevos = [r for r in todos if r.lower() not in pool]
    for r in nuevos:
        rel = os.path.dirname(os.path.relpath(r, R.carpeta(L)))
        mp.SetCurrentFolder(baja(carp, rel.split(os.sep)))
        mp.ImportMedia([r])
    for _ in range(6):
        pool = por_ruta()
        if all(r.lower() in pool for r in todos):
            break
        time.sleep(0.7)
    falta = [r for r in todos if r.lower() not in pool]
    assert not falta, 'no entraron al pool: %s' % falta[:3]

    for i in range(1, int(pr.GetTimelineCount()) + 1):
        t = pr.GetTimelineByIndex(i)
        if t.GetName() == NOMBRE:
            t.SetName('%s (anterior %s)' % (NOMBRE, time.strftime('%H%M%S')))
            break
    mp.SetCurrentFolder(baja(carp, ['10 TIMELINE SEBASTIAN']))
    tl = mp.CreateEmptyTimeline(NOMBRE)
    pr.SetCurrentTimeline(tl)
    while tl.GetTrackCount('video') < len(SP.PISTAS_V):
        tl.AddTrack('video')
    while tl.GetTrackCount('audio') < len(SP.PISTAS_A):
        tl.AddTrack('audio', 'stereo')
    for i, n in SP.PISTAS_V:
        tl.SetTrackName('video', i, n)
    for i, n in SP.PISTAS_A:
        tl.SetTrackName('audio', i, n)
    for (kind, pista), lista in sorted(pistas.items()):
        items = [{'mediaPoolItem': pool[r.lower()], 'startFrame': 0, 'endFrame': n,
                  'trackIndex': pista, 'recordFrame': SP.T0 + pos,
                  'mediaType': 1 if kind == 'video' else 2} for pos, n, r in lista]
        mp.AppendToTimeline(items)
    largo = tl.GetEndFrame() - tl.GetStartFrame()
    h = SP.huecos(tl)
    cuenta = {}
    for (kind, pista), lista in pistas.items():
        cuenta['%s%d' % (kind[0].upper(), pista)] = (len(tl.GetItemListInTrack(kind, pista)), len(lista))
    SP.w('%s  largo %d (pieza %d)  huecos V1 %s  nuevos en el pool %d' % (NOMBRE, largo, tot, h or 'ninguno', len(nuevos)))
    SP.w('   items (en linea, pedidos): %s' % sorted(cuenta.items()))
    drt = os.path.join(TL, '%s.drt' % NOMBRE)
    SP.aparta(drt, 'remontada_%s' % time.strftime('%H%M%S'))
    tl.Export(drt, resolve.EXPORT_DRT)
    SP.w('   .drt %s' % (os.path.getsize(drt) if os.path.exists(drt) else 'NO SE ESCRIBIO'))
    resolve.GetProjectManager().SaveProject()
    return largo == tot and not h and all(a == b for a, b in cuenta.values())


def componer():
    """El master con ffmpeg, pista por pista, desde las MISMAS listas que la
    linea de Resolve (plan()).

    Por que: el 4 dic el render de Resolve se quedo en 0 % dos veces (GUI y
    -nogui), sin abrir el codificador de la GTX 970 y sin poder pararse. La
    linea v3 esta en el proyecto para Sebastian; el archivo sale de aqui con
    la misma composicion: V1 en serie, y encima V2, V3, V4, V6 y V8 en ese
    orden, cada uno en su cuadro; A1 + A4 + A5 sumados a ganancia unidad, como
    los suma la linea (sin normalizar)."""
    pistas, tot = plan()
    fr = '24000/1001'
    seg = 1001.0 / 24000.0
    ins, fc = [], []

    def add(p):
        ins.append(p)
        return len(ins) - 1

    v1 = pistas[('video', 1)]
    eti = []
    for k, (pos, n, p) in enumerate(v1):
        i = add(p)
        fc.append('[%d:v]trim=end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[b%d]'
                  % (i, n, k))
        eti.append('[b%d]' % k)
    fc.append('%sconcat=n=%d:v=1:a=0,fps=%s,format=yuv420p[c0]' % (''.join(eti), len(v1), fr))
    cur, j = 'c0', 0
    for pista in (2, 3, 4, 6, 8):
        for pos, n, p in pistas[('video', pista)]:
            j += 1
            i = add(p)
            fc.append('[%d:v]trim=end_frame=%d,setpts=PTS-STARTPTS+%d*1001/24000/TB,'
                      'format=rgba[o%d]' % (i, n, pos, j))
            fc.append('[%s][o%d]overlay=eof_action=pass:repeatlast=0[c%d]' % (cur, j, j))
            cur = 'c%d' % j
    fc.append('[%s]trim=end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p[vout]' % (cur, tot))
    au = []
    for pista in (1, 4, 5):
        for pos, n, p in pistas[('audio', pista)]:
            i = add(p)
            k = len(au)
            fc.append('[%d:a]aformat=sample_rates=48000:channel_layouts=stereo,'
                      'atrim=end=%.6f,asetpts=PTS-STARTPTS,adelay=%d:all=1[a%d]'
                      % (i, n * seg, int(round(pos * seg * 1000)), k))
            au.append('[a%d]' % k)
    fc.append('%samix=inputs=%d:normalize=0:duration=longest,atrim=end=%.6f[aout]'
              % (''.join(au), len(au), tot * seg))
    os.makedirs(SP.RENDER, exist_ok=True)
    m = os.path.join(SP.RENDER, 'SIT_C_master.mp4')
    SP.aparta(m, 'recompuesto_%s' % time.strftime('%H%M%S'))
    gf = os.path.join(SP.TMP, 'sit_c_v3_grafo.txt')
    open(gf, 'w', encoding='utf-8').write(';\n'.join(fc))    # para leerlo
    cmd = ['ffmpeg', '-y', '-v', 'error', '-stats']
    for p in ins:
        cmd += ['-i', p]
    cmd += ['-filter_complex', ';'.join(fc), '-map', '[vout]', '-map', '[aout]',
            '-r', fr, '-frames:v', str(tot), '-c:v', 'libx264', '-crf', '12',
            '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '320k',
            '-ar', '48000', '-movflags', '+faststart', m]
    t0 = time.time()
    subprocess.run(cmd, check=True)
    SP.w('master %s  %d cuadros (pieza %d)  %.0f s' % (m, SP.cuadros(m), tot, time.time() - t0))


if __name__ == '__main__':
    for paso in sys.argv[1:]:
        SP.w('===', paso)
        if paso in ('entregas', 'verificar'):
            getattr(SP, paso)(L, 3)
        else:
            {'respiro': respiro, 'musica': musica, 'componer': componer}[paso]()
    SP.w('LISTO')
