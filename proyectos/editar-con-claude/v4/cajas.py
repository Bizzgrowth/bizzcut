#!/usr/bin/env python3
"""Cajas de la cara en pantalla (cx, cy, w, h de la cara SIN margen) por fotograma de los planos dados -> capas/cajas.js
(la capa FRENTE dibuja guías alrededor de la cara sin tocarla)."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import componer as C
out = {}
for pid, a, b, lk in C.PLANOS:
    if pid not in ("s5a", "s5b", "s5c", "s5d1", "s5d2", "s10"): continue
    tm = C.Toma.get(pid); fr = {}
    for f in range(int(round(a * C.FPS)), int(round(b * C.FPS))):
        t = f / C.FPS; k = tm.idx(t, a); cam = C.camara(pid, t, a, b, tm.caras[k])
        cx, cy, w, h = tm.caras[min(k, len(tm.caras) - 1)]
        x, y, W2, H2 = C.caja_tr((cx, cy, w, h), cam)
        fr[f] = [round(x), round(y), round(W2), round(H2)]
    out[pid] = fr
open("capas/cajas.js", "w").write("window.CAJAS = " + json.dumps(out) + ";\n")
print({k: list(v.items())[0] for k, v in out.items()})
