# -*- coding: utf-8 -*-
r"""Base de los videos de profe de «Investigación del uso ilícito de criptoactivos» (Prioridad 3, 6 dic 2026).
**Entrega provisional.**

**Pedido.** Sebastián (6 dic): «tenemos otra tanda de videos de profe a cámara, debemos dejarlos listos con gráfica
provisional y todo lo que ello implica, incluido editar y componer tropiezos, errores, etc. (…) hay algunos videos que ya
tienen unos cartones de presentación: en ese caso no poner nuestro cartón de título del video, pero sí el intro y outro
de la Fiscalía en todos los casos; si tiene el nombre del profe ya graficado como lower third o algo por el estilo,
tampoco repetir». Carpeta de Drive «VIDEOS TODOS» (`10ykJh05qEIm00qlVsNe6k2nKWykOujt5`), nueve archivos; en disco,
`E:\DAE MASTER\PRIORIDAD 03\CURSO CRIPTOACTIVOS - VIDEOS PROFE\00 FUENTES` (con nombres cortos).

**Curso y autores** (vaciado «Vaciado_Curso_Investigación del uso ilícito de criptoactivos.docx», 1.1 y 1.5): «Investigación
del uso ilícito de criptoactivos»; autores Alejandro Gómez Jaramillo y Yefrin Alexis Garavito. Unidades (2.4): 1 Inicio de
la investigación, reconocimiento y preservación; 2 Ecosistema tecnológico y trazabilidad patrimonial; 3 Construcción
jurídica y estrategia de investigación; 4 Judicialización, prueba y litigación.

**Dos profes, dos tratamientos:**

- **Alejandro Gómez Jaramillo** (curso, U1 y U3): grabaciones de StreamYard, 1280×720 a 30 c/s, sin etiqueta de color
  (se mide BT.601: el ladrillo y el pasto del fondo cuadran con la foto del fondo decodificando como 601, no como 709).
  El fondo virtual es la foto aérea de la Fiscalía con el panel DAE/Fiscalía. Traen **la etiqueta azul de StreamYard
  con su nombre** abajo a la izquierda: es el nombre del profe ya graficado, así que **no lleva rótulo nuestro**. Sí
  lleva cartón de título y de cierre (no trae cartones). El logo «streamyard» de arriba a la derecha se tapa con la
  propia foto del fondo (`lote/parche_sy.py` y `lote/limpia_sy.py`): `00 FUENTES/<clave>_limpia.mp4` es la `ORIGINAL`.
  Cuadro entero (×1,5). El plano cerrado después de un corte es `CERRADO` (0, 0, 1152, 648): deja entero el panel de
  logos; la etiqueta queda fuera mientras dura.
  Él mismo avisa al principio del archivo del curso: «yo cometí algunos errores, paré y volví a empezar». En la U1 y la
  U3 (inicio y cierre) hay una toma abandonada («Uno, dos, tres. Vamos a volverlo a hacer», «Otra vez. Vamos a
  comenzar», «No, vamos a volver a hacerlo», «no, otra vez») y después la toma completa: **entra solo la toma que él
  rehízo**, entera.
- **Yefrin Garavito** (U2 y U4): videos que editó él mismo (1920×1080 a 25 c/s, BT.709), con su cartón de presentación
  al empezar, sus rótulos («Docente · Ing. Yefrin Garavito Navarro»), sus láminas y un cartón o lámina al final. Como en
  Delitos informáticos, la franja de la videollamada con su nombre («Yefrin Alexis Garavito Navarro», abajo a la
  izquierda, y ≥ 1056) queda fuera con la ventana 1872×1053 desde (24, 0). **Sin cartón de título ni de cierre nuestros
  (`SIN_TITULO`) y sin rótulo**: intro FGN, su video entero y outro FGN.

**Dónde.** `E:\DAE MASTER\PRIORIDAD 03\CURSO CRIPTOACTIVOS - VIDEOS PROFE\<CURSO|UNIDAD n>\<INICIO|CIERRE>`; los tramos de
cada plan van en segundos de la fuente.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'herramientas',
                                'cartones'))
import balanceo as B  # noqa: E402,F401

FPS = 24000 / 1001
ANTE, TIT, CUE, SUELTA = 29, 46, 37, 54
GAP_TIT, GAP_CUE, GAP_ANTE = 28, 12, 16

RAIZ = 'E:/DAE MASTER/PRIORIDAD 03/CURSO CRIPTOACTIVOS - VIDEOS PROFE'
FUENTES = RAIZ + '/00 FUENTES/'
BIN_CURSO = ['PRIORIDAD 03', 'CURSO CRIPTOACTIVOS - VIDEOS PROFE']
MASTERS = 'D:/DAE/_masters_archivo/PRIORIDAD 03/CURSO CRIPTOACTIVOS - VIDEOS PROFE'
AE_DIR = RAIZ + '/00 MOTION GRAPHICS'
AEP = AE_DIR + '/CR_profe_mg.aep'          # no existe: la entrega provisional no lleva motion graphics
ICONOS = AE_DIR + '/iconos'
CURSO_LINEAS = ['Investigación del uso ilícito', 'de criptoactivos']
NOMBRE_CURSO = 'Investigación del uso ilícito de criptoactivos'
TITULO_BASE = None
ANCHO = 615
AUDIO_META = 'I=-16:TP=-3:LRA=7'
PRESET_ENTREGA = 'medium'
PRESET_COMPUESTO = 'veryfast'
UNIDADES = {
    1: 'Inicio de la investigación, reconocimiento y preservación',
    2: 'Ecosistema tecnológico y trazabilidad patrimonial',
    3: 'Construcción jurídica y estrategia de investigación',
    4: 'Judicialización, prueba y litigación',
}
PROFE = None          # ninguno lleva rótulo nuestro (ver arriba)
SUAVE = 0
CERRADO = (0, 0, 1152, 648)          # Alejandro: plano cerrado después de un corte (deja entero el panel de logos)


def cuadro_de(tramos, clip0):
    """Segundos de la fuente → cuadro de la línea, descontando los cortes."""
    def cuadro(t):
        acum = 0.0
        for a, b, _w in tramos:
            if a - 1e-6 <= t <= b + 1e-6:
                return clip0 + int(round((acum + t - a) * FPS))
            acum += b - a
        raise ValueError('%.2f cae en un corte' % t)
    return cuadro


def _armar(carpeta, sub, linea, export, prefijo, original, tramos, fq, clip0, extra):
    r = RAIZ + '/' + carpeta
    tr = [(t[0], t[1], t[2] if len(t) > 2 else None) for t in tramos]
    k0 = max(0, int(tr[0][0] * fq) - 30)
    d = dict(CUADRO_0=k0, CLIP0=clip0, FQ=fq,
             R=r, BIN=BIN_CURSO + [carpeta.replace('/', ' - ')], ORIGINAL=original,
             COMPUESTO=r + '/01 VIDEO/%s_compuesto_v1.mp4' % prefijo,
             TITULO=r + '/02 CARTONES/carton titulo %s.mp4' % prefijo.lower(), SUB=sub, NOMBRE_LINEA=linea,
             EXPORT=export + '-v%d', PREFIJO=prefijo, TMP='D:/DAE/_tmp/cr_p/' + prefijo.lower(),
             TRAMOS=tr, T0=tr[0][0], T1=tr[-1][1], cuadro=cuadro_de(tr, clip0), MASTER_DIR=MASTERS + '/' + carpeta)
    d.update(extra)
    return d


def _nombres(u, pieza):
    if u is None:
        sub = 'Introducción al curso' if pieza == 'INICIO' else 'Cierre del curso'
        return ('CURSO/' + pieza, sub, 'CR - CURSO - ' + pieza, 'criptoactivos - CURSO - ' + pieza, 'CRC' + pieza[0])
    return ('UNIDAD %d/%s' % (u, pieza), 'Unidad %d. %s' % (u, UNIDADES[u]), 'CR - U%d - %s' % (u, pieza),
            'criptoactivos - U%d - %s' % (u, pieza), 'CRU%d%s' % (u, pieza[0]))


def alejandro(u, pieza, clave, tramos):
    """Grabación de StreamYard de Alejandro Gómez Jaramillo (`clave`: el archivo de 00 FUENTES sin extensión; la ORIGINAL
    es su copia sin el logo, `<clave>_limpia.mp4`). Intro, cartón de título, el clip desde el 409, cartón de cierre y
    outro."""
    return _armar(*_nombres(u, pieza), FUENTES + clave + '_limpia.mp4', tramos, 30.0, 409,
                  dict(FPS_FUENTE=30, FPS_COMPUESTO='30', XY=(0, 0), VENTANA=(1280, 720), SIN_TITULO=False))


def yefrin(u, pieza, archivo, tramos):
    """Video editado por Yefrin Garavito (`archivo` en 00 FUENTES): intro, su video desde el 194 (con su cartón de
    presentación) y outro; sin cartones nuestros."""
    return _armar(*_nombres(u, pieza), FUENTES + archivo, tramos, 25.0, 194,
                  dict(FPS_FUENTE=25, FPS_COMPUESTO='25', MATRIZ_FUENTE='bt709', XY=(24, 0), VENTANA=(1872, 1053),
                       SIN_TITULO=True))
