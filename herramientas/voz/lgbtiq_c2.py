# -*- coding: utf-8 -*-
r"""ED C2 (Jairo Montero Salas): la voz dice «LGBTI» (ele ge be te i) y pasa a «LGBTIQ» (ele ge be te i cu) (30 nov 2026).

Pedido de Sebastian: los cartones ya dicen LGBTIQ; que la voz y el srt tambien. Son tres bloques de Pilar:
b02_el_activista (el cartón p01), b16_parte_civil (sin cartón) y b21_decenas (el cartón p20).

Es la cirugia de `incapacidad_c1.py` aplicada a una sola palabra: de cada bloque se pide una toma nueva con el
texto corregido (ElevenLabs, Pilar, mismo modelo y ajustes; la llave nunca se imprime) y en el master solo se
reemplaza la palabra «ele ge be te i» por «ele ge be te i cu»; lo que la palabra nueva tiene de mas sale de la
primera pausa que sigue (o del silencio final del bloque), asi que el master mide EXACTAMENTE lo mismo y la
rejilla, los cartones y la linea no se mueven.

    python lgbtiq_c2.py tomar      pide las tomas y transcribe tomas y master
    python lgbtiq_c2.py injertar   arma ED_C2_NARRADOR_v2.wav (el master no se toca: lo tiene Resolve)

Despues: `cirugia_ed.py C2 v=2 cambiar <master> <master_v2>`.
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import time

import numpy as np

H = r"D:\DAE\_repo\herramientas"
for s in ("voz", os.path.join("voz", "textos"), "montaje"):
    sys.path.insert(0, os.path.join(H, s))
import rutas_ed as R          # noqa: E402

FF = (sorted(glob.glob(r"C:\Users\call_\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe"))
      or ["ffmpeg"])[-1]
V = R.voces("C2")
MASTER = os.path.join(V, "ED_C2_NARRADOR.wav")
MASTER_V2 = MASTER[:-4] + "_v2.wav"
TRABAJO = os.path.join(V, "_lgbtiq")
PILAR = "x6LHvMgpXmty838MUqHh"
SR = 48000
BLOQUES = ["02_b02_el_activista", "16_b16_parte_civil", "21_b21_decenas"]


def nombre(b):
    return "ED_C2_%s" % b


def entra_sale(b):
    rj = json.load(open(os.path.join(V, "ED_C2_rejilla.json"), encoding="utf-8"))
    clave = b.split("_", 1)[1]
    for t in rj["tramos"]:
        if t["bloque"] == clave:
            return t["entra"], t["sale"]
    raise SystemExit("no esta %s en la rejilla" % clave)


def stt(p):
    import stt_ed
    w = p.rsplit(".", 1)[0] + "__16k.wav"
    subprocess.run([FF, "-y", "-v", "error", "-i", p, "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", w], check=True)
    d = stt_ed.stt(w)
    assert len(palabras(d)) > 5, ("el STT devolvio pocas palabras", d.get("text"))
    return d


def palabras(d):
    return [(w["text"], w["start"], w["end"]) for w in d["words"] if w["type"] == "word"]


def tramo_master(salida, b, fuente=None):
    e, s = entra_sale(b)
    subprocess.run([FF, "-y", "-v", "error", "-ss", "%.3f" % (e - 0.3), "-t", "%.3f" % (s - e + 1.1), "-i", fuente or MASTER,
                    "-ac", "1", "-c:a", "pcm_s16le", salida], check=True)


def texto_nuevo(b):
    viejo = open(os.path.join(V, "textos_tts", "pilar", nombre(b) + ".txt"), encoding="utf-8").read()
    nuevo, n = re.subn(r"ele ge be te i\b", "ele ge be te i cu", viejo)
    assert n == 1, (b, n)
    return nuevo


def tomar():
    os.makedirs(TRABAJO, exist_ok=True)
    for b in BLOQUES:
        toma = os.path.join(TRABAJO, nombre(b) + "__lgbtiq.mp3")
        txt = os.path.join(TRABAJO, nombre(b) + "__lgbtiq.txt")
        open(txt, "w", encoding="utf-8", newline="\n").write(texto_nuevo(b))
        if os.path.exists(toma):
            shutil.move(toma, toma.replace(".mp3", "__%s.mp3" % time.strftime("%H%M%S")))
        q = subprocess.run([sys.executable, os.path.join(H, "voz", "elevenlabs.py"), "decir", txt, PILAR, toma],
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env=dict(os.environ, PYTHONUTF8="1"))
        print((q.stdout + q.stderr)[-300:].encode("ascii", "replace").decode(), flush=True)
        d = stt(toma)
        json.dump(d, open(toma.replace(".mp3", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(b, "toma nueva:", d["text"].encode("ascii", "replace").decode(), flush=True)
        tramo = os.path.join(TRABAJO, nombre(b) + "__master_tramo.wav")
        tramo_master(tramo, b)
        m = stt(tramo)
        json.dump(m, open(tramo.replace(".wav", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(b, "master:", m["text"].encode("ascii", "replace").decode(), flush=True)
    print("LISTO tomar", flush=True)


def lee(p, sr=SR):
    o = subprocess.run([FF, "-v", "error", "-i", p, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(o, np.float32).reshape(-1, 2).copy()


def db_10ms(m):
    h = int(0.010 * SR)
    n = len(m) // h
    return 20 * np.log10(np.sqrt((m[:n * h].reshape(n, h) ** 2).mean(axis=1)) + 1e-9), h


def pico_db(x, t0, t1):
    db, _ = db_10ms(x[int(t0 * SR):int(t1 * SR)].mean(axis=1))
    return float(db.max())


def rms_voz(x, umbral):
    m = x.mean(axis=1)
    db, h = db_10ms(m)
    n = len(db)
    t = m[:n * h].reshape(n, h)[db > umbral]
    return float(np.sqrt((t ** 2).mean()))


def limitar(x, techo, ms=5.0):
    from scipy.ndimage import minimum_filter1d, uniform_filter1d
    a = int(SR * ms / 1000)
    pk = np.abs(x).max(axis=1)
    g = np.minimum(1.0, techo / np.maximum(pk, 1e-9))
    g = uniform_filter1d(minimum_filter1d(g, size=2 * a + 1), size=a + 1)
    return (x * g[:, None]).astype(np.float32), float(g.min()), float((g < 0.999).sum()) / SR


def corte(x, t0, t1, tarde):
    """Tiempo (s) de un tramo de 10 ms de minima energia dentro de [t0, t1): el ultimo de los casi minimos si
    `tarde`, el primero si no (que el corte quede pegado al lado de la palabra que se conserva)."""
    a = int(round(t0 * SR))
    db, h = db_10ms(x[a:int(round(t1 * SR))].mean(axis=1))
    cand = np.where(db <= db.min() + 3.0)[0]
    k = cand[-1] if tarde else cand[0]
    return (a + k * h + h // 2) / SR, float(db[k])


def silencio(x, desde, hasta, um, largo=0.18):
    """Primera racha de >= `largo` s por debajo de `um` dB desde `desde`: (inicio, fin) en s; fin = primer tramo con voz."""
    a = int(round(desde * SR))
    db, h = db_10ms(x[a:int(round(hasta * SR))].mean(axis=1))
    k = 0
    while k < len(db):
        if db[k] < um:
            j = k
            while j < len(db) and db[j] < um:
                j += 1
            if (j - k) * h / SR >= largo or j == len(db):
                return (a + k * h) / SR, (a + j * h) / SR
            k = j
        else:
            k += 1
    raise SystemExit("no hay pausa entre %.2f y %.2f" % (desde, hasta))


def indice(ps):
    return [k for k, p in enumerate(ps) if p[0].upper().startswith("LGBT")][0]


def injerta(mas, b, informe):
    S = lambda t: int(round(t * SR))
    e, s = entra_sale(b)
    rj = json.load(open(os.path.join(V, "ED_C2_rejilla.json"), encoding="utf-8"))
    clave = b.split("_", 1)[1]
    nombres = [t["bloque"] for t in rj["tramos"]]
    sig = rj["tramos"][nombres.index(clave) + 1]["entra"]
    T0 = e - 0.3
    d = json.load(open(os.path.join(TRABAJO, nombre(b) + "__lgbtiq.json"), encoding="utf-8"))
    m = json.load(open(os.path.join(TRABAJO, nombre(b) + "__master_tramo.json"), encoding="utf-8"))
    pn, pm = palabras(d), palabras(m)
    i_n, i_m = indice(pn), indice(pm)
    assert pn[i_n][0].upper() == "LGBTIQ" and pm[i_m][0].upper() == "LGBTI", (pn[i_n][0], pm[i_m][0])
    nue = lee(os.path.join(TRABAJO, nombre(b) + "__lgbtiq.mp3"))
    um = pico_db(mas, e, s) - 38
    un = pico_db(nue, 0, len(nue) / SR) - 38
    # cortes: antes de la palabra (pegado a ella) y despues (pegado a ella)
    c1m, d1m = corte(mas, T0 + pm[i_m - 1][2] - 0.02, T0 + pm[i_m][1] + 0.04, True)
    c2m, d2m = corte(mas, T0 + pm[i_m][2] - 0.03, T0 + pm[i_m + 1][1] + 0.02, False)
    c1n, d1n = corte(nue, pn[i_n - 1][2] - 0.02, pn[i_n][1] + 0.04, True)
    c2n, d2n = corte(nue, pn[i_n][2] - 0.03, pn[i_n + 1][1] + 0.02, False)
    pico = pico_db(mas, e, s)
    for t, dd in ("c1m", d1m), ("c2m", d2m), ("c1n", d1n), ("c2n", d2n):
        assert dd < pico - 15, (b, t, dd, pico)
        if dd > pico - 26:
            print("   aviso %s %s: corte a %.1f dB del pico (sin silencio claro)" % (b, t, pico - dd), flush=True)
    # la pausa que absorbe la diferencia: la primera de >= 0,18 s despues de la palabra
    p_on, p_off = silencio(mas, c2m + 0.05, sig + 1.0, um)
    P0, P1 = p_on + 0.04, p_off - 0.04
    palabra_n = nue[S(c1n):S(c2n)].copy()
    L = len(palabra_n)
    dif = L - (S(c2m) - S(c1m))                      # cuanto mas dura la palabra nueva (muestras)
    pausa = (S(P1) - S(P0)) - dif
    # nivel: la voz de las palabras que preceden (las mismas en las dos tomas)
    g = rms_voz(mas[S(e):S(c1m)], um) / max(1e-9, rms_voz(nue[0:S(c1n)], un))
    palabra_n *= g
    techo = float(np.abs(mas[S(e):S(s)]).max())
    palabra_n, gmin, t_lim = limitar(palabra_n, techo)
    f = int(0.008 * SR)
    rampa = np.linspace(0, 1, f, dtype=np.float32)[:, None]
    palabra_n[:f] *= rampa
    palabra_n[-f:] *= rampa[::-1]
    cola = mas[S(c2m):S(P0)].copy()
    cola[:f] *= rampa
    larga = S(P1) - S(P0)
    assert pausa >= int(0.15 * SR), (b, "la pausa quedaria de %.3f s" % (pausa / SR))
    if pausa <= larga:
        a = pausa // 2
        pausa_seg = np.concatenate([mas[S(P0):S(P0) + a], mas[S(P1) - (pausa - a):S(P1)]])
    else:
        pausa_seg = np.concatenate([mas[S(P0):S(P1)], mas[S(P0):S(P0) + (pausa - larga)]])
    nuevo = np.concatenate([palabra_n, cola, pausa_seg])
    assert len(nuevo) == S(P1) - S(c1m), (len(nuevo), S(P1) - S(c1m))
    mas[S(c1m):S(P1)] = nuevo
    informe.append(dict(bloque=b, entra=e, c1m=c1m, c2m=c2m, P0=P0, P1=P1, vieja_s=(S(c2m) - S(c1m)) / SR,
                        nueva_s=L / SR, dif_s=dif / SR, pausa_antes=(S(P1) - S(P0)) / SR, pausa_ahora=pausa / SR,
                        ganancia_db=20 * np.log10(g), limitador_db=-20 * np.log10(gmin), limitador_ms=1000 * t_lim,
                        corte_dB=[d1m, d2m, d1n, d2n]))
    return S(c1m), S(P1)


def injertar():
    mas = lee(MASTER)
    orig = mas.copy()
    informe, tramos = [], []
    for b in BLOQUES:
        tramos.append(injerta(mas, b, informe))
    for r in informe:
        print("%s: palabra vieja %.3f s, nueva %.3f s (%+.3f) - pausa %.3f -> %.3f s - ganancia %+.2f dB, limitador %.1f dB/%.0f ms"
              % (r["bloque"], r["vieja_s"], r["nueva_s"], r["dif_s"], r["pausa_antes"], r["pausa_ahora"],
                 r["ganancia_db"], r["limitador_db"], r["limitador_ms"]), flush=True)
        print("   cortes (dB) %s - tramo %.3f-%.3f s" % ([round(x, 1) for x in r["corte_dB"]], r["c1m"], r["P1"]), flush=True)
    assert len(mas) == len(orig)
    tmp = MASTER_V2[:-4] + "__nuevo.wav"
    pr = subprocess.run([FF, "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", tmp],
                        input=mas.astype(np.float32).tobytes())
    assert pr.returncode == 0
    if os.path.exists(MASTER_V2):
        d_ = os.path.join(V, "_descartes")
        os.makedirs(d_, exist_ok=True)
        shutil.move(MASTER_V2, os.path.join(d_, "ED_C2_NARRADOR_v2__%s.wav" % time.strftime("%H%M%S")))
    os.replace(tmp, MASTER_V2)
    otro = lee(MASTER_V2)
    print("muestras %d = %d" % (len(orig), len(otro)), flush=True)
    assert len(otro) == len(orig)
    fuera = np.ones(len(orig), bool)
    for a, c in tramos:
        fuera[a:c] = False
    print("fuera de los tres tramos: diferencia maxima %.2e" % np.abs(otro[fuera] - orig[fuera]).max(), flush=True)
    for b in BLOQUES:
        oir = os.path.join(TRABAJO, nombre(b) + "__master_v2_tramo.wav")
        tramo_master(oir, b, MASTER_V2)
        c = stt(oir)
        json.dump(c, open(oir.replace(".wav", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(b, "STT nuevo:", c["text"].encode("ascii", "replace").decode(), flush=True)
    print("LISTO injertar", flush=True)


def evaluar(b, toma_mp3=None, toma_json=None):
    """Margen (dB bajo el pico del bloque) en los cuatro cortes: hay silencio claro si pasa de 26."""
    e, s = entra_sale(b)
    mas = lee(MASTER)
    d = json.load(open(toma_json or os.path.join(TRABAJO, nombre(b) + "__lgbtiq.json"), encoding="utf-8"))
    m = json.load(open(os.path.join(TRABAJO, nombre(b) + "__master_tramo.json"), encoding="utf-8"))
    pn, pm = palabras(d), palabras(m)
    i_n, i_m = indice(pn), indice(pm)
    if pn[i_n][0].upper() != "LGBTIQ":
        return None
    nue = lee(toma_mp3 or os.path.join(TRABAJO, nombre(b) + "__lgbtiq.mp3"))
    T0 = e - 0.3
    pico = pico_db(mas, e, s)
    r = []
    for x, a, bb, tarde in ((mas, T0 + pm[i_m - 1][2] - 0.02, T0 + pm[i_m][1] + 0.04, True),
                            (mas, T0 + pm[i_m][2] - 0.03, T0 + pm[i_m + 1][1] + 0.02, False),
                            (nue, pn[i_n - 1][2] - 0.02, pn[i_n][1] + 0.04, True),
                            (nue, pn[i_n][2] - 0.03, pn[i_n + 1][1] + 0.02, False)):
        r.append(round(pico - corte(x, a, bb, tarde)[1], 1))
    return r, round((pn[i_n][2] - pn[i_n][1]) - (pm[i_m][2] - pm[i_m][1]), 3)


def reintentar(b, tope=6):
    """Pide tomas nuevas del bloque hasta que los cuatro cortes tengan silencio claro (>= 26 dB bajo el pico)."""
    txt = os.path.join(TRABAJO, nombre(b) + "__lgbtiq.txt")
    for k in range(2, tope + 1):
        toma = os.path.join(TRABAJO, nombre(b) + "__lgbtiq_k%d.mp3" % k)
        q = subprocess.run([sys.executable, os.path.join(H, "voz", "elevenlabs.py"), "decir", txt, PILAR, toma],
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env=dict(os.environ, PYTHONUTF8="1"))
        d = stt(toma)
        jf = toma.replace(".mp3", ".json")
        json.dump(d, open(jf, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        ev = evaluar(b, toma, jf)
        print(b, "toma", k, d["text"][-60:].encode("ascii", "replace").decode(), ev, flush=True)
        if ev and min(ev[0]) >= 26:
            shutil.copy2(toma, os.path.join(TRABAJO, nombre(b) + "__lgbtiq.mp3"))
            shutil.copy2(jf, os.path.join(TRABAJO, nombre(b) + "__lgbtiq.json"))
            print(b, "elegida la toma", k, flush=True)
            return True
    print(b, "ninguna toma sirvio", flush=True)
    return False


def revisar():
    for b in BLOQUES:
        print(b, "cortes (dB bajo el pico):", evaluar(b), flush=True)
    print("LISTO revisar", flush=True)


def rehacer():
    for b in BLOQUES:
        ev = evaluar(b)
        if not ev or min(ev[0]) < 26:
            reintentar(b)
    revisar()


if __name__ == "__main__":
    {"tomar": tomar, "injertar": injertar, "revisar": revisar, "rehacer": rehacer}[sys.argv[1]]()
