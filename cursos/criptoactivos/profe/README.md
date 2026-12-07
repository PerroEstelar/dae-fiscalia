# Investigación del uso ilícito de criptoactivos · videos de profe (6 dic 2026)

Curso de Prioridad 3. **Entrega provisional.** Todo lo que se decidió y por qué está en `base_cr_profe.py` y en el
encabezado de cada plan.

## El pedido

Sebastián (6 dic): «tenemos otra tanda de videos de profe a cámara, debemos dejarlos listos con gráfica provisional y
todo lo que ello implica, incluido editar y componer tropiezos, errores, etc. (…) hay algunos videos que ya tienen unos
cartones de presentación: en ese caso no poner nuestro cartón de título del video, pero sí el intro y outro de la
Fiscalía en todos los casos; si tiene el nombre del profe ya graficado como lower third o algo por el estilo, tampoco
repetir». Carpeta de Drive «VIDEOS TODOS» (`10ykJh05qEIm00qlVsNe6k2nKWykOujt5`).

## Lo que llegó

Nueve archivos, copiados a `E:\DAE MASTER\PRIORIDAD 03\CURSO CRIPTOACTIVOS - VIDEOS PROFE\00 FUENTES` con nombres cortos:

| archivo en Drive | en disco | profe | qué es |
|---|---|---|---|
| introducción general y cierre general a todo el curso (1).mp4 | `curso_inicio_y_cierre.mp4` (13:40) | Alejandro | introducción y cierre del curso |
| Unidad 1 - introducción.mp4 | `u1_inicio.mp4` (5:55) | Alejandro | dos tomas; entra la segunda |
| Unidad 1 - cierre.mp4 | `u1_cierre.mp4` (5:56) | Alejandro | dos tomas; entra la segunda |
| Bienvenida U2 - cripto.mov | `u2_inicio.mov` (2:07) | Yefrin | editado por él |
| cierre U2 - cripto.mov | `u2_cierre.mov` (2:04) | Yefrin | **sin audio desde el segundo 10** |
| Unidad tres introducción.mp4 | `u3_inicio.mp4` (5:45) | Alejandro | dos tomas; entra la segunda |
| Unidad 3 cierre.mp4 | `u3_cierre.mp4` (5:34) | Alejandro | dos tomas; entra la segunda |
| Bienvenida U4 - cripto.mov | `u4_inicio.mov` (1:42) | Yefrin | editado por él |
| cierre U4 - cripto.mov | `u4_cierre.mov` (1:16) | Yefrin | editado por él |

- **El cierre de la U2 de Drive no se puede armar.** El archivo tiene audio solo en los primeros 10 s («Hemos llegado al
  cierre de la unidad 2, Ecosistema tecnológico y trazab…»); del 10 al 2:04 es silencio digital en los dos canales (−180 dB,
  medido por canal en tramos de 5 s). Esa noche Sebastián mandó por WhatsApp el video que faltaba (`u2_cierre_wa.mp4`,
  1024×576, 2:07,7): es **otra edición**, no el mismo archivo con el audio arreglado (las láminas caen en otros sitios; solo
  cinco tramos se encuentran en los dos), así que no se puede rearmar a 1080 con la imagen vieja. Va el de WhatsApp
  escalado, legible pero más blando que los otros; si Yefrin manda el export a 1080, se rehace con `plan_cru2c.py`.

## Cómo se arma

- **Alejandro Gómez Jaramillo** (StreamYard): `lote/parche_sy.py` registra un cuadro de cada grabación contra la foto del
  fondo virtual (`E:\DAE MASTER\C - Downloads\fiscalia imagen 2 fondo logo superior izquierdo.jpg`, SIFT y afín parcial:
  escala 1,048, desplazamiento de 0 a 3 px) y saca un parche RGBA con lo que hay detrás del logo «streamyard», el color
  igualado sobre un anillo de fondo y la raya vertical blanca del fondo repuesta. `lote/limpia_sy.py` lo superpone a
  toda la grabación (x264 CRF 14, mismos cuadros, audio copiado): `00 FUENTES/<clave>_limpia.mp4`. Cuadro entero, sin
  rótulo nuestro (trae la etiqueta de StreamYard con su nombre), cartón de título y de cierre. Color BT.601.
- **Yefrin Garavito**: su video entero, con la ventana que deja fuera la franja de la videollamada con su nombre, entre
  el intro y el outro de la Fiscalía; `SIN_TITULO` (nuevo en `herramientas/montaje/ic_linea.py` e `ic_revision.py`): sin
  cartón de título ni de cierre, el clip desde el cuadro 194.
- `lote/lanzar_cr.py` hace la tanda: limpieza, `profe_cadena.py` de cada plan, `lote/entrega_ffmpeg.py` (la línea de
  Resolve y el MP4 sacado de la línea con ffmpeg, x264 CRF 18 medium, como Gerencia judicial) y los subtítulos.
- Carpeta de trabajo: `D:\DAE\_tmp\cr_p\`. Líneas de Resolve: «CR - CURSO - INICIO», «CR - U1 - INICIO», etc.

## Entregas

Drive: Investigación del uso ilícito de criptoactivos › VIDEOS › **VIDEOS FINALIZADOS**
(`1ep4JgkQp3lSX7SzjF8VdyJG2Y7HdONIH`, creada el 6 dic). Diez videos de 1920×1080 a 23,976, con su `.srt` al lado;
38,7 min en total. Los ids de Drive, los bytes y los cuadros quedan en `../subtitulos/manifiesto.json`.

| pieza | archivo | dura | cuadros | subtítulos | video | srt |
|---|---|---|---|---|---|---|
| curso · inicio | criptoactivos - CURSO - INICIO-v1 | 8:05 | 11.618 | 95 | `1P14uN3l1SB90b2chvPuvY-h12-5XAg_h` | `1x7MCazlr3SfVZvM2X49p5gettysADUci` |
| curso · cierre | criptoactivos - CURSO - CIERRE-v1 | 5:24 | 7.779 | 62 | `1Ypb930lyixH18udH6Yco4uHUtWxn-bY9` | `1Uyz5rcueSQH1zc5mbqJzV9RQ5pCMNfab` |
| U1 · inicio | criptoactivos - U1 - INICIO-v1 | 4:39 | 6.698 | 54 | `17oQH-bzcvy_SM96kowP7x1N0iVpKQDXA` | `1psv5Bkk-4JTZNB6ISJd_m2tTziI7U2yv` |
| U1 · cierre | criptoactivos - U1 - CIERRE-v1 | 3:49 | 5.486 | 42 | `16Frd1wkNg3wt0LJzX3uE2OFMLjAiucUD` | `1n2hbBoJngh2jT4IDb3PJuElh2Ao8mrvW` |
| U2 · inicio | criptoactivos - U2 - INICIO-v1 | 2:23 | 3.427 | 33 | `1HdKuoT3SP9R2wD9bxCsh3od9Q5mN_LWo` | `1H_cAMx4xKoXFyucYxee3F_2flzj2IT-h` |
| U2 · cierre | criptoactivos - U2 - CIERRE-v1 | 2:24 | 3.450 | 29 | `1ESSkNInFUlVTVNOgO6b-Lv5aarMvPWjG` | `1tt9gg9HudRdGJvnNIw6I02oaolSIdCn_` |
| U3 · inicio | criptoactivos - U3 - INICIO-v1 | 4:29 | 6.443 | 50 | `1-EvDCI_wnIeOrw76pD8zywFv515BoZrc` | `1bx-Ns9cH5nbAkNdkWjQZQHZwPHIprUac` |
| U3 · cierre | criptoactivos - U3 - CIERRE-v1 | 3:59 | 5.728 | 44 | `1DRHgdWqh2Nb0iBFe-oyUDpCL6ydJ-_i_` | `1qkU1LImLmwERoThTw-RAj1NVs4-CoDVd` |
| U4 · inicio | criptoactivos - U4 - INICIO-v1 | 1:59 | 2.842 | 27 | `1ZxCKl3p5JFIGgmh7AzEfdRjN0Atg9S6t` | `1VzHZve35NuiE28UsrIZnZWS3Zfha_k8r` |
| U4 · cierre | criptoactivos - U4 - CIERRE-v1 | 1:33 | 2.219 | 22 | `1n1OpAvEj9ZmmkyMXFaIn92kkZRvIdi9t` | `1XeLpI684rl1tnCUGs6OpGie8SJEuAa_C` |

- **Comprobado:** cuadros del MP4 = cuadros de la línea; −16,0 a −16,2 LUFS y picos de −2,6 a −3,0 dBTP en los diez.
  En Drive, copia en el servidor de cada video bajada por Drive para escritorio y comparada con la local en bloques de
  1 MiB: 0 distintos en los diez; los `.srt` iguales a los locales.
- **Subtítulos:** Scribe + `../subtitulos/correcciones.json`. Las correcciones van sobre las palabras crudas (números
  en letras, muletillas adentro), así que cada patrón se escribe corto y dentro de un tramo sin pausa. Se dejó como se
  oye: U2 inicio «bajo el estricto de las garantías procesales»; U2 cierre «Excluimos las transferencias ejecutadas, la
  operación fallida…» y «dentro de la venta consultada» (su lámina dice «ventana»; Scribe oye «venta» dos veces, también
  sobre el tramo solo). Corregido: «husos horarios», `USDT` sin comillas (Scribe lo devuelve entre comillas) y
  «SP3168-2017» → «SP3168 de 2017», como la lámina.
