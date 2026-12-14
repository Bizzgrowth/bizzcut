#!/usr/bin/env python3
"""Muro del S7 (v4): mismas 48 tejas de efectos que la v3, pero cada clip sale de un tramo con los ojos abiertos
(barrido a 5 fps + verificación a 15 fps sobre los cuadros sin efecto, eyeBlink < 0.33). -> muro/teja_NN.npy + muro/muro.json"""
import json, os, sys
import cv2, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.getcwd())
import looks
from material import clip, base, cara_x
from ojos import medir

def ventanas(d, L=2.2, umbral=0.30):
    B = json.load(open(f"barrido_{d}.json")); n = int(L * 5) + 1; out = []
    for i in range(len(B) - n):
        w = B[i:i + n]
        if any(x is None for x in w): continue
        if max(x[1] for x in w) >= umbral or max(x[4] for x in w) > 0.16: continue
        t = w[0][0]
        if d == "D2" and 110 < t < 135: continue
        if all(abs(t - o) > 2.4 for o in out): out.append(t)
    return out

VEN = {d: ventanas(d) for d in ["D1", "D2", "D3", "D4", "D5", "D6"]}
print({d: len(v) for d, v in VEN.items()}, flush=True)
rng = np.random.default_rng(11)
for d in VEN: rng.shuffle(VEN[d])
tejas, k = [], 0
orden = ["D1", "D2", "D3", "D4", "D5", "D6"] * 20
for d in orden:
    if k >= len(looks.MURO): break
    nombre, fn = looks.MURO[k]
    while VEN[d]:
        t = float(VEN[d].pop()) + 0.2
        cx = cara_x(d, t + 1)
        if cx is None: continue
        n = 30
        fr = clip(d, t, 1.0, 216, 384, fps=30, x=cx)[:n] if nombre == "CÁMARA LENTA" else clip(d, t, 2.0, 216, 384, x=cx)[:n]
        if len(fr) < n: continue
        bl = []
        for x in fr:
            m = medir(cv2.resize(base(d, x), (432, 768))); bl.append(m["blink"] if m else 1.0)
        if max(bl) >= 0.33: print("  descarta", d, round(t, 1), round(max(bl), 2), flush=True); continue
        out = []
        for j, x in enumerate(fr):
            x = base(d, x)
            if nombre == "ZOOM":
                s = 1.0 + 0.35 * (0.5 - 0.5 * np.cos(j / n * 2 * np.pi)); M = cv2.getRotationMatrix2D((108, 160), 0, s); x = cv2.warpAffine(x, M, (216, 384), borderMode=cv2.BORDER_REFLECT)
            elif nombre == "SACUDIDA":
                r2 = np.random.default_rng(j); M = cv2.getRotationMatrix2D((108, 192), float(r2.uniform(-3, 3)), 1.12); M[:, 2] += r2.uniform(-8, 8, 2); x = cv2.warpAffine(x, M, (216, 384), borderMode=cv2.BORDER_REFLECT)
            elif fn is not None:
                x = fn(x, j)
            out.append(x)
        np.save(f"muro/teja_{k:02d}.npy", np.stack(out).astype(np.uint8))
        tejas.append({"k": k, "toma": d, "t": round(t, 2), "efecto": nombre, "blink_max": round(max(bl), 3)})
        print("teja", k, d, round(t, 1), nombre, "blink", round(max(bl), 2), flush=True); k += 1
        break
json.dump(tejas, open("muro/muro.json", "w"), ensure_ascii=False, indent=1)
print("tejas", k)
