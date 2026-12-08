# -*- coding: utf-8 -*-
r"""Inicio de la unidad 3 de «Gerencia judicial», VIDEOS IA (7 dic 2026). **Entrega provisional** (ver `base_gj_ia`). **Fuente: HeyGen.**

**Fuente.** `01 VIDEO/gj_u3i_fuente.mp4` = `00 RENDERS HEYGEN/GJ_U3_INICIO_P1_heygen_standard.mp4`: avatar profe 2, voz Profe 2,
Avatar 6 Standard, 1080p, 25.000 c/s, 337.80 s. Guion aprobado: `00 GUIONES/GJ_U3_INICIO.txt` (partes en `00 GUIONES/partes`).

**Cotejo.** Scribe sobre la fuente: 938 palabras; primera 1.16 s, última 336.68 s. Entra de 0.66 a 337.48 s.
Cartones: c_met 18.66-24.50; c_dps1 33.30-38.36; c_dps2 39.22-43.08; c_preg 46.98-54.10; c_ciclo1 54.14-68.52; c_ciclo2 68.56-78.76; c_riesgo 80.96-87.12; c_efic 99.58-106.80; c_frutos 112.34-121.98; c_disc 135.76-142.76; c_tres1 145.08-150.00; c_tres2 150.10-155.86; c_noc 178.38-185.28; c_de 204.52-213.52; c_pil1 213.60-220.00; c_pil2 220.04-227.04; c_datos 247.56-252.74; c_aprend1 257.96-274.36; c_aprend2 274.44-288.16; c_kolb1 288.20-295.42; c_kolb2 295.46-304.26; c_perfil 312.64-322.64.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_ia import *  # noqa: E402,F401,F403
from base_gj_ia import armar_unidad, armar_curso, PROFE, c_ante, c_tit, cita, CERRADO  # noqa: E402

globals().update(armar_unidad(3, 'INICIO', [(0.66, 197.60), (199.12, 204.42, CERRADO), (204.42, 337.48)], 25))
VERSION = 3
# 8 dic: c_tres2 y c_aprend1 se salían 11 px de la caja; se acortan y se rinden con otro nombre.
VERSIONES = {'c_tres1': 2, 'c_tres2': 2, 'c_aprend1': 2}

ITEMS = [
    ('lt01', 'lt', 2.36, 10.36, PROFE),
    ('c_met', 'carton', 18.66, 24.50, cita('Esa sensación no es un problema de esfuerzo; es un problema de método.')),
    ('c_dps1', 'carton', 33.30, 38.36, cita('Drucker: gestionar por objetivos\nPorter: identificar aquello que hace valiosa a una organización')),
    ('c_dps2', 'carton', 39.22, 43.08, cita('Senge: concebir las instituciones como sistemas capaces de aprender')),
    ('c_preg', 'carton', 46.98, 54.10, cita('Qué debemos lograr, cómo sabremos si lo estamos logrando y qué hacemos cuando no.')),
    ('c_ciclo1', 'carton', 54.14, 68.52, c_tit('Cuatro momentos', 'Planeación\nGestión de la carga de trabajo')),
    ('c_ciclo2', 'carton', 68.56, 78.76, c_tit('Cuatro momentos', 'Toma de decisiones basada en evidencia\nEvaluación del desempeño y planes de mejora')),
    ('c_riesgo', 'carton', 80.96, 87.12, cita('Medir puede convertirse en un fin en sí mismo, y los indicadores, en una forma sofisticada de burocracia.')),
    ('c_efic', 'carton', 99.58, 106.80, c_tit('Eficiencia no es eficientismo', 'Un indicador vale en la medida en que ayuda a decidir mejor; si no cambia ninguna decisión, sobra.')),
    ('c_frutos', 'carton', 112.34, 121.98, c_tit('La evaluación del desempeño', 'Sus mejores frutos aparecen cuando se usa para comprender qué funcionó, qué falló y qué debe ajustarse.')),
    ('c_disc', 'carton', 135.76, 142.76, cita('Lo que importa no es el tamaño del despacho, sino la disciplina con que se gestiona.')),
    ('c_tres1', 'carton', 145.08, 150.00, c_tit('Tres elementos complementarios', 'Gestión por procesos y Sistema de Gestión Integral')),
    ('c_tres2', 'carton', 150.10, 155.86, c_tit('Tres elementos complementarios', 'Priorización de la acción penal con enfoque territorial\nMedición de resultados mediante indicadores')),
    ('c_noc', 'carton', 178.38, 185.28, cita('No consiste en aumentar mecánicamente el número de actuaciones ni en trasladar modelos empresariales al ejercicio de la función penal.')),
    ('c_de', 'carton', 204.52, 213.52, c_ante('Direccionamiento Estratégico 2024-2028', '«Experiencia e innovación al servicio de la justicia»')),
    ('c_pil1', 'carton', 213.60, 220.00, c_tit('Dos de sus cinco pilares', 'Primero: priorizar las investigaciones con enfoque territorial')),
    ('c_pil2', 'carton', 220.04, 227.04, c_tit('Dos de sus cinco pilares', 'Quinto: implementar indicadores compatibles con las metas institucionales')),
    ('c_datos', 'carton', 247.56, 252.74, cita('Transformar datos en evidencia, evidencia en planes y planes en resultados verificables.')),
    ('c_aprend1', 'carton', 257.96, 274.36, c_tit('El participante aprenderá a', 'Planificar los servicios de su dependencia\nGestionar la carga de trabajo')),
    ('c_aprend2', 'carton', 274.44, 288.16, c_tit('El participante aprenderá a', 'Tomar decisiones basadas en evidencia\nEvaluar el desempeño y construir planes de mejora')),
    ('c_kolb1', 'carton', 288.20, 295.42, c_tit('Ciclo de aprendizaje experiencial de Kolb', 'Partir de una experiencia concreta\nReflexionar sobre ella')),
    ('c_kolb2', 'carton', 295.46, 304.26, c_tit('Ciclo de aprendizaje experiencial de Kolb', 'Conceptualizar\nExperimentar activamente')),
    ('c_perfil', 'carton', 312.64, 322.64, c_tit('Perfil de entrada', 'Servidores de la Fiscalía que ya conocen el funcionamiento general de la entidad y su marco normativo básico.')),
]
