# -*- coding: utf-8 -*-
r"""Cierre del curso «Gerencia judicial» (4 dic 2026). **Entrega provisional** (ver `base_gj_profe`).

**Fuente.** `GERENCIA JUDICIAL - CIERRE CURSO.mp4` (llegó el 4/12; 816.053.289 bytes, 42.224 cuadros, 23:27), pasada a
`CURSO/CIERRE/01 VIDEO/gj_curso_cierre_fuente.mp4` (30 c/s parejos, CRF 12; 42.225 cuadros) y recortada entera sobre el fondo de la
Fiscalía (`D:/DAE/_tmp/gjcc/gjcc_rec.py`, cuatro tramos a la vez). Los primeros 3:03 son una toma que se cortó (sonó el teléfono) y la
conversación con el equipo; la pieza entra en la segunda toma, medio segundo antes de «Bienvenidos» (cuadro 5499), y sale 0,8 s después de
«labor.» (cuadro 42162). Quedan 33129 cuadros de la fuente (1104.3 s).

**14 cortes**, medidos con `D:/DAE/_tmp/gjcc/cortes_gjcc.py` (el `lote/cortes.py` de siempre, con esta fuente):
- 4:43.3 de la grabación, «…sus decisiones produzcan efectos. [Cuatro preguntas, una por unidad: ¿para qué?, ¿con quién?, ¿cómo?, ¿con quiénes más?] Cada unidad respondió a…»: salen los cuadros 8500 a 8830 de la fuente (11.03 s); energía en los bordes 46 y 48 dB bajo la voz; diferencia de imagen 8.4 (plano cerrado después).
- 5:50.2 de la grabación, «…promete. La primera lección [es la que,] es la que la…»: salen los cuadros 10506 a 10532 de la fuente (0.90 s); energía en los bordes 48 y 45 dB bajo la voz; diferencia de imagen 20.6 (plano cerrado después).
- 7:23.3 de la grabación, «…resolución 00562 de 2024. [Eficiencia no es eficientismo.] La justicia prima-- premial,…»: salen los cuadros 13298 a 13455 de la fuente (5.27 s); energía en los bordes 43 y 39 dB bajo la voz; diferencia de imagen 20.7 (plano cerrado después).
- 8:09.3 de la grabación, «…en el Consejo Superior, [Superior] de Política Criminal. Usted…»: salen los cuadros 14678 a 14698 de la fuente (0.70 s); energía en los bordes 36 y 42 dB bajo la voz; diferencia de imagen 9.9 (plano cerrado después).
- 8:19.2 de la grabación, «…el principio de oportunidad. [En la unidad dos, liderazgo y gestión del talento humano, el cargo otorga utilidad, el liderazgo se gana.] La segunda lección es…»: salen los cuadros 14976 a 15279 de la fuente (10.13 s); energía en los bordes 42 y 45 dB bajo la voz; diferencia de imagen 12.9 (plano cerrado después).
- 8:57.2 de la grabación, «…compromiso marca la diferencia. [Conocer, adaptar, comunicar, prevenir, anticipar.] Liderar exige conocer a…»: salen los cuadros 16115 a 16330 de la fuente (7.20 s); energía en los bordes 46 y 43 dB bajo la voz; diferencia de imagen 11.1 (plano cerrado después).
- 9:47.5 de la grabación, «…vencer quede sin responsable. [Tratar a todos exactamente igual no siempre garantiza la igualdad.] Esta unidad nos dejó…»: salen los cuadros 17626 a 17843 de la fuente (7.27 s); energía en los bordes 46 y 41 dB bajo la voz; diferencia de imagen 20.3 (plano cerrado después).
- 13:46.6 de la grabación, «…solo de la fiscalía. [Articulación interinstitucional y territorial con cuatro círculos concéntricos.] Es cierto, ningún resultado…»: salen los cuadros 24799 a 25057 de la fuente (8.63 s); energía en los bordes 41 y 48 dB bajo la voz; diferencia de imagen 19.6 (plano cerrado después).
- 14:25.1 de la grabación, «…aprenderla de manera deliberada. [Frente a este actor, ¿qué relación tengo?, debo preguntarme. ¿Jerarquía? ¿Dirección funcional? ¿Coordinación? ¿Influencia? ¿Su eje?] Fue una pregunta. Frente…»: salen los cuadros 25953 a 26342 de la fuente (13.00 s); energía en los bordes 40 y 53 dB bajo la voz; diferencia de imagen 15.4 (plano cerrado después).
- 16:06.8 de la grabación, «…negociar y cuándo escalar. [Una idea transversal: el aprendizaje institucional. Con esta secuencia: actuación, evidencia, señal, análisis competente, decisión institucional y aprendizaje.] A lo largo de…»: salen los cuadros 29004 a 29577 de la fuente (19.13 s); energía en los bordes 49 y 49 dB bajo la voz; diferencia de imagen 18.0 (plano cerrado después).
- 16:59.6 de la grabación, «…la misma instancia competente. [Nunca se debe convertir un patrón que es el servidor declara--] nunca, nunca debe convertirse…»: salen los cuadros 30589 a 30753 de la fuente (5.50 s); energía en los bordes 42 y 48 dB bajo la voz; diferencia de imagen 13.8 (plano cerrado después).
- 18:19.1 de la grabación, «…enfoques diferencial y restaurativo. [Las cuatro competencias específicas, marcándose como alcanzadas.] Hoy, al terminar, quiero…»: salen los cuadros 32972 a 33128 de la fuente (5.23 s); energía en los bordes 43 y 41 dB bajo la voz; diferencia de imagen 21.7 (plano cerrado después).
- 21:22.5 de la grabación, «…al final del curso. [Algunos requisitos de certificación: participación y permanencia mínima del 85 % en las aulas o laboratorios virtuales, entrega de la totalidad de los productos y simulaciones dentro de los términos, calificación mínima de 80 sobre 100 en la rúbrica institucional del producto de cada unidad.] El segundo es la…»: salen los cuadros 38474 a 39150 de la fuente (22.57 s); energía en los bordes 48 y 46 dB bajo la voz; diferencia de imagen 13.0 (plano cerrado después).
- 22:07.8 de la grabación, «…estibles-- establecidos. Y tercero, [de nuevo lo retomamos,] haber alcanzado una calificación…»: salen los cuadros 39833 a 39869 de la fuente (1.23 s); energía en los bordes 41 y 31 dB bajo la voz; diferencia de imagen 27.8 (plano cerrado después).

**Qué se deja.** Los tropiezos sin silencio donde cortar («prima— premial», «que vimos con much— que vimos muchas veces», «criterios de
opri— de priorización», «si realiza en lo importa— y avanza en lo importante» (bordes a 6 y 0 dB bajo la voz), «compo— competencias»,
«Para obtenerle— de, de obtenerla», «estibles— establecidos», «para acercarse a esa promesa— para acercar esa promesa»). Se dejan como
transición hablada «Y la cuarta lección: ningún resultado depende solo de la fiscalía», «Liderar es influir, no es mandar», «Cuatro límites,
uno a uno» y «Fue una pregunta».

**Para revisar.** En la certificación dice «participación y permanencia mínima del 80 %»; el rótulo que leyó antes (y que se cortó) decía
85 %. Hay que confirmar la cifra con la ficha.

El lower third entra 1,2 s después de la primera palabra y dura 8 s.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from base_gj_profe import *  # noqa: E402,F401,F403
from base_gj_profe import armar, PROFE, CERRADO  # noqa: E402

globals().update(armar('gj_curso_cierre', 'CURSO/CIERRE', 'Cierre del curso', 'GJ - CURSO - CIERRE',
                       'gerenciajudicial - CURSO - CIERRE', 'GJCC', [(5499, 8500), (8831, 8918, CERRADO), (8918, 10506), (10533, 10598, CERRADO), (10598, 13298), (13456, 13570, CERRADO), (13570, 14678), (14699, 14744, CERRADO), (14744, 14976), (15280, 15347, CERRADO), (15347, 16115), (16331, 16438, CERRADO), (16438, 17626), (17844, 17990, CERRADO), (17990, 24799), (25058, 25170, CERRADO), (25170, 25953), (26343, 26502, CERRADO), (26502, 29004), (29578, 29705, CERRADO), (29705, 30589), (30754, 30850, CERRADO), (30850, 32972), (33129, 33236, CERRADO), (33236, 38474), (39151, 39287, CERRADO), (39287, 39833), (39870, 39932, CERRADO), (39932, 42162)],
                       cruda='gj_curso_cierre_fuente.mp4'))
# 4/12/2026, 15:45: el primer compuesto salió del recortado con huecos de tiempo (las partes traían el audio de la fuente
# hasta el final y el concat sumó esas duraciones). Se rehízo el recortado y el compuesto va con otro nombre, para que
# Resolve no reuse el clip viejo; la línea mala quedó como «GJ - CURSO - CIERRE (malo 4-12)».
COMPUESTO = COMPUESTO.replace('_compuesto_v1', '_compuesto_v2')

SUAVE = 3            # cuadros de mezcla en un corte sin cambio de plano

ITEMS = [
    ('lt01', 'lt', 185.00, 193.00, PROFE),
]
