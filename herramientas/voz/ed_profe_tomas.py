# -*- coding: utf-8 -*-
r"""Tomas de la voz clonada del profe para los cierres de U4 y U5 de Enfoque diferencial (1 dic 2026).

La Fiscalia pidio que la voz diga «Directiva 0005 de 2021» (U4) y «articulo 104A» (U5); el profe decia «Directiva cero
doce» y «articulo ciento cuatro». No se volvio a grabar: con el visto bueno de Sebastian se clono su voz en ElevenLabs.

**El clon.** Instant Voice Clone (POST /v1/voices/add, campo `files`) con 10 tramos de la voz del profe sacados de sus
propios videos de U4 y U5 (194 s, corridas de habla continua con huecos de al menos 0,8 s; solo su voz, sin cartones ni
musica). El id queda en `voz_profe.json` (hoy `79tLXeYR1eL6g5vmch85`), dentro de la cuenta de ElevenLabs de Sebastian; se
usa solo para estas dos frases y se puede borrar cuando se quiera.

**Las tomas.** Seis tomas por frase (`eleven_multilingual_v2` y los ajustes de `elevenlabs.E.AJUSTES`), con el texto
vecino del guion como contexto (`previous_text` / `next_text`) para que la prosodia empalme; cada toma se transcribe con
Scribe (`stt_ed.stt`) para leer los tiempos de palabra. Las tomas y sus transcripciones quedan en
`<TRABAJO>/tomas2/<U>_k<n>.mp3|json`; `ed_profe_parche.py` usa `U4_k3` y `U5_k2`.

    python ed_profe_tomas.py            (la llave de ElevenLabs no se imprime)
"""
import base64
import glob
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
for s in ('', 'textos', os.path.join('..', 'montaje')):
    sys.path.insert(0, os.path.join(AQUI, s))
import elevenlabs as E  # noqa: E402
import stt_ed  # noqa: E402

BASE = 'D:/DAE/_tmp/ed/profe_parche'
FF = (sorted(glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe')) or ['ffmpeg'])[-1]
VOZ = json.load(open(BASE + '/voz_profe.json'))['voice_id']
CASOS = {
    'U4': dict(texto='de acuerdo con la Directiva cero cero cero cinco de dos mil veintiuno.',
               prev='La Fiscal\u00eda General de la Naci\u00f3n tiene la facultad de provocar o ser parte de estos conflictos interjurisdiccionales,',
               sig='Pero m\u00e1s all\u00e1 de promover o no los respectivos conflictos de competencia,'),
    'U5': dict(texto='el feminicidio est\u00e1 definido en el art\u00edculo ciento cuatro A del C\u00f3digo Penal, como el hecho de causar la muerte a una mujer',
               prev='A su vez,', sig='por su condici\u00f3n de ser mujer o por motivos de su identidad de g\u00e9nero,'),
}


def toma(c, k):
    d = CASOS[c]
    cuerpo = {'text': d['texto'], 'model_id': E.MODELO, 'voice_settings': dict(E.AJUSTES), 'previous_text': d['prev'], 'next_text': d['sig']}
    j = E._pedir('/text-to-speech/%s/with-timestamps?output_format=mp3_44100_192' % VOZ, cuerpo)
    os.makedirs(BASE + '/tomas2', exist_ok=True)
    out = BASE + '/tomas2/%s_k%d.mp3' % (c, k)
    open(out, 'wb').write(base64.b64decode(j['audio_base64']))
    json.dump(j['alignment'], open(out[:-4] + '_al.json', 'w'))
    w = out[:-4] + '__16k.wav'
    subprocess.run([FF, '-y', '-v', 'error', '-i', out, '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', w], check=True)
    s = stt_ed.stt(w)
    json.dump(s, open(out[:-4] + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(c, k, 'STT:', s['text'].encode('ascii', 'replace').decode(), flush=True)


if __name__ == '__main__':
    for c in ('U4', 'U5'):
        for k in range(1, 7):
            try:
                toma(c, k)
            except SystemExit as e:
                print('ERR', c, k, e, flush=True)
