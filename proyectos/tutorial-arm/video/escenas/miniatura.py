# Miniatura (1280x720): captura real del portal ya adaptado (Ceiba Propiedades) con un título sobrio en una franja
# oscura abajo. Se compone con PIL (sin estilo del challenge): python3 escenas/miniatura.py desde video/.
from PIL import Image, ImageDraw, ImageFont
F = "/home/dikay/Documentos/bizzcut/challenge/kit/recursos/fonts/"
fb, fr = ImageFont.truetype(F + "inter-700.woff2", 66), ImageFont.truetype(F + "inter-500.woff2", 34)
im = Image.open("capturas/v3/v3_portal.png").convert("RGB")
w = im.size[0]
im = im.crop((0, 0, w, round(w * 1080 / 1920))).resize((1920, 1080), Image.LANCZOS)
d = ImageDraw.Draw(im)
d.rectangle((0, 846, 1920, 1080), fill=(16, 24, 21))
d.text((90, 878), "Bizzgrowth ARM con Claude Code", font=fb, fill=(255, 255, 255))
d.text((92, 972), "Instala el ARM open source y adáptalo a tu inmobiliaria", font=fr, fill=(205, 214, 210))
im.resize((1280, 720), Image.LANCZOS).save("salida/miniatura.png")
