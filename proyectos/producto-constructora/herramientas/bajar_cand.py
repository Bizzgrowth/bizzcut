import json, os, sys, glob, io, urllib.request
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fotos_obra", "candidatas")
for j in glob.glob(D + "/*.json"):
    for o in json.load(open(j)):
        p = os.path.join(D, o["k"] + ".jpg")
        if os.path.exists(p): continue
        try:
            b = urllib.request.urlopen(urllib.request.Request(o["url"], headers={"User-Agent": "curl/8.5.0"}), timeout=60).read()
            im = Image.open(io.BytesIO(b)).convert("RGB"); im.thumbnail((600, 600)); im.save(p, quality=85)
        except Exception as e:
            print("x", o["k"], e)
# hoja
fs = sorted(glob.glob(D + "/*.jpg")); W = 6; cw, ch = 300, 220
from PIL import ImageDraw
hoja = Image.new("RGB", (W * cw, ((len(fs) + W - 1) // W) * ch), "white"); d = ImageDraw.Draw(hoja)
for i, f in enumerate(fs):
    im = Image.open(f); im.thumbnail((cw - 6, ch - 26)); x, y = (i % W) * cw, (i // W) * ch
    hoja.paste(im, (x + 3, y + 3)); d.text((x + 6, y + ch - 20), os.path.basename(f)[:-4], fill="black")
hoja.save(os.path.join(D, "..", "hoja_candidatas.jpg"), quality=80)
print(len(fs))
