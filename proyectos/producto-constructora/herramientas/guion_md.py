#!/usr/bin/env python3
"""Escribe guion.md desde video/bloques.json (tiempos) + herramientas/pantalla.json (qué se ve en cada bloque)."""
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = json.load(open(f"{R}/video/bloques.json")); P = json.load(open(f"{R}/herramientas/pantalla.json"))
mm = lambda s: f"{int(s // 60)}:{s % 60:04.1f}"
o = ["# Bizzgrowth Constructora · video de producto (16:9, mudo, para encimar la voz)", "",
     P["_cabecera"], ""]
for b in B:
    o += [f"## {mm(b['inicio'])} – {mm(b['fin'])} · {P[b['escena']]['titulo']} (voz {mm(b['voz_ini'])} – {mm(b['voz_fin'])})", "",
          f"**Voz:** {b['texto']}", "", f"*En pantalla:* {P[b['escena']]['pantalla']}", ""]
o += [f"Duración total: {mm(B[-1]['fin'])} ({B[-1]['fin']:.1f} s).", ""]
open(f"{R}/guion.md", "w").write("\n".join(o)); print("\n".join(o))
