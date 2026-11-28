# -*- coding: utf-8 -*-
r"""Cierre de la unidad 4, «Estándares especializados de investigación y prueba…» de «Estándares interamericanos…» (28
nov 2026). **Entrega provisional** (ver `base_ei_profe`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/ei_u4c_fuente.mp4` = `EI_U4_CIERRE_P1_heygen_turbo.mp4` (proyecto
1ef9833f9bd5403fa7ba75c1977341a8, 2.908 caracteres, 154,72 s). Avatar 6 **Turbo**, 1080p, 25 c/s, 154,72 s en total.
Guion: `_HEYGEN/02 GUIONES/EI_U4_CIERRE_BORRADOR.txt`.

**Cotejo.** Scribe sobre el render: 427 palabras, las del guion. Primera a 1,12 s, última a 153,64 s. Entra de 0,62 a
154,44 s (medio segundo antes de la primera palabra y 0,8 s después de la última).

**Guion compuesto.** El profe no grabó este cierre: el guion (`EI_U4_CIERRE_BORRADOR.txt`) se armó con frases suyas
(inicio de la U4, inicio de la U5 y cierre del curso). Falta el visto bueno de Sebastián.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import armar_unidad, PROFE  # noqa: E402

globals().update(armar_unidad(4, 'CIERRE', [(0.62, 154.44)], 25))

ITEMS = [
    ('lt01', 'lt', 2.32, 10.32, PROFE),
]
