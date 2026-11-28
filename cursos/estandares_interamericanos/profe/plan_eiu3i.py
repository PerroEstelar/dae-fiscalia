# -*- coding: utf-8 -*-
r"""Inicio de la unidad 3, «Principio de exhaustividad, investigación de contexto…» de «Estándares interamericanos…»
(28 nov 2026). **Entrega provisional** (ver `base_ei_profe`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/ei_u3i_fuente.mp4` = `EI_U3_INICIO_P1_heygen_turbo.mp4` (proyecto
ae5fba656759429e80b07f46f46363ca, 2.856 caracteres, 152,96 s) + `EI_U3_INICIO_P2_heygen_turbo.mp4` (proyecto
74214fd162424592828bc235f087836f, 3.593 caracteres, 195,72 s), pegadas con `lote/preparar_fuente.py` (video sin
recodificar; el audio de cada parte rellenado con silencio hasta el largo de su video, porque HeyGen lo deja ~0,8 s
más corto). Avatar 6 **Turbo**, 1080p, 25 c/s, 348,68 s en total. Guion: `_HEYGEN/02 GUIONES/EI_U3_INICIO.txt`.

**Cotejo.** Scribe sobre la fuente: 990 palabras, las del guion. Primera a 1,14 s, última a 347,64 s. Parte 1 de 0,64
a 152,20 s (última palabra «cometido.» a 151,90; el render sigue hasta 152,96). Parte 2 desde 153,83 s (primera
palabra «En» a 154,08) en plano cerrado hasta la pausa después de «humanos,» (163,78 s), y abierto hasta 348,44 s. La
costura es un corte de una frase a la siguiente: el plano cerrado disimula el salto de pose.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import armar_unidad, PROFE, CERRADO  # noqa: E402

globals().update(armar_unidad(3, 'INICIO', [(0.64, 152.20), (153.83, 163.78, CERRADO), (163.78, 348.44)], 25))

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
]
