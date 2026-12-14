#!/usr/bin/env python3
"""Ojos de Dayanne, cuadro por cuadro (FaceLandmarker de mediapipe, blendshapes).
Uso:
  python -I ojos.py tomas <dir_tomas> <tomas.json> <planos.json> <salida.json>
      planos.json: [[id, t0_reel, t1_reel], ...] -> mide los cuadros de tomas/<id>.mp4 que usa cada plano
  python -I ojos.py video <video.mp4> <tramos.json> <salida.json>
      tramos.json: [[nombre, t0, t1, [x0,y0,x1,y1] opcional], ...] -> mide esos cuadros del video final
  python -I ojos.py fuente <toma.mp4> <t0> <t1> <x0> <salida.json>   (recorte 608x1080 desde x0; barrido de candidatos)
Regla: eyeBlink (max izq/der) < 0.35 en todos los cuadros."""
import json, subprocess, sys
import cv2, numpy as np, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
MODEL = "/tmp/bizzcut-tmp/isekai/face_landmarker.task"
det = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
    base_options=BaseOptions(model_asset_path=MODEL), output_face_blendshapes=True, num_faces=1))
FPS = 30


def frames(path, vf=None, ss=None, t=None, w=1080, h=1920):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", f"{ss:.3f}"] if ss is not None else []) + ["-i", path] + (["-t", f"{t:.3f}"] if t else [])
    cmd += (["-vf", vf] if vf else []) + ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def medir(img):
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(img)))
    if not r.face_blendshapes: return None
    b = {c.category_name: c.score for c in r.face_blendshapes[0]}
    lm = r.face_landmarks[0]
    yaw = abs(lm[1].x - (lm[33].x + lm[263].x) / 2) / max(1e-6, abs(lm[263].x - lm[33].x))
    return dict(blink=round(max(b["eyeBlinkLeft"], b["eyeBlinkRight"]), 3), jaw=round(b["jawOpen"], 3),
                smile=round((b["mouthSmileLeft"] + b["mouthSmileRight"]) / 2, 3), yaw=round(yaw, 3))


def resumen(vals):
    ok = [v for v in vals if v]
    if not ok: return dict(n=len(vals), sin_cara=len(vals), blink_max=None)
    bl = [v["blink"] for v in ok]
    return dict(n=len(vals), sin_cara=len(vals) - len(ok), blink_max=max(bl), blink_med=round(float(np.mean(bl)), 3),
                jaw_max=max(v["jaw"] for v in ok), yaw_max=max(v["yaw"] for v in ok), peor_idx=int(np.argmax(bl)))


def main():
    modo = sys.argv[1]; out = {}
    if modo == "tomas":
        d, tj, pj, sal = sys.argv[2:6]; T = json.load(open(tj))
        for pid, a, b in json.load(open(pj)):
            pre = T[pid]["pre"]; k0 = int(round(pre * FPS)); n = int(round((b - a) * FPS))
            fr = frames(f"{d}/{pid}.mp4")[k0:k0 + n]
            vals = [medir(f) for f in fr]; out[pid] = dict(resumen(vals), t=[a, b], serie=[v["blink"] if v else None for v in vals])
            print(pid, {k: v for k, v in out[pid].items() if k != "serie"}, flush=True)
    elif modo == "video":
        v, tj, sal = sys.argv[2:5]
        allf = frames(v)
        for tr in json.load(open(tj)):
            nm, a, b = tr[:3]; box = tr[3] if len(tr) > 3 else None
            fr = allf[int(round(a * FPS)):int(round(b * FPS))]
            vals = []
            for f in fr:
                if box: x0, y0, x1, y1 = box; f = f[y0:y1, x0:x1]
                vals.append(medir(f))
            out[nm] = dict(resumen(vals), t=[a, b], serie=[x["blink"] if x else None for x in vals])
            print(nm, {k: v for k, v in out[nm].items() if k != "serie"}, flush=True)
    elif modo == "fuente":
        p, a, b, x0, sal = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
        fr = frames(p, vf=f"fps=30,crop=608:1080:{x0}:0", ss=a, t=b - a, w=608, h=1080)
        vals = [medir(f) for f in fr]
        out = dict(resumen(vals), serie=vals, t0=a)
        print({k: v for k, v in out.items() if k != "serie"})
    json.dump(out, open(sal, "w"))


if __name__ == "__main__":
    main()
