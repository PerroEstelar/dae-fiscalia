# -*- coding: utf-8 -*-
"""Copia a G:/My Drive/_MA subidas (carpeta de paso que Drive para escritorio sincroniza) cada entrega del lote que ya
tiene su .srt, una sola vez. Log con bytes y md5: D:/DAE/_tmp/ei_p/copiar_paso.log. Uso: copiar_paso.py [--esperar]
(con --esperar sigue hasta que todos los planes de cola.txt esten copiados, o 3 h)."""
import glob, os, shutil, sys, time
sys.path.insert(0, 'D:/DAE/_repo/herramientas/entrega')
from subir_exclusivo import copiar_exclusivo
T = 'D:/DAE/_tmp/ei_p/'
PASO = 'G:/My Drive/_MA subidas/'
VP = 'E:/DAE MASTER/PRIORIDAD 03/CURSO - ESTANDARES INTERAMERICANOS/VIDEOS/VIDEOS PROFE/'
L = T + 'copiar_paso.log'


def hechos():
    return set(l.split('|')[1] for l in open(L, encoding='utf-8') if l.count('|') >= 3) if os.path.exists(L) else set()


def ronda():
    ya = hechos(); pend = 0
    for mp4 in glob.glob(VP + '*/*/05 EXPORTS/estandaresinteramericanos - *-v1.mp4'):
        srt = mp4[:-4] + '.srt'
        for f in (srt, mp4):
            if os.path.basename(f) in ya:
                continue
            if not os.path.exists(srt):
                pend += 1; break
            if shutil.disk_usage('G:/').free < os.path.getsize(f) + 0.35e9:
                open(L, 'a', encoding='utf-8').write('%s SIN CUPO %s\n' % (time.strftime('%H:%M:%S'), os.path.basename(f))); return 1
            nb, md5 = copiar_exclusivo(f, PASO + os.path.basename(f))
            open(L, 'a', encoding='utf-8').write('%s|%s|%d|%s\n' % (time.strftime('%H:%M:%S'), os.path.basename(f), nb, md5))
    return pend


esperar = '--esperar' in sys.argv
t0 = time.time()
while True:
    p = ronda()
    cola = [l.strip() for l in open(T + 'cola.txt', encoding='utf-8') if l.strip() and l.strip() != 'FIN']
    n = len([f for f in hechos() if f.endswith('.mp4')])
    if not esperar or (n >= len(cola) + 2 and p == 0) or time.time() - t0 > 3 * 3600:
        break
    time.sleep(30)
open(L, 'a', encoding='utf-8').write('%s FIN ronda\n' % time.strftime('%H:%M:%S'))
