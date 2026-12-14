#!/usr/bin/env python3
"""Storyboard para aprobar antes del render: una foto por frase de la voz (al final de la frase), con su tiempo en el
video y su texto. Uso: python3 storyboard.py → salida/storyboard.jpg (y salida/storyboard/*.png)."""
import glob, json, os, re, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = f"{R}/video"; S = f"{R}/salida"; D = f"{S}/storyboard"
T = json.load(open(f"{V}/tiempos.json")); B = {b["escena"]: b for b in json.load(open(f"{V}/bloques.json"))}
shutil.rmtree(D, ignore_errors=True); os.makedirs(D)
mm = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
filas = []
for esc in sorted(T):
    pal, frases, cur = T[esc]["pal"], [], []
    for p in pal:
        cur.append(p)
        if re.search(r"[.?!:]$", p[2]) or p is pal[-1]:
            frases.append(cur); cur = []
    ts = [round(max(f[0][0] + 0.4, f[-1][1] - 0.15), 2) for f in frases]
    subprocess.run([f"{V}/fotos.sh", esc, ",".join(map(str, ts))], check=True, capture_output=True)
    fotos = sorted(glob.glob(f"{V}/salida/fotos/{esc}/f*.png"))
    for f, t, fr in zip(fotos, ts, frases):
        dst = f"{D}/{esc}_{t:05.2f}.png"; shutil.copy(f, dst)
        filas.append((dst, B[esc]["inicio"] + t, esc, " ".join(p[2] for p in fr)))
fnt = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", n)
W, H, CAP, COLS = 640, 360, 86, 3
n = len(filas); rows = (n + COLS - 1) // COLS
hoja = Image.new("RGB", (COLS * W + (COLS + 1) * 10, rows * (H + CAP) + (rows + 1) * 10), (40, 40, 42))
for i, (f, t, esc, txt) in enumerate(filas):
    x, y = 10 + (i % COLS) * (W + 10), 10 + (i // COLS) * (H + CAP + 10)
    hoja.paste(Image.open(f).convert("RGB").resize((W, H)), (x, y))
    d = ImageDraw.Draw(hoja)
    d.text((x + 4, y + H + 4), f"{mm(t)}  ·  {esc}", font=fnt(17), fill=(255, 210, 120))
    lin, l = [], ""
    for w_ in txt.split():
        if len(l) + len(w_) > 62: lin.append(l); l = w_
        else: l = (l + " " + w_).strip()
    lin.append(l)
    for k, ln in enumerate(lin[:3]):
        d.text((x + 4, y + H + 26 + k * 19), ln, font=fnt(16), fill=(235, 235, 235))
hoja.save(f"{S}/storyboard.jpg", quality=88)
print(f"{S}/storyboard.jpg ({n} frases)")
