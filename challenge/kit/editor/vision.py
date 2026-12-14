#!/usr/bin/env python3
"""Visión del editor (todo por CPU): dónde está la persona en cada fotograma y, en un reel de referencia, dónde pusieron los textos.

- Cara: YuNet (opencv_zoo, MIT) → caja normalizada (x, y, w, h).
- Persona: MediaPipe selfie segmenter (Apache-2.0) → máscara → caja del cuerpo y ocupación por filas.
- Textos de referencia: palabra clave amarilla (umbral HSV del degradado #FED174→#EFB31B) y texto blanco en su franja.
Los fotogramas se leen con ffmpeg por CPU (nunca aceleración por hardware).

    .venv/bin/python vision.py persona VIDEO salida.json [--cada 3]
    .venv/bin/python vision.py textos  VIDEO salida.json [--cada 3]
"""
import json, os, subprocess, sys
import numpy as np
import cv2

AQUI = os.path.dirname(os.path.abspath(__file__))
W, H = 540, 960          # análisis a media resolución (vertical)


def fotogramas(video, cada=3, tonemap=False):
    """Genera (índice, imagen BGR 540x960) cada `cada` fotogramas, decodificando por CPU."""
    vf = f"select='not(mod(n\\,{cada}))',scale={W}:{H}"
    if tonemap:   # bruto HLG: a SDR antes de analizar
        vf = ("zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,"
              "tonemap=hable,zscale=t=bt709:m=bt709:r=tv,format=yuv420p," + vf)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-vf", vf, "-vsync", "0", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         stdout=subprocess.PIPE)
    n = 0
    while True:
        buf = p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        yield n * cada, np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        n += 1


def persona(video, cada=3, tonemap=False):
    import mediapipe as mp
    det = cv2.FaceDetectorYN.create(os.path.join(AQUI, "modelos", "face_detection_yunet_2023mar.onnx"), "", (W, H), 0.7)
    seg = mp.tasks.vision.ImageSegmenter.create_from_options(mp.tasks.vision.ImageSegmenterOptions(
        base_options=mp.tasks.BaseOptions(model_asset_path=os.path.join(AQUI, "modelos", "selfie_segmenter.tflite")),
        output_confidence_masks=True))
    out = []
    for f, img in fotogramas(video, cada, tonemap):
        _, caras = det.detect(img)
        cara = None
        if caras is not None and len(caras):
            c = max(caras, key=lambda r: r[2] * r[3])
            cara = [round(float(c[0]) / W, 4), round(float(c[1]) / H, 4), round(float(c[2]) / W, 4), round(float(c[3]) / H, 4)]
        m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(img, cv2.COLOR_BGR2RGB))).confidence_masks[0].numpy_view()
        m = np.squeeze(m) > 0.5          # la máscara viene (alto, ancho, 1)
        cuerpo, filas = None, None
        if m.mean() > 0.01:
            ys, xs = np.where(m)
            cuerpo = [round(xs.min() / W, 4), round(ys.min() / H, 4), round((xs.max() - xs.min()) / W, 4), round((ys.max() - ys.min()) / H, 4)]
            filas = [round(float(v), 3) for v in m.reshape(32, H // 32, W).mean(axis=(1, 2))]   # ocupación por franja (32 franjas)
        out.append({"f": f, "cara": cara, "cuerpo": cuerpo, "ocupacion": round(float(m.mean()), 3), "filas": filas})
    return out


def textos(video, cada=3):
    """Caja de la palabra clave amarilla y del texto blanco en su franja (±18 % del alto)."""
    out = []
    for f, img in fotogramas(video, cada):
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        am = cv2.inRange(hsv, (14, 120, 200), (32, 255, 255))           # amarillo del degradado
        am = cv2.morphologyEx(am, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
        clave = blanco = None
        if am.sum() / 255 > 250:
            ys, xs = np.where(am > 0)
            clave = [xs.min() / W, ys.min() / H, (xs.max() - xs.min()) / W, (ys.max() - ys.min()) / H]
            y0, y1 = max(0, int((clave[1] - 0.18) * H)), min(H, int((clave[1] + clave[3] + 0.18) * H))
            bl = cv2.inRange(hsv[y0:y1], (0, 0, 245), (180, 30, 255))
            bl = cv2.morphologyEx(bl, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
            if bl.sum() / 255 > 120:
                ys2, xs2 = np.where(bl > 0)
                blanco = [xs2.min() / W, (ys2.min() + y0) / H, (xs2.max() - xs2.min()) / W, (ys2.max() - ys2.min()) / H]
        r = lambda b: [round(float(v), 4) for v in b] if b else None
        out.append({"f": f, "clave": r(clave), "blanco": r(blanco)})
    return out


if __name__ == "__main__":
    modo, video, salida = sys.argv[1:4]
    cada = int(sys.argv[sys.argv.index("--cada") + 1]) if "--cada" in sys.argv else 3
    tm = "--hdr" in sys.argv
    datos = persona(video, cada, tm) if modo == "persona" else textos(video, cada)
    json.dump({"video": video, "cada": cada, "w": W, "h": H, "datos": datos}, open(salida, "w"))
    print(f"{salida}: {len(datos)} muestras")
