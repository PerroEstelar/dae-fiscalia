# Gerencia judicial · videos de profe

## Inicio de la U1 v2 (5 dic 2026) — los ajustes de la revisión

La revisión de la DAE (pantallazo de Sebastián, 5 dic) marcó cuatro cosas en el inicio de la U1. Las cuatro quedan
corregidas; el detalle está en `v2/edl_gju1i2.py`.

| pieza | entrega · id | `.srt` | largo |
|---|---|---|---|
| Inicio de la unidad 1 v2 | `gerenciajudicial - U1 - INICIO-v2.mp4` · `1XO63lEHEU2E4eCHJnUn38rvAt4XTnCoZ` | `127_7yo3AV1IoIQ-_--A5uwiqQaSXHsp5` (40) | 3:05,0 · 4.436 cuadros |

- **0:53, «direccionamiento estratéfico».** La «-gi-» sonaba a «f». Se cambiaron 0,34 s (del cierre de la «t» al de
  la «c», 80,86–81,20 s de VIDEO 2) por lo mismo de VIDEO 3, que dice la misma frase (41,935–42,275 s). Los dos bordes
  caen en oclusiones; la fuente y VIDEO 2 están alineadas a la muestra (correlación 0,999 con desfase 0). Scribe lee
  «direccionamiento estratégico».
- **1:43, «pausas de puntuación que no corresponden»** en el tercer tema (el pantallazo citaba el nombre del documento
  de la unidad: «Justicia premial como herramienta de gestión: más allá de lo jurídico»). En VIDEO 2 dice «la justicia
  premial [1,0 s] como herramienta que es de gestión, preacuerdos, allanamientos [1,1 s] a cargos… a una discreción
  [0,6 s] reglada». Entra la misma frase de VIDEO 3 (90,30–104,70 s), dicha de corrido y con «discrecionalidad
  reglada»: se recortó sobre FONDO 4 V2 con `recorta_cuadro.py` (escala 0,85, centro 1220, como el resto) y va en
  plano entero, entre dos frases en plano cerrado. El nivel de habla de las dos tomas es el mismo (−24,7 contra
  −24,4 dBFS de mediana), sin ganancia.
- **Cartones de caja nuevos** (la v1 no llevaba gráficos en el cuerpo): uno por tema con el nombre del documento de la
  unidad y su puntuación («Primer tema / Marco institucional y direccionamiento estratégico de la Fiscalía General de
  la Nación», «Segundo tema / Política criminal: conceptos, instrumentos y actores», «Tercer tema / Justicia premial
  como herramienta de gestión: más allá de lo jurídico»).
- **«Sería recomendable indicar que se descarguen los Recursos académicos».** Cartón «Recomendación» sobre «Mi
  recomendación: tenga a la mano la resolución…»: «Descargue los recursos académicos de la unidad. / Tenga a la mano
  la Resolución 0412 de 2024» (así la nombran los recursos académicos de la unidad 1 en el documento: «Resolución No.
  0412 del 10 de septiembre de 2024»).
- **Cómo se armó.** `v2/gju1i2_editar.py recorte audio video` arma la fuente editada `01 VIDEO/gj_u1i_edit_v2.mp4`
  (4.528 cuadros a 30 c/s, siete piezas); `plan_gju1i2.py` la compone con tramos contiguos y `v2/gju1i2_lanzar.py`
  lanza la cadena, la entrega y los subtítulos (`gju1i2`). La línea vieja quedó como «GJ - U1 - INICIO (v1 27-11)» y
  su `.drt` en `10 TIMELINE SEBASTIAN/_anteriores`.
- **Entrega.** x264 CRF 18, 4.436 cuadros = línea, −16,2 LUFS, −2,9 dBTP. En Drive, copia en VIDEOS FINALIZADOS
  verificada byte a byte contra la local (85 bloques de 1 MiB, 0 distintos); la v1 (mp4 y `.srt`) pasó a
  `_anteriores`. Subtítulos: 40; correcciones `gju1i2` («artículos 249», «tenga a la mano», «Tendrá»).

## Bienvenida al curso v2 (5 dic 2026) — los ajustes de la revisión

La DAE mandó 14 observaciones sobre la bienvenida v1 (pantallazo de Sebastián, 5 dic). Sebastián: «lo que sea
corregible hagámoslo, así requiera clonación en ElevenLabs, edición o apoyar con texto en pantalla». La v2 corrige
las 14 y tres cosas más que no estaban en la lista. El detalle, punto por punto, está en `v2/edl_gjci2.py`.

| pieza | entrega · id | `.srt` | largo |
|---|---|---|---|
| Bienvenida al curso v2 | `gerenciajudicial - CURSO - INICIO-v2.mp4` · `16cWrVk-h4sF_7ji_3qfSuI5iSYNCpLbF` | `1VpdTF0CZ3Rfrs8uainEGfdA3l9_erVvP` (379) | 24:22,9 · 35.075 cuadros |

- **Cómo se armó.** `v2/gjci2_editar.py` arma una **fuente editada** (`01 VIDEO/gj_curso_inicio_edit_v2.mp4`, 42.865
  cuadros a 30 c/s) con la lista de piezas de `v2/edl_gjci2.py`. Cada pieza sale de su archivo: la grabación, los
  recortados del inicio de la U3 y de la U4, o un cartón a pantalla completa. Después `plan_gjci2.py` la compone como
  siempre: sus tramos son contiguos y solo dicen la ventana (entero o cerrado). Se lanzó con `v2/gjci2_lanzar.py`.
- **Correcciones con la propia voz del profe:**
  - cortes nuevos: «entraremos», «dese», «la fiscalí», «para las conversaciones», «sis», «experie» y «donde»;
  - «despacho **u** oficina»: la vocal sale de «un lado u otro»;
  - «**dirección** funcional»: sale de «los límites de la dirección funcional», estirada con rubberband al largo de
    «discreción funcional»;
  - «La tercera unidad» entra antes de «Gestión de servicios…»;
  - «Esta sensación **no** es un problema de esfuerzo» sale del inicio de la U3;
  - el párrafo «Ningún despacho… no pueden entregarse» sale del inicio de la U4 (allí dice «depende de que la
    policía judicial…»).
- **Voz clonada** (Sebastián eligió el clon del profe, 5 dic): la misión literal y la competencia general literal, en
  cartones a pantalla completa (no se ve la boca).
  - Las fuentes de los textos: la misión, del Portafolio de Servicios 2025 de la FGN, pág. 4; la competencia, de
    «07_09_2026 Definitivo DISEÑO CURSO_GERENCIA JUDICIAL».
  - El clon es un Instant Voice Clone en la cuenta de ElevenLabs de Sebastián, hecho con 10 tramos de la propia
    bienvenida (`v2/gjci2_voz.py`).
  - Tomas elegidas: `mision_k3` y `competencia_k1`. Las cuatro tomas de cada texto Scribe las transcribe exactas.
- **La grabación tiene cuatro congelados** (`freezedetect` sobre la fuente):
  - 574,2–577,3 s, donde además se pierden 2 s de audio («dirigir estratégicamente»);
  - 1127,4–1130,9 s;
  - 1394,2–1397,7 s;
  - 1402,6–1406,3 s.
  Los cuatro quedan tapados con cartones a pantalla completa, en el estilo del cartón de título: competencia general,
  los cuatro círculos de la U4 y lo que incluye cada unidad. Los de lista muestran cada renglón cuando el profe lo
  nombra. Se renderizan con Pillow en `gjci2_editar.py`.
- **Cartones de caja nuevos:** uno por unidad y uno de las evaluaciones calificadas (texto de la ficha), con columna de
  580 px.
- **Verificación:**
  - cada pieza de la fuente editada cae en su cuadro exacto (desfase 0 contra la fuente);
  - las 25 uniones nuevas pasan por Scribe y se leen como deben;
  - entrega −16,1 LUFS, pico −2,9 dBTP, 713.635.390 bytes, igual byte a byte en Drive.
- **Lección: un solo grafo de ffmpeg con 56 `trim` de la misma fuente y `concat` se cae.** Mientras pasa un cartón
  de 30 s, el decodificador de la grabación sigue y guarda en memoria los cuadros de la pieza siguiente. Se arma una
  pieza por archivo, con el mismo x264, y se pegan con el demuxer concat sin recodificar. Las piezas se sacan con
  `-ss` medio cuadro antes y `trim=start_frame=15`.
- **Lección: `trim=start_frame=N` sin `setpts=PTS-STARTPTS`** a la salida de rawvideo repite el primer cuadro hasta
  llenar desde 0. Para medir, siempre con `setpts`.
- La v1 sigue en Resolve como «GJ - CURSO - INICIO (v1 27-11)» (su `.drt` en `10 TIMELINE SEBASTIAN/_anteriores`).
  En Drive, el mp4 y el `.srt` de la v1 pasaron a VIDEOS FINALIZADOS › `_anteriores` (`1OzMiWZsb11apgrHkpcfh3XMFhq33mC0K`).
- Subtítulos: clave `gjci2`, con las correcciones de `gjci` y cuatro nuevas: «esfuerzo», «Así mismo» como en la misión
  oficial, y «unidades 1 y 2», «unidades 3 y 4».

## Cierre del curso (4 dic 2026) — entrega provisional

Pedido de Sebastián (4 dic): llegó la grabación del cierre del curso; verificarla, quitar tropiezos y rótulos leídos,
recortar al profe sobre el fondo de siempre, gráfica provisional, `.srt` y subirlo a VIDEOS FINALIZADOS.

| pieza | entrega · id | `.srt` | largo | edición |
|---|---|---|---|---|
| Cierre del curso | `gerenciajudicial - CURSO - CIERRE-v1.mp4` · `1xxBaLRuy-wVnh-IhNlhqmvXzM9iDuFet` | `1Sq386-BGSvBaKGmEdoK6mT2Wv6KWCQbd` | 18:58,4 · 27.294 cuadros | 14 cortes (11 rótulos leídos y 3 arranques en falso); 14 tramos en plano cerrado; empieza en la segunda toma |

- Mismo tratamiento que las nueve de abajo (fondo `FONDO 4 V2` al 85 % y x=1220, intro, cartón «Gerencia judicial» +
  «Cierre del curso», rótulo de nombre, cartón de cierre y outro; cuerpo sin gráficos). 652.687.772 bytes, −16,2 LUFS,
  pico −2,5 dBTP; 283 subtítulos con las correcciones `gjcc` de `../subtitulos/correcciones.json`. Verificado en Drive
  byte a byte (`verificar_drive.py`: OK). Línea de Resolve: `GJ - CURSO - CIERRE`.
- **Para revisar el contenido:** dice «permanencia mínima del 80 %» y el rótulo que lee dice «85 %». Hay que
  confirmarlo contra la ficha.
- **Lección: recortar en partes con audio deja huecos.** `recorta_cuadro` con `--desde` deja en cada parte el audio de
  la fuente desde ese punto hasta el final (no corta con `-shortest`). Al pegar las partes con el demuxer concat y
  `-c copy`, cada parte dura lo que dura su audio, y el recortado salió de 3518 s para 42.225 cuadros. La primera
  entrega duró 54 min (78.314 cuadros) y se descartó antes de pasarla: sus archivos están en `_descartes` con el sufijo
  `_MALO_4dic_` y la línea quedó como «GJ - CURSO - CIERRE (malo 4-12)». El arreglo (`lote/gjcc_arreglo.py`): partes
  solo de video, pegarlas y poner el audio de la fuente al final; antes de componer, comprobar cuadros y duración
  (42.225 cuadros, 1407,5 s). Resolve guarda la duración del clip por nombre, así que el compuesto nuevo va como
  `_compuesto_v2` (`plan_gjcc.py`).
- Archivos: `plan_gjcc.py` (los 14 cortes medidos, en su docstring), `lote/gjcc_rec.py` (recorte en cuatro partes) y
  `lote/gjcc_arreglo.py`. Temporales en `D:\DAE\_tmp\gjcc\`.

## Bienvenida al curso e inicio y cierre de las unidades 1 a 4 (27 nov 2026) — entrega provisional

Pedido de Sebastián (27 nov): procesar «de pe a pa», con gráfica provisional, los videos nuevos del profe hablando a
cámara, quitarles el fondo y poner el de siempre, editar y componer entre tomas si hace falta, subirlos y actualizar lo
que haya que actualizar. Profe: **Jairo Ignacio Acosta Aristizábal**. Fuente: tres grabaciones de cámara web en
`E:\DAE MASTER\PRIORIDAD 2\CURSO - GERENCIA JUDICIAL\VIDEOS PROFE` (detalle en `base_gj_profe.py`).

| pieza | entrega · id | `.srt` | largo | edición |
|---|---|---|---|---|
| Bienvenida al curso | `gerenciajudicial - CURSO - INICIO-v1.mp4` · `121L40NbEIwaQbC12s7BVrA-tHlJ39fIQ` | `1iBskDxHWB7K1KcfwPspxUdGQQfOBvoTu` | 24:23,1 · 35.080 cuadros | 18 cortes (rótulos leídos y arranques en falso); 16 tramos en plano cerrado |
| Inicio de la U1 | `gerenciajudicial - U1 - INICIO-v1.mp4` · `185yvKV7YF9xytSxPPgP_O_1EPO0JvLwY` | `1QXaXVhVEvl4QfZ13BwG59Kjx6ZzOGMZ2` | 3:07,7 · 4.500 cuadros | **compuesto entre dos tomas**; 1 tramo cerrado |
| Cierre de la U1 | `gerenciajudicial - U1 - CIERRE-v1.mp4` · `16pzyM1-1nZDD3A1ulRkeeGVPlMnZF4OQ` | `1bkgwM8C5HXBmy9mfRpxyQYd7rxuYMnO7` | 3:04,7 · 4.428 cuadros | sin cortes |
| Inicio de la U2 | `gerenciajudicial - U2 - INICIO-v1.mp4` · `1nJKFxnZCLkVHMYt8hftCyaglMxvOs7VQ` | `1QqMVFR6VMSuF4YxqcrQBngfbsx4Q2Ya0` | 2:57,7 · 4.261 cuadros | 1 corte |
| Cierre de la U2 | `gerenciajudicial - U2 - CIERRE-v1.mp4` · `1Wk3f2WGv4egjDA_qCjc4rN0wKFsSo9UC` | `1Dru7nNT_kVFnkFbAw4_yWHdNtlxp2bRY` | 2:54,0 · 4.172 cuadros | 2 cortes |
| Inicio de la U3 | `gerenciajudicial - U3 - INICIO-v1.mp4` · `16ktFMTqh43D0h4oq1fiOiRxv6quG3Qn5` | `1i5m6r7f7W7SRJjYq41nUjEIqif7bvajC` | 3:13,1 · 4.630 cuadros | 1 corte |
| Cierre de la U3 | `gerenciajudicial - U3 - CIERRE-v1.mp4` · `1TnmHEUIDFrtEfAkTKp1itjjYSYMCyLa0` | `1kqic0zlkpj18Y-2iWJ0u9IXswLqQnNya` | 2:59,5 · 4.304 cuadros | 3 cortes |
| Inicio de la U4 | `gerenciajudicial - U4 - INICIO-v1.mp4` · `1jXSa-IOZPv1ylh-d4V5gIo2NcMirKczD` | `1XtWTc6kL-48knVqGjOgSJO4nIAMVpjbE` | 2:57,1 · 4.246 cuadros | 1 corte |
| Cierre de la U4 | `gerenciajudicial - U4 - CIERRE-v1.mp4` · `1uij0YH7iMHZNZ54Ob27uU6AtuHs8Xr8r` | `1TQG3k75AKey_g9g2jNIdGP3xwPQzzIy6` | 2:55,0 · 4.196 cuadros | 2 cortes |

Total: 48,5 minutos, 699 subtítulos. Carpeta de Drive: VIDEOS FINALIZADOS
(https://drive.google.com/drive/folders/1Is3yRM6apr3Q6G9bhDFRghKy8B82YQuZ); cada `.srt` al lado de su video (ver
`../subtitulos/`). Las nueve verificadas en Drive byte a byte (`herramientas/entrega/verificar_drive.py`: 9 OK).

- **Gráfica provisional:** intro, cartón de título («Gerencia judicial» + «Unidad n. <nombre>» o «Introducción al curso»),
  rótulo de nombre (8 s), cartón de cierre y outro. El cuerpo va sin gráficos.
- **Fondo:** el profe va recortado (Robust Video Matting) sobre `FONDO 4 V2`, al 85 % y centrado en x=1220.
- **Cortes:** los rótulos que el profe lee en voz alta y los arranques en falso con silencio a los dos lados; cada corte
  cambia a plano cerrado hasta la pausa siguiente. Cada corte está medido y contado en su plan (`plan_gj*.py`).
- **Video:** H.264 High L4.0, 1920×1080, 23,976, Rec.709, x264 CRF 18 `medium` (3,7–4,2 Mb/s). **Audio:** AAC 320 kb/s,
  48 kHz estéreo, −16,1 a −16,3 LUFS, pico −2,5 a −2,9 dBTP (limitador sobremuestreado a 192 kHz).
- **Sin el render de Resolve.** El render de Resolve quedó en 0 % («cuMemAlloc failed 801» en su log: la placa no le da
  memoria; reiniciar Resolve no alcanzó, en octubre lo arregló reiniciar el computador). `lote/entrega_ffmpeg.py` arma
  igual la línea en Resolve (`ic_linea_externa.py`) y después la **lee** (cada item, su pista, su lugar y su recorte de
  fuente) y la compone con ffmpeg: cuadros de la entrega = cuadros de la línea en las nueve.
- **Líneas de Resolve** (proyecto «DAE MASTER - CURSOS»): `GJ - CURSO - INICIO` y `GJ - U1..U4 - INICIO|CIERRE`, con su `.drt`
  en `10 TIMELINE SEBASTIAN` de cada pieza.

### Avisos para Sebastián

- **No había cierre del curso** en estas grabaciones (el cierre de la U4 lo anuncia); llegó aparte el 4 dic (ver arriba).
- La **bienvenida dura 24:23** (la ficha pide hasta 8 min para el video de presentación): se entrega completa.
- **Para revisar el contenido:** en la bienvenida (16:17) dice «Esta sensación es un problema de esfuerzo, es un problema
  de método» (falta el «no»; en el inicio de la U3 lo dice bien) y «discreción funcional» por «dirección funcional»
  (18:45). En el cierre de la U3 (1:10) presenta «Mejoraremos la investigación de delitos complejos» como «un buen objetivo
  en clave de Drucker» y en seguida dice lo que le falta («Precisa qué, cuándo, en qué plazo…»). Los subtítulos de los dos
  primeros van corregidos; el video, como lo dijo.
- **Rótulo:** «Autor experto del curso. Jurista; fue juez de la República y procurador delegado en lo penal». La ficha de
  presentación (1 nov) lo nombra autor; el formato de diseño del 7 sep pone a Diana Carolina Flórez como autora experta y
  a él como coautor. Si va «coautor», es un rótulo nuevo por video.
- Tropiezos sin silencio donde cortar quedan en el video (lista en cada plan) y salen del subtítulo.
- Las copias de paso de `_MA subidas` (9 MP4 y 9 `.srt`) no se pueden mover con el conector: se copiaron a VIDEOS
  FINALIZADOS y las de paso se pueden mandar a la papelera.

### Archivos

- `base_gj_profe.py` (lo común y todas las decisiones) y un `plan_gj*.py` por pieza (`gjci`, `gju1i` … `gju4c`).
- `lote/`: `extraer.py` (saca cada pieza de VIDEO 3 a su `_fuente.mp4`), `cortes.py` (mide cada corte), `planes.py`,
  `recorta_lote*.py` y `pegar_partes.py` (el recorte, en cuatro procesos; la bienvenida en cuatro partes que después se
  pegan sin recodificar), `lote_cadena.py` y `orquesta.py` (compuesto, título y cartones), `entrega_ffmpeg.py` (línea +
  MP4 + revisión), `subtitular.py`, `qa_grilla.py`. `entrega_gpu.py` (render por Resolve) quedó sin usar por la falla de
  la placa; `lanza_entrega.py` contaba mal los procesos y no se usa.
- Disco: `E:\DAE MASTER\PRIORIDAD 2\CURSO - GERENCIA JUDICIAL\VIDEOS PROFE\<CURSO|UNIDAD n>\<INICIO|CIERRE>\`
  (`01 VIDEO` recortado y compuesto, `02 CARTONES`, `05 EXPORTS` con el MP4 y el `.srt`, `10 TIMELINE SEBASTIAN`).
  Temporales en `D:\DAE\_tmp\gj_p\`.
