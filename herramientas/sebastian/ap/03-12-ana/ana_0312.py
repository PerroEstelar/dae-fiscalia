"""Audiencias preliminares · revisión de Ana Salinas (documento del 3/12/2026), solo dentro de las lecciones.
Parte de la copia exacta de lo que sirve el aula 120 (base = w antes de correr) y cambia únicamente lo que pide el documento:
  1.1 p. 1  la ventana abierta no repite el título del cajón («No se quitaron los títulos de los cajones»; reunión 2/12, 21:05)
  3.1 p. 4, 5 y 8  las tres fases con a, b y c, como el párrafo que las anuncia
  3.2 p. 48  introducción breve de la matriz comparativa de TOI (mismo modelo que la de la 3.3, p. 37)
  4.1 p. 2 y 3  viñeta en lugar de número
  4.2 p. 6  número solo en las tres objeciones principales; las otras dos con viñeta
  4.3 p. 1  el cuarto recuadro (no es una de las tres piezas) con viñeta
Uso: python3 ana_0312.py   (idempotente: vuelve a partir de base/)"""
import json, re, shutil, sys
from pathlib import Path
sys.path.insert(0, '/home/claude/clap/herr')
from clara_lib import Lec, ESC_RE

R = Path('/home/claude/apana'); B = R / 'base'; W = R / 'w'
MARCA = 'AP 3/12/2026 · revisión de Ana Salinas'
VER = '0312ana1'
RX = re.compile(r'(<script type="application/json" id="contenido">)(.*?)(</script>)', re.S)
RXD = re.compile(r'(<script type="application/json" id="datos">)(.*?)(</script>)', re.S)
REG = []


def una(t, viejo, nuevo, que):
    assert t.count(viejo) == 1, (que, t.count(viejo)); return t.replace(viejo, nuevo)


def escena(l, p):
    """Número de escena (index.html?escena=n) de la página p de la lección l."""
    d = Lec(str(W / l)).pg(p); assert d['tipo'] == 'index', (l, p, d['tipo'])
    return int(ESC_RE.search(d['sec']).group(3))


def ruta(l): return W / l / ('unidad-0%s' % l[4]) / ('leccion-0%s' % l[-1])


def escenas(l, cambios):
    """cambios: {página: {clave: valor}} sobre el JSON de escenas de index.html, con el texto de las demás claves intacto."""
    f = ruta(l) / 'index.html'; t = f.read_text(encoding='utf-8'); m = RX.search(t); d = json.loads(m.group(2))
    for p, kv in cambios.items():
        n = escena(l, p); e = d['scenes'][n - 1]
        for k, v in kv.items(): e[k] = v
        REG.append((l, p, 'escena %d' % n, json.dumps(kv, ensure_ascii=False)))
    t = t[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + t[m.end(2):]
    f.write_text(t, encoding='utf-8')


# ---- vistas: «letras» y «vinetas» en la página de recuadros (ap-vistas.js/.css de cada paquete que lo usa)
JS_VIEJO = "if (!t) { cuenta++; if (num) num.textContent = String(cuenta);"
JS_NUEVO = ("/* %s: «vinetas» = viñeta en lugar de número (true: todos los recuadros; lista: las posiciones que no son parte de la\n"
            "         enumeración); «letras» = los recuadros se cuentan a, b, c, como el párrafo que los anuncia. */\n"
            "      if (!t && (E.vinetas === true || (E.vinetas || []).indexOf(i) >= 0)) { if (num) { num.textContent = ''; num.classList.add('lec-n-vineta'); } b.classList.add('lec-vineta'); return; }\n"
            "      if (!t) { cuenta++; if (num) num.textContent = E.letras ? String.fromCharCode(96 + cuenta) : String(cuenta);" % MARCA)
NAV_VIEJO = "if (tb) bt.classList.add('lec-i-' + tb);"
NAV_NUEVO = ("if (tb) bt.classList.add('lec-i-' + tb);\n      if (nb && nb.classList.contains('lec-n-vineta')) { bt.classList.add('lec-i-vineta'); bt.firstChild.innerHTML = '<span class=\"lec-punto\" aria-hidden=\"true\"></span>'; }")
CSS = ('\n/* %s: viñeta (un punto) en lugar del número del recuadro y del recorrido */\n'
       '.lec-n.lec-n-vineta{font-size:0;width:12px;height:12px;margin:7px}\n'
       '.lec-escalera .lec-n.lec-n-vineta{width:14px;height:14px;left:-30px;top:17px;margin:0}\n'
       '.lec-item.lec-i-vineta .lec-punto{display:block;width:8px;height:8px;border-radius:50%%;background:currentColor}\n' % MARCA)


def vistas(l):
    c = W / l / ('unidad-0%s' % l[4]) / 'comun'
    f = c / 'ap-vistas.js'; t = f.read_text(encoding='utf-8'); t = una(t, JS_VIEJO, JS_NUEVO, l + ' js'); t = una(t, NAV_VIEJO, NAV_NUEVO, l + ' nav'); f.write_text(t, encoding='utf-8')
    f = c / 'ap-vistas.css'; f.write_text(f.read_text(encoding='utf-8') + CSS, encoding='utf-8')
    f = ruta(l) / 'index.html'; t = f.read_text(encoding='utf-8')
    t = una(t, 'ap-vistas.css?v=70431bf0', 'ap-vistas.css?v=' + VER, l + ' css v'); t = una(t, 'ap-vistas.js?v=70431bf0', 'ap-vistas.js?v=' + VER, l + ' js v')
    f.write_text(t, encoding='utf-8'); REG.append((l, '-', 'comun', 'ap-vistas.js/.css: letras y viñetas'))


# ---- 1.1, página 1: la ventana abierta sin el título que ya lleva el cajón
VENTANA = ('<script>/* %s: «No se quitaron los títulos de los cajones» (reunión del 2/12, 21:05: «dentro también dice…, es una repetidera»).'
           ' En la página que lo pide, la ventana abierta no repite el título del cajón; el cajón lo conserva. */'
           '(function(){try{var n=+new URLSearchParams(location.search).get(\'escena\')||1,e=JSON.parse(document.getElementById(\'contenido\').textContent).scenes[n-1];'
           'if(e&&e.ventanaSinTitulo){var s=document.createElement(\'style\');s.textContent=\'.lector.amplia .hoja-cab,.lector .hoja-cab{justify-content:flex-end;border-bottom:0;padding-bottom:0;margin-bottom:2px}.lector .hoja-cab>.lectura-eyebrow{display:none}\';document.head.appendChild(s);}}catch(x){}})();</script>' % MARCA)


def u1l1():
    l = 'ap-u1-l1'; escenas(l, {1: {'ventanaSinTitulo': True}})
    f = ruta(l) / 'index.html'; t = f.read_text(encoding='utf-8')
    t = una(t, '<script src="../comun/objetos.js', VENTANA + '\n<script src="../comun/objetos.js', l + ' ventana'); f.write_text(t, encoding='utf-8')


def u3l1():
    l = 'ap-u3-l1'; vistas(l); escenas(l, {4: {'letras': True}, 5: {'letras': True}, 8: {'letras': True}})


INTRO_TOI = ('La siguiente matriz compara las técnicas ordinarias de investigación: su finalidad, los derechos fundamentales involucrados, '
             'su fundamentación y el control judicial que requieren.')


def u3l2():
    l = 'ap-u3-l2'; f = ruta(l) / 'matriz.html'; t = f.read_text(encoding='utf-8')
    t = una(t, "lz.setAttribute('aria-label', 'Tabla: ' + d.t);",
            "lz.setAttribute('aria-label', 'Tabla: ' + d.t);\n  /* %s: la matriz se presenta con su introducción, arriba, como la de la Lección 3 (es un recurso de la unidad) */\n"
            "  if (d.intro) { var pi = document.createElement('p'); pi.className = 'intro mz-intro'; pi.textContent = d.intro; lz.insertBefore(pi, Z); "
            "Z.style.paddingTop = (pi.offsetHeight + 22) + 'px'; }" % MARCA, 'matriz')
    m = RXD.search(t); d = json.loads(m.group(2)); assert list(d) == ['48'] and 'intro' not in d['48']
    d['48']['intro'] = INTRO_TOI
    t = t[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + t[m.end(2):]
    f.write_text(t, encoding='utf-8'); REG.append((l, 48, 'matriz 48', 'introducción: ' + INTRO_TOI))


def u4():
    for l in ('ap-u4-l1', 'ap-u4-l2', 'ap-u4-l3'): vistas(l)
    escenas('ap-u4-l1', {2: {'vinetas': True}, 3: {'vinetas': True}})
    escenas('ap-u4-l2', {6: {'vinetas': [3, 4]}})
    escenas('ap-u4-l3', {1: {'vinetas': [4]}})


if __name__ == '__main__':
    for l in ('ap-u1-l1', 'ap-u3-l1', 'ap-u3-l2', 'ap-u4-l1', 'ap-u4-l2', 'ap-u4-l3'):
        shutil.rmtree(W / l, ignore_errors=True); shutil.copytree(B / l, W / l)
    u1l1(); u3l1(); u3l2(); u4()
    (R / 'reg').mkdir(exist_ok=True); (R / 'reg' / 'registro_ana.json').write_text(json.dumps(REG, ensure_ascii=False, indent=1), encoding='utf-8')
    for r in REG: print(*r)
