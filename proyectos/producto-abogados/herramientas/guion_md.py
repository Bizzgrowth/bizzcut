#!/usr/bin/env python3
"""Escribe guion.md desde video/bloques.json (tiempos) + herramientas/pantalla.json (qué se ve en cada bloque)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = json.load(open(f"{R}/video/bloques.json")); P = json.load(open(f"{R}/herramientas/pantalla.json"))
mm = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
fin = B[-1]["fin"]
o = [f"# Bizzgrowth Abogados · video de producto — {P['_estado']}", "",
     f"Duración total: {mm(fin)} ({fin:.2f} s). Video 16:9 mudo (`salida/abogados.mp4`), para ponerle encima la voz de Dayanne (ElevenLabs).",
     P["_cabecera"], ""]
for b in B:
    o += [f"## {mm(b['inicio'])} – {mm(b['fin'])} · `{b['escena']}` · {P[b['escena']]['titulo']} (voz {mm(b['voz_ini'])} – {mm(b['voz_fin'])})", "",
          f"**Voz:** {b['texto']}", "", f"*En pantalla:* {P[b['escena']]['pantalla']}", ""]
o += ["## Qué es real y qué es ilustrativo", ""] + [f"- {x}" for x in P["_real"]] + [""]
open(f"{R}/guion.md", "w").write("\n".join(o)); print("\n".join(o))
