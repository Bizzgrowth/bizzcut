#!/usr/bin/env python3
"""Porcentaje "en blanco" de cada fotograma: zonas vacías grandes (bloques de 24 px sin detalle —desviación de
luminancia < 2,5— y sin detalle en ningún bloque a menos de 72 px; el aire normal entre líneas de una interfaz no cuenta).
Uso: python3 vacio.py fotos/*.png  → marca con ! los que pasan del 40 %."""
import sys
import numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a = np.asarray(Image.open(f).convert("L"), dtype=float)
    h, w = (a.shape[0] // 24) * 24, (a.shape[1] // 24) * 24
    b = a[:h, :w].reshape(h // 24, 24, w // 24, 24).std(axis=(1, 3))
    d = b >= 2.5
    r = 3
    p = np.pad(d, r)
    cerca = np.zeros_like(d)
    for dy in range(-r, r + 1):
        for dx in range(-r, r + 1):
            cerca |= p[r + dy:r + dy + d.shape[0], r + dx:r + dx + d.shape[1]]
    v = (~cerca).mean() * 100
    print(f"{'!' if v > 40 else ' '} {v:5.1f} %  {f.split('/')[-2]}/{f.split('/')[-1]}")
