# -*- coding: utf-8 -*-
r"""Inicio de la unidad 1 de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_u1i_fuente.mp4` = `00 RENDERS HEYGEN/GJ_U1_INICIO_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25 c/s, 119.52 s. Guion aprobado: `00 GUIONES/GJ_U1_INICIO.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 324 palabras; primera 1.16 s, última 118.40 s. Entra de 0,66 a 119,20 s.
Cartones: c_t1 35.84-44.34; c_t2 50.92-58.42; c_t3 66.98-74.98; c_rec 108.44-117.44.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit  # noqa: E402

globals().update(armar_unidad(1, 'INICIO', [(0.66, 119.20)], 25))
VERSION = 3

ITEMS = [
    ('lt01', 'lt', 2.36, 10.36, PROFE),
    ('c_t1', 'carton', 35.84, 44.34, c_ante('Primer tema', 'Marco institucional y direccionamiento estratégico de la Fiscalía General de la Nación')),
    ('c_t2', 'carton', 50.92, 58.42, c_ante('Segundo tema', 'Política criminal: conceptos, instrumentos y actores')),
    ('c_t3', 'carton', 66.98, 74.98, c_ante('Tercer tema', 'Justicia premial como herramienta de gestión: más allá de lo jurídico')),
    ('c_rec', 'carton', 108.44, 117.44, c_tit('Recomendación', 'Descargue los recursos académicos de la unidad.\nTenga a la mano la Resolución 0412 de 2024.')),
]
