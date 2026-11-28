# -*- coding: utf-8 -*-
"""Escribe los plan_ei*.py de las piezas hechas con HeyGen a partir del Scribe de cada fuente (o de su unico render)."""
import json, os, re, subprocess, sys
UP = '/mnt/user-data/uploads/CURSO - ESTANDARES INTERAMERICANOS/VIDEOS/VIDEOS PROFE/_HEYGEN/01 TRANSCRIPCION/renders/'
OUT = 'repo/cursos/estandares_interamericanos/profe/'
DUR = {'EI_CURSO_INICIO_P1': 201.16, 'EI_CURSO_INICIO_P2': 238.52, 'EI_U1_CIERRE_P1': 222.8, 'EI_U2_INICIO_P1': 239.36,
       'EI_U2_CIERRE_P1': 249.16, 'EI_U3_INICIO_P1': 152.96, 'EI_U3_INICIO_P2': 195.72, 'EI_U3_CIERRE_P1': 169.76,
       'EI_U3_CIERRE_P2': 147.4, 'EI_U4_INICIO_P1': 135.92, 'EI_U4_INICIO_P2': 162.36, 'EI_U5_INICIO_P1': 169.92,
       'EI_U5_INICIO_P2': 185.96, 'EI_U5_CIERRE_P1': 222.76, 'EI_U4_CIERRE_P1': 154.72}
PROY = {l.split(';')[0]: l.split(';')[1] for l in open('proyectos.log', encoding='utf-8') if ';' in l}
CAR = {}
for l in open('REGISTRO_PARTES.csv', encoding='utf-8-sig').read().splitlines()[1:]:
    c = l.split(';')
    CAR['%s_P%s' % (c[0].replace('_BORRADOR', ''), c[1])] = int(c[4])
# pieza: (plan, kind, args, partes, json, nombre fuente, guion)
P = {
    'CURSO_INICIO': ('plan_eici', "armar_curso('INICIO'", None, ['EI_CURSO_INICIO_P1', 'EI_CURSO_INICIO_P2'], 'F_EI_CURSO_INICIO', 'ei_curso_inicio', 'EI_CURSO_INICIO.txt',
                     'Inicio del curso'),
    'U1_CIERRE': ('plan_eiu1c', "armar_unidad(1, 'CIERRE'", 1, ['EI_U1_CIERRE_P1'], 'R_EI_U1_CIERRE_P1', 'ei_u1c', 'EI_U1_CIERRE.txt', 'Cierre de la unidad 1'),
    'U2_INICIO': ('plan_eiu2i', "armar_unidad(2, 'INICIO'", 2, ['EI_U2_INICIO_P1'], 'R_EI_U2_INICIO_P1', 'ei_u2i', 'EI_U2_INICIO.txt', 'Inicio de la unidad 2'),
    'U2_CIERRE': ('plan_eiu2c', "armar_unidad(2, 'CIERRE'", 2, ['EI_U2_CIERRE_P1'], 'R_EI_U2_CIERRE_P1', 'ei_u2c', 'EI_U2_CIERRE.txt', 'Cierre de la unidad 2'),
    'U3_INICIO': ('plan_eiu3i', "armar_unidad(3, 'INICIO'", 3, ['EI_U3_INICIO_P1', 'EI_U3_INICIO_P2'], 'F_EI_U3_INICIO', 'ei_u3i', 'EI_U3_INICIO.txt', 'Inicio de la unidad 3'),
    'U3_CIERRE': ('plan_eiu3c', "armar_unidad(3, 'CIERRE'", 3, ['EI_U3_CIERRE_P1', 'EI_U3_CIERRE_P2'], 'F_EI_U3_CIERRE', 'ei_u3c', 'EI_U3_CIERRE.txt', 'Cierre de la unidad 3'),
    'U4_INICIO': ('plan_eiu4i', "armar_unidad(4, 'INICIO'", 4, ['EI_U4_INICIO_P1', 'EI_U4_INICIO_P2'], 'F_EI_U4_INICIO', 'ei_u4i', 'EI_U4_INICIO.txt', 'Inicio de la unidad 4'),
    'U4_CIERRE': ('plan_eiu4c', "armar_unidad(4, 'CIERRE'", 4, ['EI_U4_CIERRE_P1'], 'F_EI_U4_CIERRE', 'ei_u4c', 'EI_U4_CIERRE_BORRADOR.txt', 'Cierre de la unidad 4'),
    'U5_INICIO': ('plan_eiu5i', "armar_unidad(5, 'INICIO'", 5, ['EI_U5_INICIO_P1', 'EI_U5_INICIO_P2'], 'F_EI_U5_INICIO', 'ei_u5i', 'EI_U5_INICIO.txt', 'Inicio de la unidad 5'),
    'U5_CIERRE': ('plan_eiu5c', "armar_unidad(5, 'CIERRE'", 5, ['EI_U5_CIERRE_P1'], 'F_EI_U5_CIERRE', 'ei_u5c', 'EI_U5_CIERRE.txt', 'Cierre de la unidad 5'),
}
UNID = {1: 'El deber de investigar graves violaciones a los derechos humanos',
        2: 'El mandato de debida diligencia…', 3: 'Principio de exhaustividad, investigación de contexto…',
        4: 'Estándares especializados de investigación y prueba…', 5: 'Participación, protección e interacción con víctimas y testigos…'}


def coma(x, d=2):
    return ('%.*f' % (d, x)).replace('.', ',')


def miles(n):
    return '{:,}'.format(n).replace(',', '.')


def plan(clave):
    nom, fn, u, partes, js, fuente, guion, titulo = P[clave]
    j = json.load(open(UP + js + '.json', encoding='utf-8'))
    w = [x for x in j['words'] if x['type'] == 'word']
    total = sum(DUR[p] for p in partes)
    notas = []
    if len(partes) == 1:
        a, b = w[0]['start'] - 0.5, min(total - 0.04, w[-1]['end'] + 0.8)
        tramos = '[(%.2f, %.2f)]' % (a, b)
        corte = 'Entra de %s a %s s (medio segundo antes de la primera palabra y 0,8 s después de la última).' % (coma(a), coma(b))
    else:
        assert len(partes) == 2
        d1 = DUR[partes[0]]
        w1 = [x for x in w if x['start'] < d1]; w2 = [x for x in w if x['start'] >= d1]
        a1, b1 = w1[0]['start'] - 0.5, w1[-1]['end'] + 0.30
        a2 = w2[0]['start'] - 0.25
        cut = None
        for i in range(len(w2) - 1):
            g = w2[i + 1]['start'] - w2[i]['end']
            if w2[i]['start'] >= w2[0]['start'] + 3.0 and g >= 0.40 and re.search(r'[.,;:?!]$', w2[i]['text']):
                cut = (w2[i]['end'] + w2[i + 1]['start']) / 2; ci = i; break
        assert cut, clave
        b3 = min(total - 0.04, w2[-1]['end'] + 0.8)
        assert b1 < d1 < a2 < cut < b3
        tramos = '[(%.2f, %.2f), (%.2f, %.2f, CERRADO), (%.2f, %.2f)]' % (a1, b1, a2, cut, cut, b3)
        corte = ('Parte 1 de %s a %s s (última palabra «%s» a %s; el render sigue hasta %s). Parte 2 desde %s s (primera '
                 'palabra «%s» a %s) en plano cerrado hasta la pausa después de «%s» (%s s), y abierto hasta %s s. La '
                 'costura es un corte de una frase a la siguiente: el plano cerrado disimula el salto de pose.'
                 % (coma(a1), coma(b1), w1[-1]['text'], coma(w1[-1]['end']), coma(d1), coma(a2), w2[0]['text'],
                    coma(w2[0]['start']), w2[ci]['text'], coma(cut), coma(b3)))
    lt0 = w[0]['start'] + 1.2
    g = '/tmp/guion_%s.txt' % clave
    open(g, 'w', encoding='utf-8').write('\n'.join(open('partes/%s.txt' % (q.replace('EI_U4_CIERRE', 'EI_U4_CIERRE_BORRADOR') if 'U4_CIERRE' in q else q), encoding='utf-8').read() for q in partes))
    r = subprocess.run([sys.executable, 'cotejo.py', UP + js + '.json', g], capture_output=True, text=True).stdout
    dif = [l for l in r.splitlines() if l.split(' ')[0] in ('replace', 'delete', 'insert')]
    ratio = re.search(r'ratio ([\d.]+)', r).group(1)
    cot = ('las del guion.' if not dif else 'las del guion salvo %s de transcripción (ratio %s): %s.'
           % ('una diferencia' if len(dif) == 1 else '%d diferencias' % len(dif), ratio, '; '.join(l.split('| guion:')[1].strip().replace(' | render:', ' →') for l in dif)))
    fuente_txt = []
    for p in partes:
        fuente_txt.append('`%s_heygen_turbo.mp4` (proyecto %s, %s caracteres, %s s)' % (p, PROY[p], miles(CAR[p]), coma(DUR[p])))
    une = (' = ' + fuente_txt[0]) if len(partes) == 1 else (' = ' + ' + '.join(fuente_txt) +
          ', pegadas con `lote/preparar_fuente.py` (video sin recodificar; el audio de cada parte rellenado con silencio '
          'hasta el largo de su video, porque HeyGen lo deja ~0,8 s más corto)')
    llamada = fn + ', %s, 25)' % tramos
    import_fn = 'armar_curso' if fn.startswith('armar_curso') else 'armar_unidad'
    extra = ', CERRADO' if len(partes) > 1 else ''
    sub = ('«%s»' % UNID[u]) if u else ''
    doc = '''# -*- coding: utf-8 -*-
r"""%s%s de «Estándares interamericanos…» (28 nov 2026). **Entrega provisional** (ver
`base_ei_profe`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/%s_fuente.mp4`%s. Avatar 6 **Turbo**, 1080p, 25 c/s, %s s en total. Guion:
`_HEYGEN/02 GUIONES/%s`.

**Cotejo.** Scribe sobre %s: %d palabras, %s Primera a %s s, última a %s s. %s
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import %s, PROFE%s  # noqa: E402

globals().update(%s)

ITEMS = [
    ('lt01', 'lt', %.2f, %.2f, PROFE),
]
''' % (titulo, (', ' + sub) if sub else '', fuente, une, coma(total), guion,
       'la fuente' if len(partes) > 1 else 'el render', len(w), cot, coma(w[0]['start']), coma(w[-1]['end']), corte,
       import_fn, extra, llamada, lt0, lt0 + 8.0)
    import textwrap
    i0 = doc.index('r"""'); i1 = doc.index('"""', i0 + 4)
    pars = doc[i0:i1].split('\n\n')
    doc = doc[:i0] + '\n\n'.join(textwrap.fill(' '.join(x.split()), 118, break_on_hyphens=False) for x in pars) + '\n' + doc[i1:]
    open(OUT + nom + '.py', 'w', encoding='utf-8').write(doc)
    return nom, tramos


if __name__ == '__main__':
    for k in sys.argv[1:]:
        print(plan(k))
