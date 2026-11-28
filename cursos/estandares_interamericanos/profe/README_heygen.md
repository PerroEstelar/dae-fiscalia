# Estándares interamericanos · videos de profe con HeyGen (28 nov 2026)

Profe: **Miguel Antonio Morón Campos**. Avatar «Profe», look **Photo Avatar** (trae el fondo de la Fiscalía), voz clonada
«profe», movimiento Natural, expresión Neutral, velocidad por defecto, 1080p. Autorización del profe: la tiene Sebastián.

## Carpetas (`VIDEOS PROFE\_HEYGEN`)
- `01 TRANSCRIPCION`: Scribe de las 10 grabaciones (`EI_*.json`, y `.txt` legible con pausas) y de cada render o fuente
  pegada (`renders/R_*.json`, `renders/F_*.json`).
- `02 GUIONES`: el guion limpio de cada pieza (`EI_*.txt`) y sus partes para HeyGen (`partes/EI_*_Pn.txt`, máx. 4.900
  caracteres; HeyGen admite 5.000 por video). `EI_U4_CIERRE_BORRADOR.txt`: no hay grabación; armado con frases del profe.
- `03 RENDERS HEYGEN`: lo que se baja de HeyGen, tal cual: `<PIEZA>_P<n>_heygen_<modelo>.mp4`.
- `05 QA`: comparaciones, hojas de revisión (`hoja_rev_<clave>.jpg`) y tiras de las costuras (`costura_<clave>.jpg`).
- `_descartes/duplicados de descarga 28nov`: los `…_1080p.mp4` que Chrome guardó además, iguales byte a byte a los renders.
- `REGISTRO_PARTES.csv`: una fila por parte (guion, caracteres, primeras y últimas palabras, proyecto de HeyGen, modelo,
  estado, render, duración, créditos). **Es el mapa para rearmar.**
- `CAMBIOS.md`: qué se cambió del habla del profe al guion (muletillas fuera; correcciones de contenido para revisar).

## Cómo se hace una pieza
1. Guion de `02 GUIONES/partes` → HeyGen (Guided Creation: look Photo Avatar → Write → Delivery), **Avatar 6 Turbo, 1080p**
   (20 créditos/min; Pro cuesta 40). Se anota el proyecto en el registro.
2. Download (botón del panel derecho y el del diálogo) → `lote/tomar_descarga.py <nombre> <duración>`: Chrome deja el MP4
   como `<uuid>.tmp` en Descargas mientras baja (y, si alguien le da Guardar, termina en la raíz de VIDEOS PROFE); el script
   espera a que deje de crecer, comprueba la duración y lo copia a `03 RENDERS HEYGEN`.
3. Scribe sobre el render (`herramientas/subtitulos/stt_final.py`) y cotejo palabra por palabra contra el guion
   (`lote/cotejo.py`).
4. `lote/preparar_fuente.py <carpeta> <nombre> <render1> [render2]` → `01 VIDEO/<nombre>_fuente.mp4`. Con dos partes, el
   video se pega sin recodificar y el audio se rehace: HeyGen lo deja ~0,8 s más corto que el video y, pegado tal cual,
   la parte 2 queda con un hueco de marcas de tiempo.
5. `lote/gen_planes.py <PIEZA>` escribe el `plan_ei*.py` desde el Scribe de la fuente: entra medio segundo antes de la
   primera palabra y 0,8 s después de la última; con dos partes, corta la cola de la parte 1 (+0,30 s) y la entrada de la
   parte 2 (−0,25 s) y pone la parte 2 en plano cerrado (`CERRADO`) hasta la primera pausa con puntuación pasados 3 s.
6. Cola `D:/DAE/_tmp/ei_p/cola.txt` (planes y `FIN`) → `lote/lote_cadena.py 2` (componer, título, cartones) +
   `lote/entrega_ffmpeg.py` (línea de Resolve + MP4 por ffmpeg) + `lote/subtitular_cola.py` (Scribe sobre el MP4 y `.srt`
   al lado, en `05 EXPORTS`). `lote/estado.py` resume; `lote/costura.py <plan>` saca la tira de la costura.
7. Drive (solo con el visto bueno de Sebastián): `lote/copiar_paso.py` copia a `G:/My Drive/_MA subidas`; de ahí, con el
   conector, `copy_file` a `VIDEOS › VIDEOS FINALIZADOS` (1-nGH3t8OiaUrpqi6D7YNkCRPp6hNEO2h). Las copias de paso no se
   pueden mover ni borrar con el conector.

## Créditos
Pro, 1.500 al mes (se renuevan el 19 dic). Al empezar el 28 nov: 1.138. Cierre del curso: 2 × 181 (v1 y v2, Pro, del 19
nov). Inicio de la U1: 74 (Turbo, 3:43). Las otras 15 partes (Turbo, 47:28): ~950. Quedan **114** (28 nov, 11:52).
