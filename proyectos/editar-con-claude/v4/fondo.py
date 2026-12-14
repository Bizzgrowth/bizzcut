#!/usr/bin/env python3
"""Persona del fondo (tomas nocturnas D4-D6): detecta caras secundarias en el cuadro completo 16:9 y comprueba que
quedan fuera del recorte 9:16 de cada plano / teja / foto. Imprime la distancia mínima (px de fuente) al borde del recorte."""
import json, os, sys
import cv2, numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.getcwd())
from material import fd, frame, cara_x
NOCHE = ("D4", "D5", "D6")
usos = []
for k, v in json.load(open("tomas/tomas.json")).items():
    if v["toma"] in NOCHE: usos.append((f"plano {k}", v["toma"], v["src"] - v["pre"], v["dur"] + v["pre"], v["x0"]))
for m in json.load(open("muro/muro.json")):
    if m["toma"] in NOCHE:
        cx = cara_x(m["toma"], m["t"] + 1); usos.append((f"teja {m['k']}", m["toma"], m["t"], 2.0, int(min(1312, max(0, cx - 304)))))
from material import recortes as _r  # noqa (solo para leer las listas de abajo)
src = open("material.py").read()
for nombre, lista in (("tel", "T = [(\"D1\", 443.4"), ("rec", "T = [(\"D1\", 379.8")):
    i = src.index(lista); T = eval(src[i + 4:src.index("\n", i)].split("#")[0])
    for j, e in enumerate(T):
        d, t = e[0], e[1]
        if d in NOCHE:
            cx = cara_x(d, t + 1); usos.append((f"{nombre} {j}", d, t, 1.8, int(min(1312, max(0, cx - 304)))))
import importlib.util
spec = importlib.util.spec_from_file_location("bruto", "rs/bruto.py"); bsrc = open("rs/bruto.py").read()
peor, malos = 1e9, []
for nm, d, t0, dur, x0 in usos:
    dmin = 1e9; n2 = 0; xs = []
    for k in range(int(dur * 5) + 1):
        try: f = frame(d, t0 + k * 0.2)
        except Exception: continue
        r = fd.detect(f)[1]
        if r is None: continue
        caras = sorted(r, key=lambda b: -b[2] * b[3])
        for b in caras[1:]:
            fx0, fx1 = b[0] * 2, (b[0] + b[2]) * 2          # fuente 1920
            n2 += 1; xs.append(int(fx0 // 50 * 50))
            dist = (x0 - fx1) if fx1 < x0 else ((fx0 - (x0 + 608)) if fx0 > x0 + 608 else -1)
            dmin = min(dmin, dist)
    print(f"{nm:10s} {d} t={t0:.1f} x0={x0}  caras secundarias vistas={n2} (x {sorted(set(xs))[:6]})  distancia mínima al recorte={'—' if dmin == 1e9 else round(dmin)} px", flush=True)
    if dmin < 0: malos.append(nm)
print("DENTRO DEL RECORTE:", malos)
