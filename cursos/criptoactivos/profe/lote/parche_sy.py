# -*- coding: utf-8 -*-
"""Tapa el logo «streamyard» (arriba a la derecha) de las grabaciones de Alejandro Gómez Jaramillo.

El fondo virtual de StreamYard es la foto aérea `fiscalia imagen 2 fondo logo superior izquierdo.jpg` (E:\\DAE MASTER\\C -
Downloads). Se registra un cuadro de la grabación contra esa foto con SIFT solo en zonas de fondo (afín parcial con RANSAC),
se toma de la foto lo que hay detrás del logo, se le iguala el color con un ajuste lineal sobre un anillo de fondo alrededor
del logo y se repone la raya vertical blanca del fondo (x 1240–1242) que el logo interrumpe. Sale un PNG RGBA de 1280×720
(alfa = el rectángulo del logo, dilatado 4 px y difuminado), que se superpone quieto a todo el video.

    python parche_sy.py <cuadro.png> <fondo.jpg> <salida.png> [<comprobacion.png>]
"""
import sys

import cv2
import numpy as np

LOGO = (1132, 18, 1262, 104)          # x0, y0, x1, y1 en el cuadro de 1280×720
ANILLO = (1090, 0, 1280, 140)
RAYA = {1240: 0.33, 1241: 0.62, 1242: 0.20}


def parche(cuadro, fondo):
    F = cv2.imread(cuadro).astype(np.float32)
    B = cv2.imread(fondo)
    m = np.zeros(F.shape[:2], np.uint8)
    m[120:640, 0:260] = 255
    m[120:480, 1110:1275] = 255
    m[0:20, 560:1100] = 255
    s = cv2.SIFT_create(4000)
    k1, d1 = s.detectAndCompute(cv2.cvtColor(F.astype(np.uint8), cv2.COLOR_BGR2GRAY), m)
    k2, d2 = s.detectAndCompute(cv2.cvtColor(B, cv2.COLOR_BGR2GRAY), None)
    ms = cv2.BFMatcher().knnMatch(d1, d2, k=2)
    good = [a for a, b in ms if a.distance < 0.75 * b.distance]
    src = np.float32([k1[g.queryIdx].pt for g in good])
    dst = np.float32([k2[g.trainIdx].pt for g in good])
    A, inl = cv2.estimateAffinePartial2D(src, dst, method=cv2.RANSAC, ransacReprojThreshold=2.0)
    W = cv2.warpAffine(B, A, (F.shape[1], F.shape[0]), flags=cv2.WARP_INVERSE_MAP | cv2.INTER_LANCZOS4,
                       borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    logo = np.zeros(F.shape[:2], np.uint8)
    cv2.rectangle(logo, LOGO[:2], LOGO[2:], 255, -1)
    anillo = np.zeros_like(logo)
    anillo[ANILLO[1]:ANILLO[3], ANILLO[0]:ANILLO[2]] = 255
    anillo[cv2.dilate(logo, np.ones((9, 9), np.uint8)) > 0] = 0
    anillo[:, 1236:1247] = 0
    i = anillo > 0
    M = np.linalg.lstsq(np.c_[W[i], np.ones(i.sum())], F[i], rcond=None)[0]
    Wc = np.clip(np.c_[W.reshape(-1, 3), np.ones(W.shape[0] * W.shape[1])] @ M, 0, 255).reshape(W.shape)
    for x, a in RAYA.items():
        Wc[:, x] = Wc[:, x] * (1 - a) + 255 * a
    alfa = cv2.GaussianBlur(cv2.dilate(logo, np.ones((9, 9), np.uint8)).astype(np.float32) / 255, (0, 0), 4)
    rgba = np.dstack([Wc, alfa * 255]).astype(np.uint8)
    return F, rgba, A, int(inl.sum()), float(np.abs(Wc[i] - F[i]).mean())


if __name__ == '__main__':
    F, rgba, A, n, err = parche(sys.argv[1], sys.argv[2])
    cv2.imwrite(sys.argv[3], rgba)
    print('escala %.4f  desplazamiento %.1f %.1f  puntos %d  error anillo %.1f' % (A[0, 0], A[0, 2], A[1, 2], n, err))
    if len(sys.argv) > 4:
        a = rgba[..., 3:4].astype(np.float32) / 255
        O = F * (1 - a) + rgba[..., :3] * a
        c = np.hstack([F[0:160, 1040:1280], O[0:160, 1040:1280]]).astype(np.uint8)
        cv2.imwrite(sys.argv[4], cv2.resize(c, None, fx=2.5, fy=2.5, interpolation=cv2.INTER_NEAREST))
