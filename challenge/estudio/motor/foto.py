#!/usr/bin/env python3
"""Fotograma de la edición en el instante t (con su zoom y una vista aproximada de los subtítulos) para que la IA lo
mire con Read. Sale en proyectos/<p>/fotos/t<t>.jpg.

    python foto.py <proyecto> '{"t": 3.2}'
"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
from proyecto import ESTUDIO, args, carpeta, cargar, escala, grupos, ruta_medio, tramos

nombre, a = args()
p = cargar(nombre)
t = float(a["t"])
W, H = p.get("ancho", 1080), p.get("alto", 1920)
ts = tramos(p)
d = next((d for d in ts if d["e_in"] <= t < d["e_out"]), ts[-1])
src = d["in"] + (t - d["e_in"])
dirf = os.path.join(carpeta(nombre), "fotos"); os.makedirs(dirf, exist_ok=True)
crudo = os.path.join(dirf, "_crudo.png")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{src:.3f}", "-i", ruta_medio(nombre, p["medios"][d["medio"]]), "-frames:v", "1",
                "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", crudo], check=True)
im = Image.open(crudo).convert("RGB")
s, (fx, fy) = escala(d.get("escala"), t - d["e_in"]), (d.get("foco") or (0.5, 0.5))
if s != 1:                                            # mismo zoom que mlt/la vista previa: escala s alrededor del foco
    cw, ch = W / s, H / s
    x0, y0 = fx * W - fx * cw, fy * H - fy * ch
    im = im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((W, H), Image.LANCZOS)
dr = ImageDraw.Draw(im)
fuente = os.path.join(ESTUDIO, "web", "fuentes", "montserrat-var.ttf")
for g in grupos(p):
    if g["v0"] <= t < g["v1"]:
        tk = g.get("tam_clave") or 118; tp = round(tk * 0.5)
        fk, fp = ImageFont.truetype(fuente, tk), ImageFont.truetype(fuente, tp)
        try:
            fk.set_variation_by_axes([800]); fp.set_variation_by_axes([600])
        except Exception:
            pass
        x, y = g.get("x", W // 2), g.get("y_clave", 1150)
        if g.get("antes"):
            dr.text((x, y - tp * 1.08), g["antes"], font=fp, fill="white", anchor="mt", stroke_width=2, stroke_fill="black")
        dr.text((x, y), g["clave"], font=fk, fill="#F6C03C", anchor="mt", stroke_width=2, stroke_fill="black")
        if g.get("despues"):
            dr.text((x, y + tk), g["despues"], font=fp, fill="white", anchor="mt", stroke_width=2, stroke_fill="black")
out = os.path.join(dirf, f"t{t:06.2f}.jpg")
im.resize((W // 2, H // 2)).save(out, quality=85)
os.remove(crudo)
print(f"✓ {out}  (tramo {d['id']}, fuente {src:.2f} s, zoom {s:.2f})", flush=True)
