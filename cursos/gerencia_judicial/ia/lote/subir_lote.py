# -*- coding: utf-8 -*-
"""Gerencia judicial VIDEOS IA: copia exclusiva de entregas (mp4 + srt) a G:/My Drive/_MA subidas. Uso: subir_lote.py <ruta> [<ruta> ...]"""
import os, sys, time
sys.path.insert(0, 'D:/DAE/_repo/herramientas/entrega')
from subir_exclusivo import copiar_exclusivo
PASO = 'G:/My Drive/_MA subidas/'
log = open('D:/DAE/_tmp/gj_ia/subir_lote.log', 'a', encoding='utf-8')
for f in sys.argv[1:]:
    t = time.time()
    nb, md5 = copiar_exclusivo(f, PASO + os.path.basename(f))
    print(time.strftime('%H:%M:%S'), 'copiado', os.path.basename(f), nb, md5, '%.0f s' % (time.time() - t), file=log, flush=True)
print(time.strftime('%H:%M:%S'), 'SUBIDA LISTA', file=log, flush=True)
