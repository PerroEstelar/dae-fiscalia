# -*- coding: utf-8 -*-
r"""Introducción al curso de «Investigación del uso ilícito de criptoactivos» (6 dic 2026). **Entrega provisional** (ver `base_cr_profe`).

Fuente: `curso_inicio_y_cierre.mp4` («introducción general y cierre general a todo el curso (1).mp4», 13:40), una
grabación de StreamYard con las dos piezas. Antes de empezar, el profe les habla a los editores (2,4–50,3 s: «en este
video vamos a hacer primero la introducción general (…) yo cometí algunos errores, paré y volví a empezar (…) Bueno,
comencemos»): no entra. La introducción va de «Bienvenidos y bienvenidas al curso…» (55,48) a «Bienvenidos a este curso»
(505,64); lo que sigue («Bueno, ya una vez que hemos hecho la introducción…») es el paso al cierre y no entra.

Un corte: «…audiencias de acusación, y li— y poder desarrollar…» pierde «y li—» (205,94–206,52; los dos bordes en
silencio, −54 y −48 dB bajo la voz); la frase siguiente va en plano cerrado hasta la pausa. «Mmm, es— el— la
metodología» (269–272) se deja: «el—» va pegado a «la» y el corte se notaría más.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_cr_profe import *  # noqa: E402,F401,F403
from base_cr_profe import alejandro, CERRADO  # noqa: E402,F401

globals().update(alejandro(None, 'INICIO', 'curso_inicio_y_cierre', [(54.98, 205.75), (206.75, 216.30, CERRADO), (216.30, 506.44)]))

ITEMS = []
