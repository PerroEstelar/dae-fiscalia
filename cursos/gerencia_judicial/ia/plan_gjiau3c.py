# -*- coding: utf-8 -*-
r"""Cierre de la unidad 3 de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_u3c_fuente.mp4` = `00 RENDERS HEYGEN/GJ_U3_CIERRE_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25.000 c/s, 110.72 s. Guion aprobado: `00 GUIONES/GJ_U3_CIERRE.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 304 palabras; primera 1.12 s, última 109.68 s. Entra de 0.62 a 110.48 s.
Cartones: c_ind 11.86-16.14; c_eval 16.22-25.74; c_obj 43.04-51.16; c_porter 51.20-59.54; c_crit 64.14-75.68; c_senal 76.52-84.70; c_ind3 91.98-102.08.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita  # noqa: E402

globals().update(armar_unidad(3, 'CIERRE', [(0.62, 110.48)], 25))
VERSION = 3

ITEMS = [
    ('lt01', 'lt', 2.32, 10.32, PROFE),
    ('c_ind', 'carton', 11.86, 16.14, c_tit('Cada indicador debe responder a una pregunta', '¿Qué decisión me permite tomar?')),
    ('c_eval', 'carton', 16.22, 25.74, cita('La evaluación del desempeño es una herramienta de aprendizaje, no de fiscalización.')),
    ('c_obj', 'carton', 43.04, 51.16, c_tit('Un buen objetivo', 'Precisa qué, cuándo, en qué plazo y con qué medio.')),
    ('c_porter', 'carton', 51.20, 59.54, c_tit('La ventaja competitiva de Porter', 'Concentrar los recursos donde hay mayor impacto.')),
    ('c_crit', 'carton', 64.14, 75.68, c_tit('Criterios de priorización de la Resolución 0562', 'Objetivo, subjetivo y complementario.')),
    ('c_senal', 'carton', 76.52, 84.70, cita('Una señal aislada no es un patrón.')),
    ('c_ind3', 'carton', 91.98, 102.08, c_tit('Defina tres indicadores', 'Uno de gestión, uno de resultado, uno de oportunidad.')),
]
