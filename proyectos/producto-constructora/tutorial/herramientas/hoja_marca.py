# Hoja de la puerta 1: panel original (Constructora Horizonte) frente al adaptado (Pinturas Medina), mismas pantallas, + logo.
import os
from PIL import Image, ImageDraw, ImageFont
T = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(T, "capturas")
PARES = [("Inicio de sesión", "h/entrar.png", "m/entrar.png"), ("Inicio", "promo/inicio.png", "m/inicio.png"),
         ("Partidas y precios", "h/servicios.png", "m/servicios.png"), ("Pipeline", "promo/pipeline.png", "m/pipeline.png"),
         ("Presupuesto por audio", "promo/presup_borrador.png", "m1/presup_borrador.png"), ("PDF del presupuesto", "promo/pdf-1.png", "m/pdf_p1.png")]
W = 900
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 22)
filas = []
for tit, a, b in PARES:
    if not os.path.exists(os.path.join(C, b)):
        continue
    ims = []
    for r in (a, b):
        p = os.path.join(C, r)
        if not os.path.exists(p):
            im = Image.new("RGB", (W, 462), "#ddd")
        else:
            im = Image.open(p).convert("RGB")
            if "pdf" in r:
                im = im.crop((0, 0, im.width, int(im.width * 0.5)))
            im = im.resize((W, int(im.height * W / im.width)))
            im = im.crop((0, 0, W, min(im.height, 462)))
        ims.append(im)
    h = max(i.height for i in ims)
    fila = Image.new("RGB", (W * 2 + 30, h + 44), "white")
    d = ImageDraw.Draw(fila)
    d.text((10, 8), f"{tit} · antes (Horizonte)", font=fs, fill="#333")
    d.text((W + 30, 8), "después (Pinturas Medina)", font=fs, fill="#333")
    fila.paste(ims[0], (0, 44)); fila.paste(ims[1], (W + 30, 44))
    filas.append(fila)
logo = Image.open(os.path.join(T, "marca_diseno", "isotipo_512.png")).convert("RGBA").resize((240, 240))
cab = Image.new("RGB", (W * 2 + 30, 300), "white")
cab.paste(logo, (20, 30), logo)
d = ImageDraw.Draw(cab)
d.text((300, 70), "Pinturas Medina · isotipo (rodillo + ola ocre)", font=f, fill="#14343C")
d.text((300, 120), "Petróleo #14343C · teal #1D6F78 · ocre #E4A63D · Plus Jakarta Sans + Inter", font=fs, fill="#333")
d.text((300, 160), "22 partidas en COP (preparación, estuco, muros y techos por m², fachadas, puertas y rejas)", font=fs, fill="#333")
d.text((300, 200), "Pipeline «Pintura»: Contacto › Visita › Presupuesto enviado › Aprobado › En ejecución", font=fs, fill="#333")
alto = cab.height + sum(x.height + 16 for x in filas)
hoja = Image.new("RGB", (W * 2 + 30, alto), "white")
hoja.paste(cab, (0, 0)); y = cab.height
for x in filas:
    hoja.paste(x, (0, y)); y += x.height + 16
out = os.path.join(T, "revision", "puerta1_marca.jpg")
hoja.save(out, quality=88)
print(out, hoja.size)
