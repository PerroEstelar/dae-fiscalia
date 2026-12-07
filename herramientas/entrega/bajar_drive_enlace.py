# -*- coding: utf-8 -*-
"""Baja de Drive archivos compartidos con enlace (aqui, los dos videos de lengua de senas de Gerencia judicial, 7 dic 2026) por la URL de descarga
directa, en bloques de 8 MB, con reanudacion por Range si se corta. Log: <destino>/bajar.log"""
import html
import os
import re
import sys
import time
import urllib.request

DEST = sys.argv[1].rstrip('/\\') + '/'
ARCH = [('15xSk_eWBZ0Yql0xeaPQolbWEhfKAnGws', 'GERENCIA JUDICIAL CIERRE.mov', 6165628858),
        ('1B2BO2y3w5VFMvm9FZaRrDvK9I_LTJw5b', 'Gerencia judicial inicio curso.mov', 9203357970)]
os.makedirs(DEST, exist_ok=True)
log = open(DEST + 'bajar.log', 'a', encoding='utf-8')
UA = {'User-Agent': 'Mozilla/5.0'}


def w(*a):
    print(time.strftime('%H:%M:%S'), *a, file=log, flush=True)


def abrir(fid, desde):
    url = 'https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t' % fid
    for _ in range(3):
        h = dict(UA)
        if desde:
            h['Range'] = 'bytes=%d-' % desde
        r = urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120)
        if 'text/html' not in r.headers.get('Content-Type', ''):
            return r
        pag = r.read().decode('utf-8', 'replace')
        campos = dict(re.findall(r'name="([^"]+)" value="([^"]*)"', pag))
        accion = re.search(r'action="([^"]+)"', pag)
        if not accion:
            raise RuntimeError('pagina sin formulario: ' + pag[:200])
        url = html.unescape(accion.group(1)) + '?' + '&'.join('%s=%s' % kv for kv in campos.items())
    raise RuntimeError('no salio el archivo')


for fid, nombre, tam in ARCH:
    p = DEST + nombre
    if os.path.exists(p) and os.path.getsize(p) == tam:
        w('ya esta', nombre)
        continue
    parcial = p + '.parcial'
    for intento in range(20):
        hay = os.path.getsize(parcial) if os.path.exists(parcial) else 0
        if hay == tam:
            break
        try:
            r = abrir(fid, hay)
            if hay and r.status != 206:
                w('sin Range, empiezo de cero', nombre); hay = 0
            f = open(parcial, 'r+b' if hay else 'wb')
            f.seek(hay)
            t0, n0 = time.time(), hay
            while True:
                b = r.read(8 << 20)
                if not b:
                    break
                f.write(b); hay += len(b)
                if time.time() - t0 > 30:
                    w(nombre, '%.2f de %.2f GB' % (hay / 1e9, tam / 1e9), '%.1f MB/s' % ((hay - n0) / (time.time() - t0) / 1e6))
                    t0, n0 = time.time(), hay
            f.close()
        except Exception as e:
            w('corte', nombre, intento, str(e)[:200]); time.sleep(10)
    if os.path.getsize(parcial) == tam:
        os.replace(parcial, p)
        w('LISTO', nombre, tam)
    else:
        w('FALLO', nombre, os.path.getsize(parcial), 'de', tam)
w('BAJAR FIN')
