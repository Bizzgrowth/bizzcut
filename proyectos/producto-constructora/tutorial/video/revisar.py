#!/usr/bin/env python3
"""Revisión cuadro a cuadro del video final sin reproductor: fotogramas a cada lado de cada corte de escena y en las
palabras clave, en hojas de 3 columnas con su tiempo (revision/final_*.jpg)."""
import json, os, subprocess as sp, sys
from PIL import Image, ImageDraw, ImageFont
V = os.path.dirname(os.path.abspath(__file__)); P = os.path.dirname(os.path.dirname(V))
MP4 = os.path.join(P, "salida", "constructora_tutorial.mp4")
ESC = json.load(open(os.path.join(V, "escenas.json"))); PAL = json.load(open(os.path.join(V, "palabras.json")))
CLAVE = ["Copiamos", "clonamos", "VS", "Instala", "convierte", "revisa", "levanta", "arranca", "arregla", "panel", "pipeline",
         "visitas", "presupuestos", "avance", "partidas", "presupuesto.", "cargar", "pasas", "Reemplaza", "marca", "Cambia", "logo",
         "contacto,", "ejecución.", "crea,", "recordatorios", "maestro:", "simulador", "voz,", "transcribe,", "precios", "pregunta",
         "«Aprobar»", "PDF", "logo.", "datos", "zonas", "agendar", "conecte", "WhatsApp", "clave", "Mejor", "Excel", "desde", "marca."]
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
D = os.path.join(V, "revision", "final"); os.makedirs(D, exist_ok=True)


def foto(t, rot):
    out = os.path.join(D, f"{t:07.2f}.png")
    sp.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", MP4, "-frames:v", "1", "-vf", "scale=640:-1", out], check=True)
    im = Image.open(out).convert("RGB"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 640, 30], fill=(0, 0, 0)); d.text((6, 3), f"{t:.2f}s {rot}", font=f, fill=(255, 255, 0))
    return im


def hoja(nombre, items):
    ims = [foto(t, r) for t, r in items]
    W, H = ims[0].size; c = 3; filas = (len(ims) + c - 1) // c
    h = Image.new("RGB", (W * c, H * filas), "white")
    for i, im in enumerate(ims):
        h.paste(im, ((i % c) * W, (i // c) * H))
    p = os.path.join(V, "revision", f"final_{nombre}.jpg"); h.save(p, quality=85); print(p)


cortes = []
for n, (a, b) in ESC.items():
    if a > 0:
        cortes += [(a - 0.07, f"fin {n}"), (a + 0.04, f"ini {n}")]
hoja("cortes", cortes)
vistos, clave = set(), []
for s, e, x in PAL:
    if x in CLAVE and x not in vistos:
        vistos.add(x); clave.append((s + 0.25, x))
for k in range(0, len(clave), 15):
    hoja(f"palabras_{k // 15 + 1}", clave[k:k + 15])
