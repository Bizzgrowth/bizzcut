#!/usr/bin/env python3
"""tutorial/guion.md: por escena, rango de tiempo en el video final, la voz exacta y lo que se ve."""
import json, os
AQ = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(AQ)
from pantallas import PANTALLA  # noqa: E402
ti = json.load(open(os.path.join(T, "video", "tiempos.json")))
mm = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"
out = ["# Bizzgrowth Estética · tutorial (16:9, 1920×1080, 30 fps)", "",
       "Voz continua de Dayanne (voz/voz.mp3, 2:01,6) con 0,5 s de entrada y 1 s de cola. Cada cambio en pantalla cae en su palabra.",
       "Marca de ejemplo: **Serena Spa** (ficticia), aplicada de verdad en una copia local (tutorial/marca, rama local tutorial-serena; sin commits ni push).", ""]
for n, v in ti.items():
    tit, des = PANTALLA[n]
    out += [f"## {mm(v['ini'])} – {mm(v['ini'] + v['dur'])} · {tit}", "", f"**Voz:** {v['texto']}", "", f"**En pantalla:** {des}", ""]
open(os.path.join(T, "guion.md"), "w").write("\n".join(out))
print("guion.md listo")
