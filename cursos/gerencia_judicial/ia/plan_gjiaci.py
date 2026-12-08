# -*- coding: utf-8 -*-
r"""Introducción al curso de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_curso_inicio_fuente.mp4` = `00 RENDERS HEYGEN/GJ_CURSO_INICIO_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25.000 c/s, 254.28 s. Guion aprobado: `00 GUIONES/GJ_CURSO_INICIO.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 766 palabras; primera 1.14 s, última 253.16 s. Entra de 0.64 a 253.96 s.
Cartones: c_daniel 27.98-35.86; c_const 39.54-47.44; c_desb 56.56-73.50; c_gest 95.90-104.64; c_m1 108.86-115.86; c_m2 115.90-124.90; c_m3 125.72-133.46; c_prop 133.50-142.56; c_pil 142.66-157.44; c_quien 157.48-164.00; c_conv 177.62-188.96; c_enf 189.00-201.66; c_calib 216.04-230.74; c_eval 230.78-249.04.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita  # noqa: E402

globals().update(armar_curso('INICIO', [(0.64, 253.96)], 25))
VERSION = 3

ITEMS = [
    ('lt01', 'lt', 2.34, 10.34, PROFE),
    ('c_daniel', 'carton', 27.98, 35.86, c_ante('Investigador auxiliar', 'Daniel Antonio Niño Carreño')),
    ('c_const', 'carton', 39.54, 47.44, cita('La calidad de la respuesta institucional y funcional dentro del sistema penal no depende solo del conocimiento jurídico de quien investiga y acusa.')),
    ('c_desb', 'carton', 56.56, 73.50, cita('Un fiscal puede dominar el derecho penal y, aun así, ver cómo su despacho se desborda.')),
    ('c_gest', 'carton', 95.90, 104.64, c_tit('Gestionar', 'Es crear las condiciones para que una decisión jurídicamente competente pueda ejecutarse y producir el efecto misional esperado.')),
    ('c_m1', 'carton', 108.86, 115.86, c_tit('Misión de la Fiscalía', 'La Fiscalía General de la Nación garantiza el derecho al acceso a la justicia de los habitantes del territorio nacional,')),
    ('c_m2', 'carton', 115.90, 124.90, cita('por medio de la investigación de las conductas punibles, el ejercicio de la acción penal y de la acción de extinción del derecho de dominio, en el marco del debido proceso.')),
    ('c_m3', 'carton', 125.72, 133.46, cita('Así mismo, protege los derechos a la verdad y a la reparación de las víctimas de los delitos y participa activamente en el diseño y la ejecución de la política criminal del Estado.')),
    ('c_prop', 'carton', 133.50, 142.56, cita('Que esa estrategia deje de ser un documento institucional y se convierta en criterio de decisión cotidiana en cada despacho y en cada oficina.')),
    ('c_pil1', 'carton', 142.66, 149.92, c_tit('Prioridades estratégicas', 'Priorización territorial\nAnálisis criminal y tecnología\nAtención a las víctimas')),
    ('c_pil2', 'carton', 149.96, 157.44, c_tit('Prioridades estratégicas', 'Terminación anticipada y juicio\nIndicadores de gestión y resultados')),
    ('c_quien', 'carton', 157.48, 164.00, c_tit('A quién se dirige', 'A todos los servidores de la Fiscalía General de la Nación. No supone formación previa en gerencia pública.')),
    ('c_conv', 'carton', 177.62, 188.96, cita('La competencia que se desarrolla es la misma para cualquier servidor, aplicada a la escala de su propio despacho u oficina.')),
    ('c_enf', 'carton', 189.00, 201.66, c_tit('Enfoque pedagógico', 'El ciclo de aprendizaje experiencial de Kolb: cada tema parte de un caso realista y pide una decisión inicial.')),
    ('c_calib', 'carton', 216.04, 230.74, c_tit('La calibración al alcance real del cargo', 'Lo que puede ordenar\nLo que debe solicitar o negociar\nLo que debe escalar')),
    ('c_eval', 'carton', 230.78, 249.04, c_tit('La evaluación', 'Chequeos formativos sin nota, con retroalimentación inmediata, y evaluaciones calificadas.')),
]
