# -*- coding: utf-8 -*-
r"""Bienvenida al curso «Gerencia judicial», **v2** (5 dic 2026): los ajustes de la revisión de la DAE.

La v1 es `plan_gjci.py` (27 nov, 18 cortes sobre la grabación recortada). La v2 no compone la grabación sino **la fuente
editada** `01 VIDEO/gj_curso_inicio_edit_v2.mp4`, que arma `v2/gjci2_editar.py` con la lista de `v2/edl_gjci2.py` (ahí
está, punto por punto, qué se corrigió y cómo: cortes nuevos, la frase del «no» del inicio de la U3, el párrafo de la
policía del inicio de la U4, «La tercera unidad», la «u» de «despacho u oficina», «dirección funcional», y los
cuatro cartones a pantalla completa: misión y competencia general con la voz clonada del profe, y los cuatro círculos
de la U4 y los recursos de cada unidad, que tapan tres congelados de la grabación).

Los `TRAMOS` son contiguos (la fuente editada ya no tiene cortes): solo dicen la ventana de cada pieza. Después de
cada corte, la frase siguiente va en plano cerrado; los cartones de caja van siempre en plano entero.

**Cartones de caja nuevos** (la v1 iba sin gráficos en el cuerpo): uno por unidad cuando el profe la presenta
(la revisión marcó que la U3 no se anunciaba y que «La cuarta unidad…» se oía como el final del párrafo anterior) y
uno de las evaluaciones calificadas (21:46), con lo que dice la ficha del curso.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, 'v2'))
from base_gj_profe import *  # noqa: E402,F401,F403
from base_gj_profe import armar, PROFE, CERRADO, B, ANTE, TIT, CUE, GAP_ANTE, GAP_TIT  # noqa: E402
import edl_gjci2 as L  # noqa: E402

_TR = [(e0, e1, CERRADO) if w == 'C' else (e0, e1) for e0, e1, w in L.tramos()]
globals().update(armar('gj_curso_inicio', 'CURSO/INICIO', 'Introducción al curso', 'GJ - CURSO - INICIO',
                       'gerenciajudicial - CURSO - INICIO', 'GJCI', _TR, cruda='VIDEO 1 GERENCIA JUDICIAL TOMA1.mp4'))
ORIGINAL = R + '/01 VIDEO/gj_curso_inicio_edit_v2.mp4'  # noqa: F405
COMPUESTO = COMPUESTO.replace('_compuesto_v1', '_compuesto_v2')  # noqa: F405
TMP = 'D:/DAE/_tmp/gj_p/gjci2'
VERSION = 2


# columna de 580 px (de x=170 a 750): el profe va a la derecha, desde x≈860 en plano entero
COL = 580


def c_ante(ante, titulo):
    return B.piezas(ante, 'med', ANTE, 0, COL) + B.piezas(titulo, 'bold', TIT, GAP_ANTE, COL)


def c_tit(titulo, cuerpo):
    return B.piezas(titulo, 'bold', TIT, 0, COL) + B.piezas(cuerpo, 'med', CUE, GAP_TIT, COL)


def _e(t):
    """Segundos de la grabación (S) → segundos de la fuente editada."""
    return L.a_editado(t)


ITEMS = [
    ('lt01', 'lt', _e(65.30), _e(73.30), PROFE),
    ('c_u1', 'carton', _e(739.55), _e(745.20), c_ante('Unidad 1', 'Contexto estratégico y política criminal')),
    ('c_u2', 'carton', _e(851.35), _e(857.20), c_ante('Unidad 2', 'Liderazgo y gestión del talento humano')),
    ('c_u3', 'carton', _e(978.80), _e(984.80), c_ante('Unidad 3', 'Gestión de servicios, planeación y seguimiento')),
    ('c_u4', 'carton', _e(1078.30), _e(1082.90), c_ante('Unidad 4', 'Articulación interinstitucional y territorial')),
    ('c_eval', 'carton', _e(1347.50), _e(1355.55), c_tit(
        'Evaluaciones calificadas',
        'Unidades 1 y 2: al cierre de cada tema.\nUnidades 3 y 4: una evaluación integradora al cierre de la unidad.')),
]
