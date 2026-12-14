#!/usr/bin/env python3
"""Hoja de contacto: python hoja.py salida.jpg ancho columnas img1 img2 ...  (orden dado; rótulo = nombre)"""
import sys, cv2, numpy as np
out, w, cols, fs = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
h = int(w * 16 / 9); rows = (len(fs) + cols - 1) // cols
g = np.full((rows * (h + 4), cols * (w + 4), 3), 30, np.uint8)
for k, f in enumerate(fs):
    im = cv2.resize(cv2.imread(f), (w, h), interpolation=cv2.INTER_AREA)
    lab = f.split("/")[-1].replace("_control.png", "").replace(".png", "")
    cv2.rectangle(im, (0, 0), (len(lab) * 9 + 8, 20), (0, 0, 0), -1); cv2.putText(im, lab, (4, 15), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 255), 1, cv2.LINE_AA)
    r, c = divmod(k, cols); g[r * (h + 4):r * (h + 4) + h, c * (w + 4):c * (w + 4) + w] = im
cv2.imwrite(out, g, [cv2.IMWRITE_JPEG_QUALITY, 88])
