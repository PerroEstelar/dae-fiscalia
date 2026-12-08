# -*- coding: utf-8 -*-
r"""Cierre de la unidad 1 de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_u1c_fuente.mp4` = `00 RENDERS HEYGEN/GJ_U1_CIERRE_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25.000 c/s, 120.24 s. Guion aprobado: `00 GUIONES/GJ_U1_CIERRE.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 336 palabras; primera 1.12 s, última 119.20 s. Entra de 0.62 a 120.00 s.
Cartones: c_i1 16.82-31.30; c_i2 31.34-36.38; c_i3 36.42-45.16; c_efic 45.26-50.06; c_neg 54.36-63.28; c_vict 72.48-78.48; c_prueba 89.12-92.98; c_oport 97.54-107.16; c_tarea 107.20-114.46.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita  # noqa: E402

globals().update(armar_unidad(1, 'CIERRE', [(0.62, 120.00)], 25))
VERSION = 3

ITEMS = [
    ('lt01', 'lt', 2.32, 10.32, PROFE),
    ('c_i1', 'carton', 16.82, 31.30, c_ante('Primera idea', 'La estrategia no es un documento lejano')),
    ('c_i2', 'carton', 31.34, 36.38, c_ante('Segunda idea', 'La política criminal no se decide solo en el Congreso: usted la ejerce cada día')),
    ('c_i3', 'carton', 36.42, 45.16, c_ante('Tercera idea', 'La discrecionalidad del fiscal es reglada')),
    ('c_efic', 'carton', 45.26, 50.06, cita('Cerrar más procesos sin esas condiciones no es eficiencia, es eficientismo.')),
    ('c_neg', 'carton', 54.36, 63.28, cita('Lo que distingue el allanamiento del preacuerdo es la negociación.')),
    ('c_vict', 'carton', 72.48, 78.48, cita('La víctima debe ser informada y escuchada, pero participar no es vetar.')),
    ('c_prueba', 'carton', 89.12, 92.98, cita('Aceptar cargos no releva al Estado de contar con un mínimo de prueba.')),
    ('c_oport', 'carton', 97.54, 107.16, c_tit('Colaboración eficaz', 'La vía es el principio de oportunidad con su causal y su control judicial, no el preacuerdo.')),
    ('c_tarea', 'carton', 107.20, 114.46, c_tit('Lleve una tarea a su despacho', 'Identifique tres casos que hoy esperan en fila y pregúntese qué criterios de priorización los moverían.')),
]
