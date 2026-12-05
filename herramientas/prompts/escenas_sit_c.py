# -*- coding: utf-8 -*-
r"""SITUACION C «El plazo de 24 horas» · v3 (4 dic 2026).

CINCO ESCENAS
    1. el almacen de insumos (r01)
    2. el trayecto por la periferia y la interceptacion en silueta (r02-r05)
    3. la casa: la esposa y la llamada de las 16:30 (r06-r08)
    4. el pueblo: los rumores (r09)
    5. la oficina de atencion de denuncias: el servidor (r10 en adelante)

POR QUE HAY UNA v3
    La Fiscalia aprobo otro cierre para la C (lo mando Sebastian el 4 dic
    2026). La v2 era verbatim del documento «16 situaciones» del Drive, que
    terminaba en un analista que DUDA entre desaparicion forzada (Art. 165) y
    secuestro extorsivo (Art. 169), y la imagen lo contaba con dos carpetas
    grises iguales y una mano entre ellas, sin rostro. El texto aprobado ya no
    dice eso: el servidor responsable de la atencion y gestion de la denuncia
    IDENTIFICA elementos de secuestro extorsivo, ADVIERTE que la
    interceptacion, la privacion de la libertad y el paradero desconocido
    piden una valoracion integral, y de ahi la busqueda inmediata, la
    documentacion y la articulacion con las dependencias competentes.

    r01 a r09 no cambian: el texto de c01 a c06 es el mismo palabra por
    palabra, y las placas, los detalles, el movimiento y los cartones de esa
    parte se quedan. Sale todo lo del analista (r10 dos carpetas, r11 el
    analista de espaldas, el detalle de la mano entre carpetas y los dos
    cartones de los articulos).

EL SERVIDOR LLEVA ROSTRO, Y POR QUE
    La regla de la serie era que una decision equivocada -o una duda que
    empuja la respuesta- no cae sobre un rostro. Este servidor no decide mal
    ni duda: identifica, advierte y activa. Va con cara, atento y sereno, sin
    sonrisa y sin drama, y en gris como toda la institucion. Su primera placa
    (r10) va sin carton encima, como la presentacion de cada protagonista.

COMPONER CONTRA EL CARTON
    Casi todo el cierre va con carton (texto a la izquierda, x 13-77 %, y
    41-60 %): el servidor y lo que hace van en la MITAD DERECHA del cuadro,
    la izquierda es pared o ventana en penumbra.

EL DETALLE DE LAS PRENDAS
    El hombre de la llamada describe la ropa de Fernando como prueba de
    supervivencia. Fernando es el unico con color en esta pieza -su chaleco
    mostaza-: el espectador ya vio en r01-r03 exactamente lo que describe el
    hombre, y eso es lo que hace que la llamada pese.
"""

R = {}

R[1] = (233, 'dia', ('fernando',), None, False, False, '''
Medium-wide shot inside a small agricultural supply shop in a Colombian town,
the camera at standing eye level and perfectly level.

%(fernando)s stands behind a plain wooden counter, setting down a small plain
paper sack of seed in front of a farmer in a plain grey shirt and rubber boots
seen in three-quarter back view. Fernando is CORDIAL AND BUSY: a short smile,
already reaching for the next thing.

Behind him, plain shelves stacked with PLAIN UNMARKED SACKS, plain plastic
containers and farm hand tools -hoes, rakes, a coil of rope, a plain
watering can-.
No brand, no label, no logo, no lettering, no price tag anywhere.

Ordinary daylight from the open street door, one dominant direction.
''')

R[2] = (133, 'dia', ('fernando',), None, False, True, '''
Wide shot of the outskirts of a small Colombian town in the early afternoon,
the camera at standing eye level and perfectly level: the last low houses, a
plain wall, an unpaved shoulder, the road leading out toward open country.

A plain grey family car drives along the road toward the camera's left, in
the middle distance. Through the side window %(fernando)s is just readable
at the wheel, small in the frame, his mustard vest the only colour.

The car has no logo, no badge and no number plate visible.

Bright early-afternoon daylight from one dominant direction, short shadows.
''')

R[3] = (196, 'dia', ('fernando',), None, False, False, '''
Medium close shot of %(fernando)s driving, seen through the open driver's
window from outside the car, the camera at his eye level and perfectly
level.

His left forearm rests on the window frame, his right hand on the wheel. He is
UNHURRIED: looking ahead at the road with the faint absent look of someone on
a route he drives every week.

Beyond him, through the far window, a blur of painted plain pasture and fence.
Bright daylight from one dominant direction.
''')

R[4] = (163, 'contraluz', (), False, True, True, '''
Wide shot of an unpaved road at the edge of town with the sun low behind the
scene, the camera at standing eye level and perfectly level.

A plain grey family car stands stopped at an angle on the road, its driver's
door open. A few metres ahead of it a plain motorcycle stands on its stand,
and TWO STANDING SILHOUETTES are beside the motorcycle, still, seen as solid
dark shapes against the bright sky. Further down the road, a PLAIN CLOSED BOX
TRUCK waits with its rear doors shut.

The silhouettes are only shapes: no faces, no features, nothing in their
hands. Nobody is inside or beside the car.

The bright low sky behind is the only light; everything nearer reads as
silhouette and edge.
''')

R[5] = (163, 'dia', (), False, False, True, '''
Very wide shot of a long unpaved road crossing flat open country, the camera
at standing eye level and perfectly level.

A PLAIN CLOSED BOX TRUCK is small in the far distance, driving away along the
road, a low trail of dust hanging behind it. No lettering, no logo, no plate.

THERE IS NOBODY ELSE IN THE FRAME and nothing on the road between the camera
and the truck.

Ordinary daylight from one dominant direction; the far horizon dissolves into
a soft haze.
''')

R[6] = (240, 'dia', ('esposafernando',), False, False, False, '''
Medium shot of a plain sitting room in a town house in the afternoon, the
camera at standing eye level and perfectly level.

%(esposafernando)s stands in the middle of the room with a plain phone held
to her ear, her other arm folded tight across her waist. She has just heard
the first words: FROZEN, eyes wide and fixed on the floor, the body very
still.

Plain furniture, a plain table with a cloth, a window with a simple metal
frame. Ordinary afternoon daylight from that window, one dominant direction.
''')

R[7] = (206, 'contraluz', ('esposafernando',), False, False, False, '''
Close shot of %(esposafernando)s, the phone at her ear, the camera at her eye
level and perfectly level, her face and shoulders filling most of the frame.

She is LISTENING TO SOMETHING UNBEARABLE and holding still to hear every word:
eyes closed, brow drawn, lips pressed, her free hand flat against her
collarbone.

The window behind her is the only bright thing in the frame; her face is in
soft shadow with one clean edge of light.
''')

R[8] = (260, 'contraluz', (), False, False, True, '''
Wide shot of a lonely spot in open country at the end of an unpaved track:
a single large tree beside a plain wooden fence post and a cattle gate, the
camera at standing eye level and perfectly level.

THERE IS NOBODY IN THE FRAME: no figure, no vehicle, no package, nothing
left on the ground.

The low sky behind the tree is the only bright thing; the tree and the gate
read as silhouette and edge.

What the camera asserts: a place chosen because nobody is there.
''')

R[9] = (236, 'dia', ('vecinos',), False, False, True, '''
Medium-wide shot of a town street corner, the camera at standing eye level and
perfectly level.

%(vecinos)s stand together in the shade of a shop doorway, talking low, heads
inclined toward each other. The older man glances sideways down the street.
They are UNEASY AND CURIOUS: the posture of people repeating something they
have only heard.

Plain painted walls, a plain metal shutter half down. Ordinary daylight from
one dominant direction lays a bright plane across the street.
''')

R[10] = (223, 'dia', ('servidoratencion',), False, False, False, '''
Medium shot of a small plain office for receiving reports in a Colombian
municipal building, the camera at seated eye level and perfectly level.

%(servidoratencion)s sits at a plain grey desk in the RIGHT HALF of the
frame, reading a short stack of plain printed pages that he holds in both
hands, a plain pen held between two fingers of his right hand. He is
ATTENTIVE AND STEADY: eyes down on the page, brow slightly drawn, reading it
to the end. His mouth is closed.

On the desk: a plain desk phone, a plain monitor seen from the side, a plain
grey folder. The LEFT HALF of the frame is a plain wall and the edge of a
plain metal filing cabinet in soft shadow, with nothing in it that draws the
eye.

Ordinary daylight from a window out of frame on the right, one dominant
direction.
''')

R[11] = (124, 'dia', ('servidoratencion',), False, False, False, '''
Close shot of %(servidoratencion)s, head and shoulders, the camera at his eye
level and perfectly level, his head in the RIGHT HALF of the frame.

He has just lifted his eyes from the page he holds low in his hand:
CONCENTRATED, weighing what he has read, lips closed, his gaze level and
directed toward the left edge of the frame, past the camera, never into it.

Behind him, the plain office wall in soft light, out of focus as a flat
painted plane. Ordinary daylight from one dominant direction lays one clean
light side on his face.
''')

R[12] = (292, 'dia', ('servidoratencion',), False, False, False, '''
Medium-wide shot of the same small office, the camera at standing eye level
and perfectly level.

%(servidoratencion)s stands at his desk in the RIGHT HALF of the frame,
leaning slightly forward with both hands resting flat on the desk, looking
down over FOUR plain printed pages laid side by side in one row in front of
him, taking all of them in together. He is DELIBERATE AND CALM. The pages
carry only plain flat grey bars.

The LEFT part of the frame: a plain window with a simple metal frame and
plain glass, its light falling across the floor; nothing else.

Ordinary daylight from that window, one dominant direction.
''')

R[13] = (139, 'dia', ('servidoratencion',), False, False, False, '''
Medium shot of %(servidoratencion)s seated at his plain grey desk in the
RIGHT HALF of the frame, the camera at seated eye level and perfectly level.

He holds the receiver of the plain desk phone to his ear with his left hand
while the fingers of his right hand rest on the keyboard in front of the
plain monitor. He is SPEAKING, mid-sentence, focused and unhurried, his eyes
on the monitor. A plain grey folder lies open beside the keyboard.

The LEFT HALF of the frame is the plain office wall in soft shadow.
Ordinary daylight from a window out of frame on the right, one dominant
direction.
''')

R[14] = (294, 'dia', ('servidoratencion', 'colegas'), False, False, False, '''
Wide shot of a plain meeting room in the same building, the camera at
standing eye level and perfectly level, the people SMALL in the frame.

ALL THREE PEOPLE ARE GROUPED IN THE RIGHT THIRD OF THE FRAME, around the far
end of a plain grey table: %(servidoratencion)s stands and sets an open plain
grey folder down on the table in front of %(colegas)s, who are seated: the
woman already has one hand on the top page and is reading it, the man leans
in toward the folder. They are WORKING TOGETHER: professional, engaged,
nobody smiling broadly and nobody looking at the camera.

The LEFT TWO THIRDS of the frame hold no person: the near, empty end of the
table, a plain wall and a plain window with a simple metal frame. Ordinary
daylight from that window, one dominant direction, lays a light plane across
the floor and the wall.
''')

NOMBRE = {1: 'el_almacen', 2: 'la_periferia', 3: 'fernando_al_volante',
          4: 'dos_siluetas', 5: 'el_camion_cerrado', 6: 'la_esposa',
          7: 'la_llamada', 8: 'el_punto_rural', 9: 'los_rumores',
          10: 'el_servidor_lee', 11: 'el_servidor_pp',
          12: 'la_valoracion_integral', 13: 'la_activacion',
          14: 'la_articulacion'}

CON_PERSONA = {1, 2, 3, 4, 6, 7, 9, 10, 11, 12, 13, 14}
SILUETAS = {4}
CARTONES = {7, 11, 12, 13, 14}
TOPE_SIN_GENTE = 3
TOTAL = 3552 - (182 + 119 + 48 + 119 + 182)

DET = {
 (1, 'el_saco_en_el_mostrador'): dict(cuadros=90, entra=80, registro='dia',
     escena='Close shot of a man\'s hand setting a small plain paper sack of '
            'seed down on a worn wooden counter.',
     gesto='The hand sets the sack down and pats it once, flat.'),
 (6, 'los_nudillos_en_el_telefono'): dict(cuadros=90, entra=70,
     registro='dia',
     escena='Extreme close shot of a woman\'s hand gripping a plain phone '
            'against her ear, knuckles and fingers visible.',
     gesto='The fingers tighten on the phone; nothing else moves.'),
 (10, 'el_subrayado'): dict(cuadros=90, entra=133, registro='dia',
     escena='Close shot of a man\'s right hand in a plain light grey cuff '
            'holding a plain pen, its tip resting on a plain printed page '
            'that lies on a plain grey desk; the lines on the page are plain '
            'flat grey bars with no readable character.',
     gesto='The pen draws one short straight line under one grey bar and '
           'lifts off the page.'),
}

BROLL = {
 'el_reloj_de_la_cocina': ('dia', 'Close shot of a plain round kitchen wall '
                           'clock with tick marks and no numbers above a '
                           'plain table.'),
 'el_almacen_cerrado': ('contraluz', 'The agricultural shop seen from the '
                        'street at dusk, its plain metal shutter down.'),
}

MOV = {
 5: 'el camion se aleja y el polvo queda suspendido',
 8: 'las hojas del arbol se mueven con el viento',
}


def comprobar():
    fallos = []
    tot = sum(v[0] for v in R.values())
    if sorted(R) != list(range(1, len(NOMBRE) + 1)):
        fallos.append('faltan ranuras')
    if tot != TOTAL:
        fallos.append('los cuadros suman %d y la rejilla dice %d' % (tot, TOTAL))
    racha = mejor = 0
    for i in sorted(R):
        racha = 0 if i in CON_PERSONA else racha + 1
        mejor = max(mejor, racha)
    if mejor > TOPE_SIN_GENTE:
        fallos.append('%d ranuras seguidas sin gente' % mejor)
    return fallos, tot, mejor
