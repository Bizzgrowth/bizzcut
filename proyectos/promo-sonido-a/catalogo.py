#!/usr/bin/env python3
"""Arma el catálogo real de BizzSound: recorre las librerías del usuario, mide cada sonido (duración, tono, carácter,
forma de onda) y escribe banco/catalogo.json + datos/muro.js (lo que dibuja el muro de ondas del video).
Uso: python proyectos/promo-sonido-a/catalogo.py"""
import os, glob, json, re, sys
import numpy as np, soundfile as sf
from multiprocessing import Pool
AQUI = os.path.dirname(os.path.abspath(__file__))
S = "/media/dikay/Archivos/Sounds"; C = "/media/dikay/Archivos/Samples & Pressets/Cymatics x Henry Fong - Artist Pack"
CUI = f"{S}/Boom Library - Casual UI/Designed"; MAT = f"{S}/Matter [Boom Library]"; NEO = f"{S}/Boom Library Neon"
MUT = f"{S}/Boom Library Mutate Organic Construction Kit"
# (carpeta, expresión sobre el nombre, categoría, tipo, uno de cada N)
REGLAS = [
 (CUI, r"^UIClick_CLICK", "Interfaz", "Clic", 1), (CUI, r"^UIClick_CONFIRM", "Interfaz", "Confirmación", 1),
 (CUI, r"^UIMisc_DENY", "Interfaz", "Error", 1), (CUI, r"^UIMisc_MATCH", "Interfaz", "Acierto", 1),
 (CUI, r"^UIMvmt_POP UP", "Interfaz", "Pop", 1), (CUI, r"^MAGPoof", "Interfaz", "Destello", 1),
 (CUI, r"^UIMisc_ZAP", "Glitch", "Zap", 1), (CUI, r"^UIMvmt_WHOOSH", "Whooshes", "Whoosh", 1),
 (MAT, r"^(WHSH|SWSH)_", "Whooshes", "Whoosh", 1), (MAT, r"IMPACT", "Impactos", "Impacto", 1),
 (MAT, r"EXPLOSION", "Impactos", "Explosión", 1), (MAT, r"ABILITY CHARGE", "Transiciones", "Carga", 1),
 (MAT, r"ABILITY RELEASE", "Transiciones", "Descarga", 1), (MAT, r"ABILITY DEACTIVATE", "Transiciones", "Apagado", 1),
 (MAT, r"PARTICLES", "Texturas", "Partículas", 1), (MAT, r"TEXTURE", "Texturas", "Textura", 1), (MAT, r"^AMBDsgn", "Ambientes", "Ambiente", 1),
 (NEO, r"^NEON WHOOSH", "Whooshes", "Whoosh", 2), (NEO, r"^NEON HIT", "Impactos", "Golpe", 2), (NEO, r"^NEON BLAST", "Impactos", "Estallido", 2),
 (NEO, r"^NEON ZAP", "Glitch", "Zap", 1), (NEO, r"^NEON PING", "Glitch", "Ping", 1), (NEO, r"^NEON AMBIENCE", "Ambientes", "Ambiente", 1),
 (NEO, r"^NEON TEXTURE", "Texturas", "Textura", 2), (NEO, r"^NEON PARTICLES", "Texturas", "Partículas", 2), (NEO, r"^NEON MOVEMENT", "Transiciones", "Movimiento", 2),
 (f"{C}/FX/Impacts", r".", "Impactos", "Impacto", 1), (f"{C}/FX/Risers", r".", "Transiciones", "Riser", 1),
 (f"{C}/FX/Noise Sweeps", r"Up", "Transiciones", "Barrido arriba", 1), (f"{C}/FX/Noise Sweeps", r"Down", "Transiciones", "Barrido abajo", 1),
 (f"{C}/FX/Various FX", r".", "Glitch", "Efecto", 1),
 (f"{C}/Drum One Shots/Kicks", r".", "Percusión", "Kick", 1), (f"{C}/Drum One Shots/Claps", r".", "Percusión", "Clap", 1),
 (f"{C}/Drum One Shots/Hihats", r".", "Percusión", "Hi-hat", 1), (f"{C}/Drum One Shots/Open Hats", r".", "Percusión", "Open hat", 1),
 (f"{C}/Drum One Shots/Snaps", r".", "Percusión", "Snap", 1), (f"{C}/Drum One Shots/Rims", r".", "Percusión", "Rim", 1),
 (f"{C}/Drum One Shots/Snares", r".", "Percusión", "Snare", 1), (f"{C}/Drum One Shots/Toms", r".", "Percusión", "Tom", 1),
 (f"{C}/Drum One Shots/Percussion", r".", "Percusión", "Percusión", 1), (f"{C}/Drum One Shots/Experimental", r".", "Percusión", "Golpe raro", 1),
 (f"{C}/Bass One Shots", r".", "Percusión", "Bajo", 4), (f"{C}/Foley", r".", "Orgánicos", "Foley", 1),
 (MUT, r".", "Orgánicos", "Orgánico", 16),
]
NOTAS = ["Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#", "La", "La#", "Si"]
def nota(f):
    n = int(round(69 + 12 * np.log2(f / 440))); return f"{NOTAS[n % 12]}{n // 12 - 1}"
def medir(a):
    path, cat, tipo = a
    try:
        inf = sf.info(path); sr = inf.samplerate
        y, _ = sf.read(path, frames=int(15 * sr), dtype="float32", always_2d=True); m = y.mean(1)
        w = max(1, int(0.005 * sr)); n = len(m) // w
        env = np.abs(m[:n * w]).reshape(n, w).max(1); pk = env.max() + 1e-9
        act = env > pk * 10 ** (-46 / 20); idx = np.flatnonzero(act)
        a0 = idx[0]; gap = 36; b0 = idx[-1] + 1   # 180 ms de silencio separan las tomas de un kit
        d = np.diff(idx); cortes = np.flatnonzero(d > gap)
        if len(cortes): b0 = idx[cortes[0]] + 1
        seg = m[a0 * w:b0 * w]; dur = len(seg) / sr
        if b0 >= n - 2 and inf.duration > 15.2: dur = inf.duration   # sonido continuo: dura todo el archivo
        S2 = np.abs(np.fft.rfft(seg[:sr * 4] * np.hanning(min(len(seg), sr * 4)))) ** 2; f = np.fft.rfftfreq(min(len(seg), sr * 4), 1 / sr)
        tot = S2.sum() + 1e-20; cen = float((S2 * f).sum() / tot)
        k = (f > 40) & (f < 5000); fp = float(f[k][S2[k].argmax()]); tonal = S2[k].max() / (S2[k].mean() + 1e-20) > 400
        nb = 24; e2 = np.abs(seg[:len(seg) // nb * nb]).reshape(nb, -1).max(1); onda = [round(float(v), 2) for v in np.sqrt(e2 / (e2.max() + 1e-9))]
        car = "grave" if cen < 200 else "suave" if cen < 800 else "presente" if cen < 2500 else "brillante" if cen < 6000 else "de cristal"
        return dict(categoria=cat, tipo=tipo, origen=path, duracion_s=round(dur, 2), caracter=car, centroide_hz=round(cen),
                    tono=(f"{nota(fp)} · {fp:.0f} Hz" if tonal else None), onda=onda)
    except Exception as e:
        print("ERR", path, e, file=sys.stderr); return None
if __name__ == "__main__":
    trabajos = []; vistos = set()
    for carpeta, rx, cat, tipo, paso in REGLAS:
        fs = sorted(glob.glob(glob.escape(carpeta) + ("/**/*.wav" if carpeta == MUT else "/*.wav"), recursive=True))
        fs = [p for p in fs if re.search(rx, os.path.basename(p)) and p not in vistos][::paso]
        vistos.update(fs); trabajos += [(p, cat, tipo) for p in fs]
    with Pool(8) as pool: res = [r for r in pool.map(medir, trabajos, chunksize=4) if r]
    cuenta = {}; cat = []
    for i, r in enumerate(res):
        largo = " corto" if r["duracion_s"] < 0.35 else " largo" if r["duracion_s"] > 4 else ""
        base = f"{r['tipo']} {r['caracter']}{largo}"; cuenta[base] = cuenta.get(base, 0) + 1
        cat.append(dict(id=f"BS-{i + 1:04d}", nombre=f"{base} {cuenta[base]:02d}", **r))
    porcat = {}
    for c in cat: porcat[c["categoria"]] = porcat.get(c["categoria"], 0) + 1
    json.dump(dict(producto="BizzSound", total=len(cat), categorias=porcat, sonidos=cat), open(f"{AQUI}/banco/catalogo.json", "w"), ensure_ascii=False, indent=1)
    muro = dict(total=len(cat), categorias=porcat, s=[[c["nombre"], c["categoria"], c["duracion_s"], c["onda"]] for c in cat])
    open(f"{AQUI}/datos/muro.js", "w").write("window.MURO=" + json.dumps(muro, ensure_ascii=False, separators=(",", ":")) + ";")
    print(len(cat), porcat)
