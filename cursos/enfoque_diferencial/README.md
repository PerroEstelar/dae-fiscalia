# Enfoque diferencial · PRIORIDAD 2

**El curso se llama «Enfoque diferencial»** (formato de diseño FGN-AP01-F-204, «Nombre del
curso: ENFOQUE DIFERENCIAL»). «…en la práctica del fiscal» es solo el nombre de la carpeta de
Drive y no va en ningún video: ver «Título corregido» en `profe/README.md`.

Carpeta del Drive: `1gp1dof3SncgICHNNiuEW3HHBYxdSCZDJ` («PRIORIDAD 2 -
ENFOQUE DIFERENCIAL EN LA PRÁCTICA DEL FISCAL»). Los cinco casos no son de
ninguna unidad: van en `VIDEOS` (`1qKmKVuwmNGKaTLbzgtm2pc5-uqf98k9u`). Las
entregas suben **solo con el OK de Sebastián**.

Árbol: `E:\DAE MASTER\PRIORIDAD 2\CURSO - ENFOQUE DIFERENCIAL\` (00 DOCUMENTOS
FUENTE, 00 PERSONAJES, VIDEOS\CASO 1..5 con las diez carpetas de la serie).
Bins iguales en `DAE MASTER - CURSOS`, vecino de Gerencia judicial y Derechos
humanos dentro de «PRIORIDAD 2». Rutas en `herramientas/voz/textos/rutas_ed.py`;
metadatos y textos en `guion_ed.py`.

PRIORIDAD 0X / X (Sebastián, 3 nov): si conviven «PRIORIDAD 2» y «PRIORIDAD
02» se funden en la de un dígito. Medido en disco y en el pool: no hay ningún
par duplicado (solo «PRIORIDAD 03», sin «3»), así que no se tocó nada.

## Lo que pidió Sebastián (3 nov)

- El guion empieza DESPUÉS del subtítulo «Fase de experiencia concreta» (ese
  subtítulo no va en el video). Verbatim.
- «De pe a pa», cinematográfico, como película: varios ángulos, los mismos
  personajes, consistencia, planos a media acción, varios planos
  complementarios de la misma escena.
- Reservar ~2.000 créditos de Magnific para cambios.

## Cinco videos

| | narra | ranuras | cuadros de narración | acento | rótulo |
|---|---|---|---|---|---|
| C1 Édgar Molano | Carlos | 23 | 4314 | cárdigan de Yolanda | Molano (r01) |
| C2 Jairo Montero Salas | Pilar | 31 | 5396 | la camisa del cumpleaños | Jairo (r01), Mauricio (r22) |
| C3 El patrullero Wilmer | Carlos (+ Andrés: la frase de Wilmer) | 25 | 4697 | sin acento | Wilmer (r01) |
| C4 La niña del resguardo de Putumayo | Pilar | 19 | 3772 | blusa de la madre | — |
| C5 La denuncia de Valentina | Pilar (+ Julián: el funcionario) | 20 | 3531 | abrigo de Valentina | Valentina (r02) |

Receta de la serie (`montaje/ed_pieza.py`): voz → rejilla → cruce → escenas →
placas → `elegir` → `construir` → detalles → Kling → cartones → rótulos →
blancos → música → `montar` → `revisar`. Geometría: intro 182 · entrada 119 ·
ranuras · respiro 48 · cierre 119 · outro 182.

## Puesta en escena (biblia P3)

Cada caso es una película corta: lugares con placa ancla (primera tanda, con
una placa aprobada de Ley 1826 como referencia de ESTILO) y el resto de los
planos pedidos con su ancla como referencia de LUGAR o del MISMO plano.
`prompts/escenas_ed_c1..c5.py` traen, por ranura, lo que se oye encima, quién
lleva cara y por qué, las rimas y los insertos.

Lo que no se dibuja nunca: el crimen de Jairo (ni cuerpo ni arma: el estante
con el hueco y la silla con la camisa), los golpes a Wilmer (la mano en el
antebrazo, los celulares en alto), la niña de Putumayo (su camino, su morral),
el abuso (la puerta cerrada). Agresores y quien amenaza: silueta o de
espaldas. Ninguna decisión equivocada cae sobre una cara: el coronel, el fiscal
de turno, el fiscal de la hipótesis «pasional» y el funcionario de la
recepción van de espaldas o en manos.

Rimas: la carpeta delgada (C1 r06) y la gruesa (r23); la sala de psicología
vacía (C1 r07) y ocupada (r21); las dos mecedoras (C2 r22) y la mecedora vacía
(r31); el formato con una casilla (C3 r15) y con tres (r23); el Taita en su
porche al principio y al final (C4 r02, r19); la única casilla (C5 r13) y la
mano que escribe en ella (r15).

## Placas y créditos

Seedream 5 Flash 2k 16:9 (35 créditos). 118 ranuras: 115 placas + 3 que
reusan otra con cámara distinta (C1 r18←r10, C2 r12←r09, C5 r08←r07), y 9
insertos de detalle. Cinco tandas; 19 placas rehechas por defectos medidos en
la hoja de contacto (una persona dos veces, texto legible —«NO» en las
chaquetas salió de escribir «NO badge» en mayúsculas—, caras de agresores,
insignias, la camisa ignorada con parche). Elegidas en
`prompts/elegidas_ed.json`; identificadores en `prompts/placa_id_ed.json`.

Lección de esta tanda: **una prohibición en mayúsculas dentro de la ropa de un
personaje se dibuja como texto** («NO badge, NO patch» → parches que dicen
NO). La ropa se describe en positivo: «de tela completamente lisa, sin nada
cosido, prendido ni impreso».

## Cartones

`cartones/cartones_ed.py`, verbatim, densidad 49–62 %. Los insultos (C2, C3)
los dice la voz y no se escriben; el hecho de violencia sexual del C4 tampoco.

## Pase previo a la revisión de Sebastián (3 nov, noche) — v2 de las cinco líneas

El mismo pase que en Ley 1826 (ver `cursos/ley_1826/README.md`: lo que él
ajusta a mano en las líneas que aprueba y lo que pide después de revisar), con
la reserva de créditos en 1.500. Líneas nuevas `… v2`, la v1 en
`_ARCHIVO versiones anteriores` (bin y disco), revisión interna en
`D:\DAE\_tmp\ed\revision\ED_<K>_v2_REVISION_INTERNA.mp4`.

- **Respiro con fundido a negro** horneado (`ed_pieza.respiro`, 16 cuadros).
- **El último cartón termina con el cuerpo**; el respiro queda limpio
  (`cartones_ed.calcula`). Un cartón que pise una ranura con rótulo se corta
  donde ella empieza (no pasaba en ninguno).
- **Huecos de más de 400 cuadros sin cartón**, medidos: C2 914–1567, C3
  1022–1519 y 2233–2807, C4 777–1289, C5 521–1107 (la primera mitad del C3
  iba al 35 %). Entran: C2 «Una mañana de finales de agosto,» y «Su cuerpo fue
  hallado al día siguiente, coincidiendo con la fecha de su cumpleaños»; C3
  «Los dos hombres se negaron y, ante la insistencia de Wilmer, se resistieron
  físicamente» y «Los dos agresores fueron capturados por agresión a servidor
  público,»; C4 «Jacanamijoy, aprovechando su posición de autoridad y la
  confianza que esta le confería ante la familia y la comunidad,»; C5 «En la
  recepción, el funcionario le solicitó su documento de identidad.» y «le
  preguntó en voz alta, frente a otras personas que esperaban de turno». Los
  golpes, el abuso y los insultos siguen sin escribirse.
- **Las cuatro caminatas hacia cámara** (C1 r01, C3 r04, C5 r01, C5 r18): el
  clip conformado terminaba con la cabeza cortada por arriba (Kling acerca al
  personaje y el recorte al 88 % lo adelanta). Ahora el encuadre se abre del
  0,88 al 1,00 a lo largo del clip (`mov_ed.ABRE`, smoothstep: un retroceso
  de cámara suave) y la ventana útil es más larga (48 / 96 / 84 / 78 cuadros
  desde `_enteros`; en C5 r18 Kling vuelve transparente a Valentina desde el
  82): la cabeza queda en cuadro y el estirado baja (C3 r04 de 3,0× a 2,6×;
  C5 r01 de 3,2× a 2,7×; C5 r18 1,8×; C1 r01 2,5×).
- **Kling ×4 (560 cr), boca en planos de habla:** C1 r11 la defensora
  argumenta; C3 r19 Wilmer ante el reportero; C4 r13 el fiscal entre los dos
  colegas; C5 r05 Valentina responde. 16 clips en 118 ranuras.
- Créditos: 2.071 → 1.511.

## Revisión de Sebastián · C3 El patrullero Wilmer (4 nov) — en SU línea v2, sin remontar

Pedido: «ningún personaje de la Policía Nacional se ve como un patrullero
colombiano por el uniforme, sobre todo en los planos del incidente en el
aeropuerto (búscalos de referencia); hay clips con negros demasiado duros,
todo debería ser más grisáceo; la r09 no da la idea de la policía sacando a
la gente del aeropuerto; la r11 debería ser un cenital de la misma escena; en
el 1:39 agrega un inserto con una variación de ángulo». Presupuesto apretado:
solo stills y la cámara de la casa.

- **El uniforme.** Referencia: el uniforme de servicio urbano de la Policía
  Nacional (verde oliva) con el chaleco reflectivo verde-amarillo de dos
  franjas grises y la gorra verde. El uniforme azul se presentó en 2021 como
  piloto en diez ciudades (El Heraldo, policia.gov.co, RTVC); las fuentes
  consultadas no confirman que haya reemplazado al verde, y la imagen que se
  reconoce del patrullero es la del verde con el chaleco: esa se usó. `base_ed.UNIFORME_POLICIA` (párrafo entero que
  `arma` agrega cuando hay un patrullero) y `UNIFORME_CORTO` dentro del token
  de Wilmer y de su compañero. Sin letras («POLICÍA» de la espalda),
  insignia, escudo, bandera, placa ni arma, como siempre. Hoja nueva de
  Wilmer (la vieja como referencia de cara; la anterior en
  `00 PERSONAJES/_descartes`).
- **Re-vestidas sobre la misma placa** (REF 'mismo': mismo plano, misma gente,
  misma luz, solo cambia la ropa; una tirada cada una, candidata `p`): r01,
  r02, r04, r05, r06, r10, r12, r13, r24, r25. **Nuevas:** r09 (los dos
  patrulleros escoltan a los dos pasajeros hacia la puerta de salida, luz de
  techo, los pasajeros con la cabeza baja y la cara fuera), r11 (picado
  cenital de la misma escena). Detalles: el brazo de la r11 re-vestido (la
  primera tirada agarraba a otro policía: descartada, segunda tirada con la
  r09 de referencia) y el **contraplano** nuevo en la r12 (desde detrás del
  banco, Wilmer de frente escribiendo el informe), V3 2339-2435 — el 1:39 es el
  cuadro 2374. Los tres, quietos con la cámara de la casa.
- **El color del uniforme.** La limpieza de la serie apagaba el verde
  (x0,08) y el amarillo suelto (x0,15): el uniforme habría salido gris. En
  `escenas.CHALECO` la limpieza deja el verde-amarillo del chaleco a
  s ≤ 0,55 y el verde oliva a s ≤ 0,30 (`ed_pieza.topes_chaleco`; también en
  `detalle_ed` y `hojas_ref_ed`). El chaleco no es acento: no se gira a la
  mostaza. En la revisión interna el chaleco de r02 y r10 salió blanco-gris:
  graduadas sin techo, el grade les dejó un frío de 0,37-0,39 y la relimpieza
  se llevó el chaleco. Ahora `construir` le devuelve tono y saturación de la
  limpia (`reinyectar_acento` en la banda 34-62) y lo vuelve a acotar.
- **Los negros.** Medido sobre su línea: las placas de noche de la terminal
  tenían p50 18-31 y 53-70 % del cuadro bajo 30 (r02, r08-r11; el detalle del
  brazo 75 %). Dos cosas: SIN_TECHO para las de noche (el registro les sube el
  medio tono) y a TODO el C3 una curva suave que levanta la sombra
  (`ed_pieza.gris`, `GRIS = (30, 130)`: 0 → 30, 20 → 42, 45 → 58, 90 → 93,
  blancos intactos). Las 25 ranuras y el respiro rehorneados; el Kling de la
  r19 y el detalle de la r22, que se quedan, llevan la misma curva en ffmpeg
  (`gris_vf`, mismo archivo, `ReplaceClip`).
- **Fuera de su línea** los Kling de r04, r09 y r24 (mostraban la chaqueta
  vieja; `MOVIMIENTO/_descartes`): esas ranuras quedan con la placa nueva y la
  cámara de la casa. Todo con `cirugia_ed C3 v=2 relink / quitar / poner`;
  nada más cambió en la línea. `.drt` reexportado.
- Créditos: 1.336 → **776** (16 stills × 35: la hoja, 12 placas, 2 detalles
  y la tirada descartada del brazo).

## Revisión de Sebastián · C4 La niña del resguardo de Putumayo (4 nov) — marcadores en SU línea v2, sin remontar

Nueve marcadores en la línea general (no en los clips), cada uno con su
instrucción. Presupuesto apretado: solo stills y la cámara de la casa.

| marcador | ranura | pedido | lo que se hizo |
|---|---|---|---|
| 415 (0:17) | r01 | presentar a la niña: hoja de personaje, meterla en el lugar, rótulo | hoja `nina` (Yaneth: niña indígena de unos diez años, trenza, camiseta gris clara, falda gris, botas de caucho, el morral gris); r01 'mismo' con ella caminando hacia cámara por el camino, la casa atrás; rótulo «Yaneth Payaguaje · Niña de la comunidad» en V8 409-529 (la voz dice su nombre en 396-422) |
| 590 (0:24) | r02 | «Taita se pronuncia con tilde en la primera a» | en d02 ElevenLabs dijo «taíta» (STT: «tahita»); toma nueva con «Táita» y SOLO la palabra injertada en el máster (`voz/taita_c4.py`): bordes por energía, RMS igualado (−19,3 → −19,4 dB), fundidos de 12 ms en el silencio, mismas 7.551.604 muestras. STT del tramo nuevo: «Taita». d06 y d16 ya decían «Taita». Resolve tiene abierto el WAV y Windows no deja reescribirlo: va como `ED_C4_NARRADOR_v2.wav` y entra con `cirugia_ed cambiar` (ReplaceClip) |
| 849 (0:35) | r03 | otro ángulo, que no se parezca a la anterior | picado general del resguardo desde la ladera (el camino, las casas, la casa del cabildo, el río), de día; antes era el interior oscuro de la casa mirando a la puerta |
| 1121 (0:46) | r04 | muy oscura, negros demasiado negros | `GRIS = (30, 130)` en todo el C4 y SIN_TECHO en r04 y r19 (medido en su línea: p2/p50 13/16 y 15/17) |
| 3198 (2:13) | r15 detalle | dos planos seguidos de manos levantadas se ve raro: el mismo plano con la gente solo presente | inserto nuevo `la_mesa` (REF 'mismo' del anterior: misma mesa, nadie levanta la mano), quieto, V3 3145-3235 |
| 3466 (2:24) | r17 | la niña | 'mismo': de la mano de su madre en la orilla; fuera el Kling de la madre sola (`MOVIMIENTO/_descartes`) |
| 3550 (2:28) | r18 | la niña | 'mismo': sentada al lado de su madre en el escalón, el morral en sus piernas |
| 3836 (2:39) | r19 | muy oscura + la niña | 'mismo': las dos de espaldas, de la mano, mirando la casa; el Taita lejos en su porche. Grade sin techo + curva gris |
| 3979 (2:45) | r19 | inserto de apoyo: contrapicado, figura en sombra del Taita | detalle `el_contrapicado` V3 3979-4073 (hasta el corte al respiro), quieto. Primera tirada recortada al 70 %: al borde derecho había una mujer de mostaza junto a otra casa |

- **La niña se dibuja desde hoy** (antes la regla del curso era no dibujarla):
  pedido explícito de Sebastián, personaje ficticio. Va como una niña común en
  un momento cotidiano, vestida de escuela, con dignidad (`base_ed.C_NINA`,
  y la regla de 8 cabezas dice que ella es una niña de unas seis). Nunca en la
  casa del Taita ni cerca de él; el abuso sigue sin imagen.
- **El cartón p01** («En un resguardo indígena cercano a Puerto Guzmán,
  Putumayo,») se corta donde entra el rótulo: 236 → 106 cuadros. Va con
  otro nombre (`cartones_ed.RENOMBRA`): el pool cachea la duración. La
  ventana que un cartón no puede pisar es ahora la del rótulo en pantalla
  (entra .. entra + cuadros), no la ranura entera. Los otros trece cartones,
  comprobados idénticos a su línea.
- **El respiro se queda** (la r01 vacía, `RESPIRO_FIJO`): la r01 cambió y el
  respiro de su línea es el camino sin nadie.
- **Kling** de r10 y r13, que se quedan: la misma curva gris en ffmpeg.
- **La curva gris, medida** (p2/p50 antes → después): días 22-23/83-86 →
  43/87-89; contraluz r02 y r09 19-20/60 → 41/69; r04 16/36 → 39/52 y r19
  15/32 → 38/49 (sin techo); nada bajo 30 en ninguna de las 19.
- Cirugía (`cad_c4_rev.py`): 21 relink (19 ranuras + 2 Kling), 3 quitar
  (Kling r17, inserto de las manos, p01), 4 poner (la mesa, el contrapicado,
  p01 cortado, rótulo) y 1 cambiar (la voz). `cirugia_ed retrato`: la línea
  y el plan coinciden, nada más cambió; largo 4422. `.drt` reexportado (el
  anterior a `_descartes`).
- Revisión interna (`D:\DAE\_tmp\ed\revision\ED_C4_v2_REVISION_INTERNA.mp4`):
  4422/4422 cuadros, −19,3 LUFS, pico −4,0; único negro el último cuadro del
  respiro (171,84 s).
- Créditos: 776 → **426** (10 stills × 35: la hoja en dos tiradas, cinco
  placas, dos detalles y la segunda tirada del contrapicado, que no se usó).

## Revisión de Sebastián · C5 La denuncia de Valentina y el marcador del C1 (4 nov, tarde) — en SU línea v2, sin remontar

«keep my changes but identify and read markers throughout the timeline with my
required adjustments in ed c5, then export all 5 cases». Leídos los marcadores
de las cinco líneas: C5 tiene uno (1051) y el C1 uno (755); los nueve del C4
ya estaban hechos. Sus cambios a mano, medidos contra el plan, se conservan:
C1 p01 cortado a 480-653, C4 inserto de la mesa partido en 3145-3198 +
3198-3283 y la cama corrida 19 cuadros, C5 p12 corrido de 3254 a 3289.

- **C5 · 1051, «mucho golpeo de aire en el micrófono».** Medido por bloque:
  en e05 (Julián, «¿Ese es su nombre real... o es un apodo?») hay un golpe de
  aire de −7 dBFS bajo 80 Hz entre «real...» y «o es» —8 dB POR ENCIMA del
  habla—; e11 (su segunda pregunta) 19 dB bajo el habla; Pilar 32 dB bajo.
  `voz/aire_c5.py`: paso alto de 100 Hz (cuatro polos) en los dos bloques de
  Julián y, solo en los tramos con energía bajo 60 Hz sobre −40 dBFS (290 ms en
  e05, ninguno en e11), paso alto de 200 Hz; el nivel del habla igualado. El
  golpe queda en −43 dBFS (27 dB bajo el habla); el resto del máster idéntico
  y del mismo largo. `ED_C5_NARRADOR_v3.wav` por `cirugia_ed cambiar` (la v2,
  solo con el paso alto, dejaba el golpe 8,5 dB bajo el habla).
- **C5 · 1051, «aquí está hablando un funcionario, no ella, it's
  misleading».** La pregunta de Julián (1037-1094) caía sobre el primer plano
  de Valentina con la boca en movimiento (el Kling de la r05). Contraplano
  nuevo `la_pregunta` (REF 'mismo' de la r03): sobre el hombro del
  funcionario, de espaldas como siempre, la cédula de ella en la mano mientras
  pregunta; ella quieta, esperando, la boca cerrada. V3 1029-1100, el corte
  justo antes de «Valentina explicó» (1105). `abre`: un contraplano puede
  entrar en el cuadro 0 de su ranura.
- **C1 · 755, «missing around this part».** La voz dice «por un vecino del
  barrio» y la r03 (el vecino) era la calle con la puerta vacía: la placa
  aprobada había perdido la silueta que el prompt pedía. Mismo plano con el
  vecino en silueta tras la reja; la primera tirada lo dejó oscuro sobre
  oscuro, la segunda con el pasillo iluminado detrás de él. Rehorneada en su
  sitio y relink.
- Créditos: 426 → **321** (3 stills).

## Entregas

Con su OK, caso por caso. `ed_pieza <L> v=2 exportar entregas verificar` sobre
SU línea v2 tal como la dejó (máster H.264 NVIDIA 32 Mbps en
`D:\DAE\_tmp\ed\render`, MP4 receta Fiscalía x264 crf 18 + copia 720p en
`05 EXPORTS`); el `.drt` de `10 TIMELINE SEBASTIAN` se reexporta después del
export (el anterior a `_descartes`). Camino al Drive: copia con el nombre de
entrega (`guion_ed.ENTREGA`) a `G:\My Drive\_ED subidas` (md5 igual), Drive la
sincroniza, `update_file(parentId=VIDEOS)`.

| | archivo en `05 EXPORTS` | cuadros | LUFS · pico | MB | Drive `VIDEOS` |
|---|---|---|---|---|---|
| C1 Édgar Molano (4 nov, «you are good to export and upload») | `ED_C1_v1.mp4` | 4964/4964 | −19,2 · −4,1 | 55 | `PRIO 2 - ENFOQUE DIFERENCIAL - CASO 1 EDGAR MOLANO.mp4` · `1E5jbysh98ZfEXY_n0Nuh3-4XGbd86-a6` |
| C2 Jairo Montero Salas (4 nov, «export and upload ed c2») | `ED_C2_v1.mp4` | 6046/6046 | −19,1 · −4,1 | 83 | `PRIO 2 - ENFOQUE DIFERENCIAL - CASO 2 JAIRO MONTERO SALAS.mp4` · `1BZUppd4nYSmb_06Ps86qqYYFDxJXD1-h` |
| C3 El patrullero Wilmer (4 nov, tras su revisión: «export and upload that one too») | `ED_C3_v1.mp4` | 5347/5347 | −19,2 · −3,5 | 54 | `PRIO 2 - ENFOQUE DIFERENCIAL - CASO 3 EL PATRULLERO WILMER.mp4` · `13nUHnPO0K35pLLYFIoGPl59IUxAdVcBo` |
| C1 Édgar Molano, **re-entrega** (4 nov tarde, el vecino de la r03) | `ED_C1_v2.mp4` | 4964/4964 | −19,2 · −4,1 | 55 | `PRIO 2 - ENFOQUE DIFERENCIAL - CASO 1 EDGAR MOLANO.mp4` · `1y73bAumsCauu1EpopufJZHYtp0wBoCPa` (la v1 a `VIDEOS/_versiones anteriores`, `1E5jbysh98ZfEXY_n0Nuh3-4XGbd86-a6`) |
| C4 La niña del resguardo de Putumayo (4 nov, «export all 5 cases») | `ED_C4_v1.mp4` | 4422/4422 | −19,3 · −4,2 | 79 | `PRIO 2 - ENFOQUE DIFERENCIAL - CASO 4 LA NIÑA DEL RESGUARDO DE PUTUMAYO.mp4` · `14W63d4YqaqSkyk-Fva7H0Hcz2Np6gKNn` |
| C5 La denuncia de Valentina (4 nov, tras su revisión) | `ED_C5_v1.mp4` | 4181/4181 | −19,3 · −4,2 | 47 | `PRIO 2 - ENFOQUE DIFERENCIAL - CASO 5 LA DENUNCIA DE VALENTINA.mp4` · `1fP0XJPaVtIvyk0mnHuL2C7aZyGsArCOP` |
| C1 Édgar Molano, **re-entrega v3** (24 nov, «con incapacidad de resistir») | `ED_C1_v3.mp4` | 4964/4964 | −19,2 · −4,1 | 55 | `PRIO 2 - ENFOQUE DIFERENCIAL - CASO 1 EDGAR MOLANO - v3.mp4` · `1bbSYiyj1631g77X1-G-GpUHl030vUwnW` (la v2, `1y73bAumsCauu1EpopufJZHYtp0wBoCPa`, sigue en `VIDEOS`: el conector no la deja mover; va a mano a `VIDEOS/_anteriores`) |
| C2 Jairo Montero Salas, **re-entrega v3** (30 nov, «LGBTI» → «LGBTIQ» en cartones, voz y srt) | `ED_C2_v3.mp4` | 6046/6046 | −19,1 · −4,1 | 83 | `PRIO 2 - ENFOQUE DIFERENCIAL - CASO 2 JAIRO MONTERO SALAS - v3.mp4` · `1mK9SC3ozAPeKTzyZZZXpPRrthYxD9foD`; srt `... - v3.srt` · `1rhFk6PHllLAoHyyyyssQt-6SUDpwSUnX` (la v1, `1BZUppd4nYSmb_06Ps86qqYYFDxJXD1-h`, sigue en `VIDEOS`: el conector no la deja mover, va a mano a `VIDEOS/_anteriores`; la v2 solo de cartones y su srt ya están en `_anteriores`) |

El único «negro» de cada uno es el último cuadro del respiro (C1 194,44 s;
C2 239,57 s; C3 210,42 s; C4 171,84 s; C5 161,79 s), el fundido horneado.
**Los cinco están en `VIDEOS`.** C2 y C3 no se reexportaron en esa primera entrega (el C2 sí, el 30 nov: v3, más abajo): sus líneas
coinciden con el plan y no tienen marcadores, y lo entregado salió de esas
mismas líneas. El C4 se entrega hasta el último cuadro del outro (4422):
Sebastián corrió la cama 19 cuadros y la línea mide 4441, pero esos 19 cuadros
son negro con la cola de la cama, que es silencio digital (medido);
`ed_pieza.entregas` recorta a la pieza cuando el máster es más largo.
`entregas=N` / `verificar=N` hacen una re-entrega con su número.

## «Con incapacidad de resistir» en el caso 1 (24 nov 2026) — en SU línea v2, sin remontar

Revisión de la Fiscalía, por Sebastián: «en vez de "con incapaz de resistir" por "con incapacidad de resistir", hay que
ver si podemos ajustar el audio». Es el bloque a04 (Carlos), la imputación del artículo 210.

- **Voz** (`herramientas/voz/incapacidad_c1.py`): toma nueva del a04 con el texto corregido y, en el máster, solo la
  frase «con incapacidad de resistir,» reemplaza a la vieja. La nueva dura 0,29 s más; entra 80 ms antes (sin pisar
  la respiración que sigue a «abusivo») y la respiración que había antes de «artículo» se va (la toma nueva tampoco
  respira ahí): queda una pausa de 0,42 s. Nivel igualado por el RMS de la voz y las puntas acotadas al pico del a04
  viejo (−5,0 dBFS; 48 ms de limitador). `ED_C1_NARRADOR_v2.wav` mide las mismas 8.636.506 muestras y fuera de
  39,53-41,66 s es idéntico muestra a muestra. «resistir,» termina 0,10 s antes del corte de imagen de la r06.
  STT del video entregado: «…acceso carnal abusivo con incapacidad de resistir, artículo doscientos diez…».
- **Cartón p03**: `ED_C1_p03_carton_incapacidad.mov` (`cartones_ed.RENOMBRA`), mismos 310 cuadros y mismo lugar
  (1167); tres renglones.
- **Línea**: `cirugia_ed C1 v=2 cambiar` del cartón y del máster (salió 1 y entró 1 en cada uno). `.drt` reexportado;
  el anterior en `10 TIMELINE SEBASTIAN/_descartes`.
- **Entrega**: `ed_pieza C1 v=2 exportar entregas=3 verificar=3`. `ed_pieza.exportar` ahora fija `ExportVideo` y
  `ExportAudio` (la trampa de la DA del 10 nov).
- **Ojo**: el artículo 210 del Código Penal se titula «Acceso carnal o acto sexual abusivos con incapaz de resistir»;
  el cambio lo pidió la revisión y se hizo tal cual.

## «LGBTI» → «LGBTIQ» en el caso 2 (30 nov 2026) — cartones, voz y srt, en SU línea v2, sin remontar

Pedido de Sebastián: en el caso 2 (Jairo Montero Salas) donde dice «LGBTI» debe decir «LGBTIQ»; después pidió cambiar también
el audio y los srt (la voz, letra por letra: ele, ge, be, te, i, cu).

- **Cartones** (`cartones_ed.py`: `EN_PANTALLA = {'LGBTI': 'LGBTIQ'}`, aplicado en `calcula()`, y `RENOMBRA['C2']`):
  `ED_C2_p01_carton_lgbtiq.mov` y `ED_C2_p20_carton_lgbtiq.mov`, mismos 188 y 243 cuadros y mismo lugar. Los viejos quedan
  en `02 CARTONES` sin tocar.
- **Voz** (`herramientas/voz/lgbtiq_c2.py`): tres bloques, con la voz de Pilar (`x6LHvMgpXmty838MUqHh`) deletreando
  «ele ge be te i cu». Solo se reemplaza la palabra, no el bloque: b02 (+0,400 s; pausa 1,03 → 0,63 s), b16 (+0,140 s;
  0,81 → 0,67 s) y b21 (+0,330 s; 1,05 → 0,72 s). La pausa que sigue a la palabra absorbe la diferencia, así que lo demás no
  se mueve. Nivel igualado por el RMS de la voz que la precede y puntas acotadas. Se descartan las tomas cuyo corte quede a menos de
  26 dB bajo el pico del bloque (b16 y b21 necesitaron una segunda toma). `ED_C2_NARRADOR_v2.wav` mide las mismas 10.803.139
  muestras y fuera de los tres tramos (14,282–17,212; 167,690–173,160; 213,140–221,280 s del máster) es idéntico muestra a
  muestra. STT del resultado: «LGBTIQ» en los tres.
- **Srt** (`PRIO 2 - ENFOQUE DIFERENCIAL - CASO 2 JAIRO MONTERO SALAS - v3.srt`): cambian cinco cues: 4 («LGBTIQ en su ciudad»,
  25,400–29,570), 46 y 47 («activistas LGBTIQ de la ciudad», 2:57,360–3:02,556 y 3:02,640–3:05,350) y 59 y 60 («LGBTIQ en la
  región», 3:44,040–3:48,066 y 3:48,150–3:53,400). El resto es igual al srt original.
- **Línea**: `cirugia_ed C2 v=2 cambiar` de los dos cartones y del máster (salió 1 y entró 1 en cada uno). `.drt` reexportado;
  los anteriores a `10 TIMELINE SEBASTIAN/_descartes`.
- **Entrega**: primero v2 (solo cartones), luego v3 (cartones + voz + srt): `ed_pieza C2 v=2 exportar entregas=3 verificar=3`.
  6046/6046 cuadros, −19,1 LUFS · −4,1 dBFS como la v1; el video es idéntico al de la v2 (PSNR infinito en los 6046 cuadros) y el
  audio es idéntico al de la v1 hasta el segundo 26 y después solo difiere en los tres bloques y en el residuo del AAC que les
  sigue (−32 dB o menos bajo la señal), sin desfase (correlación con retraso 0 en los tramos entre bloques). El único negro es el
  último cuadro del respiro (239,57 s).
- **DaVinci**: el render con audio se quedaba en 0 %. La salida de monitor de Fairlight apuntaba a unos audífonos Bluetooth (CR-11) que
  no estaban presentes (el log repetía «WASAPI: switching to AUTO because exclusive mode not allowed»); sin audio sí renderizaba. Se
  cambió `Preferences\Fairlight\Monitoring\MonitorIO.xml` al Jabra LINK 230 (respaldo `MonitorIO.xml.antes_de_dispositivo_30nov`);
  si se vuelve a usar el CR-11 hay que elegir esa salida otra vez en Fairlight. `StopRendering` no detiene un trabajo colgado: hay que
  matar Resolve. La aceleración por hardware de la decodificación no era la causa (`config.dat` quedó como estaba).
- **Aula**: la copia del video en el aula no se tocó; falta el sí de Sebastián.

## Estado

Ver el documento del proyecto `claude/ED_Enfoque_Diferencial_03_noviembre.md`.

## Videos de profe · Camilo Borrero García (15 nov 2026)

Doce videos «de pe a pa»: presentación del curso, presentación y contenido de las unidades
1 a 5, y conclusiones. Tienen intro y outro, cartón de título con el nombre del curso, lower
third, cartones de caja y listas de AE. Están en Drive, en `VIDEOS / VIDEOS PROFE - Camilo
Borrero García` (`1LNFO7X0A15EnIifpRpEycKcGW1LIqYLA`). Planes, decisiones y entregas en
[`profe/README.md`](profe/README.md). Árbol en `D:\DAE MASTER\PRIORIDAD 2\CURSO - ENFOQUE
DIFERENCIAL\VIDEOS PROFE\`, porque E: no tenía espacio; hay un `LEER` en E:.
