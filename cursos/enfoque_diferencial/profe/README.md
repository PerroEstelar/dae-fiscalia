# Enfoque diferencial · videos de profe (Camilo Borrero García, 15 nov 2026)

Pedido de Sebastián (15 nov): «hacer lo mismo para todos los videos en esta carpeta, profe
hablando a cámara de pe a pa». La carpeta es «Videos enfoques diferenciales», del profe
(`caborrerog@unal.edu.co`, Drive `1dTALmfoD-P3cyiIoO39tg-0-3rTOy7mJ`): 12 grabaciones, 2 h 12 min.

Es el formato de las introducciones de Delitos ambientales:
- intro y outro FGN;
- cartón de título con el nombre del curso arriba y el video abajo;
- lower third del profe;
- cartones de caja verbatim y listas de After Effects;
- audio v2 de los profes;
- entrega MP4 con la receta del 23 oct.

Herramientas: `ic_pieza`, `ic_linea_externa`, `mp4_entrega` e `ic_revision`, con
`DAE_PLAN=plan_ed…`. La base común es `base_ed_profe.py`; hay un plan por video.

## Los 12 videos

| plan | video | fuente | tramo (cuadros de la fuente) | gráficos | cobertura |
|---|---|---|---|---|---|
| `plan_ed00` | Presentación del curso | `ed_00_presentacion_general` (1:52) | 28–3266 | 8 | 68 % |
| `plan_ed1p` | Unidad 1 · presentación | `ed_u1_presentacion` (0:47) | 54–1355 | 3 | 75 % |
| `plan_ed1c` | Unidad 1 · contenido «Igualdad y diferencia» | `ed_u1_contenido` (22:11) | 50–39876 | 79 | 63 % |
| `plan_ed2p` | Unidad 2 · presentación | `ed_u2_presentacion` (0:44) | 14–1262 | 3 | 65 % |
| `plan_ed2c` | Unidad 2 · contenido «Sujetos de especial protección constitucional» | `ed_u2_contenido` (21:44) | 14–39013 | 65 | 63 % |
| `plan_ed3p` | Unidad 3 · presentación | `ed_u3_presentacion` (0:52) | 38–1496 | 4 | 72 % |
| `plan_ed3c` | Unidad 3 · contenido «Enfoques diferenciales y derechos especiales» | `ed_u3_contenido` (26:18) | 18–47240 | 80 | 62 % |
| `plan_ed4p` | Unidad 4 · presentación | `ed_u4_presentacion` (0:43) | 51–1210 | 4 | 79 % |
| `plan_ed4c` | Unidad 4 · contenido «Etnicidad» | `ed_u4_contenido` (25:53) | 54–46519 | 72 | 62 % |
| `plan_ed5p` | Unidad 5 · presentación | `ed_u5_presentacion` (0:46) | 35–1168 | 4 | 79 % |
| `plan_ed5c` | Unidad 5 · contenido «El enfoque de género» | `ed_u5_contenido` (27:56) | 17–50160 | 80 | 62 % |
| `plan_ed99` | Conclusiones del curso | `ed_99_conclusiones` (2:06) | 7–3623 | 8 | 70 % |

Cada tramo va de 0,7 s antes de la primera palabra a 0,8 s después de la última. Al final
de cada grabación el profe se acerca a la cámara para cortarla, y eso queda afuera.

Las presentaciones de unidad quedan por encima del 70 %. Son de 40 s, con tres frases y un
lower third de 6 s, y cada frase es un punto del curso.

## La fuente

Grabaciones de teléfono:
- HEVC Rec.709, codificadas a 1080×1920 con rotación, así que se ven en 1920×1080;
- audio AAC **mono**;
- fondo virtual del edificio de la Universidad Nacional, con el panel DAE/Fiscalía arriba
  (x 190–890, y 78–235).

Dos cosas que cambian el procedimiento:

- **La cadencia no es pareja.** Declaran 30 fps, pero cada tanto traen un cuadro de 35 ms: el
  contenido de la U5 tiene 50.246 cuadros en 1675,74 s, 26 menos que 30 × duración.
  - Cortar por número de cuadro (`trim=start_frame`) corría el final del video casi un
    segundo respecto del audio.
  - El plan pone `POR_TIEMPO = True` y `ic_pieza._trim` corta por tiempo en la rejilla de
    30. La base de tiempo es 1/600, así que f/30 cae exacto en un tick.
  - Medido: el compuesto sale con un cuadro de más como mucho, y el audio queda del mismo
    largo.
- **El audio es mono.** `ic_pieza.base_audio` arma el dual-mono ANTES de medir y normalizar
  cuando la fuente tiene un canal. Medido: −16,0 LUFS y −3,0 dBTP en los 12. Las fuentes
  venían entre −30 y −33 LUFS.

Las fuentes se leyeron de una copia en `G:\My Drive\_MA subidas\_ED profes` (8,2 GB, en
streaming de Drive), no copiadas a disco.

## Ventana, columna y lower third

**Ventana 1440×810 desde (0, 40), ×1,33.** Es la misma para los 12 videos.
- Se probó con la caja dibujada en 8 cuadros de cada video (`caja_ed.py`).
- La cabeza del profe queda desde x≈810 de salida.
- El panel entra entero.
- Abajo solo se corta pecho.

**La columna de cartones y listas es de 560** (`MAXW`). El pelo largo baja por la izquierda
hasta los hombros.
- Se midió la cima de los 410 gráficos (≥ 250) y se simularon sobre cuadros del compuesto.
- Las listas de cuatro filas no llevan título.
- La enumeración de la presentación del curso (nueve poblaciones en 17 s) va en tres listas
  de tres. Cada última fila queda 4 s o más.

**El lower third lleva el nombre a 40 px y el cargo a 440 de ancho**, en tres renglones.
Termina en x≈590.

**El fondo virtual trae un marco fino** a la izquierda:
- una línea vertical en x≈157 de salida;
- un «DAE» vertical en x≈95–115.

No se puede dejar afuera: correr la ventana 120 px pone la cabeza en x≈650, encima de la
columna. Queda como parte del fondo institucional, y la barra amarilla de los cartones pasa
por encima del «DAE».

## Los textos

Salen de la transcripción de Scribe (WAV mono a 16 kHz), sin muletillas y verbatim.

Correcciones de la transcripción:
- «mancos» (no «bancos»);
- «altisonante»;
- «indebido privilegio»;
- el apartheid «campeó».

Lo que el profe nombra de oído va con su forma escrita:
- C-586 de 2016;
- Ley 581 de 2000;
- SU-020 de 2022;
- T-254 de 1994;
- artículo 104A;
- Ley 1761 de 2015;
- Sisma Mujer.

Tres cosas que dice y el cartón no repite:
- llama «artículo 49» al que enumera los derechos de los niños (es el 44): el cartón dice
  «La Constitución»;
- la Ley 70 es de 1993 (él dice 1992): va sin año;
- la «T302 de 2025» va como «una sentencia reciente».

Herramientas de texto (scratchpad del 15 nov, no en el repo): `gen_plan.py` pasa un plan con
tiempos por frase (`A('frase')`, `Z('frase')`, `W('frase')`) a números contra el JSON de Scribe,
y `ajusta.py` recorta a tiempo de lectura (10 car/s) y quita solapes.

## Dónde quedó

- **Disco:** `D:\DAE MASTER\PRIORIDAD 2\CURSO - ENFOQUE DIFERENCIAL\VIDEOS PROFE\`.
  - E: no tenía espacio (8 GB libres); hay un `LEER` en el mismo sitio de E:.
  - Carpetas por video: `00 PRESENTACION DEL CURSO`, `UNIDAD n\PRESENTACION`,
    `UNIDAD n\CONTENIDO` y `99 CONCLUSIONES`.
  - Dentro de cada una: 01 VIDEO, 02 CARTONES, 05 EXPORTS, 09 MOTION GRAPHICS y
    10 TIMELINE SEBASTIAN (con el `.drt`).
- **After Effects:** `E:\DAE MASTER\PRIORIDAD 2\CURSO - ENFOQUE DIFERENCIAL\00 MOTION GRAPHICS\ED_profe_mg.aep`,
  con las comps `ED00_*`, `ED1P_*`, `ED1C_*`… Es una copia de `MA_intros_mg.aep` con las
  comps nuevas.
- **Resolve:** bins `PRIORIDAD 2 / CURSO - ENFOQUE DIFERENCIAL / VIDEOS PROFE / …`; líneas
  `ED - CURSO - PRESENTACION`, `ED - U1 - PRESENTACION` … `ED - CURSO - CONCLUSIONES`.
- **Máster de paso** (decisión de Sebastián, 15 nov): el máster de 32 Mb/s se rinde en
  `D:\DAE\_tmp\ed_profes\master`, se usa para la entrega, se verifica y va a la papelera de
  Windows. En `05 EXPORTS\_master` queda un `LEER` que lo dice.

## Voz: «Directiva 0005 de 2021» (U4) y «artículo 104A» (U5) — cierres v4 (30 nov – 1 dic 2026)

Nota de revisión de la Fiscalía sobre el audio de los videos: “«Directiva 0005 de 2021» en el cierre de la U4;
«artículo 104A» en el cierre de la U5. La transcripción ya lo corrige.” (la sigla del caso 2 va en
`../README.md`). Los `.srt` de Drive y el cartón de U4 todavía decían «Directiva 012» y «artículo 104».

| video | la voz decía | la voz dice ahora | cartón | `.srt` |
|---|---|---|---|---|
| U4 cierre | «de acuerdo con la Directiva cero doce» | «…Directiva cero cero cero cinco de dos mil veintiuno» | `c54_directiva`: «Directiva 0005 de 2021» (decía «Directiva 012»; `VERSIONES` en `plan_ed4c.py`, rehecho con `reparchar.py`) | cue 389 |
| U5 cierre | «en el artículo ciento cuatro del Código Penal» | «…artículo ciento cuatro A del Código Penal» | ya decía «104A» | cue 318 |

- **Voz.** No se volvió a grabar: con el visto bueno de Sebastián se clonó la voz del profe en ElevenLabs (Instant Voice
  Clone, 10 tramos de 194 s en total sacados de sus propios videos; id `79tLXeYR1eL6g5vmch85`, queda en la cuenta de
  Sebastián y se puede borrar). `../../../herramientas/voz/ed_profe_tomas.py` pide seis tomas por frase, con el texto vecino
  como contexto, y las transcribe. Del clon solo se usa lo mínimo: en U5 «cuatro A del» (0,84 s) y en U4
  «tiva cero cero cero cinco de dos mil veintiuno» (2,66 s); todo lo demás es la voz del profe, muestra por muestra.
- **Empalme** (`../../../herramientas/voz/ed_profe_parche.py`, `python ed_profe_parche.py U5 todo`): cortes en cierres de
  consonante o pausas, toma al nivel de las palabras previas, limitador al pico de la entrega, fundidos de 8 ms. La voz
  nueva dura más que la vieja, así que el segundo corte se calcula para que la diferencia sea EXACTAMENTE `n` cuadros
  (`n` × 2002 muestras): **U5 +10 cuadros (0,417 s), U4 +38 cuadros (1,585 s)**.
- **Video.** Para que labios y voz no se desfasen se alargan esos cuadros reciclando el gesto del propio profe (ping-pong
  de una ventana de `n`/2 + 1 cuadros, con el cartón quieto y la cara casi quieta en los dos puntos de reflexión; la
  ventana se busca sola: U4 cuadros 36906–36925, U5 cuadros 29979–29984). Solo se recodifica entre los cuadros clave que
  rodean el alargue (receta de `mp4_entrega.VIDEO`; el SPS/PPS sale idéntico con las etiquetas de color como opciones de
  entrada y `setsar=1`); el resto se copia paquete a paquete. Todo lo que viene después se corre `n` cuadros: audio,
  video y `.srt` (U5: 110 cues; U4: 6).
- **Audio.** AAC LC 48 kHz estéreo a 256 kb/s re-codificado desde el empalme (el de Resolve era de 179 kb/s): fuera del
  parche 48 dB de relación con el original, mismo sonido (−16,0 LUFS; pico −2,0 U4 y −2,2 U5 dBFS), sin desfase.
- **Verificación** (`verifica`): cuadros = viejos + `n`; pts seguidos; cuadro clave en los empalmes; lo copiado,
  idéntico paquete a paquete (U4 37 904 cuadros, U5 40 844); mismos SPS/PPS; decodificación completa sin errores; una
  transcripción nueva del parche dice «directiva 0005 de 2021» / «artículo 104 A», y la palabra siguiente («Pero» /
  «como») arranca exactamente `n` cuadros después que en la entrega vieja.
- **Pendiente de quien revise.** El video de U4 repite, durante 1,6 s, un gesto del profe mientras la voz dice la cifra
  (no se le leen los labios a esa velocidad, pero conviene mirarlo). Las líneas de Resolve `ED - U4 - CONTENIDO` y
  `ED - U5 - CONTENIDO` (`.drt`) y las copias en el aula siguen con el video anterior; no se tocaron.

| entrega (Drive, carpeta de profe) | bytes | Drive | `.srt` |
|---|---|---|---|
| `enfoquediferencial - U4 - CIERRE-v4.mp4` | 963.584.011 | `1yX9-5s6OlRw1CJOjW7ChYeoB1t9kiH0H` | `1eYzxeGOdbXiOSynGYudK0AWGlicPwPRm` |
| `enfoquediferencial - U5 - CIERRE-v4.mp4` | 1.199.938.419 | `1_8j8kWoqKF-74StkqyyUWHut9oro2wZc` | `1Dzv5ZKt1AMCN4VnnRBDxLtGr-eF9GLxH` |

- En disco: `…\UNIDAD 4\CONTENIDO\05 EXPORTS\enfoquediferencial - U4 - CONTENIDO-v4.mp4` y `…CIERRE-v4.srt` (igual en U5); las
  v3 (y la v4 «solo cartón» de U4) pasaron a `_descartes`.
- **Drive.** Subidas a `_ED subidas` y copiadas por servidor a la carpeta de profe; se comprobaron byte a byte contra lo
  local con copias de servidor en `_ED subidas/_verif profe v4` (`15WUuv--Cgn0Mei81xNGn8FafpjRguA4D`). Los `.srt`
  quedaron con tipo `application/octet-stream` (los v3 eran `application/x-subrip`). Las v3 de la carpeta de profe
  (`1RpdgAMDjrGEuiMKXxPMNZPo0yT8-FFLd`, `1b_fd_E-rZnlPIbKcxKKlip8KSv7P_bDA`, `1J1dSWpInEPLg7iFhP5c8Nl0U_sbDmnnZ`,
  `1FQHQ92nDNKrcWczbpHgqyA5qlanKa33R`) siguen ahí hasta que se pasen a `_anteriores` (`1V1yIxkiYvM7BH656mmdmaq2LOl-Ps3IX`).

## «Rrom» en los cartones: U3 cierre v4 y U4 cierre v3 (24 nov 2026)

Revisión de la Fiscalía (Tatiana López): «la forma correcta de escribir es Rrom». Los `.srt` ya se habían corregido
el 21 nov (`../subtitulos/README.md`); el 24 nov Sebastián pidió revisar que en todos los videos del curso saliera
«Rrom» en pantalla y en los `.srt`. Quedaban tres cartones:

| video | cartón | decía | dice |
|---|---|---|---|
| U3 cierre | `c35_rom` | «El pueblo gitano o rom» | «El pueblo gitano o Rrom» |
| U3 cierre | `c36_decreto` | «Protección integral del pueblo rom» | «Protección integral del pueblo Rrom» |
| U4 cierre | `c16_afro_rom` | «…el pueblo rom esperan…» | «…el pueblo Rrom esperan…» |

- Se rehicieron como en las v3 del 17 nov (`VERSIONES` + `reparchar.py`): solo el tramo entre los cuadros clave que
  encierran cada cartón se vuelve a codificar; el resto, el audio y la duración son los de la entrega anterior.
- En los otros diez videos, en los planes y en los textos de los casos no hay más «rom».

| entrega (Drive) | bytes | Drive | `.srt` |
|---|---|---|---|
| `enfoquediferencial - U3 - CIERRE-v4.mp4` | 1.232.042.172 | `1yQqEmtMY9KuQcLRp6sHSv5ojSuuK7zZA` | `1Ha8aR-nBFpyUdbvUnw0Nju33q5ijYQ33` |
| `enfoquediferencial - U4 - CIERRE-v3.mp4` | 950.411.643 | `1RpdgAMDjrGEuiMKXxPMNZPo0yT8-FFLd` | `1b_fd_E-rZnlPIbKcxKKlip8KSv7P_bDA` |

- **Drive.** Subidas con `subir_exclusivo` a `_MA subidas` y copiadas por servidor a la carpeta de profe (el conector
  ya no mueve lo que sube Drive para escritorio). Los `.srt` son copias de servidor de los anteriores con el nombre
  nuevo (mismos tiempos). Los `.srt` anteriores están en `_anteriores` (`1V1yIxkiYvM7BH656mmdmaq2LOl-Ps3IX`); los
  dos videos anteriores (U3 v3 y U4 v2) el conector no los deja mover y siguen en la carpeta hasta pasarlos a mano.
- **Verificación byte a byte**: copias en `_MA subidas/_verif entregas ed rrom` (`1BV5pytM6jWY70qO2XEXWii9kNaepuzzS`),
  a comparar con `verificar_drive.py` contra `…CONTENIDO-v4.mp4` y `…CONTENIDO-v3.mp4` de `05 EXPORTS`.

## Revisión de textos: cinco entregas v3 (17 nov 2026)

Sebastián, con las v2 entregadas: «en uno de los videos, en uno de sus gráficos de texto, en vez
de la línea "unas lentes" que diga "unos lentes", en masculino… revisa los guiones antes de
entregar el paquete entero».

Se leyeron los 410 textos en pantalla de los 12 planes. Seis cartones cambiaron, en cinco videos:

| video | cartón (en el video) | decía | dice |
|---|---|---|---|
| Inicio del curso | `c02_lentes` (0:41) | «usar unas lentes» | «usar unos lentes» |
| U1 cierre | `c39_segregacion` (10:41) | «no violaba la constitución» | «la Constitución» |
| U1 cierre | `c58_cartas` (19:38) | «el joker o el as» | «el jóker o el as» (DLE) |
| U2 cierre | `c29_sillas` (12:17) | «niños de brazos y movilidad reducida» | «niños de brazos y usuarios con movilidad reducida» |
| U3 cierre | `c48_frontera` (20:33) | «deba dársele… a los niños, niñas y adolescentes» | «dárseles» |
| U5 cierre | `c05_contacto` (2:45) | «sin algún tipo de contacto físico» | «sin ningún tipo de contacto físico» |

- Cuatro son palabras del profe copiadas tal cual («unas lentes», «dársele», «sin algún tipo» y la
  minúscula, que es de la transcripción). En el de las sillas el error fue al acortar: el profe
  dice «niños de brazos y usuarios con movilidad reducida» y el cartón se comió «usuarios con».
- **La regla:** el cartón lleva las palabras del profe, pero escritas bien. Lo que al oído pasa
  (una concordancia, un género, un régimen) en pantalla se lee como error. Y al acortar una
  enumeración no se le quita el sustantivo a un elemento.
- **Lo que se vio y se dejó**, por si lo piden:
  - «Los test de igualdad», «Tres tipos de test» y «Test diferenciados» en el cierre de la U1, y
    «Los tests de igualdad» en el inicio de la U1. La forma académica de hoy es «tests»; dos de
    los tres son listas de After Effects.
  - «Personas con capacidades diferentes» (inicio del curso, lista de AE): lo dice el profe; en
    los cierres se usa «personas con discapacidad».
  - «Cincuenta por ciento» junto a «30 %» en el cierre de la U2.
  - «Retroprocesos» (cierre de la U4): lo dice el profe así.
  - «En razón a» (dos cartones): admitido, aunque se prefiere «en razón de».
- **Cómo se rehicieron.** `VERSIONES = {clave: 2}` y `VERSION = 3` en cada plan; el cartón nuevo
  se rinde como «<PREFIJO>_<clave> v2.mov» y `herramientas/montaje/reparchar.py` cambia el cartón
  en la línea, rinde y codifica solo el tramo entre los cuadros clave que lo encierran (10 a 18 s)
  y copia el resto de la v2 sin recodificar. En las cinco: cuadros = línea, lo copiado idéntico
  paquete a paquete, audio idéntico, cuadro clave en cada empalme, decodificación sin errores;
  fuera del cartón el tramo nuevo da 46,6 dB o más contra la v2. Hojas con el antes y el después:
  `D:\DAE\_tmp\ed_profes\<clave>\reparchar_hoja.jpg`.
- **Drive.** Las cinco v3 se compararon byte a byte (`verificar_drive.py`); las cinco v2 que
  reemplazan están en la papelera. En la carpeta hay 12 archivos: cinco v3 y siete v2.
- **Disco.** La v2 de esos cinco está en `05 EXPORTS\_descartes`; el cartón anterior, en
  `02 CARTONES\_descartes`; el `.drt` anterior, en `10 TIMELINE SEBASTIAN\_descartes`.

| entrega (Drive) | cuadros | tramos nuevos | bytes | Drive |
|---|---|---|---|---|
| `enfoquediferencial - CURSO - INICIO-v3.mp4` | 3.406 | 985–1369 | 78.199.935 | `1aP2L0XyBwyNM3o_eQXjhbJleeYVN3ZK6` |
| `… - U1 - CIERRE-v3.mp4` | 32.647 | 15337–15577 y 28201–28489 | 810.011.261 | `16utmP9Q2zSw__DGZ2L-tClqHiBSnUs3z` |
| `… - U2 - CIERRE-v3.mp4` | 31.986 | 17641–18073 | 870.286.999 | `1qcuv_vpVOP546L0yql3TkH-3ORBR7PMt` |
| `… - U3 - CIERRE-v3.mp4` | 38.558 | 29545–29881 | 1.232.320.773 | `1HseQRlJC8DhagwkpGHo-v0Dpm8fP_Nuo` |
| `… - U5 - CIERRE-v3.mp4` | 40.892 | 3913–4249 | 1.186.348.222 | `1J1dSWpInEPLg7iFhP5c8Nl0U_sbDmnnZ` |

Las otras siete entregas siguen en v2 (tabla de abajo).

## Título corregido: entregas v2 (17 nov 2026)

Sebastián: «todos los videos de Enfoque diferencial el título está mal, deben decir únicamente
Enfoque diferencial; en este momento está apareciendo Enfoque diferencial en la práctica del
fiscal».

- **De dónde salió el título largo.** Del nombre de la carpeta del curso en Drive («PRIORIDAD 2 -
  ENFOQUE DIFERENCIAL EN LA PRÁCTICA DEL FISCAL», creada el 26 oct copiando el patrón de la de
  Justicia restaurativa). Pasó a `guion_ed.CURSO` el 3 nov y a `base_ed_profe.CURSO_LINEAS` el
  15 nov sin cruzarlo con el formato de diseño del curso (FGN-AP01-F-204), que dice «Nombre del
  curso: ENFOQUE DIFERENCIAL». Error mío.
- **Dónde aparecía.** Solo en el cartón de título de estos 12 videos: al principio (cuadros
  194–408) y antes del outro. Los 5 casos animados llevan «Enfoque diferencial · Caso N» y no se
  tocaron.
- **Cómo se corrigió.** `CURSO_LINEAS = ['Enfoque diferencial']`, cartones nuevos
  (`02 CARTONES/carton titulo <clave> v2.mp4`) y `herramientas/montaje/retitular.py`: cambia el
  cartón en la línea de Resolve, rinde y codifica solo la cabeza y la cola, y copia el cuerpo de
  la v1 sin recodificar. En las 12: cuadros = línea, cuerpo idéntico paquete a paquete, audio
  idéntico (md5), PSNR de las partes nuevas contra Resolve 53 dB de media (mín. 45) y
  decodificación completa sin errores. Hojas: `D:\DAE\_tmp\ed_profes\<clave>\retitular_hoja.jpg`.
- **Drive.** Las 12 v2 se copiaron con `subir_exclusivo` y se compararon byte a byte con
  `verificar_drive.py` (12 «OK»). Las 12 v1 están en la papelera de Drive: **los enlaces viejos
  ya no sirven**. En la carpeta quedan solo las 12 v2.
- **Disco.** En `05 EXPORTS` queda solo la v2; la v1 y, en seis carpetas, una primera pasada de
  la v2 (misma imagen, con los SPS/PPS repetidos en cada cuadro clave) están en
  `05 EXPORTS\_descartes`, con un `LEER`. El cartón viejo, en `02 CARTONES\_descartes`.
- **Resolve.** Las 12 líneas llevan el cartón nuevo; el `.drt` nuevo está en
  `10 TIMELINE SEBASTIAN` y el anterior en su `_descartes` («… (titulo anterior).drt»).
- **Planes.** `base_ed_profe.VERSION = 2`. Un cambio nuevo en un video va como v3.

| entrega (Drive) | cuadros | empalmes (cabeza · cola) | bytes | Drive |
|---|---|---|---|---|
| `enfoquediferencial - CURSO - INICIO-v2.mp4` | 3.406 | 409 · 2997 | 78.334.541 | `1jNhmwG74BcacjDC5VvXj8wQ1DMIfmc5g` |
| `… - U1 - INICIO-v2.mp4` | 1.857 | 409 · 1448 | 38.257.312 | `19Ki9wkvy-E1TDK_VPgfl0zyqfUdH7l6B` |
| `… - U1 - CIERRE-v2.mp4` | 32.647 | 409 · 32233 (cierre en 32238) | 810.377.276 | `1yBMRi5eWe0gBzTKgm-BqyW5xw8OGfWLf` |
| `… - U2 - INICIO-v2.mp4` | 1.815 | 409 · 1406 | 38.664.785 | `11D0z5p5oVOsfxPDM0F2BUAh8d0Kgjfyy` |
| `… - U2 - CIERRE-v2.mp4` | 31.986 | 409 · 31561 (cierre en 31577) | 870.446.867 | `1dLOLoi3zNMntagxYzXyo9XAwsnRx-str` |
| `… - U3 - INICIO-v2.mp4` | 1.983 | 409 · 1561 (cierre en 1574) | 42.504.718 | `1YpmTo4hpFjQx_8-u8rBcZRxIRzCeArG_` |
| `… - U3 - CIERRE-v2.mp4` | 38.558 | 409 · 38137 (cierre en 38149) | 1.232.427.270 | `1vc5ifM_2LjfDtMb91lyaqjAR-DdZlG5-` |
| `… - U4 - INICIO-v2.mp4` | 1.744 | 409 · 1321 (cierre en 1335) | 34.274.489 | `17lyuSJmr2w3XdUd-m6UyWctJRD11Zuok` |
| `… - U4 - CIERRE-v2.mp4` | 37.952 | 409 · 37543 | 950.572.513 | `1Pv1lBHUpBRhlEQ2lxcZWaWiEYrzMP_6E` |
| `… - U5 - INICIO-v2.mp4` | 1.723 | 409 · 1314 | 34.315.951 | `1TpMS5YdZWAn8-sdsASBpoZ2oQ4E8JGcR` |
| `… - U5 - CIERRE-v2.mp4` | 40.892 | 409 · 40483 | 1.186.616.683 | `1NVWr-hsvnffKpdeZoZUMyGwW9X11D3LJ` |
| `enfoquediferencial - CURSO - CONCLUSIONES-v2.mp4` | 3.708 | 409 · 3289 (cierre en 3299) | 91.544.516 | `1cQAXXzFYeWhax-04dmRcmh_csClmZI1M` |

Largo, sonoridad y gráficos son los de la v1 (tabla de abajo): el audio y el cuerpo no cambiaron.
Cinco de estas v2 (el inicio del curso y los cierres de las unidades 1, 2, 3 y 5) se reemplazaron
el mismo día por las v3 de la sección de arriba y están en la papelera de Drive.
Las copias locales siguen llamándose `PRESENTACION` / `CONTENIDO`; en Drive, `INICIO` / `CIERRE`.

## Entregas v1 (15 nov 2026; reemplazadas por las v2 el 17 nov)

Los ids de esta sección son de las v1, que están en la papelera de Drive.

Drive: carpeta VIDEOS del curso →
[VIDEOS PROFE - Camilo Borrero García](https://drive.google.com/drive/folders/1LNFO7X0A15EnIifpRpEycKcGW1LIqYLA)
(`1LNFO7X0A15EnIifpRpEycKcGW1LIqYLA`). Los 12 archivos están juntos y el tamaño de cada uno
se comprobó contra el disco.

**Nombres en Drive (16 nov 2026).** Sebastián pidió «inicio» en vez de «presentación» y
«cierre» en vez de «contenido». Se renombraron los 11 archivos en Drive (mismos ids, mismo
contenido); `CURSO - CONCLUSIONES` quedó igual. Las copias locales en `05 EXPORTS` y los
`EXPORT` de los planes conservan los nombres viejos (`PRESENTACION`, `CONTENIDO`). La revisión
de ese día: los 12 están en la carpeta, cada uno con el tamaño de su entrega, y no hay nada suelto
en esa carpeta, en `VIDEOS` ni en las carpetas de paso (`G:\My Drive\_* subidas` vacías). La
carpeta del profe (`1dTALmfoD-P3cyiIoO39tg-0-3rTOy7mJ`) tiene sus 12 grabaciones crudas, enteras
(nombres de la grabadora con fecha y hora, como «Presentación General Cur-20261110-095521.mov»);
son de él y no se tocan.

| entrega | largo | cuadros = línea | LUFS · pico | PSNR | MiB | Drive |
|---|---|---|---|---|---|---|
| `enfoquediferencial - CURSO - INICIO-v1.mp4` | 2:22 | 3.406 | −16,3 · −3,0 | 49,8 | 74 | `1lSvKUu6o8Wg_uV__Zr2XOcypOjpFvbZg` |
| `… - U1 - INICIO-v1.mp4` | 1:17 | 1.857 | −16,6 · −3,0 | 50,4 | 36 | `1EUmd6gAbBTfiPgwGDyFfuW8GY6BEaBuU` |
| `… - U1 - CIERRE-v1.mp4` | 22:42 | 32.647 | −16,0 · −2,3 | 49,4 | 773 | `13gvB9TLcKEme07XxgfjDag5c5jE2gE2Y` |
| `… - U2 - INICIO-v1.mp4` | 1:16 | 1.815 | −16,5 · −3,0 | 50,3 | 37 | `1wsYqIRFtpnShTdlxRfjC8gSlKaFQ8erF` |
| `… - U2 - CIERRE-v1.mp4` | 22:14 | 31.986 | −16,0 · −2,8 | 49,0 | 830 | `1gNVmlOlWn1jxplYcP2GDzD67_R9IFTul` |
| `… - U3 - INICIO-v1.mp4` | 1:23 | 1.983 | −16,5 · −3,0 | 50,2 | 40 | `1xZAwjK8GO_aMcts5xNRIs76h4uoxg9xz` |
| `… - U3 - CIERRE-v1.mp4` | 26:48 | 38.558 | −16,0 · −2,8 | 48,4 | 1.175 | `1rTn58-92E7RYSyGVtAC681tQe4XNuDod` |
| `… - U4 - INICIO-v1.mp4` | 1:13 | 1.744 | −16,6 · −3,0 | 50,7 | 32 | `1uk3vRgrQRy3QMVjFe6Hz6A2DoW1mBgNk` |
| `… - U4 - CIERRE-v1.mp4` | 26:23 | 37.952 | −16,0 · −2,0 | 49,4 | 906 | `1ff2KuM-qABxpZuO9jinr16Pvtz6aCtIZ` |
| `… - U5 - INICIO-v1.mp4` | 1:12 | 1.723 | −16,5 · −3,0 | 50,6 | 32 | `1ocq9p5tTdy98OdJlN6xClXh0RoNvCtgu` |
| `… - U5 - CIERRE-v1.mp4` | 28:26 | 40.892 | −16,0 · −2,2 | 48,9 | 1.131 | `1XfGRSlGip68DjIJ3v0jXQDX3cNAMQpza` (17 nov) |
| `enfoquediferencial - CURSO - CONCLUSIONES-v1.mp4` | 2:35 | 3.708 | −16,2 · −3,0 | 49,7 | 87 | `1chY2F2Rl_E_WjQXb4tD7KHGPEdCAabZM` |

Todas son H.264 High L4.0, 1920×1080, Rec.709 y 23,976, con audio AAC 48 kHz estéreo. El
audio sale copiado del máster.

**El cierre de la U5 se congelaba en Drive (17 nov 2026).** Avisaron que se quedaba en el 22:34.
La copia de Drive tenía el mismo tamaño que la local y, desde el MiB 887 (hacia el 22:16) hasta
el final, ceros; la local estaba sana (md5 `8250d34a6e8ccfa46a63208755e39fc9`). Se volvió a
subir con `herramientas/entrega/subir_exclusivo.py` y se comprobó byte a byte con
`verificar_drive.py`: el id nuevo es `1XfGRSlGip68DjIJ3v0jXQDX3cNAMQpza`, y el viejo
(`12nFMusviNbgCg_h_6R8v5QoRKfticxFB`) está en la papelera, así que su enlace ya no sirve. Las
otras 11 entregas de esta carpeta y las 11 de DH se verificaron igual y están bien. Ver la
sección de `CLAUDE.md` sobre entregas con la cola en ceros.

Las hojas de revisión (`D:\DAE\_tmp\ed_profes\<fuente>\hoja_rev_1.jpg`) tienen un cuadro por
gráfico, más intro, título, cierre y outro.

Las copias de las fuentes en `G:\My Drive\_MA subidas\_ED profes` se mandaron a la papelera de
Drive. Los originales siguen en la carpeta del profe.

**Lo que hubo que rehacer:** `mg_armar` del contenido de la U1 se cortó dos veces porque aftr no
respondió a tiempo («batch timed out after 30000ms»). Fue con After Effects cargado: aerender,
Resolve y x264 corrían a la vez. Con la máquina libre, la misma comp se arma en 7 s.
- AE terminó igual la primera comp después del timeout. Su render anterior quedó en
  `09 MOTION GRAPHICS\_descartes`, con un `LEER`.
- Se rearmaron y se rindieron las 15 listas.
