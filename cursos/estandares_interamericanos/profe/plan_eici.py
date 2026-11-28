# -*- coding: utf-8 -*-
r"""Inicio del curso de «Estándares interamericanos…» (28 nov 2026). **Entrega provisional** (ver `base_ei_profe`).
**Fuente: HeyGen.**

**Fuente.** `01 VIDEO/ei_curso_inicio_fuente.mp4` = `EI_CURSO_INICIO_P1_heygen_turbo.mp4` (proyecto
dee293a7d7ff4d26880b4146ef893239, 3.721 caracteres, 201,16 s) + `EI_CURSO_INICIO_P2_heygen_turbo.mp4` (proyecto
ef54675b3133400b92e675985905b5f0, 4.377 caracteres, 238,52 s), pegadas con `lote/preparar_fuente.py` (video sin
recodificar; el audio de cada parte rellenado con silencio hasta el largo de su video, porque HeyGen lo deja ~0,8 s
más corto). Avatar 6 **Turbo**, 1080p, 25 c/s, 439,68 s en total. Guion: `_HEYGEN/02 GUIONES/EI_CURSO_INICIO.txt`.

**Cotejo.** Scribe sobre la fuente: 1224 palabras, las del guion salvo una diferencia de transcripción (ratio 0.9992):
del caso de jineth bedoya contra colombia → del caso de gineth bedoya contra colombia. Primera a 1,16 s, última a
438,62 s. Parte 1 de 0,66 a 200,40 s (última palabra «país.» a 200,10; el render sigue hasta 201,16). Parte 2 desde
202,03 s (primera palabra «En» a 202,28) en plano cerrado hasta la pausa después de «complejos.» (206,96 s), y abierto
hasta 439,42 s. La costura es un corte de una frase a la siguiente: el plano cerrado disimula el salto de pose.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_ei_profe import *  # noqa: E402,F401,F403
from base_ei_profe import armar_curso, PROFE, CERRADO  # noqa: E402

globals().update(armar_curso('INICIO', [(0.66, 200.40), (202.03, 206.96, CERRADO), (206.96, 439.42)], 25))

ITEMS = [
    ('lt01', 'lt', 2.36, 10.36, PROFE),
]
