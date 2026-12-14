#!/usr/bin/env python3
"""hoja.py salida.jpg ancho_celda columnas img1 img2 ... → hoja de contacto con el nombre de cada imagen."""
import sys, os
from PIL import Image, ImageDraw
out, w, cols, imgs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
ims = []
for p in imgs:
    im = Image.open(p).convert("RGB"); h = int(im.height * w / im.width); ims.append((os.path.basename(p), im.resize((w, min(h, int(w * 1.2))) if False else (w, h))))
ch = max(i.height for _, i in ims) + 22
rows = (len(ims) + cols - 1) // cols
S = Image.new("RGB", (cols * (w + 8), rows * ch), "white"); d = ImageDraw.Draw(S)
for k, (n, im) in enumerate(ims):
    x, y = (k % cols) * (w + 8), (k // cols) * ch
    S.paste(im.crop((0, 0, w, min(im.height, ch - 22))), (x, y + 20)); d.text((x + 4, y + 4), n, fill="black")
S.save(out, quality=85); print(out, S.size)
