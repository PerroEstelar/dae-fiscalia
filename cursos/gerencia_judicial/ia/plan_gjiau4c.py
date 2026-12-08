# -*- coding: utf-8 -*-
r"""Cierre de la unidad 4 de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_u4c_fuente.mp4` = `00 RENDERS HEYGEN/GJ_U4_CIERRE_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25.000 c/s, 109.40 s. Guion aprobado: `00 GUIONES/GJ_U4_CIERRE.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 320 palabras; primera 1.14 s, última 108.34 s. Entra de 0.64 a 109.14 s.
Cartones: c_func 11.64-16.74; c_voc 22.48-26.76; c_diag 31.62-37.38; c_escalar 37.42-40.96; c_verbo 51.18-55.04; c_hito 55.08-62.98; c_esc 63.02-75.56; c_apr 92.88-99.88.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita  # noqa: E402

globals().update(armar_unidad(4, 'CIERRE', [(0.64, 109.14)], 25))
VERSION = 3

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
    ('c_func', 'carton', 11.64, 16.74, cita('La dirección funcional no es mando jerárquico. Coordinar con el juez no es presionar su decisión.')),
    ('c_voc', 'carton', 22.48, 26.76, cita('La vocería es una función institucional, no un atributo personal.')),
    ('c_diag', 'carton', 31.62, 37.38, c_tit('El primer paso es diagnosticar la relación', 'Jerárquica, funcional, de coordinación o de influencia.')),
    ('c_escalar', 'carton', 37.42, 40.96, cita('Escalar es un modo de intervención, no es el paso previo.')),
    ('c_verbo', 'carton', 51.18, 55.04, cita('Ajuste el verbo a la relación: ¿exijo, solicito o propongo?')),
    ('c_hito', 'carton', 55.08, 62.98, c_tit('Un hito necesita cuatro elementos', 'Qué significa terminado, un responsable, una fecha cuando la criticidad lo exija y evidencia verificable.')),
    ('c_esc', 'carton', 63.02, 75.56, c_tit('Un escalamiento de calidad', 'Se activa por criterios objetivos, nunca por frustración.')),
    ('c_apr', 'carton', 92.88, 99.88, cita('Esa diferencia entre la primera y la segunda respuesta es su aprendizaje.')),
]
