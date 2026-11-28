# -*- coding: utf-8 -*-
"""Estado corto del lote de videos de profe de Estandares interamericanos (HeyGen): una linea por plan."""
import os, re, sys, time
T = 'D:/DAE/_tmp/ei_p/'
VP = 'E:/DAE MASTER/PRIORIDAD 03/CURSO - ESTANDARES INTERAMERICANOS/VIDEOS/VIDEOS PROFE/'
CAR = {'eici': 'CURSO/INICIO', 'eicc': 'CURSO/CIERRE'}
for u in range(1, 6):
    CAR['eiu%di' % u] = 'UNIDAD %d/INICIO' % u; CAR['eiu%dc' % u] = 'UNIDAD %d/CIERRE' % u
cola = [l.strip() for l in open(T + 'cola.txt', encoding='utf-8') if l.strip() and l.strip() != 'FIN']
ent = open(T + 'lote_entrega.log', encoding='utf-8', errors='replace').read()
subs = open(T + 'subs/subtitular.log', encoding='utf-8', errors='replace').read()
for p in cola:
    k = p.replace('plan_', '')
    cl = T + k + '/cadena.log'
    s = open(cl, encoding='utf-8', errors='replace').read() if os.path.exists(cl) else ''
    pasos = re.findall(r'== (\w+)', s)
    cad = 'LISTA' if 'LOTE LISTO' in s else ('FALLO' if 'LOTE FALLO' in s else '+'.join(pasos) or '-')
    m = re.findall(r'entrega %s rc 0 (\w+) (\d+ s) \| [^,]+, cuadros (\d+) / linea (\d+) (\w+), (\d+) MB.*?sonido (\{[^}]*\})' % p, ent)
    e = ('%s %s %s/%s %sMB %s' % (m[-1][0], m[-1][1], m[-1][2], m[-1][3], m[-1][5], m[-1][6].replace("'", ''))) if m else \
        ('LINEA' if re.search(r'linea %s True' % p, ent) else '-')
    for x in ('LINEA FALLO', 'FFMPEG FALLO', 'SIN CADENA', 'FALTA MEDIA', 'ENTREGA EXCEPCION'):
        if x + ' ' + p in ent:
            e = x
    sr = re.findall(r'srt %s \| (.*)' % p, subs)
    print('%-11s cadena %-28s entrega %-60s srt %s' % (k, cad[:28], e[:60], (sr[-1][-60:] if sr else '-')))
print(time.strftime('%H:%M:%S'))
