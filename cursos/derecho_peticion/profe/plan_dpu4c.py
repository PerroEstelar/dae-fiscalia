# -*- coding: utf-8 -*-
r"""Cierre de la unidad 4 de «Derecho de petición y acción de tutela» (2 dic 2026). **Entrega provisional** (ver `base_dp_profe`).

Fuente: `Derecho de petición Unidad 4 cierre.mp4` (30:54,5); llegó a `E:\DAE MASTER\CURSO DERECHOS DE PETICION\` el 2 dic a
las 18:34. Misma cámara y mismo fondo que las demás (H.264 Constrained Baseline a 30, AAC estéreo 48 kHz). Una sola toma; el
profe dice en voz alta desde dónde retoma cada vez que se traba. Bordes en RMS de 10 ms (`D:\DAE\_tmp\dp_p\u4c\bordes.txt`):
a la mitad del silencio, hasta 0,45 s antes de la primera palabra y 0,7 s después de la última.

Qué sale:
- 0–6,77: antes de «Llegamos al cierre de la cuarta unidad» (el audio viene en silencio digital hasta 7,22).
- 509,70–537,45: «La matriz de seguimiento debe expresar una actuación, un responsable, un plazo, una evidencia y un estado
  real. No corresponde marcar cumplido porque un área confirmó recepción sin una—» y «Pauso, voy a retomar desde el
  seguimiento, la matriz de seguimiento, y lo voy a cambiar por el seguimiento». Sigue la segunda lectura, con el cambio que
  él anuncia: «El seguimiento de una respuesta a una acción de tutela debe expresar…».
- 611,70–625,03: el primer «Puede exigir contacto, información, una valoración, active— activación que se—» y «retomo desde
  "puede exigir"».
- 688,10–709,21: el primer «El ejemplo de la mujer con mayor discapacidad hizo concreta esa obligación», «Retomo desde el
  ejemplo», «El ejemplo de una mayor con discapacidad—» y «retomo nuevamente».
- 1469,20–1485,49: «El ciudadano documenta—» (leyó mal «El cuidado documental»), «Retomo desde "el ciudadano"» y 10,7 s de
  pausa.
- 1613,20–1633,24: el primer «Estas preguntas no son formalidades añadidas. Ayudan a evitar que una tarea aparezca
  determinada sin haber producido lo recorrido» y «Perdón, retomo desde "estas preguntas"».
- Termina en «…para contribuir a una atención efectiva» (1845,33; el borde a 0,7 s). Sale «Finalizamos».

Quedan las pausas de lectura (la más larga, 2,8 s antes de «El caso ficticio de Mariana Ríos…») y los tropiezos sueltos sin
disculpa («co— contribuyen», «para cual— que cualquier servidor», «arresto a la— hasta de seis meses», «para información—
para entrega de información», «accesi— accesible», «las alternativas, eh, intentadas»); salen del subtítulo.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_dp_profe import *  # noqa: E402,F401,F403
from base_dp_profe import armar, armar_unidad, rotulo  # noqa: E402,F401

globals().update(armar_unidad(4, 'CIERRE', 'Derecho de petición Unidad 4 cierre.mp4',
                             [(6.77, 509.70), (537.45, 611.70), (625.03, 688.10), (709.21, 1469.20), (1485.49, 1613.20),
                              (1633.24, 1846.05)]))

ITEMS = rotulo(T0 + 1.5)  # noqa: F821
