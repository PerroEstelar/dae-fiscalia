# -*- coding: utf-8 -*-
r"""Gerencia judicial · inicio de la unidad 1 **v2** (5 dic 2026): la lista de edición de la fuente editada.

La v1 (27 nov) es `plan_gju1i.py`: la toma completa de VIDEO 2 con la frase de la evaluación de VIDEO 3. La revisión de
la DAE (5 dic) pidió:
- «Tercer tema: Justicia premial como herramienta de gestión: más allá de lo jurídico» (el nombre del tema en el
  documento de la unidad, con su puntuación) y, en 1:43, «pausas de puntuación en la lectura que no corresponden».
  En VIDEO 2 dice «la justicia premial [1,0 s] como herramienta que es de gestión, preacuerdos, allanamientos [1,1 s] a
  cargos… a una discreción [0,6 s] reglada». En la otra toma (VIDEO 3, 90,6–103,8 s) lo dice de corrido: «…la justicia
  premial como herramienta de gestión, preacuerdos, allanamientos a cargos y principio de oportunidad, entendidos
  como decisiones estratégicas sometidas a una discrecionalidad reglada» (como la ficha). Esa frase entra en lugar de
  la de VIDEO 2, recortada sobre el fondo como el resto (`gju1i2_editar.py recorte`). Y un cartón por tema con el
  nombre del documento de la unidad.
- 0:53, «direccionamiento estratéfico»: la fricativa de «-gi-» suena a «f». Se cambia lo que va del cierre de la «t»
  al de la «c» (80,86–81,20 s de VIDEO 2) por lo mismo de la otra toma, que dice la misma frase (41,935–42,275 s de
  VIDEO 3). Mismo largo; los dos bordes caen dentro de una oclusión (silencio).
- «Sería recomendable indicar que se descarguen los Recursos académicos»: cartón en «Mi recomendación…».

Piezas: `F` = la fuente de la v1 (`gj_u1i_fuente.mp4` y su recortado; segundos de esa fuente, donde VIDEO 2 = F + 43,3),
`V3R` = el recortado nuevo del tramo de VIDEO 3 (segundos de VIDEO 3; el tramo empieza en el cuadro `V3R_CUADRO0`).
"""
FQ = 30
V3R_CUADRO0 = 2709          # VIDEO 3, 90,30 s: primer cuadro del tramo que se recorta
V3R_CUADROS = 432           # hasta 104,70 s


def F(a, b, w='E'):
    return {'v': 'F', 'a': a, 'b': b, 'w': w}


PIEZAS = [
    F(46 / 30, 77.55),                              # hasta «…y, sobre todo,»
    F(77.55, 86.85, 'C'),                           # «la idea de que la política criminal… principio de oportunidad.»
    {'v': 'V3R', 'a': 90.30, 'b': 104.70, 'w': 'E'},  # «El tercero estudia… discrecionalidad reglada.» (VIDEO 3)
    F(103.90, 105.33, 'C'),                         # «Partamos de un caso.»
    F(105.33, 3933 / 30),
    F(5057 / 30, 5250 / 30, 'C'),                   # la evaluación, de VIDEO 3 (como en la v1)
    F(4265 / 30, 4793 / 30),                        # «Mi recomendación…» hasta el final
]

# (blanco en F) ← (donante en VIDEO 3), mismo largo
PARCHE = {'blanco': (80.86 - 43.30, 81.20 - 43.30), 'donante': (41.935, 42.275),
          'nota': 'direccionamiento estratéfico -> estratégico'}


def cuadros(p):
    if p['v'] == 'V3R':
        return int(round(p['a'] * FQ)) - V3R_CUADRO0, int(round((p['b'] - p['a']) * FQ))
    return int(round(p['a'] * FQ)), int(round((p['b'] - p['a']) * FQ))


def tabla():
    e, out = 0, []
    for p in PIEZAS:
        f0, n = cuadros(p)
        out.append(dict(p, f0=f0, n=n, e0=e))
        e += n
    return out


def a_editado(t, fuente='F'):
    """Segundos de F (o de VIDEO 3 con fuente='V3R') → segundos de la fuente editada."""
    for q in tabla():
        if q['v'] == fuente and q['a'] - 1e-6 <= t <= q['b'] + 1e-6:
            return (q['e0'] + int(round(t * FQ)) - (q['f0'] + (V3R_CUADRO0 if fuente == 'V3R' else 0))) / FQ
    raise ValueError('%.2f no está en ninguna pieza de %s' % (t, fuente))


def tramos():
    return [(q['e0'], q['e0'] + q['n'], q['w']) for q in tabla()]


if __name__ == '__main__':
    for i, q in enumerate(tabla()):
        print('%d %-4s f0 %5d n %5d e0 %5d %s' % (i, q['v'], q['f0'], q['n'], q['e0'], q['w']))
    t = tabla()[-1]
    print('total %d cuadros = %.2f s' % (t['e0'] + t['n'], (t['e0'] + t['n']) / FQ))
