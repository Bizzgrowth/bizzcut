#!/usr/bin/env python3
"""Colocación de subtítulos de dos niveles según dónde está la persona (reglas medidas en el reel de referencia).

Visión por CPU con modelos de licencia comercial libre:
- caras: YuNet (opencv_zoo, MIT) → modelos/face_detection_yunet_2023mar.onnx
- persona: MediaPipe selfie segmenter (Apache-2.0) → modelos/selfie_segmenter.tflite

Reglas medidas (referencias/edicion-pieza-2/analisis.md §1.4 y ref_texto_medidas.json; 23 grupos con palabra clave):
- La clave NUNCA toca la cara (solape 0 en 17/17 planos con cara).
- En planos medios (cara ≥ ~11 % del alto) el bloque va sobre el pecho: el borde superior de la clave queda 0,073·H por
  debajo de la barbilla (mediana; rango 0,056–0,124 ≈ 108–238 px a 1920) y el 89 % de la caja cae sobre la persona.
- Centro vertical de la clave: mediana 0,625·H (p10 0,58 · p90 0,67). Nunca por debajo de ~0,80·H (interfaz de redes).
- Centro horizontal: sigue a la cara, desplazado hacia el lado libre (|dx| hasta 0,22·W); solo 9/23 van centrados en 0,5.
  En planos largos de la misma persona alterna de lado entre grupos (0,66 → 0,51 → 0,67 → 0,58 → 0,36).
- Ancho de la clave: mediana 0,48·W (0,27–0,73); alto de la caja ≈ 0,049·H. Márgenes laterales ≥ 0,07·W.
- Apilado: lo que va ANTES de la clave, encima (15/17), alineado a un borde de la clave (11/15), hacia el centro o la cara;
  lo que va DESPUÉS, debajo. El texto pequeño mide ≈ 48–55 % de la clave.
- Planos abiertos (persona pequeña): la referencia no tapa a la persona si hay hueco; aquí se puntúa el solape con la
  persona mucho más caro, así que el bloque se va al espacio libre más cercano a la altura del pecho.
- Fondo claro o cargado detrás del bloque → píldora oscura translúcida (como en el B-roll de 2,07–3,67 s de la referencia).
- Contraste: la clave amarilla evita fondos amarillos (chalecos reflectantes); si no hay sitio sin amarillo, lleva un halo
  oscuro amplio (sobre el pecho) o la píldora (en el hueco).
"""
import os
import numpy as np
import cv2
from PIL import ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.join(AQUI, "modelos")
FUENTE = os.path.join(AQUI, "capas", "fonts", "montserrat-var.ttf")
AW, AH = 270, 480                      # resolución de análisis (9:16)


class Vision:
    def __init__(self):
        import mediapipe as mp
        from mediapipe.tasks import python as mpt
        from mediapipe.tasks.python import vision
        self.mp = mp
        self.seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=mpt.BaseOptions(model_asset_path=os.path.join(MOD, "selfie_segmenter.tflite")), output_confidence_masks=True))
        self.det = cv2.FaceDetectorYN.create(os.path.join(MOD, "face_detection_yunet_2023mar.onnx"), "", (AW * 2, AH * 2), 0.6, 0.3, 20)
        self.caps = {}

    def fotograma(self, video, t):
        cap = self.caps.setdefault(video, cv2.VideoCapture(video))
        cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000)
        ok, im = cap.read()
        if not ok:
            raise ValueError(f"no se pudo leer {video} en {t}")
        return cv2.resize(im, (AW, AH), interpolation=cv2.INTER_AREA)

    def analizar(self, video, t):
        """→ dict(cara=[x,y,w,h] normalizada o None, persona=máscara bool AHxAW, luma=AHxAW float 0–255)."""
        im = self.fotograma(video, t)
        big = cv2.resize(im, (AW * 2, AH * 2))
        _, f = self.det.detect(big)
        caras = [] if f is None else [[float(r[0]) / (2 * AW), float(r[1]) / (2 * AH), float(r[2]) / (2 * AW), float(r[3]) / (2 * AH), float(r[14])] for r in f if r[14] > 0.7]
        cara = max(caras, key=lambda c: c[2] * c[3])[:4] if caras else None
        rgb = np.ascontiguousarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB))
        m = self.seg.segment(self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=rgb)).confidence_masks[0].numpy_view()
        m = m[..., 0] if m.ndim == 3 else m
        persona = cv2.resize(m, (AW, AH)) > 0.5
        hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
        amarillo = (hsv[..., 0] >= 18) & (hsv[..., 0] <= 50) & (hsv[..., 1] > 65) & (hsv[..., 2] > 95)   # p. ej. chaleco reflectante
        return {"cara": cara, "persona": persona, "amarillo": amarillo, "luma": cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32),
                "bordes": cv2.Canny(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), 60, 160) > 0}


def escena(vision, video, tiempos):
    """Une varios instantes (inicio, medio, fin de un grupo): caja de cara que abarca todas, máscara = unión."""
    datos = [vision.analizar(video, t) for t in tiempos]
    caras = [d["cara"] for d in datos if d["cara"]]
    cara = None
    if caras:
        x0 = min(c[0] for c in caras); y0 = min(c[1] for c in caras)
        x1 = max(c[0] + c[2] for c in caras); y1 = max(c[1] + c[3] for c in caras)
        cara = [x0, y0, x1 - x0, y1 - y0]
    persona = np.any([d["persona"] for d in datos], axis=0)
    return {"cara": cara, "persona": persona, "luma": datos[len(datos) // 2]["luma"], "bordes": np.any([d["bordes"] for d in datos], axis=0),
            "amarillo": np.mean([d["amarillo"] for d in datos], axis=0) > 0.5}


def transformar(esc, s, foco):
    """Aplica el zoom del clip (escala s alrededor del punto foco, como mlt.Edicion) a la escena analizada."""
    fx, fy = foco
    out = dict(esc)
    if esc["cara"]:
        x, y, w, h = esc["cara"]
        out["cara"] = [fx + s * (x - fx), fy + s * (y - fy), w * s, h * s]
    X, Y = np.meshgrid((np.arange(AW) + 0.5) / AW, (np.arange(AH) + 0.5) / AH)
    sx = ((fx + (X - fx) / s) * AW).astype(np.float32); sy = ((fy + (Y - fy) / s) * AH).astype(np.float32)
    for k in ("persona", "bordes", "amarillo"):
        out[k] = cv2.remap(esc[k].astype(np.uint8), sx, sy, cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT) > 0
    out["luma"] = cv2.remap(esc["luma"], sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    return out


_fuentes = {}


def ancho_texto(txt, tam, peso):
    """Ancho en px de txt en Montserrat (variable) a ese tamaño y peso, con el tracking del CSS (−0,025 em clave / 0 pequeño)."""
    key = (tam, peso)
    if key not in _fuentes:
        f = ImageFont.truetype(FUENTE, tam)
        try:
            f.set_variation_by_axes([peso])
        except Exception:
            pass
        _fuentes[key] = f
    w = _fuentes[key].getlength(txt)
    return w - (0.025 * tam * max(0, len(txt) - 1) if peso >= 800 else 0)


def maquetar(g, W=1080, tam=118, ancho_max=0.80):
    """Tamaños y cajas de un grupo {antes, clave, despues}. Devuelve dict con tam_clave, tam_peq, anchos y alto del bloque."""
    tk = tam
    wk = ancho_texto(g["clave"], tk, 800)
    if wk > ancho_max * W:
        tk = int(tk * ancho_max * W / wk); wk = ancho_texto(g["clave"], tk, 800)
    tp = round(tk * 0.5)
    wa = ancho_texto(g.get("antes") or "", tp, 600) if g.get("antes") else 0
    wd = ancho_texto(g.get("despues") or "", tp, 600) if g.get("despues") else 0
    hk, hp = tk * 1.0, tp * 1.08
    alto = hk + (hp if wa else 0) + (hp if wd else 0)
    return {"tam_clave": tk, "tam_peq": tp, "w_clave": wk, "w_antes": wa, "w_despues": wd, "h_clave": hk, "h_peq": hp,
            "ancho": max(wk, wa, wd), "alto": alto}


def colocar(esc, g, x_pref_dx=0.0, W=1080, H=1920, margen=0.07, y_max=0.80, alterno=0, tam=118):
    """Elige tamaño y posición del bloque (centro x, borde superior de la clave) puntuando candidatos con las reglas medidas.
    esc: escena ya transformada al encuadre de salida. g: grupo {antes, clave, despues}. x_pref_dx: zigzag preferido.
    En plano abierto prueba tamaños menores (hasta 70 %) para que el bloque quepa en el hueco sin tapar a la persona.
    Devuelve dict(maqueta…, x=centro px, y_clave=borde sup. de la clave px, alin, modo, solape_persona, pildora)."""
    cara = esc["cara"]
    pers = esc["persona"]
    grande = bool(cara) and cara[3] >= 0.11                 # plano medio: el pecho es sitio válido (como la referencia)
    best = None
    for fac in ((1.0,) if grande else (1.0, 0.88, 0.78, 0.7)):
        m = maquetar(g, tam=int(tam * fac))
        bw, bh = m["ancho"] / W, m["alto"] / H
        sobre = (m["h_peq"] / H) if m["w_antes"] else 0.0
        if cara:
            fcx, chin = cara[0] + cara[2] / 2, cara[1] + cara[3]
            y_ref = chin + 0.073                              # borde sup. de la clave: 0,073·H bajo la barbilla (medido)
            x_ref = fcx + (0.5 - fcx) * 0.45 + x_pref_dx      # hacia el centro/lado libre + zigzag
        else:
            y_ref, x_ref = 0.625 - (m["h_clave"] / H) / 2, 0.5 + x_pref_dx * 0.5
        xs = np.arange(margen + bw / 2, 1 - margen - bw / 2 + 1e-6, 0.0125) if bw < 1 - 2 * margen else [0.5]
        for xc in xs:
            for yk in np.arange(0.20, y_max - (bh - sobre) + 1e-6, 0.0075):
                x0, x1 = xc - bw / 2, xc + bw / 2
                y0, y1 = yk - sobre, yk - sobre + bh
                c = (1 - fac) * 1.2                           # reducir el texto cuesta: solo si gana hueco de verdad
                if cara:                                      # la cara con un margen del 15 % es intocable
                    mx, my = cara[2] * 0.15, cara[3] * 0.15
                    ix = max(0, min(x1, cara[0] + cara[2] + mx) - max(x0, cara[0] - mx))
                    iy = max(0, min(y1, cara[1] + cara[3] + my) - max(y0, cara[1] - my))
                    if ix * iy > 0:
                        continue
                    if y0 < cara[1] + cara[3] + 0.008:        # siempre por debajo de la barbilla, como la referencia
                        c += 3.0
                a, b = int(y0 * AH), max(int(y0 * AH) + 1, int(y1 * AH)); l, r = int(x0 * AW), max(int(x0 * AW) + 1, int(x1 * AW))
                solape = pers[a:b, l:r].mean() if b > a and r > l else 0
                c += solape * (0.25 if grande else 3.0)       # sobre el pecho vale en plano medio; en plano abierto, al hueco
                ka, kb = int(yk * AH), max(int(yk * AH) + 1, int((yk + m["h_clave"] / H) * AH))
                amar = esc["amarillo"][ka:kb, l:r].mean() if r > l else 0
                c += amar * 4.0                               # amarillo sobre amarillo (chaleco) no se lee: se evita
                c += abs(yk - y_ref) * (6.0 if grande else 2.0)
                c += abs(xc - x_ref) * 1.6
                c += max(0, abs(yk + (m["h_clave"] / H) / 2 - 0.625) - 0.09) * 4   # banda vertical medida (0,55–0,72)
                if best is None or c < best[0]:
                    best = (c, xc, yk, solape, m, sobre, amar)
    _, xc, yk, solape, m, sobre, amar = best
    bw, bh = m["ancho"] / W, m["alto"] / H
    # píldora (como el B-roll cargado de la referencia): solo fuera del pecho y con fondo claro o muy cargado
    x0, x1 = int((xc - bw / 2) * AW), int((xc + bw / 2) * AW)
    y0, y1 = int((yk - sobre) * AH), int((yk - sobre + bh) * AH)
    zona = esc["luma"][max(0, y0):y1, max(0, x0):x1]
    bordes = esc["bordes"][max(0, y0):y1, max(0, x0):x1]
    pildora = (not grande) and bool(zona.size) and (np.percentile(zona, 70) > 170 or bordes.mean() > 0.14 or amar > 0.15)
    halo = grande and (amar > 0.03 or (bool(zona.size) and np.percentile(zona, 70) > 185))   # chaleco amarillo o fondo claro tras la clave: halo oscuro amplio
    if cara:
        fcx = cara[0] + cara[2] / 2
        # el pequeño se alinea al borde de la clave que mira a la cara; si el bloque va centrado, alterna de borde
        alin = "izq" if xc > fcx + 0.04 else ("der" if xc < fcx - 0.04 else ("izq" if alterno % 2 == 0 else "der"))
    else:
        alin = "izq" if alterno % 2 == 0 else "der"
    out = dict(m)
    out.update({"x": int(round(xc * W)), "y_clave": int(round(yk * H)), "alin": alin, "modo": "pecho" if grande else "hueco",
                "solape_persona": round(float(solape), 2), "amarillo_detras": round(float(amar), 2), "pildora": bool(pildora), "halo": bool(halo)})
    return out
