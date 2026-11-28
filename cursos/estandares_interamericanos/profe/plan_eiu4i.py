# -*- coding: utf-8 -*-
r"""Inicio de la unidad 4, «Estándares especializados de investigación y prueba…» de «Estándares interamericanos…» (28
nov 2026). **Entrega provisional** (ver `base_ei_profe`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/ei_u4i_fuente.mp4` = `EI_U4_INICIO_P1_heygen_turbo.mp4` (proyecto
ebcc3f3aae664d6e9efdd297f312f075, 2.453 caracteres, 135,92 s) + `EI_U4_INICIO_P2_heygen_turbo.mp4` (proyecto
221a0b4033954dc38f5659f69a853fe7, 2.979 caracteres, 162,36 s), pegadas con `lote/preparar_fuente.py` (video sin
recodificar; el audio de cada parte rellenado con silencio hasta el largo de su video, porque HeyGen lo deja ~0,8 s
más corto). Avatar 6 **Turbo**, 1080p, 25 c/s, 298,28 s en total. Guion: `_HEYGEN/02 GUIONES/EI_U4_INICIO.txt`.

**Cotejo.** Scribe sobre la fuente: 815 palabras, las del guion. Primera a 1,14 s, última a 297,24 s. Parte 1 de 0,64
a 135,14 s (última palabra «criminales.» a 134,84; el render sigue hasta 135,92). Parte 2 desde 136,81 s (primera
palabra «En» a 137,06) en plano cerrado hasta la pausa después de «humanos.» (143,30 s), y abierto hasta 298,04 s. La
costura es un corte de una frase a la siguiente: el plano cerrado disimula el salto de pose.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import armar_unidad, PROFE, CERRADO  # noqa: E402

globals().update(armar_unidad(4, 'INICIO', [(0.64, 135.14), (136.81, 143.30, CERRADO), (143.30, 298.04)], 25))

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
]
