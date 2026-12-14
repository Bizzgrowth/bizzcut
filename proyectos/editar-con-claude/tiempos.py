#!/usr/bin/env python3
"""Tiempos de cada palabra de la narración → palabras.json.
Provisional (sin audio): ritmo uniforme de ~2,7 palabras/s con pausas en la puntuación.
Con la voz real: python3 tiempos.py --voz voz.json  (salida de kit/montaje/transcribir.py sobre la voz)."""
import json, re, sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
TEXTO = ("Este reel no lo edité yo. Lo editó Claude Code, y solo se lo pedí en español. Le paso mis tomas en crudo: "
         "corta los silencios, quita las retomas y se queda con la última toma buena. Le enseño reels que me gustan: "
         "mide su ritmo, sus subtítulos y sus colores, y los copia. Tiene más de ochenta efectos: whip, crash zoom, "
         "punch-in, cambio de fondo, pantallas de Mac reales. ¿Y esta voz? Tampoco la grabé. Es mi voz clonada. "
         "Comenta qué video quieres que edite.")
PAL = TEXTO.split()
INICIO, WPS = 0.25, 2.7
if "--voz" in sys.argv:
    segs = json.load(open(sys.argv[sys.argv.index("--voz") + 1]))
    ws = [w for s in segs for w in s["w"]]
    assert len(ws) == len(PAL), f"la voz tiene {len(ws)} palabras y el guion {len(PAL)}: revisar a mano"
    out = [{"w": p, "s": round(w[0], 3), "e": round(w[1], 3)} for p, w in zip(PAL, ws)]
else:
    pausa = lambda p: 0.34 if p[-1] in ".?" else 0.24 if p[-1] == ":" else 0.14 if p[-1] == "," else 0.0
    peso = [0.10 + 0.052 * len(re.sub(r"\W", "", p)) for p in PAL]
    total = len(PAL) / WPS
    k = (total - sum(pausa(p) for p in PAL)) / sum(peso)
    t, out = INICIO, []
    for p, w in zip(PAL, peso):
        d = w * k
        out.append({"w": p, "s": round(t, 3), "e": round(t + d, 3)})
        t += d + pausa(p)
json.dump(out, open(os.path.join(AQUI, "palabras.json"), "w"), ensure_ascii=False, indent=0)
print(len(out), "palabras; fin de la voz", out[-1]["e"])
