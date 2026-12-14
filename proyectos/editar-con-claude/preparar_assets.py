#!/usr/bin/env python3
"""Recursos reales para el reel (se corre una vez): sprites de las vistas previas de efectos de reel-studio,
mosaico de miniaturas y forma de onda de la toma en crudo del Día 1."""
import os, json, subprocess
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(AQUI, "assets")
FX = os.path.expanduser("~/.reel-studio/fx-thumbs/v1-40f3490fcb")
TOMA = os.path.expanduser("~/Documentos/ai_challenge/Dia_01/Camera Recording - Oct 30, 2026 (1).mp4")

def frames(f, w=216, h=384):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w).astype(float)

info = {}
for n in ["whip", "crash-zoom", "zoom-blur", "punch-in", "bg-replace"]:
    f = f"{FX}/{n}.mp4"
    fr = frames(f); d = np.abs(np.diff(fr, axis=0)).mean((1, 2))
    info[n] = {"n": len(fr), "pico": int(d.argmax()) + 1}
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", f"tile={len(fr)}x1", "-frames:v", "1", f"{A}/fx_{n}.png"], check=True)
MOS = ["captions", "whip", "kinetic", "crash-zoom", "light-leak", "headline-box", "zoom-through", "bg-replace", "punch-in",
       "glitch", "spotlight", "split-screen", "counter", "zoom-blur", "film-look", "lower-third", "rgb-split", "orbit",
       "phone-fan", "backdrop-word", "flash", "led-sign", "tier-list", "reel-frame"]
for i, n in enumerate(MOS):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.9", "-i", f"{FX}/{n}.mp4", "-frames:v", "1", "-q:v", "3", f"{A}/mos_{i:02d}.jpg"], check=True)
info["mosaico"] = MOS
# forma de onda real de la toma en crudo (25,5–32,85 s del archivo), 1 barra cada 6 px a 121,6 px/s
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", "25.5", "-t", "7.35", "-i", TOMA, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.int16).astype(float) / 32768
paso = 16000 * 6 / 121.6
barras = [float(np.sqrt((a[int(i * paso):int((i + 1) * paso)] ** 2).mean() + 1e-12)) for i in range(int(len(a) / paso))]
m = max(barras); info["onda"] = [round(b / m, 3) for b in barras]
json.dump(info, open(f"{A}/info.json", "w"))
print({k: v for k, v in info.items() if k not in ("onda", "mosaico")}, len(info["onda"]), "barras")
