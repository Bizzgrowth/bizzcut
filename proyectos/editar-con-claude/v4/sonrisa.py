#!/usr/bin/env python3
"""CTA: mide cuadro a cuadro ojos, sonrisa, boca y cabeza.  Uso:
  python -I sonrisa.py fuente <toma> <t0> <t1> <x0> <out.json>     (recorte 608x1080 de la fuente)
  python -I sonrisa.py video <video> <t0> <t1> <out.json>            (video final 1080x1920)"""
import json, sys
import numpy as np, mediapipe as mp
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/proyectos/editar-con-claude/v4")
from ojos import det, frames
K = ["eyeBlinkLeft", "eyeBlinkRight", "eyeSquintLeft", "eyeSquintRight", "mouthSmileLeft", "mouthSmileRight", "jawOpen", "mouthPucker", "mouthFunnel"]
def medir(img):
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(img)))
    if not r.face_blendshapes: return None
    b = {c.category_name: c.score for c in r.face_blendshapes[0]}; lm = r.face_landmarks[0]
    yaw = abs(lm[1].x - (lm[33].x + lm[263].x) / 2) / max(1e-6, abs(lm[263].x - lm[33].x))
    # lengua: no hay blendshape fiable; se usa tongueOut si existe
    return dict(blink=max(b["eyeBlinkLeft"], b["eyeBlinkRight"]), squint=max(b["eyeSquintLeft"], b["eyeSquintRight"]),
                smile=(b["mouthSmileLeft"] + b["mouthSmileRight"]) / 2, jaw=b["jawOpen"], pucker=b["mouthPucker"], funnel=b["mouthFunnel"],
                tongue=b.get("tongueOut", 0.0), yaw=yaw, cy=float(np.mean([p.y for p in lm])))
modo = sys.argv[1]
if modo == "fuente":
    src, t0, t1, x0, out = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    F = frames(src, f"crop=608:1080:{x0}:0,scale=1080:1920,fps=30", ss=t0, t=t1 - t0)
else:
    src, t0, t1, out = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
    F = frames(src, None, ss=t0, t=t1 - t0)
S = [medir(f) for f in F]
json.dump(dict(t0=t0, serie=S), open(out, "w"))
ok = [s for s in S if s]
print(f"n={len(S)} sin_cara={len(S)-len(ok)}", {k: round(max(s[k] for s in ok), 3) for k in ("blink", "squint", "jaw", "pucker", "funnel", "tongue", "yaw")},
      "smile_min", round(min(s["smile"] for s in ok), 3), "cy_med", round(float(np.mean([s['cy'] for s in ok])) * 1920))
