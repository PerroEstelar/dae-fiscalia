# -*- coding: utf-8 -*-
r"""Inicio (bienvenida) de la unidad 2 de SRPA (3 dic 2026). **Entrega provisional.**

**Pedido.** Sebastián (3 dic): «video de cierre unidad 2 SRPA le falta fondo de pantalla e intro y outro, o sea
gráfica provisional»; «sí, haz eso, empiézalo a recortar mientras yo consigo el nombre»; «ok, por ahora entonces sin
rótulo». Estaba en pausa desde el 17 nov (grabado contra una pared blanca; se esperaba otra grabación que no llegó).

**Fuente.** `srpa_u2_bienvenida_fuente.mp4` (Drive del curso → VIDEOS/UNIDADES, «Unidad 2 - presentacion.mp4»,
`1qsD7ZqT7FroRDFYu9XUx1T1hZW_egdVv`): cámara, 1280×720, 30 fps, 300,8 s, contra una pared blanca. El profe no dice su
nombre. Es **Manuel Enrique López Betancourt** (Sebastián, 3 dic: «el profesor se llama Manuel Enrique López
Betancourt», con tilde en López; el diseño escribe «Betancur» y el Excel de autores «Betancurt»: se le preguntó y
eligió «Betancourt»). La v1 salió sin rótulo; la **v2** lleva el rótulo, sobre el mismo compuesto.

**Recorte.** `D:\DAE\_tmp\sr_u2\recorta_cuadro.py` (Robust Video Matting resnet50 sobre el cuadro entero; la persona
a 1920×1080, corrida 280 px a la derecha, sobre `FONDO 4 V2.png`, ahogo 0,25). La `ORIGINAL` del plan es el recortado
(1920×1080, 30 fps, BT.709); el mate crudo queda al lado (`…_recortado_mate.mp4`).

**Tramo.** STT (Scribe): 637 palabras, de 0,66 a 299,54 s, una sola toma. Entra de 0,16 a 300,34 s (medio segundo antes
de la primera palabra y 0,8 s después de la última). Sin cartones ni listas; lower third de 1 a 9 s.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_sr_profe import *  # noqa: E402,F401,F403
from base_sr_profe import armar  # noqa: E402

XY, VENTANA = (0, 0), (1920, 1080)
MATRIZ_FUENTE = 'bt709'
globals().update(armar(
    'srpa_u2_bienvenida_recortado.mp4', 'UNIDAD 2/BIENVENIDA', 2, 'SRPA - U2 - INICIO', 'srpa - U2 - INICIO',
    'SR2I', [(0.16, 300.34, None)]))

MANUEL = ('Manuel Enrique\nLópez Betancourt',      # en dos renglones: en uno, «Betancourt» le tocaba la camisa
          'Coautor del curso. Abogado especialista en Derecho Penal', {'top': 820})   # 50 px más arriba, como el
                                                     # rótulo de dos renglones de Trata (el bloque no se sale del cuadro)
# cargo: del diseño instruccional («Abogado especialista en Derecho Penal…»), recortado como los demás rótulos
ITEMS = [
    ('lt01', 'lt', 1.0, 9.0, MANUEL),
]
VERSION = 2      # la v1 (3 dic) salió sin rótulo
