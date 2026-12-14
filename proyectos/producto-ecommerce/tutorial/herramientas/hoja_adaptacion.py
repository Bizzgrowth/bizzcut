# Hoja de la puerta 1: panel original (Nativa Moda) frente al adaptado (Calzado Rivera), mismas pantallas, y el logo.
import sys
from PIL import Image, ImageDraw, ImageFont
C = "/home/dikay/Documentos/bizzcut/proyectos/producto-ecommerce/tutorial/video/capturas/"
PARES = [("entrar.png", "entrar.png"), ("inicio.png", "inicio.png"), ("tallas.png", "tallas.png"), ("ia.png", "ia.png")]
F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
W, H = 1100, 564
hoja = Image.new("RGB", (W * 2 + 60, 80 + len(PARES) * (H + 50) + 330), "#f6f3ec")
d = ImageDraw.Draw(hoja)
d.text((20, 25), "ORIGINAL · Nativa Moda (tienda de ejemplo)", fill="#333", font=F)
d.text((W + 40, 25), "ADAPTADO · Calzado Rivera (copia local, rama calzado-rivera)", fill="#333", font=F)
y = 70
for a, b in PARES:
    for k, (car, f) in enumerate((("nativa/", a), ("rivera/", b))):
        im = Image.open(C + car + f).convert("RGB").resize((W, H))
        hoja.paste(im, (20 + k * (W + 20), y))
    d.text((20, y + H + 8), a.replace(".png", ""), fill="#666", font=F)
    y += H + 50
logo = Image.open(sys.argv[2]).convert("RGB")
logo.thumbnail((W * 2, 300))
hoja.paste(logo, (20, y))
hoja.save(sys.argv[1], quality=88)
print(sys.argv[1], hoja.size)
