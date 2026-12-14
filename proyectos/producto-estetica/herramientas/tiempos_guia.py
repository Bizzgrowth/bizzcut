#!/usr/bin/env python3
"""Tiempos desde la voz GUÍA (ElevenLabs, solo para medir; no se entrega): voz/guia/<escena>.json (alineación por carácter)
→ video/tiempos.json (palabras relativas al inicio de cada escena) y video/bloques.json (ventanas del guion).
Cada escena: ENTRA s de aire antes de la voz + la voz + SALE s después (entre bloques quedan ENTRA + SALE = 0,5 s);
la última se queda COLA s sobre la imagen. Duraciones en fotogramas enteros (30 fps)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = json.load(open(f"{R}/voz/bloques.json"))
ENTRA, SALE, COLA = 0.2, 0.3, 2.0
fr = lambda t: round(round(t * 30) / 30, 4)
tiempos, bloques, t0 = {}, [], 0.0
for k, (esc, texto) in enumerate(B):
    a = json.load(open(f"{R}/voz/guia/{esc}.json"))
    ch, ini, fin = a["caracteres"], a["inicio"], a["fin"]
    pal, cur, s, e = [], "", None, None
    for c, i, f in zip(ch + [" "], ini + [0], fin + [0]):
        if c.isspace():
            if cur.strip(): pal.append([round(ENTRA + s, 3), round(ENTRA + e, 3), cur])
            cur, s = "", None
        else:
            if s is None: s = i
            cur += c; e = f
    habla = pal[-1][1]
    dur = fr(habla + (COLA if k == len(B) - 1 else SALE))
    tiempos[esc] = {"fin": habla, "dur": dur, "pal": pal, "texto": texto}
    bloques.append({"escena": esc, "inicio": round(t0, 4), "fin": round(t0 + dur, 4), "voz": [round(t0 + pal[0][0], 2), round(t0 + habla, 2)], "texto": texto})
    print(f"{esc:17s} {t0:6.2f} → {t0 + dur:6.2f}  ({dur:5.2f} s, voz {pal[0][0]:.2f}–{habla:.2f})")
    t0 += dur
print(f"total {t0:.2f} s")
json.dump(tiempos, open(f"{R}/video/tiempos.json", "w"), ensure_ascii=False)
json.dump(bloques, open(f"{R}/video/bloques.json", "w"), ensure_ascii=False, indent=1)
