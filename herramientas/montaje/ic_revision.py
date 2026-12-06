# Hoja de revisión de la entrega MP4 de la introducción o del cierre del curso (te_revision.py con el plan de DAE_PLAN).
import glob, json, os, re, subprocess, sys
import importlib as _il  # noqa: E402
# el plan sale de DAE_PLAN (plan_ic, plan_cc, plan_bi, plan_bc, plan_u4l1…): se busca en cursos/
_plan = os.environ.get('DAE_PLAN', 'plan_ic')
for _r, _ds, _fs in os.walk(r'D:\DAE\_repo\cursos'):
    if _plan + '.py' in _fs:
        sys.path.insert(0, _r)
        break
P = _il.import_module(_plan)  # noqa: E402
from PIL import Image, ImageDraw, ImageFont
FB = glob.glob(os.path.expanduser('~') + '/AppData/Local/Microsoft/WinGet/Packages/Gyan.FFmpeg*/*/bin')[0]
f = '%s/05 EXPORTS/%s.mp4' % (P.R, P.EXPORT % int(sys.argv[1]))   # la entrega es MP4
j = json.loads(subprocess.run([FB + '/ffprobe.exe', '-v', 'error', '-count_packets', '-show_streams', '-of', 'json', f], capture_output=True, text=True).stdout)
v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]
a = [s for s in j['streams'] if s['codec_type'] == 'audio']
r = subprocess.run([FB + '/ffmpeg.exe', '-hide_banner', '-nostats', '-i', f, '-vn', '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True, errors='replace').stderr
s = r[r.rfind('Summary'):]
print(v['codec_name'], v.get('profile'), v['width'], v['height'], v['nb_read_packets'], 'audio', bool(a), re.findall(r'(I|Peak):\s+(-?[\d.]+)', s), os.path.getsize(f) // 1000000, 'MB')
clip = float(subprocess.run([FB + '/ffprobe.exe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', P.COMPUESTO], capture_output=True, text=True).stdout)
fin = P.CLIP0 + int(round(clip * P.FPS))
marcas = [('intro', 100), ('titulo', 300)] + [(c, (P.cuadro(a) + P.cuadro(b)) // 2 if t == 'carton' else P.cuadro(b) - 20) for c, t, a, b, _ in P.ITEMS]
marcas += [('cierre', fin + 30), ('cierre', fin + 120), ('cierre', fin + 200), ('outro', fin + 275), ('outro', fin + 365), ('outro', fin + 395)]
if getattr(P, 'SIN_TITULO', False):      # sin cartones nuestros: el clip pegado al intro y al outro (ver ic_linea)
    marcas = [('intro', 100), ('intro', 190), ('clip', P.CLIP0 + 5), ('clip', P.CLIP0 + 150)]
    marcas += [(c, (P.cuadro(a) + P.cuadro(b)) // 2 if t == 'carton' else P.cuadro(b) - 20) for c, t, a, b, _ in P.ITEMS]
    marcas += [('clip', fin - 120), ('clip', fin - 5), ('outro', fin + 5), ('outro', fin + 90), ('outro', fin + 180)]
os.makedirs(P.TMP + '/rev', exist_ok=True)
col = 6; out = Image.new('RGB', (480 * col, 300 * ((len(marcas) + col - 1) // col)), 'black'); d = ImageDraw.Draw(out)
for i, (nm, fr) in enumerate(marcas):
    p = P.TMP + '/rev/%03d.png' % i
    if os.path.exists(p):
        os.remove(p)
    subprocess.run([FB + '/ffmpeg.exe', '-y', '-v', 'error', '-ss', '%.3f' % (fr / P.FPS), '-i', f, '-frames:v', '1', '-vf', 'scale=480:270', p])
    x, y = (i % col) * 480, (i // col) * 300
    if os.path.exists(p):      # un -ss en los últimos cuadros puede no devolver nada
        out.paste(Image.open(p), (x, y))
    d.text((x + 6, y + 276), '%s %d' % (nm, fr), fill='white')
out.save(P.TMP + '/hoja_rev_%s.jpg' % sys.argv[1], quality=82)
print('hoja lista')
