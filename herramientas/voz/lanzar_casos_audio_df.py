# -*- coding: utf-8 -*-
r"""Desaparición forzada · U3 L5, estudio de caso «Efectos del trasvase desarticulado y violación del plazo razonable»:
cinco audios separados (ElevenLabs, voz de Pilar Durán, la de los casos de Ley 1826 y Derecho de petición) (4 dic 2026).

    python lanzar_casos_audio_df.py <df_casos_tts.json>     pide los que faltan y masteriza (MP3 192 kb/s, 48 kHz, −16 LUFS, −1,5 dBTP)
Carpeta: E:\DAE MASTER\PRIORIDAD 03\CURSO - INVESTIGACION JUDICIAL Y FORENSE DE LA DESAPARICION FORZADA\CASOS AUDIO\
(crudo\, textos_tts\, _descartes\). La llave de ElevenLabs no se imprime.
"""
import json, os, sys
sys.path.insert(0, r'D:\DAE\_repo\herramientas\voz')
sys.path.insert(0, r'D:\DAE\_repo\herramientas\voz\textos')
import elevenlabs as E
import casos_audio_lp as C
import lanzar_casos_audio_lp as LP

RAIZ = r'E:\DAE MASTER\PRIORIDAD 03\CURSO - INVESTIGACION JUDICIAL Y FORENSE DE LA DESAPARICION FORZADA\CASOS AUDIO'
LP.RAIZ = RAIZ

if __name__ == '__main__':
    casos = json.load(open(sys.argv[1], encoding='utf-8'))
    for s in ('crudo', 'textos_tts'):
        os.makedirs(os.path.join(RAIZ, s), exist_ok=True)
    for c in casos:
        cod = c['id']
        crudo = os.path.join(RAIZ, 'crudo', cod + '.mp3')
        if not os.path.exists(crudo):
            with open(os.path.join(RAIZ, 'textos_tts', cod + '.txt'), 'w', encoding='utf-8', newline='\n') as f:
                f.write(c['tts'])
            E.decir(c['tts'], C.VOZ['Mujer'], crudo)
        sal, lufs, pico = LP.master(cod, crudo)
        d = LP.dur(sal)
        print('%-32s %5.1f s  %4d palabras  %5.1f p/min  %5.1f LUFS  pico %5.1f' % (cod, d, c['palabras'], c['palabras'] / d * 60, lufs, pico), flush=True)
    print('LISTO', flush=True)
