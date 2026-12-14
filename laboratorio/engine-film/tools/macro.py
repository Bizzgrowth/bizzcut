# High-resolution crop of the sheet around the hero tag, for the macro opening / loop shot.
#   ../bidflow-film/tools/.venv/Scripts/python.exe tools/macro.py
import json, re, pymupdf
from pathlib import Path
PDF = r'C:\Users\Jonathan Paredes\Documents\Prime\data\attachments\19ed3997c5f092c5\151 Wooster Street_CD_021026.pdf'
page = pymupdf.open(PDF)[5]                                  # ID-105
hits = sorted([w for w in page.get_text('words') if w[4] == 'W-2'], key=lambda w: (round(w[1] / 300), w[0]))
for i, w in enumerate(hits[:12]): print(i, [round(v, 1) for v in w[:4]])
w = hits[int(__import__('sys').argv[1]) if len(__import__('sys').argv) > 1 else 0]
cx, cy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
HW, HH, S = 240, 240, 12.0                                   # crop half-size in pt (square: covers 16:9 and 9:16), pixels per pt
clip = pymupdf.Rect(cx - HW, cy - HH, cx + HW, cy + HH)
pix = page.get_pixmap(matrix=pymupdf.Matrix(S, S), clip=clip, alpha=False)
pix.save('assets/macro/id105-w2.png')
json.dump({'sheet': 'ID-105', 'tag': 'W-2', 'box': [round(v, 2) for v in w[:4]], 'clip': [clip.x0, clip.y0, clip.x1, clip.y1], 'pxPerPt': S, 'px': [pix.width, pix.height]}, open('assets/macro/id105-w2.json', 'w'))
print('crop', pix.width, pix.height, 'tag at', round(cx, 1), round(cy, 1))
