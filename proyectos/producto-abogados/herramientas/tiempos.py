#!/usr/bin/env python3
"""Tiempos del video desde la voz GUÍA (voz/guia/<escena>.json, alineación por carácter de ElevenLabs; no se entrega).
La voz guía de la API habla más rápido que la voz final de Dayanne (≈2,6 palabras/s medido en tutorial-crm/voz/mezcla):
cada bloque dura max(guía × 1,08 ; palabras / 2,6 + 0,3) y sus palabras se estiran en proporción.
Cada escena: PRE s de entrada + voz + POST s de cola (la última, COLA). Escribe video/tiempos.json y video/bloques.json."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = json.load(open(f"{R}/voz/bloques.json"))
PRE, POST, COLA, PPS = 0.3, 0.3, 1.6, 2.6
fr = lambda t: round(round(t * 30) / 30, 4)
tiempos, bloques, t0 = {}, [], 0.0
for k, (esc, txt) in enumerate(B):
    a = json.load(open(f"{R}/voz/guia/{esc}.json"))
    ch, ini, fin = a["caracteres"], a["inicio"], a["fin"]
    habla = max(fin[-1] * 1.08, len(txt.split()) / PPS + 0.3)
    f = habla / fin[-1]
    pal, cur, ci = [], "", None
    for i, c in enumerate(ch + [" "]):
        if c.isspace():
            if cur:
                pal.append([round(PRE + ini[ci] * f, 3), round(PRE + fin[i - 1] * f, 3), cur]); cur = ""
        else:
            if not cur: ci = i
            cur += c
    dur = fr(PRE + habla + (COLA if k == len(B) - 1 else POST))
    tiempos[esc] = {"fin": round(PRE + habla, 3), "dur": dur, "pal": pal, "texto": txt}
    bloques.append({"escena": esc, "inicio": round(t0, 4), "fin": round(t0 + dur, 4),
                    "voz_ini": round(t0 + PRE, 2), "voz_fin": round(t0 + PRE + habla, 2), "texto": txt})
    print(f"{esc:15s} {t0:6.2f} → {t0 + dur:6.2f}  ({dur:5.2f} s)  voz {t0 + PRE:6.2f}–{t0 + PRE + habla:6.2f}  ×{f:.2f}")
    t0 += dur
print(f"total {t0:.2f} s")
json.dump(tiempos, open(f"{R}/video/tiempos.json", "w"), ensure_ascii=False)
json.dump(bloques, open(f"{R}/video/bloques.json", "w"), ensure_ascii=False, indent=1)
