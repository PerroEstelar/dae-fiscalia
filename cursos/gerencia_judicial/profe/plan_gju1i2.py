# -*- coding: utf-8 -*-
r"""Inicio de la unidad 1 de «Gerencia judicial», **v2** (5 dic 2026): los ajustes de la revisión de la DAE.

La v1 es `plan_gju1i.py` (27 nov). La v2 compone **la fuente editada** `01 VIDEO/gj_u1i_edit_v2.mp4`, que arma
`v2/gju1i2_editar.py` con la lista de `v2/edl_gju1i2.py` (ahí está qué se corrigió y cómo):
- 0:53, «direccionamiento estratéfico»: la sílaba sale de la otra toma, que dice la misma frase (parche de 0,34 s
  entre dos oclusiones; Scribe lee «estratégico»).
- 1:43, las pausas de la frase del tercer tema («la justicia premial [1 s] como herramienta que es de gestión…
  allanamientos [1,1 s] a cargos… a una discreción [0,6 s] reglada»): entra la misma frase de VIDEO 3, dicha de corrido
  y con «discrecionalidad reglada», recortada sobre el fondo como el resto.

**Cartones de caja nuevos** (la v1 no llevaba gráficos en el cuerpo):
- uno por tema, con el nombre del documento de la unidad y su puntuación («Política criminal: conceptos, instrumentos
  y actores», «Justicia premial como herramienta de gestión: más allá de lo jurídico»), cuando el profe lo anuncia;
- «Recomendación», sobre «Mi recomendación: tenga a la mano la resolución…»: la revisión pidió indicar que se descarguen
  los recursos académicos. La resolución va como la nombra el documento de la unidad en sus recursos académicos
  («Resolución No. 0412 del 10 de septiembre de 2024»).

Los `TRAMOS` son contiguos: solo dicen la ventana de cada pieza. Después de cada corte la frase siguiente va en plano
cerrado; los cartones van siempre en plano entero.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, 'v2'))
from base_gj_profe import *  # noqa: E402,F401,F403
from base_gj_profe import armar_unidad, PROFE, CERRADO, B, ANTE, TIT, CUE, GAP_ANTE, GAP_TIT  # noqa: E402
import edl_gju1i2 as L  # noqa: E402

_TR = [(e0, e1, CERRADO) if w == 'C' else (e0, e1) for e0, e1, w in L.tramos()]
globals().update(armar_unidad(1, 'INICIO', _TR))
ORIGINAL = R + '/01 VIDEO/gj_u1i_edit_v2.mp4'  # noqa: F405
COMPUESTO = COMPUESTO.replace('_compuesto_v1', '_compuesto_v2')  # noqa: F405
TMP = 'D:/DAE/_tmp/gj_p/gju1i2'
VERSION = 2

SUAVE = 3

# columna de 580 px (de x=170 a 750): el profe va a la derecha, desde x≈860 en plano entero (mismo recorte que la bienvenida)
COL = 580


def c_ante(ante, titulo):
    return B.piezas(ante, 'med', ANTE, 0, COL) + B.piezas(titulo, 'bold', TIT, GAP_ANTE, COL)


def c_tit(titulo, cuerpo):
    return B.piezas(titulo, 'bold', TIT, 0, COL) + B.piezas(cuerpo, 'med', CUE, GAP_TIT, COL)


def _f(t):
    """Segundos de VIDEO 2 → segundos de la fuente editada."""
    return L.a_editado(t - 43.30)


def _v3(t):
    """Segundos de VIDEO 3 (el tramo del tercer tema) → segundos de la fuente editada."""
    return L.a_editado(t, 'V3R')


ITEMS = [
    ('lt01', 'lt', L.a_editado(3.22), L.a_editado(11.22), PROFE),
    ('c_t1', 'carton', _f(93.55), _f(101.95), c_ante(
        'Primer tema', 'Marco institucional y direccionamiento estratégico de la Fiscalía General de la Nación')),
    ('c_t2', 'carton', _f(110.60), _f(117.45), c_ante(
        'Segundo tema', 'Política criminal: conceptos, instrumentos y actores')),
    ('c_t3', 'carton', _v3(90.55), _v3(98.50), c_ante(
        'Tercer tema', 'Justicia premial como herramienta de gestión: más allá de lo jurídico')),
    ('c_rec', 'carton', _f(185.50), _f(198.10), c_tit(
        'Recomendación',
        'Descargue los recursos académicos de la unidad.\nTenga a la mano la Resolución 0412 de 2024.')),
]
