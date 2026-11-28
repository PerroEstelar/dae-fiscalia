# -*- coding: utf-8 -*-
r"""Base de los videos de profe de «Estándares interamericanos de investigación de graves violaciones a los derechos
humanos» (Prioridad 03, 28 nov 2026). **Entrega provisional** (intro, cartón de título, lower third, cartón de cierre
y outro; el cuerpo sin gráficos: `ITEMS` lleva solo el lower third).

**Pedido.** Sebastián (28 nov): rehacer con HeyGen todos los videos de profe del curso (inicio del curso, inicio y
cierre de cada unidad y cierre del curso) a partir de lo que el profe grabó, con su avatar y su voz clonada (con
autorización del profe), y pasarlos a nuestro estándar de profe a cámara con gráfica provisional. «Debemos ser muy
calculadores y ahorrativos.»

**La fuente es HeyGen, no una grabación.** Las grabaciones del profe Miguel Antonio Morón Campos (`VIDEOS PROFE/*.mp4`,
webcam, sin calidad para publicar) se transcribieron (Scribe), se limpiaron (`_HEYGEN/02 GUIONES`, cambios en
`_HEYGEN/CAMBIOS.md`) y se le pidieron a HeyGen por texto: look «Photo Avatar» del avatar «Profe» (ya trae el fondo de la
Fiscalía, `FONDO 4 V2`, con el panel de logos arriba a la izquierda), voz clonada «profe», movimiento Natural, expresión
Neutral, velocidad por defecto, 1080p. HeyGen admite 5.000 caracteres por video (~4:30): los guiones más largos van en
partes (`_HEYGEN/REGISTRO_PARTES.csv`) y se pegan en `01 VIDEO/<nombre>_fuente.mp4`; en cada unión el plan pone un
tramo en plano cerrado (`CERRADO`), como en los cortes de los otros profes.

**No hay recorte.** El render de HeyGen ya es el profe sobre el fondo: la `ORIGINAL` del plan es la fuente tal cual.

**Audio.** Voz sintética limpia: sin la cadena v2 de los profes (pensada para webcam); solo un pasa-altos y el loudnorm a
−16 LUFS / −3 dBTP.

**Cartón de título.** El nombre del curso en tres renglones; debajo, «Introducción al curso», «Cierre del curso»,
«Unidad n. Introducción» o «Unidad n. Cierre» (como Trata: los nombres de las unidades no entran con el del curso).

**Lower third.** «Miguel Antonio Morón Campos · Abogado; magíster en Conflicto Social y Construcción de Paz. Profesor de
la Universidad Nacional», con lo que él dice de sí en la bienvenida. Falta confirmar si va «Autor experto del curso».

**Dónde.** `E:\DAE MASTER\PRIORIDAD 03\CURSO - ESTANDARES INTERAMERICANOS\VIDEOS\VIDEOS PROFE\<CURSO|UNIDAD n>\<INICIO|CIERRE>`
(`01 VIDEO`, `02 CARTONES`, `05 EXPORTS`, `10 TIMELINE SEBASTIAN`). Temporales en `D:\DAE\_tmp\ei_p\`.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'herramientas',
                                'cartones'))
import balanceo as B  # noqa: E402

CLIP0 = 409
FPS = 24000 / 1001
ANTE, TIT, CUE, SUELTA = 29, 46, 37, 54
GAP_TIT, GAP_CUE, GAP_ANTE = 28, 12, 16

CURSO_DISCO = 'E:/DAE MASTER/PRIORIDAD 03/CURSO - ESTANDARES INTERAMERICANOS'
RAIZ = CURSO_DISCO + '/VIDEOS/VIDEOS PROFE'
HEYGEN = RAIZ + '/_HEYGEN'
BIN_CURSO = ['PRIORIDAD 03', 'CURSO - ESTANDARES INTERAMERICANOS', 'VIDEOS', 'VIDEOS PROFE']
MASTERS = 'D:/DAE/_masters_archivo/PRIORIDAD 03/CURSO - ESTANDARES INTERAMERICANOS/VIDEOS PROFE'
AE_DIR = RAIZ + '/00 MOTION GRAPHICS'
AEP = AE_DIR + '/EI_profe_mg.aep'            # no existe: la entrega provisional no lleva motion graphics
ICONOS = AE_DIR + '/iconos'
NOMBRE_CURSO = 'Estándares interamericanos de investigación de graves violaciones a los derechos humanos'
CURSO_LINEAS = ['Estándares interamericanos de', 'investigación de graves violaciones', 'a los derechos humanos']
TITULO_BASE = None
XY, VENTANA = (0, 0), (1920, 1080)
CERRADO = (0, 0, 1728, 972)                  # plano cerrado: deja entero el panel de logos (x 54–780, y 38–171)
ANCHO = 470
LT = (44, 560)
LT_TOP = 800                                 # cima del lower third: con el nombre en dos renglones, sin esto baja a y=1090
AUDIO_META = 'I=-16:TP=-3:LRA=7'
AUDIO_CADENA = 'highpass=f=60'
MATRIZ_FUENTE = 'bt709'
PRESET_ENTREGA = 'medium'
PROFE = ('Miguel Antonio\nMorón Campos',
         'Abogado; magíster en Conflicto Social y Construcción de Paz. Profesor de la Universidad Nacional')
UNIDADES = {
    1: 'El deber de investigar graves violaciones a los derechos humanos',
    2: 'El mandato de debida diligencia en las investigaciones penales por graves violaciones a los derechos humanos',
    3: 'Principio de exhaustividad, investigación de contexto, estrategias de judicialización y calificación '
       'jurídica de los hechos',
    4: 'Estándares especializados de investigación y prueba según la naturaleza de la grave violación a los derechos '
       'humanos',
    5: 'Participación, protección e interacción con víctimas y testigos en investigaciones por graves violaciones a '
       'los derechos humanos'}
PIEZAS = {'INICIO': 'Introducción', 'CIERRE': 'Cierre'}


def armar(nombre, carpeta, sub, linea, export, prefijo, tramos, fq):
    """Constantes de un plan. `nombre`: la fuente es `01 VIDEO/<nombre>_fuente.mp4` (el render de HeyGen, o sus
    partes pegadas); `tramos`, lo que entra en segundos de la fuente: [(t0, t1)] o [(t0, t1, ventana)]. `fq`, los
    cuadros por segundo del render."""
    r = RAIZ + '/' + carpeta
    tr = [(t[0], t[1], t[2] if len(t) > 2 else None) for t in tramos]

    def cuadro(t):
        """Segundos de la fuente → cuadro de la línea, descontando los cortes."""
        acum = 0.0
        for a, b, _w in tr:
            if a - 1e-6 <= t <= b + 1e-6:
                return CLIP0 + int(round((acum + t - a) * FPS))
            acum += b - a
        raise ValueError('%.2f cae fuera de los tramos' % t)

    fuente = r + '/01 VIDEO/' + nombre + '_fuente.mp4'
    return dict(
        R=r, BIN=BIN_CURSO + [carpeta.replace('/', ' - ')],
        ORIGINAL=fuente, FUENTE_CRUDA=fuente,
        COMPUESTO=r + '/01 VIDEO/%s_compuesto_v1.mp4' % prefijo,
        TITULO=r + '/02 CARTONES/carton titulo %s.mp4' % prefijo.lower(), SUB=sub, NOMBRE_LINEA=linea,
        EXPORT=export + '-v%d', PREFIJO=prefijo, TMP='D:/DAE/_tmp/ei_p/' + prefijo.lower(),
        TRAMOS=tr, T0=tr[0][0], T1=tr[-1][1], cuadro=cuadro, MASTER_DIR=MASTERS + '/' + carpeta,
        FPS_FUENTE=fq, FPS_COMPUESTO=str(fq), POR_TIEMPO=False)


def armar_curso(pieza, tramos, fq):
    """Inicio ('INICIO') o cierre ('CIERRE') del curso."""
    sub = 'Introducción al curso' if pieza == 'INICIO' else 'Cierre del curso'
    return armar('ei_curso_' + pieza.lower(), 'CURSO/' + pieza, sub, 'EI - CURSO - ' + pieza,
                 'estandaresinteramericanos - CURSO - ' + pieza, 'EIC' + pieza[0], tramos, fq)


def armar_unidad(u, pieza, tramos, fq):
    """Inicio o cierre de una unidad: línea «EI - Un - INICIO», entrega «estandaresinteramericanos - Un - INICIO»."""
    return armar('ei_u%d%s' % (u, pieza[0].lower()), 'UNIDAD %d/%s' % (u, pieza),
                 'Unidad %d. %s' % (u, PIEZAS[pieza]), 'EI - U%d - %s' % (u, pieza),
                 'estandaresinteramericanos - U%d - %s' % (u, pieza), 'EIU%d%s' % (u, pieza[0]), tramos, fq)


def _p(texto, peso, px, gap):
    return B.piezas(texto, peso, px, gap, ANCHO)


def cita(t):
    return _p(t, 'bold', TIT, 0) if len(t) <= 78 else _p(t, 'med', CUE, 0)


def c_tit(titulo, cuerpo):
    return _p(titulo, 'bold', TIT, 0) + _p(cuerpo, 'med', CUE, GAP_TIT)


def lista(titulo, *filas):
    return {'titulo': titulo, 'filas': list(filas)}
