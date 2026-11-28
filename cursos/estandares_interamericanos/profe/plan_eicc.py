# -*- coding: utf-8 -*-
r"""Cierre del curso «Estándares interamericanos…» (28 nov 2026). **Entrega provisional** (ver `base_ei_profe`).
**Fuente: HeyGen.**

**Fuente.** `01 VIDEO/ei_curso_cierre_fuente.mp4` = `_HEYGEN/03 RENDERS HEYGEN/EI_CURSO_CIERRE_P1_heygen_v2_pro.mp4`:
el proyecto «Conclusiones: Estándares de investigación en DDHH» (ed44e87a433d4f2d92867840063f0cf2) que hizo Sebastián
el 19 nov, **versión 2** (Sebastián, 28 nov: «usa el último que sí sirvió»). Avatar 6 **Pro**, 1080p, 25 c/s,
271,36 s (6.784 cuadros). No hay grabación del profe de este cierre: el guion (4.996 caracteres) es el que se escribió
para la prueba.

**Cotejo.** Scribe sobre el render: 746 palabras, las del guion. Primera palabra 1,14 s, última 270,36 s. Entra de
0,64 a 271,16 s.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import armar_curso, PROFE  # noqa: E402

globals().update(armar_curso('CIERRE', [(0.64, 271.16)], 25))

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
]
