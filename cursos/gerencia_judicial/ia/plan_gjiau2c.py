# -*- coding: utf-8 -*-
r"""Cierre de la unidad 2 de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_u2c_fuente.mp4` = `00 RENDERS HEYGEN/GJ_U2_CIERRE_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25.000 c/s, 112.24 s. Guion aprobado: `00 GUIONES/GJ_U2_CIERRE.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 310 palabras; primera 1.16 s, última 111.18 s. Entra de 0.66 a 111.98 s.
Cartones: c_igual 19.08-31.38; c_idea 31.42-40.08; c_barrera 48.38-52.96; c_su 67.20-75.82; c_ester 75.86-82.54; c_tarea 96.56-105.78; c_u3 106.64-111.58.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita  # noqa: E402

globals().update(armar_unidad(2, 'CIERRE', [(0.66, 111.98)], 25))
VERSION = 3

ITEMS = [
    ('lt01', 'lt', 2.36, 10.36, PROFE),
    ('c_igual', 'carton', 19.08, 31.38, cita('Tratar a todos exactamente igual no siempre garantiza la igualdad.')),
    ('c_idea', 'carton', 31.42, 40.08, cita('Quien aprende a liderar sin homogeneizar, aprende también a perseguir el delito sin olvidar a la persona.')),
    ('c_barrera', 'carton', 48.38, 52.96, cita('Identificar la barrera y ajustar el entorno para que se conserve su función.')),
    ('c_su', 'carton', 67.20, 75.82, c_tit('Sentencia SU-512 de 2024, Corte Constitucional', 'Corresponden apoyos y ajustes de procedimiento.')),
    ('c_ester', 'carton', 75.86, 82.54, cita('Decidir que una víctima no tenía miedo porque regresó con el agresor es un estereotipo, no una máxima de la experiencia.')),
    ('c_tarea', 'carton', 96.56, 105.78, c_tit('Una tarea para su despacho', 'Elija a un colaborador e identifique su nivel de disposición frente a una tarea clave.')),
    ('c_u3', 'carton', 106.64, 111.58, c_ante('En la unidad 3', 'Planear, medir, decidir y mejorar')),
]
