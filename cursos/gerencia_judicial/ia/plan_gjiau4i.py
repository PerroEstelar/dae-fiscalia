# -*- coding: utf-8 -*-
r"""Inicio de la unidad 4 de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_u4i_fuente.mp4` = `00 RENDERS HEYGEN/GJ_U4_INICIO_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25.000 c/s, 222.72 s. Guion aprobado: `00 GUIONES/GJ_U4_INICIO.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 607 palabras; primera 1.14 s, última 221.72 s. Entra de 0.64 a 222.52 s.
Cartones: c_nota 17.50-32.66; c_red 37.48-46.08; c_signif 52.66-70.16; c_ensayo 81.30-90.56; c_desaf1 90.60-102.72; c_desaf2 102.96-112.96; c_preg 113.92-126.50; c_coord 136.78-158.06; c_circ1 182.66-199.72; c_circ2 200.68-209.42; c_hilo 209.46-222.12.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita, CERRADO  # noqa: E402

globals().update(armar_unidad(4, 'INICIO', [(0.64, 222.52)], 25))
VERSION = 3

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
    ('c_nota', 'carton', 17.50, 32.66, c_tit('Nota de alcance', 'La competencia que se desarrolla es la misma para cualquier servidor, aplicada a la escala de su propio despacho.')),
    ('c_red', 'carton', 37.48, 46.08, cita('Una red de personas, dependencias, capacidades, información y actores externos que pueden incidir en el resultado misional.')),
    ('c_signif', 'carton', 52.66, 70.16, cita('Significa reconocer qué corresponde hacer desde el propio rol, cuándo se requiere coordinación, cuándo debe solicitarse apoyo o escalarse una situación.')),
    ('c_ensayo', 'carton', 81.30, 90.56, cita('Una de las partes del cargo que con más frecuencia se aprende por ensayo y error, en lugar de enseñarse de manera deliberada.')),
    ('c_desaf1', 'carton', 90.60, 102.72, c_tit('Los desafíos de esta unidad', 'Una solicitud a otra dependencia que no avanza\nUna actuación urgente')),
    ('c_desaf2', 'carton', 102.96, 112.96, c_tit('Los desafíos de esta unidad', 'Una autoridad territorial que solicita información\nUn medio de comunicación que exige una respuesta inmediata')),
    ('c_preg', 'carton', 113.92, 126.50, cita('La pregunta no es simplemente quién tiene más autoridad, sino qué puede hacer el servidor desde su propio rol.')),
    ('c_coord', 'carton', 136.78, 158.06, c_tit('La coordinación interinstitucional', 'Es una capacidad de gestión que atraviesa los distintos roles y niveles de responsabilidad de la Fiscalía.')),
    ('c_circ1', 'carton', 182.66, 199.72, c_tit('Cuatro círculos', 'Dentro de la Fiscalía\nPolicía Judicial, Rama Judicial y otras entidades')),
    ('c_circ2', 'carton', 200.68, 209.42, c_tit('Cuatro círculos', 'Territorio y gobernanza multinivel\nVocería institucional y comunicación')),
    ('c_hilo', 'carton', 209.46, 222.12, cita('El hilo conductor no es simplemente coordinar, sino gestionar interdependencias para proteger resultados misionales.')),
]
