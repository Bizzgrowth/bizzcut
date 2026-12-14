#!/usr/bin/env python3
"""Voz definitiva (un audio continuo): python3 tiempos_final.py <audio> <transcripcion.json>
Reparte el audio en escenas por la primera palabra de cada bloque (bloques.py) y escribe video/tiempos.json (palabras
relativas al inicio de cada escena), video/voz.json y video/bloques.json. El audio no se corta, acelera ni estira: la
escena i dura desde el corte i hasta el corte i+1 (cortes en el medio del silencio entre bloques, en fotogramas exactos)."""
import json, os, re, subprocess, sys, unicodedata
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bloques import BLOQUES, COLA
AUD, TRA = sys.argv[1], sys.argv[2]
W = [[a, b, x.strip()] for s in json.load(open(TRA)) for a, b, x, p in s["w"]]
norm = lambda x: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", x.lower()).encode("ascii", "ignore").decode())
wn = [norm(w[2]) for w in W]
idx, j = [], 0
for esc, frase in BLOQUES:
    q = [norm(x) for x in frase.split()]
    k = j
    while wn[k:k + len(q)] != q:
        k += 1
        if k >= len(wn):
            # respaldo: whisper pudo escribir distinto la primera palabra → se busca solo la segunda y tercera
            k = j
            while wn[k + 1:k + len(q)] != q[1:]:
                k += 1
                if k >= len(wn):
                    raise SystemExit(f"no encuentro «{frase}»")
            break
    idx.append(k); j = k + 1
total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AUD], capture_output=True, text=True).stdout)
fr = lambda t: round(round(t * 30) / 30, 4)
cortes = [0.0] + [fr((W[i - 1][1] + W[i][0]) / 2) for i in idx[1:]] + [fr(max(W[-1][1] + COLA, total))]
tiempos, bloques = {}, []
for n, (esc, _) in enumerate(BLOQUES):
    a, b = cortes[n], cortes[n + 1]
    pal = [[round(w[0] - a, 3), round(w[1] - a, 3), w[2]] for w in W if a <= w[0] < b]
    dur = round(b - a, 4)
    tiempos[esc] = {"fin": round(pal[-1][1], 3), "dur": dur, "pal": pal, "texto": " ".join(p[2] for p in pal)}
    bloques.append({"escena": esc, "inicio": a, "fin": b, "texto": tiempos[esc]["texto"]})
    print(f"{esc:13s} {a:7.2f} → {b:7.2f}  ({dur:5.2f} s)  {tiempos[esc]['texto'][:70]}")
json.dump(tiempos, open(f"{R}/video/tiempos.json", "w"), ensure_ascii=False)
json.dump({"continuo": os.path.abspath(AUD), "duracion_audio": total}, open(f"{R}/video/voz.json", "w"), indent=1)
json.dump(bloques, open(f"{R}/video/bloques.json", "w"), ensure_ascii=False, indent=1)
