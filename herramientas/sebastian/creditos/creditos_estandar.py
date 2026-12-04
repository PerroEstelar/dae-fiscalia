"""Estándar de créditos de los cursos DAE (Sebastián, 4/12/2026; reunión final de Audiencias preliminares con Ana Salinas).

Rehace la rejilla de «Créditos del curso» de una presentación del curso (presentacion-del-curso.html) con el estándar:
  1. Cuatro tarjetas en dos columnas, en este orden (la que no tenga personas no va y las demás conservan el orden):
       Expertos Fiscalía General de la Nación  |  Autores de contenido
       Consultores de contenido                |  Auxiliar de investigación (Auxiliares, si son varios)
  2. Debajo, a todo el ancho, «Digitalización de contenidos educativos», tal como está.
  3. En cada tarjeta: el título en negrita y solo los nombres, uno por línea, sin negrita. Sin cargos, reseñas ni hojas de vida.
  4. Colores: columna izquierda con el acento de la primera tarjeta del curso, derecha con el de la segunda (paleta del curso).
  5. El texto de introducción no cambia. El PDF descargable lleva el mismo orden (una columna, como imprime el estándar).
Las personas salen de la página misma (títulos equivalentes: «Autores», «Autoras», «Autores de contenidos», «Consultores expertos»…).

Uso: python3 creditos_estandar.py <entrada.html> <salida.html>   → imprime el resumen; falla si algo no cuadra."""
import re, sys
from pathlib import Path

ORDEN = [('expertos', 'Expertos Fiscalía General de la Nación'), ('autores', 'Autores de contenido'),
         ('consultores', 'Consultores de contenido'), ('auxiliares', 'Auxiliar de investigación')]
SINONIMOS = {'expertos': r'^Expertos? (de la )?Fiscalía', 'autores': r'^Autor(es|as)?( de contenidos?)?$',
             'consultores': r'^Consultor(es|as)?( expertos?| de contenidos?)?$', 'auxiliares': r'^Auxiliar(es)? de investigación$'}
MARCA = '<!-- Créditos con el estándar DAE del 4/12/2026: Expertos FGN | Autores de contenido; Consultores de contenido | Auxiliar de investigación; solo nombres, sin negrita -->'
CSS_V = re.compile(r'(\.credito \.persona\{font-family:Montserrat,sans-serif;font-weight:)700;')


def aplicar(h):
    s = h.find('<section class="creditos" id="creditos">'); e = h.find('</section>', s)
    assert s > 0 and e > s, 'sin sección de créditos'
    sec = h[s:e]
    g = sec.find('<div class="creditos-grid">'); d = sec.find('<div class="credito credito-ancho"', g)
    while d > 0 and 'Digitalización' not in sec[d:d + 200]: d = sec.find('<div class="credito credito-ancho"', d + 1)
    assert g > 0 and d > g, 'sin rejilla o sin Digitalización'
    ini = sec.rfind('<!--', 0, g); ini = ini if ini > 0 and sec[ini:g].rstrip().endswith('-->') and '<p' not in sec[ini:g] else g
    tarjetas = re.findall(r'<div class="credito( credito-ancho)?" style="--accent:(#[0-9A-Fa-f]{6})"><h3>(.*?)</h3>(.*?)</div>', sec[g:d], re.S)
    grupos, acentos = {}, [t[1] for t in tarjetas]
    for _, _, titulo, cuerpo in tarjetas:
        k = next((k for k, rx in SINONIMOS.items() if re.search(rx, titulo.strip(), re.I)), None)
        assert k, 'título sin equivalente en el estándar: ' + titulo
        grupos.setdefault(k, []).extend(re.findall(r'<p class="persona">(.*?)</p>', cuerpo))
    assert len(acentos) >= 2
    izq, der = acentos[0], acentos[1]
    html, i = '', 0
    for k, titulo in ORDEN:
        ns = grupos.get(k) or []
        if not ns: continue
        if k == 'auxiliares' and len(ns) > 1: titulo = 'Auxiliares de investigación'
        html += '<div class="credito" style="--accent:%s"><h3>%s</h3>%s</div>' % (izq if i % 2 == 0 else der, titulo, ''.join('<p class="persona">%s</p>' % n for n in ns))
        i += 1
    nuevo = sec[:ini] + MARCA + '<div class="creditos-grid">' + html + sec[d:]
    h2 = h[:s] + nuevo + h[e:]
    h2, n = CSS_V.subn(r'\g<1>400;', h2)
    s2 = h2.find('<section class="creditos"'); assert 'class="rol"' not in h2[s2:h2.find('</section>', s2)]
    return h2, {k: grupos.get(k, []) for k, _ in ORDEN}, (izq, der), n


if __name__ == '__main__':
    h = Path(sys.argv[1]).read_text(encoding='utf-8')
    h2, g, ac, n = aplicar(h)
    Path(sys.argv[2]).write_text(h2, encoding='utf-8')
    for k, v in g.items(): print(k, v)
    print('acentos', ac, '· css negrita→normal', n)
