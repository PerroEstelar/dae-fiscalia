# -*- coding: utf-8 -*-
r"""Inicio de la unidad 5, «Participación, protección e interacción con víctimas y testigos…» de «Estándares
interamericanos…» (28 nov 2026). **Entrega provisional** (ver `base_ei_profe`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/ei_u5i_fuente.mp4` = `EI_U5_INICIO_P1_heygen_turbo.mp4` (proyecto
039a3f78b2184d8eb1a441a7c04b6db5, 3.169 caracteres, 169,92 s) + `EI_U5_INICIO_P2_heygen_turbo.mp4` (proyecto
f25bb6349dd34767a3eb31147b3418d1, 3.394 caracteres, 185,96 s), pegadas con `lote/preparar_fuente.py` (video sin
recodificar; el audio de cada parte rellenado con silencio hasta el largo de su video, porque HeyGen lo deja ~0,8 s
más corto). Avatar 6 **Turbo**, 1080p, 25 c/s, 355,88 s en total. Guion: `_HEYGEN/02 GUIONES/EI_U5_INICIO.txt`.

**Cotejo.** Scribe sobre la fuente: 1018 palabras, las del guion salvo una diferencia de transcripción (ratio 0.9990):
clara que pueda darles seguridad y certeza → clara que pueda darle seguridad y certeza. Primera a 1,14 s, última a
354,80 s. Parte 1 de 0,64 a 169,14 s (última palabra «penal.» a 168,84; el render sigue hasta 169,92). Parte 2 desde
170,79 s (primera palabra «En» a 171,04) en plano cerrado hasta la pausa después de «colectivos.» (176,66 s), y
abierto hasta 355,60 s. La costura es un corte de una frase a la siguiente: el plano cerrado disimula el salto de
pose.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import armar_unidad, PROFE, CERRADO  # noqa: E402

globals().update(armar_unidad(5, 'INICIO', [(0.64, 169.14), (170.79, 176.66, CERRADO), (176.66, 355.60)], 25))

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
]
