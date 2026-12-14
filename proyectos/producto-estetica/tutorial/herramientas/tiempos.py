#!/usr/bin/env python3
"""Tiempos de cada escena desde la voz continua (voz/voz.json de faster-whisper + voz/texto.md, que manda en el texto).
Escribe video/tiempos.json: {escena: {ini, dur, pal: [[ini, fin, palabra], ...] (tiempos LOCALES de la escena)}}.
El video empieza LEAD s antes de la voz y termina COLA s después. Cada corte cae a mitad del silencio entre la última
palabra de una escena y la primera de la siguiente, redondeado a cuadros de 30 fps."""
import json, os, sys
AQ = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(AQ)
sys.path.insert(0, os.path.join(T, "voz"))
from alinear import alinear  # noqa: E402
LEAD, COLA, FPS = 0.5, 1.0, 30
# primera frase de cada escena (en el texto)
ESCENAS = [
    ("01_github", "¿Tienes un spa"),
    ("02_clonar", "y lo clonamos"),
    ("03_instalar", "Ahora le damos"),
    ("04_aura", "Entramos. Esta es"),
    ("05_marca", "Pero tú no tienes"),
    ("06_carta", "Ahora tu carta"),
    ("07_asistente", "viene la"),
    ("08_prueba", "Y la ponemos a"),
    ("09_whatsapp", "Para salir en"),
    ("10_cierre", "Y así, tu spa"),
]
texto = open(os.path.join(T, "voz", "texto.md"), encoding="utf-8").read().split()
ref = [[0, 0, w] for w in texto]
_vj = os.path.join(T, "voz", "voz.json")
if not os.path.exists(_vj):
    _vj = os.path.join(T, "voz", "voz_propia.json")
print("transcripción:", os.path.basename(_vj))
vj = json.load(open(_vj))
nue = [[a, b, t.strip()] for sg in vj for a, b, t, *_ in sg["w"]]
dur_voz = float(os.popen(f'ffprobe -v error -show_entries format=duration -of csv=p=0 "{os.path.join(T, "voz", "voz.mp3")}"').read())
par, _ = alinear(ref, nue, dur_voz)
pal = [[round(a, 3), round(b, 3), texto[i]] for i, (a, b) in enumerate(par)]
idx = []
for nombre, frase in ESCENAS:
    fw = frase.split()
    k = next(i for i in range(len(texto)) if texto[i:i + len(fw)] == fw)
    if nombre == "07_asistente": k -= 1
    idx.append(k)
fr = lambda x: round(round(x * FPS) / FPS, 4)
cortes = [0.0]
for k in idx[1:]:
    cortes.append(fr(LEAD + (pal[k - 1][1] + pal[k][0]) / 2))
total = fr(LEAD + dur_voz + COLA)
cortes.append(total)
out = {}
for n, (nombre, _) in enumerate(ESCENAS):
    a, b = cortes[n], cortes[n + 1]
    k0, k1 = idx[n], (idx[n + 1] if n + 1 < len(idx) else len(pal))
    out[nombre] = {"ini": a, "dur": round(b - a, 4),
                   "pal": [[round(LEAD + x - a, 3), round(LEAD + y - a, 3), w] for x, y, w in pal[k0:k1]]}
    out[nombre]["texto"] = " ".join(w for *_, w in pal[k0:k1])
json.dump(out, open(os.path.join(T, "video", "tiempos.json"), "w"), ensure_ascii=False, indent=1)
for n, v in out.items():
    print(f'{n:14s} {v["ini"]:7.2f} +{v["dur"]:6.2f}  {v["texto"][:70]}')
print("total", total, "voz", dur_voz)
