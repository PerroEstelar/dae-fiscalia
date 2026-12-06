# -*- coding: utf-8 -*-
r"""Gerencia judicial · bienvenida al curso **v2** (5 dic 2026): la lista de edición (EDL) que arma la fuente editada.

La v1 (27 nov) salió de `plan_gjci.py`: la grabación recortada con 18 cortes. La revisión de la DAE (5 dic) pidió
14 ajustes, y para varios hacen falta cosas que un corte no da (otra toma del mismo profe, cartones a pantalla
completa, voz clonada). Por eso la v2 se arma en dos pasos:

1. `gjci2_editar.py` arma con esta EDL **la fuente editada** (`01 VIDEO/gj_curso_inicio_edit_v2.mp4`, 30 c/s, el
   video entero sin recortar y el audio ya parchado): pieza por pieza, cada una de su archivo.
2. `plan_gjci2.py` la compone como siempre (`ic_pieza`): sus `TRAMOS` son contiguos (ya no hay cortes) y solo dicen
   la ventana de cada pieza (entero o cerrado).

Cada pieza: `v` es la fuente (`S` = la grabación de la bienvenida, `X3` = la misma con otro decodificador, para una
pieza fuera de orden; `U3`/`U4` = el inicio de la U3 / U4, en segundos de VIDEO 3; `CARD` = un cartón a pantalla
completa), `a`-`b` el tramo en segundos de su fuente, `w` la ventana (E entero, C cerrado). El audio de cada pieza
es el de su fuente desde `a` exacto (al cuadro le falta o sobra menos de medio cuadro) y dura lo mismo que el video.
Los cartones a pantalla completa llevan el audio de `S` (tapan un congelado de la grabación) o la voz clonada.

**Qué corrige** (minutos de la v1; revisión del 5 dic):
- 1:07 «despacho o oficina» → «despacho u oficina»: la «o» fundida se cambia por la «u o» del propio profe en «un
  lado u otro» (parche de audio, mismo largo).
- 5:00 «En este curso, entraremos-- entendemos»: sale «entraremos».
- 6:11 la misión: el profe leyó otra redacción. Cartón a pantalla completa con la misión literal (Portafolio de
  Servicios 2025 de la FGN, pág. 4), leída con su voz clonada (Sebastián eligió el clon, 5 dic).
- 7:25 «esa estrategia dese-- deje»: sale «dese».
- 9:30 la grabación se congela 3,1 s (574,2 a 577,3 de la fuente) y el audio se pierde 2 s: falta «dirigir
  estratégicamente». Cartón a pantalla completa con la competencia general literal del diseño del curso, leída con
  la voz clonada desde «dirigir…» (también arregla 9:46: «todo ello» y «enfoques diferencial y restaurativo»).
- 12:17 «la fiscalí-- la Fiscalía»: sale «la fiscalí».
- 15:02 «para las conversaciones, para las conversaciones difíciles»: sale la primera.
- 15:59 no anuncia la unidad 3: entra «La tercera unidad» (dicho por él 20 s después) antes de «Gestión de servicios…».
- 16:17 «Esta sensación es un problema de esfuerzo» (falta el «no»): la frase sale del inicio de la U3, donde la dice
  bien (mismo día, misma ropa), en plano cerrado.
- 17:44 «La cuarta unidad…» se oía como el final del párrafo anterior: cartones de unidad en las cuatro unidades.
- 17:57 «depende de la policía, que la-- de que la policía judicial»: el párrafo entero («Ningún despacho… no pueden
  entregarse») sale del inicio de la U4, donde lo dice limpio.
- 19:18 «experie-- experiencial»: sale «experie».
- 21:46 «…tres y cuatro, donde una evaluación integradora…»: sale «donde», y un cartón con las evaluaciones de la ficha.
- Fuera de la lista: otros tres congelados de 3,5 s (18:30, 22:28 y 22:37 de la v1) se tapan con cartones a pantalla
  completa de lo que el profe está diciendo; «discreción funcional» → «dirección funcional» con su propia voz (dice
  «la dirección funcional» en la misma bienvenida); «sin sis-- sustituir» → «sin sustituir».
"""
FQ = 30
OFF_U3 = 20101          # VIDEO 3, cuadro donde empieza gj_u3i_fuente / recortado
OFF_U4 = 31032          # VIDEO 3, cuadro donde empieza gj_u4i_fuente / recortado

# la voz clonada (gjci2_voz.py): tomas elegidas y su largo en s
CLON = {'mision': ('mision_k3.mp3', 30.093), 'competencia': ('competencia_k1.mp3', 22.013)}


def S(a, b, w='E'):
    return {'v': 'S', 'a': a, 'b': b, 'w': w}


PIEZAS = [
    S(265 / 30, 7339 / 30), S(7582 / 30, 7688 / 30, 'C'), S(7688 / 30, 8463 / 30), S(8497 / 30, 8610 / 30, 'C'),
    S(8610 / 30, 302.55),
    S(303.43, 305.25, 'C'),                     # sale «entraremos--»
    S(305.25, 371.70),
    {'v': 'CARD', 'card': 'mision', 'audio': 'clon', 'lead': 0.40, 'tail': 0.50, 'w': 'E'},
    S(392.40, 12029 / 30),
    S(12056 / 30, 12172 / 30, 'C'),
    S(12172 / 30, 447.79),
    S(448.31, 449.11, 'C'),                     # sale «dese--»
    S(449.11, 573.85),
    {'v': 'CARD', 'card': 'competencia', 'audio': 'clon', 'lead': 0.30, 'tail': 0.45, 'w': 'E'},
    S(600.15, 18647 / 30),
    S(18868 / 30, 19014 / 30, 'C'),
    S(19014 / 30, 746.335),
    S(746.875, 749.38, 'C'),                    # sale «la fiscalí--»
    S(749.38, 25188 / 30),
    S(25253 / 30, 25334 / 30, 'C'),
    S(25334 / 30, 27320 / 30),
    S(27361 / 30, 914.05, 'C'),
    S(915.43, 963.65),                          # sale «para las conversaciones,»
    S(964.00, 965.57, 'C'),                     # sale «sis--»
    S(965.57, 29038 / 30),
    S(29084 / 30, 973.40, 'C'),
    {'v': 'X3', 'a': 995.20, 'b': 996.40, 'w': 'E'},   # «La tercera unidad»
    S(973.70, 978.70, 'C'),                     # «Gestión de servicios, de planeación y seguimiento.»
    S(978.70, 991.25),
    {'v': 'U3', 'a': 696.05, 'b': 700.42, 'w': 'C'},   # «Esta sensación no es un problema de esfuerzo…»
    S(995.20, 1082.95),
    {'v': 'U4', 'a': 1040.25, 'b': 1057.45, 'w': 'C'},  # «Ningún despacho… no pueden entregarse.»
    {'v': 'CARD', 'card': 'circulos', 'audio': 'S', 'a': 1106.60, 'b': 1134.60, 'w': 'E'},
    S(1134.60, 34559 / 30),
    S(34597 / 30, 34716 / 30, 'C'),
    S(34716 / 30, 1178.80),
    S(1179.66, 1180.87, 'C'),                   # sale «experie-»
    S(1180.87, 35698 / 30),
    S(35713 / 30, 35871 / 30, 'C'),
    S(35871 / 30, 37020 / 30),
    S(37292 / 30, 37401 / 30, 'C'),
    S(37401 / 30, 37502 / 30),
    S(37521 / 30, 37609 / 30, 'C'),
    S(37609 / 30, 39152 / 30),
    S(39313 / 30, 39402 / 30, 'C'),
    S(39402 / 30, 39806 / 30),
    S(40067 / 30, 40165 / 30, 'C'),
    S(40165 / 30, 1355.60),
    S(1355.97, 1362.60, 'C'),                   # sale «donde»
    S(1362.60, 40952 / 30),
    S(41000 / 30, 41033 / 30, 'C'),
    S(41070 / 30, 1381.20),
    {'v': 'CARD', 'card': 'recursos', 'audio': 'S', 'a': 1381.20, 'b': 1408.30, 'w': 'E'},
    S(1408.30, 44096 / 30),
    S(44114 / 30, 1471.37, 'C'),
    S(1471.37, 44774 / 30),
]

# parches de audio en S (mismo largo): (inicio, fin) del blanco ← (inicio, fin) del donante, en segundos de S
PARCHES = [
    {'blanco': (59.60, 59.81), 'donante': (970.975, 971.185), 'nota': 'despacho «o» oficina -> «u o» de «lado u otro»'},
    {'blanco': (1144.25, 1145.57), 'donante': (1116.17, 1117.30), 'nota': 'discreción funcional -> dirección funcional',
     'estirar': True},
]
SALA = (299.45, 301.60)       # tono de sala para la voz clonada (pausa limpia de S, -69 dBFS)
CLON_GANANCIA_DB = {'mision': -3.9, 'competencia': -4.5}   # al nivel de habla del profe (mediana, -28,6 dB)

CARDS = {
    'mision': {
        'titulo': 'Misión de la Fiscalía General de la Nación',
        'texto': ('La Fiscalía General de la Nación garantiza el derecho al acceso a la justicia de los habitantes del '
                  'territorio nacional, por medio de la investigación de las conductas punibles, el ejercicio de la '
                  'acción penal y de la acción de extinción del derecho de dominio, en el marco del debido proceso. '
                  'Así mismo, protege los derechos a la verdad y a la reparación de las víctimas de los delitos y '
                  'participa activamente en el diseño y la ejecución de la política criminal del Estado.')},
    'competencia': {
        'titulo': 'Competencia general del curso',
        'texto': ('Dirige estratégicamente su dependencia a partir de la toma de decisiones basada en información '
                  'oportuna, la gestión de equipos y recursos orientada a resultados y la articulación con otras '
                  'instancias de la entidad y del Estado, todo ello en coherencia con los lineamientos de la Fiscalía '
                  'General de la Nación y con los principios de los enfoques diferencial y restaurativo.')},
    'circulos': {
        'titulo': 'La cuarta unidad recorre cuatro círculos',
        'items': [(1108.75, 'La coordinación con otras direcciones de la Fiscalía.'),
                  (1111.95, 'La articulación con la Policía Judicial y la Rama Judicial, con los límites de la '
                            'dirección funcional y de la independencia judicial.'),
                  (1119.90, 'La relación con alcaldes, gobernadores y espacios territoriales de seguridad, desde la '
                            'gobernanza multinivel.'),
                  (1127.30, 'La vocería institucional en situaciones de alta visibilidad, con respeto por la reserva de '
                            'la actuación penal.')]},
    'recursos': {
        'titulo': 'Cada unidad incluye',
        'items': [(1383.15, 'Una actividad de acompañamiento dirigido.'),
                  (1385.80, 'Actividades y productos de aprendizaje.'),
                  (1388.35, 'Recursos académicos y referencias bibliográficas.'),
                  (1391.55, 'Fichas, plantillas y rúbricas para utilizar en su despacho.')],
        'nota': (1397.15, 'El glosario está organizado por unidad, con la fuente normativa, jurisprudencial o doctrinal '
                          'de cada término.')},
}


def cuadros(p):
    """(cuadro inicial en su archivo, cuántos cuadros) de una pieza."""
    if p['v'] == 'CARD':
        if p['audio'] == 'clon':
            return 0, int(round((p['lead'] + CLON[p['card']][1] + p['tail']) * FQ))
        return 0, int(round((p['b'] - p['a']) * FQ))
    off = {'S': 0, 'X3': 0, 'U3': OFF_U3, 'U4': OFF_U4}[p['v']]
    return int(round(p['a'] * FQ)) - off, int(round((p['b'] - p['a']) * FQ))


def tabla():
    """Cada pieza con su cuadro de inicio en la fuente editada (`e0`) y su largo (`n`)."""
    e, out = 0, []
    for p in PIEZAS:
        f0, n = cuadros(p)
        q = dict(p, f0=f0, n=n, e0=e)
        out.append(q)
        e += n
    return out


def a_editado(t):
    """Segundos de S → segundos de la fuente editada (solo piezas de S, no X3)."""
    for q in tabla():
        if q['v'] == 'S' and q['a'] - 1e-6 <= t <= q['b'] + 1e-6:
            return (q['e0'] + int(round(t * FQ)) - q['f0']) / FQ
    raise ValueError('%.2f no está en ninguna pieza de S' % t)


def tramos():
    """Los TRAMOS del plan: contiguos, en cuadros de la fuente editada, con la ventana."""
    return [(q['e0'], q['e0'] + q['n'], q['w']) for q in tabla()]


if __name__ == '__main__':
    tot = 0
    for i, q in enumerate(tabla()):
        print('%2d %-4s %-12s f0 %6d n %5d  e0 %6d  %s' % (i, q['v'], q.get('card', ''), q['f0'], q['n'], q['e0'], q['w']))
        tot = q['e0'] + q['n']
    print('total %d cuadros = %.1f s' % (tot, tot / FQ))
