# -*- coding: utf-8 -*-
"""Toma la ultima descarga de HeyGen (Chrome la deja como <uuid>.tmp en Descargas mientras baja; si alguien le da
Guardar, termina en la raiz de VIDEOS PROFE como '<titulo>_1080p.mp4') y la copia a _HEYGEN/03 RENDERS HEYGEN/<nombre>.mp4
si la duracion coincide. Espera hasta `espera` s a que aparezca/termine.
Uso: tomar_descarga.py <nombre> <duracion_s> [desde_epoch] [espera_s]"""
import glob, json, os, shutil, subprocess, sys, time
FB = glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin')[0]
D = os.path.expanduser('~/Downloads')
VP = r'E:\DAE MASTER\PRIORIDAD 03\CURSO - ESTANDARES INTERAMERICANOS\VIDEOS\VIDEOS PROFE'
H = VP + r'\_HEYGEN\03 RENDERS HEYGEN'
nombre, dur = sys.argv[1], float(sys.argv[2])
desde = float(sys.argv[3]) if len(sys.argv) > 3 else time.time() - 600
espera = float(sys.argv[4]) if len(sys.argv) > 4 else 40
usados = os.path.join(H, '_descargas_tomadas.txt')
ya = set(open(usados, encoding='utf-8').read().split('\n')) if os.path.exists(usados) else set()
dst = os.path.join(H, nombre + '.mp4')
res = {}


def durac(f):
    r = subprocess.run([FB + '/ffprobe.exe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def candidatos():
    c = []
    for f in glob.glob(D + '/*.tmp') + glob.glob(D + '/*.crdownload') + glob.glob(D + '/*.mp4') + glob.glob(VP + '/*_1080p.mp4'):
        try:
            if os.path.getmtime(f) >= desde and os.path.basename(f) not in ya:
                c.append(f)
        except OSError:
            pass
    return sorted(c, key=lambda f: os.path.getmtime(f) if os.path.exists(f) else 0, reverse=True)


t0 = time.time()
while time.time() - t0 < espera and 'ok' not in res:
    for f in candidatos():
        try:
            s1 = os.path.getsize(f); time.sleep(1.0); s2 = os.path.getsize(f)
        except OSError:
            continue
        if s1 != s2 or s2 < 1e6:
            res['creciendo'] = os.path.basename(f); continue
        d = durac(f)
        if d is None or abs(d - dur) > 1.5:
            continue
        try:
            shutil.copyfile(f, dst + '.parcial')
        except OSError as e:
            res['error_copia'] = str(e); continue
        if durac(dst + '.parcial') is None:
            os.remove(dst + '.parcial'); continue
        os.replace(dst + '.parcial', dst)
        open(usados, 'a', encoding='utf-8').write(os.path.basename(f) + '\n')
        res.update(ok=dst, dur=d, bytes=os.path.getsize(dst), fuente=os.path.basename(f))
        break
    else:
        time.sleep(1.5)
print(json.dumps(res, ensure_ascii=True))
