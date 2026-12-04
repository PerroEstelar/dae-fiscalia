# -*- coding: utf-8 -*-
r"""Cierre de la unidad 2 de SRPA, partes A y B (3 dic 2026). **Entrega provisional.**

**Pedido.** El de `plan_sr2i` (Sebastián, 3 dic): gráfica provisional, el profe recortado sobre el fondo de la DAE,
con el rótulo de Manuel Enrique López Betancourt.

**Fuente.** `srpa_u2_cierre_A+B_fuente.mov`: las dos grabaciones de Drive («Unidad 2 - A.mp4»,
`1ScxZx8j2XjvxNlfPgPCh4JPQjC5PAbHR`, y «Unidad 2 - B.mp4», `1JyVnQURMPVQLQzbe9mUKU5l18fjVFaFP`) unidas el 17 nov sin
recodificar el video; 1280×720, 30 fps, PCM; 1.707,2 s. El mismo profe de la bienvenida, contra la pared blanca.

**Recorte.** Igual que la bienvenida (`recorta_cuadro.py`, `FONDO 4 V2.png`, ahogo 0,25); la `ORIGINAL` es el recortado.

**Tramo.** STT (Scribe): 3.802 palabras, de 0,50 a 1.706,63 s. Sin tomas falsas: las repeticiones que marca la
transcripción («la Defensoría del Pueblo, y la Defensoría del Pueblo…», «un buen enganche en el proceso, un buen
enganche en su atención…») son énfasis de su forma de hablar, no arranques en falso. La pausa más larga (3,5 s, 272,5)
es antes de «Porque la Fiscalía es un gran logro…», en medio de su argumento: se deja. Entra entero (0 a 1.707,2 s).
Sin cartones ni listas; lower third de 1 a 9 s.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_sr_profe import *  # noqa: E402,F401,F403
from base_sr_profe import armar  # noqa: E402

XY, VENTANA = (0, 0), (1920, 1080)
MATRIZ_FUENTE = 'bt709'
globals().update(armar(
    'srpa_u2_cierre_A+B_recortado.mp4', 'UNIDAD 2/CIERRE', 2, 'SRPA - U2 - CIERRE', 'srpa - U2 - CIERRE',
    'SR2C', [(0.0, 1707.2, None)]))

MANUEL = ('Manuel Enrique\nLópez Betancourt',      # en dos renglones: en uno, «Betancourt» le tocaba la camisa
          'Coautor del curso. Abogado especialista en Derecho Penal', {'top': 820})   # 50 px más arriba, como el
                                                     # rótulo de dos renglones de Trata (el bloque no se sale del cuadro)
# cargo: del diseño instruccional («Abogado especialista en Derecho Penal…»), recortado como los demás rótulos
ITEMS = [
    ('lt01', 'lt', 1.0, 9.0, MANUEL),
]
