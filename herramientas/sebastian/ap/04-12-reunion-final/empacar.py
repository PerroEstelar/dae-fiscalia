"""Paquetes SCORM de Audiencias preliminares para el aula 120 (revisión de Ana Salinas, 3/12/2026; copia del empacador de la ronda 16).
Para cada lección: ZIP de /home/claude/ap0212/w/<lec>, «antes» = SHA del paquete que hoy sirve el aula (zbase/esperado.json),
lista de archivos cambiados (para leerlos del aula después de subir) y partes de ≤ 10,4 MB. Escribe zips/info.json e inyector.js."""
import json, hashlib, zipfile, os, sys, re
from pathlib import Path
R = Path('/home/claude/ap0412'); W = R / 'w'; B = R / 'base'; Z = R / 'zips'; P = Z / 'partes'
ESP = json.loads(Path('/home/claude/ap0212/zips/info.json').read_text())   # lo que sirve hoy el aula (subido el 3/12, ronda 16, comprobado)
PARTE = 10_400_000
sha = lambda b: hashlib.sha256(b).hexdigest()


def archivos(d):
    return sorted(p for p in d.rglob('*'))


def empacar(l):
    nombre = '%s-scorm12.zip' % l; dest = Z / nombre
    with zipfile.ZipFile(dest, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p in archivos(W / l):
            rel = p.relative_to(W / l).as_posix()
            if p.is_dir(): z.writestr(zipfile.ZipInfo(rel + '/', date_time=(2026, 12, 4, 11, 0, 0)), b'')
            else:
                zi = zipfile.ZipInfo(rel, date_time=(2026, 12, 4, 11, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
                z.writestr(zi, p.read_bytes(), compresslevel=6)
    b = dest.read_bytes()
    with zipfile.ZipFile(dest) as z: assert z.testzip() is None and 'imsmanifest.xml' in z.namelist()
    cambios = []
    for p in archivos(W / l):
        if p.is_dir(): continue
        rel = p.relative_to(W / l); q = B / l / rel
        if not q.exists() or q.read_bytes() != p.read_bytes(): cambios.append([rel.as_posix(), sha(p.read_bytes())[:16]])
    salen = [p.relative_to(B / l).as_posix() for p in archivos(B / l) if p.is_file() and not (W / l / p.relative_to(B / l)).exists()]
    n = (len(b) + PARTE - 1) // PARTE
    for i in range(n): (P / ('%s.p%02d' % (nombre, i + 1))).write_bytes(b[i * PARTE:(i + 1) * PARTE])
    e = ESP[nombre]
    return nombre, dict(cm=e['cm'], bytes=len(b), sha=sha(b), antes=e['sha'], n=n, cambios=cambios, salen=salen)


if __name__ == '__main__':
    Z.mkdir(exist_ok=True); P.mkdir(exist_ok=True)
    for f in list(Z.glob('*.zip')) + list(P.glob('*')): f.unlink()
    lecs = sys.argv[1:] or sorted(p.name for p in W.glob('ap-u*'))
    N = {}
    for l in lecs:
        k, v = empacar(l); N[k] = v
        print(k, v['cm'], v['bytes'], v['n'], 'partes', len(v['cambios']), 'cambiados', ('salen ' + str(v['salen'])) if v['salen'] else '')
    (Z / 'info.json').write_text(json.dumps(N, indent=1), encoding='utf-8')
    base = Path('/home/claude/clap/zips16/inyector.js').read_text(encoding='utf-8')
    i = base.index('window._N=')
    j = base.index('\n', i)
    (Z / 'inyector.js').write_text(base[:i] + 'window._N=' + json.dumps({k: {x: v[x] for x in ('cm', 'bytes', 'sha', 'antes', 'n', 'cambios')} for k, v in N.items()}, separators=(',', ':')) + ';' + base[j:], encoding='utf-8')
    print('inyector', (Z / 'inyector.js').stat().st_size)
