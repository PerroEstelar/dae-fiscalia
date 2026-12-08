# -*- coding: utf-8 -*-
r"""Cierre del curso de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_curso_cierre_fuente.mp4` = `00 RENDERS HEYGEN/GJ_CURSO_CIERRE_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25.000 c/s, 258.00 s. Guion aprobado: `00 GUIONES/GJ_CURSO_CIERRE.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 748 palabras; primera 1.16 s, última 256.96 s. Entra de 0.66 a 257.76 s.
Cartones: c_rec 20.00-23.64; c_conv 44.44-50.82; c_l1 50.86-68.46; c_efic 79.96-87.94; c_l2 87.98-105.68; c_igual 107.08-111.56; c_l3 119.80-132.30; c_eval 132.34-141.64; c_l4 141.68-157.50; c_lim 163.80-179.64; c_apr 180.94-185.04; c_senal 187.00-196.16; c_serv 203.32-212.78; c_cuando 216.06-223.78; c_mis 227.82-241.12; c_prop 241.16-250.46.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita  # noqa: E402

globals().update(armar_curso('CIERRE', [(0.66, 257.76)], 25))
VERSION = 3

ITEMS = [
    ('lt01', 'lt', 2.36, 10.36, PROFE),
    ('c_rec', 'carton', 20.00, 23.64, c_tit('El recorrido del curso', 'Del marco general a la decisión concreta.')),
    ('c_conv', 'carton', 44.44, 50.82, cita('Cómo convertir la misión institucional en resultados verificables desde el propio despacho.')),
    ('c_l1', 'carton', 50.86, 68.46, c_ante('Primera lección', 'La estrategia no es un documento lejano')),
    ('c_efic', 'carton', 79.96, 87.94, cita('Cerrar más procesos sin legalidad, prueba suficiente, proporcionalidad y respeto por las víctimas no es eficiencia, sino eficientismo.')),
    ('c_l2', 'carton', 87.98, 105.68, c_ante('Segunda lección', 'Los resultados los producen personas')),
    ('c_igual', 'carton', 107.08, 111.56, cita('Tratar a todos exactamente igual no siempre garantiza la igualdad.')),
    ('c_l3', 'carton', 119.80, 132.30, c_ante('Tercera lección', 'Gestionar exige medir para decidir')),
    ('c_eval', 'carton', 132.34, 141.64, cita('La evaluación del desempeño es una herramienta de aprendizaje, no de fiscalización.')),
    ('c_l4', 'carton', 141.68, 157.50, c_ante('Cuarta lección', 'Ningún resultado depende solo de la Fiscalía')),
    ('c_lim', 'carton', 163.80, 179.64, cita('La dirección funcional no es mando jerárquico\nLa coordinación con el juez no es presión sobre su decisión\nLa vocería es una función institucional, no un atributo personal')),
    ('c_apr', 'carton', 180.94, 185.04, c_ante('Una idea transversal', 'El aprendizaje institucional')),
    ('c_senal', 'carton', 187.00, 196.16, cita('Una experiencia aislada es una señal que debe documentarse, contrastarse y canalizarse a la instancia competente, nunca un patrón que el servidor declara por sí mismo.')),
    ('c_serv', 'carton', 203.32, 212.78, cita('Decide con criterio dentro de su competencia, sin pasividad frente a lo que le corresponde y sin extralimitación de una autoridad que no tiene.')),
    ('c_cuando', 'carton', 216.06, 223.78, cita('Sabe cuándo ordenar, cuándo coordinar, cuándo negociar y cuándo escalar.')),
    ('c_mis', 'carton', 227.82, 241.12, cita('Acceso a la justicia, verdad y reparación para las víctimas, y una respuesta penal pronta, pertinente y eficaz.')),
    ('c_prop', 'carton', 241.16, 250.46, cita('El curso habrá cumplido su propósito si cada participante regresa a su despacho con herramientas concretas para acercar esa promesa a la realidad de su trabajo diario.')),
]
