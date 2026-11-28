# -*- coding: utf-8 -*-
r"""Cierre de la unidad 3, «Principio de exhaustividad, investigación de contexto…» de «Estándares interamericanos…»
(28 nov 2026). **Entrega provisional** (ver `base_ei_profe`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/ei_u3c_fuente.mp4` = `EI_U3_CIERRE_P1_heygen_turbo.mp4` (proyecto
fc4611966b9b4f93ac1f2c6587bdb916, 3.121 caracteres, 169,76 s) + `EI_U3_CIERRE_P2_heygen_turbo.mp4` (proyecto
ae9a33c53d3c4a0ca800bfcad0598615, 2.705 caracteres, 147,40 s), pegadas con `lote/preparar_fuente.py` (video sin
recodificar; el audio de cada parte rellenado con silencio hasta el largo de su video, porque HeyGen lo deja ~0,8 s
más corto). Avatar 6 **Turbo**, 1080p, 25 c/s, 317,16 s en total. Guion: `_HEYGEN/02 GUIONES/EI_U3_CIERRE.txt`.

**Cotejo.** Scribe sobre la fuente: 849 palabras, las del guion. Primera a 1,14 s, última a 316,10 s. Parte 1 de 0,64
a 169,06 s (última palabra «probar.» a 168,76; el render sigue hasta 169,76). Parte 2 desde 170,65 s (primera palabra
«En» a 170,90) en plano cerrado hasta la pausa después de «humanidad,» (175,80 s), y abierto hasta 316,90 s. La
costura es un corte de una frase a la siguiente: el plano cerrado disimula el salto de pose.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import armar_unidad, PROFE, CERRADO  # noqa: E402

globals().update(armar_unidad(3, 'CIERRE', [(0.64, 169.06), (170.65, 175.80, CERRADO), (175.80, 316.90)], 25))

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
]
