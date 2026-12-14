#!/usr/bin/env python3
"""Pone el diálogo real «Registrar despacho del pedido N.º 1025» (captura despacho_1025.png, tomada con la lista sin
desplazar) sobre la misma lista desplazada 250 px CSS (compuesto real de envios.png + envios_alto.png). El velo del
diálogo se reproduce con el desenfoque y la atenuación medidos en la captura real (4 px, x0,598) y la sombra con la
razón real captura/fondo alrededor del cuadro."""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scroll_compuesto import compuesto
C = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "video", "capturas", "despues")
base = compuesto(f"{C}/envios.png", f"{C}/envios_alto.png", 250)
base.save(f"{C}/envios_s250.png")
D = np.asarray(Image.open(f"{C}/despacho_1025.png").convert("RGB")).astype(float)
k = 0.598
fe = np.asarray(Image.open(f"{C}/envios.png").convert("RGB").filter(ImageFilter.GaussianBlur(4))).astype(float) * k
fp = np.asarray(base.filter(ImageFilter.GaussianBlur(4))).astype(float) * k
x0, x1, y0, y1 = 937, 2138, 117, 1458
# sombra: razón suavizada (gris) entre la captura real y su fondo sin diálogo, solo en una franja de 90 px alrededor
g = lambda a: np.asarray(Image.fromarray(np.clip(a.mean(2), 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(12))).astype(float)
S = np.clip(g(D) / np.maximum(g(fe), 1), 0.4, 1.0)
M = np.zeros(S.shape, bool); M[max(0, y0 - 90):y1 + 90, max(0, x0 - 90):x1 + 90] = True
S[~M] = 1.0
O = fp * S[..., None]
O[y0:y1, x0:x1] = D[y0:y1, x0:x1]
Image.fromarray(np.clip(O, 0, 255).astype(np.uint8)).save(f"{C}/despacho_1025_s250.png")
print("listo")
