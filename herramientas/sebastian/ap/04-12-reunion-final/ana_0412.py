"""Audiencias preliminares · reunión final con Ana Salinas (4/12/2026, min 18:03–19:40), Unidad 4 · Lección 4, página 10 de 16
(«4.3. Justicia restaurativa en las audiencias preliminares: mecanismos de aplicación y ejemplos prácticos»).
Ana: las reglas de los artículos 519 y 520 «son parte del mismo artículo»; «Protección de las garantías procesales» y «Ausencia de
coacción» no van como recuadros 3 y 4, sino «sin número… solo en este cajón», el de «Artículos 519 y 520 CPP».
Se hace con un subtítulo interno («subint», h4) que no abre recuadro ni entra en el recorrido. El texto no cambia.
Uso: python3 ana_0412.py   (idempotente: parte de base/)"""
import json, re, shutil
from pathlib import Path
R = Path('/home/claude/ap0412'); B = R / 'base' / 'ap-u4-l4'; W = R / 'w' / 'ap-u4-l4'
MARCA = 'AP 4/12/2026 · reunión final con Ana Salinas'
VER = '0412ana1'
RX = re.compile(r'(<script type="application/json" id="contenido">)(.*?)(</script>)', re.S)

def una(t, v, n, q):
    assert t.count(v) == 1, (q, t.count(v)); return t.replace(v, n)

shutil.rmtree(W, ignore_errors=True); shutil.copytree(B, W)
U = W / 'unidad-04'
f = U / 'leccion-04' / 'index.html'; t = f.read_text(encoding='utf-8'); m = RX.search(t); D = json.loads(m.group(2))
e = D['scenes'][9]
assert e['seccion'].startswith('4.3. Justicia restaurativa en las audiencias preliminares')
fl = e['bloques'][0]['flujo']
n = 0
for z in fl:
    if z.get('t') == 'sub' and z['x'] in ('Protección de las garantías procesales', 'Ausencia de coacción'):
        z['t'] = 'subint'; n += 1
assert n == 2
e['rotulos'] = [r for r in e['rotulos'] if r not in ('Protección de las garantías procesales', 'Ausencia de coacción')]
e['_ana_0412'] = MARCA + ': «Protección de las garantías procesales» y «Ausencia de coacción» dentro del recuadro de los artículos 519 y 520, sin número'
t = t[:m.start(2)] + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + t[m.end(2):]
t = una(t, 'comun/app.js?v=21594428', 'comun/app.js?v=' + VER, 'app v')
t = una(t, 'comun/ap-vistas.css?v=63c603a8', 'comun/ap-vistas.css?v=' + VER, 'css v')
f.write_text(t, encoding='utf-8')

f = U / 'comun' / 'app.js'; a = f.read_text(encoding='utf-8')
a = una(a, "      if (z.t === 'sub') return '<h3 class=\"cmp-sub\">' + esc(may(z.x)) + '</h3>';",
        "      /* %s: «subint» = subtítulo dentro del recuadro en curso (no abre recuadro ni va al recorrido). */\n"
        "      if (z.t === 'subint') return '<h4 class=\"cmp-subint\">' + esc(may(z.x)) + '</h4>';\n"
        "      if (z.t === 'sub') return '<h3 class=\"cmp-sub\">' + esc(may(z.x)) + '</h3>';" % MARCA, 'app sub')
f.write_text(a, encoding='utf-8')
f = U / 'comun' / 'ap-vistas.css'
f.write_text(f.read_text(encoding='utf-8') + '\n/* %s: subtítulo interno del recuadro, sin número */\n'
             '.lec-bloque h4.cmp-subint{margin:14px 0 6px;font:800 15px/1.3 Montserrat,Arial,sans-serif;color:#2F4F45}\n' % MARCA, encoding='utf-8')
print('ok', e['rotulos'])
