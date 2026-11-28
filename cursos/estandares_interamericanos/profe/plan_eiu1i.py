# -*- coding: utf-8 -*-
r"""Inicio de la unidad 1, «El deber de investigar graves violaciones a los derechos humanos», de «Estándares
interamericanos…» (28 nov 2026). **Entrega provisional** (ver `base_ei_profe`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/ei_u1i_fuente.mp4` = `_HEYGEN/03 RENDERS HEYGEN/EI_U1_INICIO_P1_heygen_turbo.mp4`, una sola
parte (4.196 caracteres de guion, `_HEYGEN/02 GUIONES/EI_U1_INICIO.txt`): Avatar 6 **Turbo**, 1080p, 25 c/s, 222,28 s
(5.557 cuadros), AAC estéreo 48 kHz. Proyecto de HeyGen bf1d5f2f9fa44950a69f82b8ca2a1db9. Es la prueba de Turbo
contra la versión 2 del cierre del curso (Pro): misma cara, mismo look.

**Cotejo.** Scribe sobre el render: 640 palabras, iguales a las del guion (los años los transcribe en cifras). Primera
palabra 1,14 s, última 221,22 s. Entra de 0,64 a 222,02 s (medio segundo antes y 0,8 s después).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import armar_unidad, PROFE  # noqa: E402

globals().update(armar_unidad(1, 'INICIO', [(0.64, 222.02)], 25))

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
]
