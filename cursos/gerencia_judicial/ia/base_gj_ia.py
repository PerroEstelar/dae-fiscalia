# -*- coding: utf-8 -*-
r"""Base de los videos de profe de «Gerencia judicial» hechos con HeyGen (VIDEOS IA, 7 dic 2026). **Entrega
provisional** (intro, cartón de título, lower third, cartones de caja, cartón de cierre y outro), como Estándares
interamericanos (`base_ei_profe`).

**Pedido.** Sebastián (7 dic): rehacer los videos de profe de Gerencia judicial con el avatar «profe 2» de HeyGen
(voz «Profe 2»), con los guiones aprobados (doc «Gerencia judicial · guiones de los videos del profesor»), pasarlos
por la gráfica provisional y dejarlos en `VIDEOS IA`, con su `.srt`. Primero el inicio de la U1.

**Fuente: HeyGen.** Look «profe 2» (trae el fondo de la Fiscalía con el panel DAE/FISCALÍA), voz «Profe 2», Avatar 6
Standard, 1080p, sin Fast, gestos «No style», velocidad por defecto. No hay recorte: la `ORIGINAL` es la fuente tal cual.
Los renders se guardan en `VIDEOS IA/00 RENDERS HEYGEN`; los guiones, en `VIDEOS IA/00 GUIONES`.

**Audio.** Voz sintética limpia: pasa-altos y loudnorm a −16 LUFS / −3 dBTP.

**Cartón de título** como los de VIDEOS PROFE: «Gerencia judicial» y debajo «Unidad n. <nombre de la unidad>»,
«Introducción al curso» o «Cierre del curso». **Lower third** el mismo de VIDEOS PROFE.

**Dónde.** `E:\DAE MASTER\PRIORIDAD 2\CURSO - GERENCIA JUDICIAL\VIDEOS IA\<CURSO|UNIDAD n>\<INICIO|CIERRE>`
(`01 VIDEO`, `02 CARTONES`, `05 EXPORTS`). Temporales en `D:\DAE\_tmp\gj_ia\`. Entrega `-v3` (la v1/v2 son las del
profe grabado, en VIDEOS PROFE).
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

CURSO_DISCO = 'E:/DAE MASTER/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL'
RAIZ = CURSO_DISCO + '/VIDEOS IA'
HEYGEN = RAIZ + '/00 RENDERS HEYGEN'
BIN_CURSO = ['PRIORIDAD 2', 'CURSO - GERENCIA JUDICIAL', 'VIDEOS IA']
MASTERS = 'D:/DAE/_masters_archivo/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL/VIDEOS IA'
AE_DIR = RAIZ + '/00 MOTION GRAPHICS'
AEP = AE_DIR + '/GJ_ia_mg.aep'            # no existe: la entrega provisional no lleva motion graphics
ICONOS = AE_DIR + '/iconos'
NOMBRE_CURSO = 'Gerencia judicial'
CURSO_LINEAS = ['Gerencia judicial']
TITULO_BASE = None
XY, VENTANA = (0, 0), (1920, 1080)
CERRADO = (0, 0, 1728, 972)                  # plano cerrado: deja entero el panel de logos (x 54–780, y 38–171)
ANCHO = 470
LT = (44, 520)
LT_TOP = 800                                 # cima del lower third: con el nombre en dos renglones, sin esto baja a y=1090
AUDIO_META = 'I=-16:TP=-3:LRA=7'
AUDIO_CADENA = 'highpass=f=60'
MATRIZ_FUENTE = 'bt709'
PRESET_ENTREGA = 'medium'
PROFE = ('Jairo Ignacio\nAcosta Aristizábal',
         'Autor experto del curso. Jurista; fue juez de la República y procurador delegado en lo penal')
UNIDADES = {
    1: 'Contexto estratégico y política criminal',
    2: 'Liderazgo y gestión del talento humano',
    3: 'Gestión de servicios, planeación y seguimiento',
    4: 'Articulación interinstitucional y territorial'}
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
        EXPORT=export + '-v%d', PREFIJO=prefijo, TMP='D:/DAE/_tmp/gj_ia/' + prefijo.lower(),
        TRAMOS=tr, T0=tr[0][0], T1=tr[-1][1], cuadro=cuadro, MASTER_DIR=MASTERS + '/' + carpeta,
        FPS_FUENTE=fq, FPS_COMPUESTO=str(fq), POR_TIEMPO=False)


def armar_curso(pieza, tramos, fq):
    """Inicio ('INICIO') o cierre ('CIERRE') del curso."""
    sub = 'Introducción al curso' if pieza == 'INICIO' else 'Cierre del curso'
    return armar('gj_curso_' + pieza.lower(), 'CURSO/' + pieza, sub, 'GJ IA - CURSO - ' + pieza,
                 'gerenciajudicial - CURSO - ' + pieza, 'GJIAC' + pieza[0], tramos, fq)


def armar_unidad(u, pieza, tramos, fq):
    """Inicio o cierre de una unidad: línea «GJ IA - Un - INICIO», entrega «gerenciajudicial - Un - INICIO-v3» y el
    nombre de la unidad en el cartón de título, como en VIDEOS PROFE."""
    return armar('gj_u%d%s' % (u, pieza[0].lower()), 'UNIDAD %d/%s' % (u, pieza),
                 'Unidad %d. %s' % (u, UNIDADES[u]), 'GJ IA - U%d - %s' % (u, pieza),
                 'gerenciajudicial - U%d - %s' % (u, pieza), 'GJIAU%d%s' % (u, pieza[0]), tramos, fq)


def _p(texto, peso, px, gap):
    return B.piezas(texto, peso, px, gap, ANCHO)


def cita(t):
    return _p(t, 'bold', TIT, 0) if len(t) <= 78 else _p(t, 'med', CUE, 0)


def c_tit(titulo, cuerpo):
    return _p(titulo, 'bold', TIT, 0) + _p(cuerpo, 'med', CUE, GAP_TIT)


def lista(titulo, *filas):
    return {'titulo': titulo, 'filas': list(filas)}


def c_ante(ante, titulo):
    return _p(ante, 'med', ANTE, 0) + _p(titulo, 'bold', TIT, GAP_ANTE)

