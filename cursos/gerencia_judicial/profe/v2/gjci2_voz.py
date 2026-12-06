# -*- coding: utf-8 -*-
r"""Gerencia judicial, bienvenida al curso v2 (5 dic 2026): voz clonada del profe para los dos textos oficiales.

La revisión pidió (1) que la misión de la Fiscalía sea la literal (el profe leyó otra redacción, 6:11 de la v1) y
(2) arreglar 9:30, donde la grabación se congela 3 s y se pierde el audio de «dirigir estratégicamente» (la
competencia general queda sin verbo). No se puede volver a grabar: **Sebastián eligió la voz clonada del profe**
(5 dic, «Voz clonada del profe», con la autorización a su cargo). Las dos frases van sobre cartones a pantalla
completa, así que no se ve la boca.

**El clon.** Instant Voice Clone (POST /v1/voices/add, varios campos `files`) con 10 tramos de habla continua del profe
sacados de la propia grabación de la bienvenida (209 s, sin tropiezos, lejos del congelado). El id queda en
`<TRABAJO>/voz_profe_gj.json`, en la cuenta de ElevenLabs de Sebastián; se usa solo para estas dos frases.

**Las tomas.** Cuatro por texto (`eleven_multilingual_v2`, ajustes de `elevenlabs.AJUSTES`, con el texto vecino del
guion como contexto para que la prosodia empalme). Cada toma se transcribe con Scribe para comprobar las palabras.

    python gjci2_voz.py clon        crea el clon (si no existe el json)
    python gjci2_voz.py tomas       pide las tomas que faltan y las transcribe
La llave de ElevenLabs no se imprime.
"""
import base64
import glob
import json
import os
import subprocess
import sys
import uuid
import urllib.request
import urllib.error

AQUI = os.path.dirname(os.path.abspath(__file__))
VOZ_DIR = os.path.normpath(os.path.join(AQUI, '..', '..', '..', '..', 'herramientas', 'voz'))
sys.path.insert(0, VOZ_DIR)
import elevenlabs as E  # noqa: E402
import stt_ed  # noqa: E402

T = 'D:/DAE/_tmp/gjci2'
FF = sorted(glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin/ffmpeg.exe'))[-1]
FUENTE = ('E:/DAE MASTER/PRIORIDAD 2/CURSO - GERENCIA JUDICIAL/VIDEOS PROFE/CURSO/INICIO/01 VIDEO/'
          'VIDEO 1 GERENCIA JUDICIAL TOMA1.mp4')
MUESTRAS = [(22.13, 39.79), (110.59, 133.47), (200.13, 222.65), (362.63, 382.55), (613.95, 636.15),
            (799.83, 822.45), (980.19, 997.97), (1106.78, 1134.26), (1219.56, 1242.50), (1412.46, 1429.58)]
JSON_VOZ = T + '/voz_profe_gj.json'

TEXTOS = {
    'mision': dict(
        texto=('La Fiscalía General de la Nación garantiza el derecho al acceso a la justicia de los habitantes del '
               'territorio nacional, por medio de la investigación de las conductas punibles, el ejercicio de la acción '
               'penal y de la acción de extinción del derecho de dominio, en el marco del debido proceso. Así mismo, '
               'protege los derechos a la verdad y a la reparación de las víctimas de los delitos y participa '
               'activamente en el diseño y la ejecución de la política criminal del Estado.'),
        prev='Su punto de referencia es el direccionamiento estratégico y, por supuesto, la misión institucional. '
             '¿Recordamos esa misión?',
        sig='La visión, por su parte, proyecta para el 2028 una institución moderna, innovadora, eficiente.'),
    'competencia': dict(
        texto=('dirigir estratégicamente su dependencia a partir de la toma de decisiones basada en información '
               'oportuna, la gestión de equipos y recursos orientada a resultados y la articulación con otras '
               'instancias de la entidad y del Estado, todo ello en coherencia con los lineamientos de la Fiscalía '
               'General de la Nación y con los principios de los enfoques diferencial y restaurativo.'),
        prev='¿Qué competencias vamos a desarrollar? El curso tiene una competencia general: al terminar, usted debe saber',
        sig='Fíjese en los verbos y en los apoyos de esta frase: decidir con información, gestionar personas y recursos, '
            'articularse con otros.'),
}


def clon():
    if os.path.exists(JSON_VOZ):
        print('ya existe', json.load(open(JSON_VOZ))['voice_id'], flush=True)
        return
    os.makedirs(T + '/muestras', exist_ok=True)
    archivos = []
    for i, (a, b) in enumerate(MUESTRAS):
        out = T + '/muestras/m%02d.mp3' % i
        subprocess.run([FF, '-y', '-v', 'error', '-ss', '%.3f' % a, '-to', '%.3f' % b, '-i', FUENTE, '-vn', '-ac', '1',
                        '-ar', '44100', '-c:a', 'libmp3lame', '-b:a', '192k', out], check=True)
        archivos.append(out)
    b = uuid.uuid4().hex
    cuerpo = b''
    campos = {'name': 'Jairo Acosta - Gerencia judicial (clon, bienvenida v2)',
              'description': 'Profe Jairo Ignacio Acosta Aristizabal. Solo para la mision y la competencia general de la '
                             'bienvenida al curso Gerencia judicial (DAE).',
              'remove_background_noise': 'false'}
    for k, v in campos.items():
        cuerpo += ('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (b, k, v)).encode('utf-8')
    for f in archivos:
        cuerpo += ('--%s\r\nContent-Disposition: form-data; name="files"; filename="%s"\r\nContent-Type: audio/mpeg\r\n\r\n'
                   % (b, os.path.basename(f))).encode('utf-8') + open(f, 'rb').read() + b'\r\n'
    cuerpo += ('--%s--\r\n' % b).encode('utf-8')
    req = urllib.request.Request(E.BASE + '/voices/add', data=cuerpo, method='POST',
                                 headers={'xi-api-key': E.llave(), 'Accept': 'application/json',
                                          'Content-Type': 'multipart/form-data; boundary=%s' % b})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            j = json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit('ElevenLabs respondió %s: %s' % (e.code, e.read().decode('utf-8', 'replace')[:500]))
    json.dump({'voice_id': j['voice_id'], 'muestras': MUESTRAS}, open(JSON_VOZ, 'w'), indent=1)
    print('CLON', j['voice_id'], flush=True)


def toma(clave, k, voz):
    d = TEXTOS[clave]
    out = T + '/tomas/%s_k%d.mp3' % (clave, k)
    if os.path.exists(out):
        return
    cuerpo = {'text': d['texto'], 'model_id': E.MODELO, 'voice_settings': dict(E.AJUSTES),
              'previous_text': d['prev'], 'next_text': d['sig']}
    j = E._pedir('/text-to-speech/%s/with-timestamps?output_format=mp3_44100_192' % voz, cuerpo)
    os.makedirs(T + '/tomas', exist_ok=True)
    open(out, 'wb').write(base64.b64decode(j['audio_base64']))
    json.dump(j['alignment'], open(out[:-4] + '_al.json', 'w'))
    w = out[:-4] + '__16k.wav'
    subprocess.run([FF, '-y', '-v', 'error', '-i', out, '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', w], check=True)
    s = stt_ed.stt(w)
    json.dump(s, open(out[:-4] + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(clave, k, 'STT:', s['text'].encode('ascii', 'xmlcharrefreplace').decode(), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'clon':
        clon()
    elif sys.argv[1] == 'tomas':
        voz = json.load(open(JSON_VOZ))['voice_id']
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
        for c in TEXTOS:
            for k in range(1, n + 1):
                try:
                    toma(c, k, voz)
                except SystemExit as e:
                    print('ERR', c, k, e, flush=True)
        print('TOMAS LISTAS', flush=True)
