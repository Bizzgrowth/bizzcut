#!/usr/bin/env python3
"""Exporta el banco BizzSound como producto: cada sonido del catálogo recortado, a 48 kHz / 24 bit, pico -1 dBFS y con
nombre limpio, en banco/BizzSound/<carpeta por uso>/. Añade las transiciones "reverse suave" (derivadas) al catálogo.
No toca las librerías de origen. Uso: python proyectos/promo-sonido-a/exportar_banco.py"""
import os, json, sys, unicodedata, shutil
import numpy as np, soundfile as sf
from math import gcd
from multiprocessing import Pool
from scipy.signal import resample_poly
AQUI = os.path.dirname(os.path.abspath(__file__)); DEST = f"{AQUI}/banco/BizzSound"; SR = 48000
CARPETA = {"Carga": "01_Transiciones", "Descarga": "01_Transiciones", "Apagado": "01_Transiciones", "Movimiento": "01_Transiciones",
           "Whoosh": "02_Whooshes", "Reverse suave": "03_Reverse", "Riser": "04_Risers", "Barrido arriba": "04_Risers", "Barrido abajo": "04_Risers",
           "Clic": "05_Clicks_UI", "Acierto": "05_Clicks_UI", "Error": "05_Clicks_UI", "Confirmación": "06_Notificaciones",
           "Pop": "07_Pops_Texto", "Destello": "07_Pops_Texto"}
POR_CAT = {"Impactos": "08_Impactos", "Glitch": "09_Glitch", "Texturas": "10_Texturas", "Ambientes": "11_Ambientes", "Percusión": "12_Percusion_Musical", "Orgánicos": "13_Foley_Organicos"}
def limpio(nombre):
    t = unicodedata.normalize("NFD", nombre); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return "BizzSound_" + "_".join(p.capitalize() for p in t.replace("-", " ").split())
def a48(y, sr):
    if sr == SR: return y
    g = gcd(SR, sr); return resample_poly(y, SR // g, sr // g, axis=0).astype("float32")
def toma(path, continuo):
    inf = sf.info(path); sr = inf.samplerate
    y, _ = sf.read(path, frames=-1 if continuo else int(15 * sr), dtype="float32", always_2d=True)
    m = y.mean(1); w = max(1, int(0.005 * sr)); n = len(m) // w
    env = np.abs(m[:n * w]).reshape(n, w).max(1); pk = env.max() + 1e-9; idx = np.flatnonzero(env > pk * 10 ** (-46 / 20))
    a0, b0 = idx[0], idx[-1] + 1
    if not continuo:
        cortes = np.flatnonzero(np.diff(idx) > 36)
        if len(cortes): b0 = idx[cortes[0]] + 1
    y = y[max(0, a0 * w - int(0.003 * sr)):min(len(y), b0 * w + int(0.06 * sr))]
    if y.shape[1] == 1: y = np.repeat(y, 2, 1)
    return a48(y[:, :2], sr)
def acabado(y):
    y = y - y.mean(0); ni = int(0.003 * SR); nf = min(int(0.03 * SR), len(y) // 3)
    y[:ni] *= np.linspace(0, 1, ni)[:, None]; y[-nf:] *= np.linspace(1, 0, nf)[:, None]
    return (y * (10 ** (-1 / 20) / (np.abs(y).max() + 1e-9))).astype("float32")
def reverse_suave(y, largo, lp):
    from pedalboard import Pedalboard, Reverb, LowpassFilter, HighpassFilter
    y = np.vstack([y, np.zeros((int((largo + 0.3) * SR), 2), "float32")])
    y = Pedalboard([HighpassFilter(60), Reverb(room_size=0.8, damping=0.6, wet_level=0.6, dry_level=0.5)])(np.ascontiguousarray(y.T), SR).T
    y = y[:int(largo * SR)][::-1].copy(); y = Pedalboard([LowpassFilter(lp), LowpassFilter(lp)])(np.ascontiguousarray(y.T), SR).T
    nfi = int(largo * 0.6 * SR); y[:nfi] *= (np.linspace(0, 1, nfi) ** 2)[:, None]; return y.astype("float32")
def medir(y):
    m = y.mean(1); S2 = np.abs(np.fft.rfft(m[:SR * 4] * np.hanning(min(len(m), SR * 4)))) ** 2; f = np.fft.rfftfreq(min(len(m), SR * 4), 1 / SR)
    cen = float((S2 * f).sum() / (S2.sum() + 1e-20)); nb = 24; e = np.abs(m[:len(m) // nb * nb]).reshape(nb, -1).max(1)
    return round(cen), [round(float(v), 2) for v in np.sqrt(e / (e.max() + 1e-9))]
def uno(c):
    try:
        y = toma(c["origen"], c["duracion_s"] >= 14.9)
        if c.get("receta"): y = reverse_suave(y, c["receta"]["largo_s"], c["receta"]["paso_bajo_hz"])
        y = acabado(y); carpeta = CARPETA.get(c["tipo"]) or POR_CAT[c["categoria"]]
        rel = f"banco/BizzSound/{carpeta}/{limpio(c['nombre'])}.wav"; os.makedirs(os.path.dirname(f"{AQUI}/{rel}"), exist_ok=True)
        sf.write(f"{AQUI}/{rel}", y, SR, subtype="PCM_24")
        c = dict(c, archivo=rel, carpeta=carpeta, duracion_s=round(len(y) / SR, 2), formato="WAV 48 kHz / 24 bit estéreo, pico -1 dBFS")
        if c.get("receta"): c["centroide_hz"], c["onda"] = medir(y)
        return c
    except Exception as e:
        print("ERR", c["id"], c["origen"], e, file=sys.stderr); return None
if __name__ == "__main__":
    d = json.load(open(f"{AQUI}/banco/catalogo.json")); son = [c for c in d["sonidos"] if not c.get("receta")]
    CY = "/media/dikay/Archivos/Samples & Pressets/Cymatics x Henry Fong - Artist Pack/Drum One Shots"
    fuentes = [f"Toms/Cymatics - Tom ({n}).wav" for n in ("Tent", "Boom", "Crossed", "Place", "Able", "Elder")] + [f"Kicks/Cymatics - Kick ({n}).wav" for n in ("Era", "Pick", "Future")] + \
              [f"Claps/Cymatics - Clap ({n}).wav" for n in ("Price", "Drummer", "What")] + [f"Percussion/Cymatics - Percussion ({n}).wav" for n in ("Lower", "Corpus")]
    for i, f in enumerate(fuentes):
        largo = [0.6, 0.9, 1.1, 1.4, 1.8][i % 5]; lp = [1100, 1300, 1600][i % 3]
        son.append(dict(id=f"BS-{len(son) + 1:04d}", nombre=f"Reverse suave {'corto' if largo < 1 else 'largo' if largo > 1.3 else 'medio'} {i + 1:02d}", categoria="Transiciones", tipo="Reverse suave",
                        origen=f"{CY}/{f}", duracion_s=largo, caracter="suave", centroide_hz=0, tono=None, onda=[],
                        receta=dict(pasos="reverb + invertir + paso bajo", largo_s=largo, paso_bajo_hz=lp)))
    if os.path.isdir(DEST): shutil.rmtree(DEST)
    with Pool(8) as pool: res = pool.map(uno, son, chunksize=4)
    ok = [c for c in res if c]; porcat = {}; porcarp = {}
    for c in ok: porcat[c["categoria"]] = porcat.get(c["categoria"], 0) + 1; porcarp[c["carpeta"]] = porcarp.get(c["carpeta"], 0) + 1
    json.dump(dict(producto="BizzSound", total=len(ok), categorias=porcat, carpetas=dict(sorted(porcarp.items())), sonidos=ok), open(f"{AQUI}/banco/catalogo.json", "w"), ensure_ascii=False, indent=1)
    muro = dict(total=len(ok), categorias=porcat, s=[[c["nombre"], c["categoria"], c["duracion_s"], c["onda"]] for c in ok])
    open(f"{AQUI}/datos/muro.js", "w").write("window.MURO=" + json.dumps(muro, ensure_ascii=False, separators=(",", ":")) + ";")
    print(len(ok), "de", len(son), dict(sorted(porcarp.items())), porcat)
