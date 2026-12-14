#!/usr/bin/env python3
"""Tiempos PROVISIONALES (sin audio): estima el tiempo de cada palabra del guion aprobado (~14,5 caracteres/s, pausas en
comas y puntos) y escribe video/tiempos.json con el mismo formato que tiempos_final.py. Sirve para armar y revisar las
escenas antes de que llegue la voz; con la voz real se reemplaza todo con tiempos_final.py."""
import json, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from bloques import BLOQUES, COLA
pars = [p.strip() for p in open(f"{R}/guion_aprobado.md", encoding="utf-8").read().split("\n\n") if p.strip()]
assert len(pars) == len(BLOQUES), (len(pars), len(BLOQUES))
CPS, P_COMA, P_PUNTO, ENTRE = 16.5, 0.22, 0.42, 0.55
tiempos, bloques, t0 = {}, [], 0.0
for (esc, _), par in zip(BLOQUES, pars):
    t, pal = 0.35, []
    for w in par.split():
        d = max(0.16, len(re.sub(r"[^\wáéíóúñü]", "", w, flags=re.I)) / CPS + 0.05)
        pal.append([round(t, 3), round(t + d, 3), w]); t += d
        if w.endswith((",", ":")): t += P_COMA
        elif w.endswith((".", "?", "!")): t += P_PUNTO
    fin = pal[-1][1]
    dur = round(round((fin + (COLA if esc == BLOQUES[-1][0] else ENTRE)) * 30) / 30, 4)
    tiempos[esc] = {"fin": round(fin, 3), "dur": dur, "pal": pal, "texto": par}
    bloques.append({"escena": esc, "inicio": round(t0, 4), "fin": round(t0 + dur, 4), "texto": par}); t0 += dur
    print(f"{esc:13s} {dur:6.2f} s  {par[:60]}")
print(f"total provisional {t0:.1f} s")
json.dump(tiempos, open(f"{R}/video/tiempos.json", "w"), ensure_ascii=False)
json.dump(bloques, open(f"{R}/video/bloques.json", "w"), ensure_ascii=False, indent=1)
json.dump({"continuo": None, "provisional": True, "duracion_audio": t0}, open(f"{R}/video/voz.json", "w"), indent=1)
