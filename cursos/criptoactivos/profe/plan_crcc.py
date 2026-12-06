# -*- coding: utf-8 -*-
r"""Cierre del curso de «Investigación del uso ilícito de criptoactivos» (6 dic 2026). **Entrega provisional** (ver `base_cr_profe`).

Fuente: la misma grabación que la introducción (`curso_inicio_y_cierre.mp4`). El cierre va de «Concluimos el curso…»
(525,30) a «Hasta luego» (814,34). Sin cortes adentro: los tropiezos («la eliminaci— la delimitación», «y cos— y
custodia») van pegados a la palabra siguiente.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_cr_profe import *  # noqa: E402,F401,F403
from base_cr_profe import alejandro, CERRADO  # noqa: E402,F401

globals().update(alejandro(None, 'CIERRE', 'curso_inicio_y_cierre', [(524.80, 815.14)]))

ITEMS = []
