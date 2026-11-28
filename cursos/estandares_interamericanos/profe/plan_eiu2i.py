# -*- coding: utf-8 -*-
r"""Inicio de la unidad 2, «El mandato de debida diligencia…» de «Estándares interamericanos…» (28 nov 2026).
**Entrega provisional** (ver `base_ei_profe`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/ei_u2i_fuente.mp4` = `EI_U2_INICIO_P1_heygen_turbo.mp4` (proyecto
96ff2d65352f42f0b2841ab1689903c4, 4.447 caracteres, 239,36 s). Avatar 6 **Turbo**, 1080p, 25 c/s, 239,36 s en total.
Guion: `_HEYGEN/02 GUIONES/EI_U2_INICIO.txt`.

**Cotejo.** Scribe sobre el render: 664 palabras, las del guion. Primera a 1,16 s, última a 238,30 s. Entra de 0,66 a
239,10 s (medio segundo antes de la primera palabra y 0,8 s después de la última).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import armar_unidad, PROFE  # noqa: E402

globals().update(armar_unidad(2, 'INICIO', [(0.66, 239.10)], 25))

ITEMS = [
    ('lt01', 'lt', 2.36, 10.36, PROFE),
]
