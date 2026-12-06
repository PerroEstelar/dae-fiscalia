# -*- coding: utf-8 -*-
r"""Cierre de la unidad 2 de «Investigación del uso ilícito de criptoactivos» (6 dic 2026). **Entrega provisional** (ver `base_cr_profe`).

Fuente: `u2_cierre_wa.mp4`, el video que Sebastián mandó por WhatsApp el 6 dic en la noche («aquí está el video faltante de
esa serie»): 1024×576 a 25 c/s, BT.709, 3.193 cuadros (2:07,7), AAC a 44,1 kHz. Es otra edición, no el mismo archivo con
el audio arreglado: el de Drive (`u2_cierre.mov`, 1920×1080, 3.097 cuadros, voz solo hasta el segundo 10) tiene las láminas
en otros sitios, y solo cinco tramos (el cartón, una lámina, tres planos cortos) se encuentran en los dos. No se puede
rearmar a 1080 con la imagen vieja; va el de WhatsApp escalado. Si Yefrin manda el export a 1080, se rehace con este mismo
plan cambiando la `ORIGINAL`, la ventana y el largo.

Editado por Yefrin Garavito: su cartón «Cierre de la unidad 2 · Resultados delimitados y límites consignados» (0–5 s, sin
voz), él con sus rótulos y láminas, «Hacia la unidad 3» y «Simulación pedagógica» al final. Entra entero.

La ventana es la de los otros videos de Yefrin llevada a 1024 de ancho: deja fuera la franja de la videollamada con su
nombre («Yefrin Alexis Garavito Navarro», abajo a la izquierda, y ≥ 563): 1000×562 desde (12, 0), ×1,92.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_cr_profe import *  # noqa: E402,F401,F403
from base_cr_profe import yefrin, CERRADO  # noqa: E402,F401

globals().update(yefrin(2, 'CIERRE', 'u2_cierre_wa.mp4', [(0.0, 127.72)]))
XY = (12, 0)
VENTANA = (1000, 562)

ITEMS = []
