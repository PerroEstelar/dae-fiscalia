# -*- coding: utf-8 -*-
r"""Inicio de la unidad 2 de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_u2i_fuente.mp4` = `00 RENDERS HEYGEN/GJ_U2_INICIO_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25.000 c/s, 154.28 s. Guion aprobado: `00 GUIONES/GJ_U2_INICIO.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 469 palabras; primera 1.14 s, última 153.18 s. Entra de 0.64 a 153.98 s.
Cartones: c_pers 10.64-19.88; c_dirig 28.20-34.58; c_jefe 62.74-67.76; c_comp 67.88-82.06; c_igual 107.06-131.78; c_idea 131.82-137.70; c_cuid 144.02-153.58.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita  # noqa: E402

globals().update(armar_unidad(2, 'INICIO', [(0.64, 153.98)], 25))
VERSION = 3

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
    ('c_pers', 'carton', 10.64, 19.88, c_tit('Ninguna estrategia se ejecuta sola', 'Entre la decisión de priorizar un fenómeno criminal y el resultado que se espera hay personas.')),
    ('c_dirig', 'carton', 28.20, 34.58, cita('Cualquier formación, y para el caso la jurídica, prepara bien para muchas cosas, pero rara vez para dirigir un equipo.')),
    ('c_jefe', 'carton', 62.74, 67.76, c_tit('No es lo mismo ser jefe que ser líder', 'El cargo otorga autoridad; el liderazgo se gana.')),
    ('c_comp', 'carton', 67.88, 82.06, cita('Un jefe puede obtener obediencia; un líder obtiene compromiso.')),
    ('c_igual', 'carton', 107.06, 131.78, c_tit('La igualdad material y los ajustes razonables', 'Tratar a cada persona según sus necesidades, sin caer en estereotipos ni sustituir su voluntad.')),
    ('c_idea', 'carton', 131.82, 137.70, cita('Quien aprende a liderar sin homogeneizar aprende también a perseguir el delito sin olvidar a la persona.')),
    ('c_cuid', 'carton', 144.02, 153.58, cita('Que cada servidor asuma el cuidado de su equipo como parte de su responsabilidad por los resultados del despacho.')),
]
