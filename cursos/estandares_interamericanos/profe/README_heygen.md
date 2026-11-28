# Estándares interamericanos · videos de profe con HeyGen (28 nov 2026)

Profe: **Miguel Antonio Morón Campos**. Avatar «Profe», look **Photo Avatar** (trae el fondo de la Fiscalía), voz clonada
«profe», movimiento Natural, expresión Neutral, velocidad por defecto, 1080p. Autorización del profe: la tiene Sebastián.

## Carpetas
- `01 TRANSCRIPCION`: Scribe de las 10 grabaciones (`EI_*.json`, y `.txt` legible con pausas) y de cada render (`renders/`).
- `02 GUIONES`: el guion limpio de cada pieza (`EI_*.txt`) y sus partes para HeyGen (`partes/EI_*_Pn.txt`, máx. 4.900
  caracteres; HeyGen admite 5.000 por video). `EI_U4_CIERRE_BORRADOR.txt`: no hay grabación; armado con frases del profe.
- `03 RENDERS HEYGEN`: lo que se baja de HeyGen, tal cual: `<PIEZA>_P<n>_heygen_<modelo>.mp4`.
- `05 QA`: comparaciones y hojas de cuadros.
- `REGISTRO_PARTES.csv`: una fila por parte (guion, caracteres, primeras y últimas palabras, proyecto de HeyGen, modelo,
  estado, render, duración, créditos). **Es el mapa para rearmar:** las partes de una pieza se pegan en orden de `parte`
  en `<CURSO|UNIDAD n>/<INICIO|CIERRE>/01 VIDEO/<nombre>_fuente.mp4`, y el plan pone un tramo en plano cerrado en cada unión.
- `CAMBIOS.md`: qué se cambió del habla del profe al guion (muletillas fuera; correcciones de contenido para revisar).

## Cómo se hace una pieza
1. Guion de `02 GUIONES/partes` → HeyGen (Guided Creation: look Photo Avatar → Write → Delivery), **Avatar 6 Turbo, 1080p**
   (20 créditos/min; Pro cuesta 40). Se anota el proyecto en el registro.
2. Download → Chrome deja el MP4 como `.tmp` en Descargas (no lo renombra): se copia a `03 RENDERS HEYGEN` con su nombre.
3. Scribe sobre el render y cotejo palabra por palabra contra el guion (`cotejo.py`).
4. `01 VIDEO/<nombre>_fuente.mp4` (la parte, o las partes pegadas) → `plan_ei*.py` → `profe_cadena.py <plan> componer titulo
   cartones` → `lote/entrega_ffmpeg.py` (línea de Resolve + MP4 por ffmpeg) → `05 EXPORTS`.

## Créditos
Pro, 1.500 al mes (se renuevan el 19 dic). Al empezar el 28 nov: 1.138. Cierre del curso: 2 × 181 (v1 y v2, Pro, del 19 nov).
Inicio de la U1: 74 (Turbo, 3:43).
