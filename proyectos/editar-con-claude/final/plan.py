#!/usr/bin/env python3
"""Plan de reel-studio del reel final (efectos sincronizados con la voz) + words_out.json corregido.
Uso: python3 plan.py  (después de montaje.py, analyze y cut)."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D = "montaje.studio"
a = json.load(open(f"{D}/analysis.json"))
FIX = {"edite": "edité", "edito": "editó", "entregarmelo,": "entregármelo,", "reel": "REEL"}
words = []
for i, w in enumerate(a["words"]):
    t = w["w"]
    if t == "a" and i + 1 < len(a["words"]) and a["words"][i + 1]["w"] == "reel": continue
    if t == "reel" and w["s"] > 20: t = "«REEL»"
    else: t = FIX.get(t, t) if t != "reel" else t
    words.append({"w": t, "s": round(w["s"], 3), "e": round(w["e"], 3)})
json.dump(words, open(f"{D}/words_out.json", "w"), ensure_ascii=False)
W = {w["w"].strip(".,¿?«»").lower(): w["s"] for w in reversed(words)}   # primera aparición
FIN = 22.8
OR, VERDE, FONT = "#FF6A2B", "#18A558", "Montserrat:900"
fx = []
def add(track, name, s, e, **p):
    fx.append(dict(track=track, fx=name, start=round(s, 3), end=round(e, 3), **p))
# color: cálido en todo el reel
add("grade", "white-balance", 0, FIN, temperature=24, protect_skin=0.4)
add("grade-2", "saturation", 0, FIN, saturation=1.12, vibrance=0.18, protect_skin=0.5)
add("grade-3", "vignette", 0, FIN, amount=0.2, center="face", size=0.95)
# 1 · gancho
add("text", "kinetic", 0.0, 1.95, text="NO LO|EDITÉ YO", times="0.5|1.12", font=FONT, accent=OR, overlap=0, layer_scale=0.85)
add("camera", "punch-in", 0.45, 0.86, zoom=1.18)
add("text", "spotlight", 1.95, 2.95, text="CLAUDE")
# 2 · la toma en crudo y el pedido
add("overlay", "timeline", 2.95, 4.6, text="EN CRUDO", sub="la toma tal cual la grabé", tc="REC")
add("overlay", "messages", 4.6, 5.95, title="Claude", text="Edítame esta toma como reel|Cortes, subtítulos y zooms")
add("overlay", "reel-frame", 5.95, 7.35, text="Editado por Claude")
# 3 · lo que hizo
add("overlay", "todo", 7.3, 10.3, title="CLAUDE EDITÓ", text="Cortes|Subtítulos|Zooms|Transiciones",
    layer_scale=1.2, layer_x=0.1, layer_y=0.03, ticks="|".join(f"{W[k]:.2f}" for k in ("cortes", "subtítulos", "zooms", "transiciones")))
# 4 · copiar un estilo
add("overlay", "split-screen", 10.3, 12.12, images=os.path.abspath(f"{D}/assets/ref_reel.jpg"), labels="REFERENCIA|YO", ref_y=0.05)
add("grade-4", "swipe", 12.12, 13.42, grade="pop")
# 5 · 80 efectos, cero apps
add("overlay", "counter", 13.42, 15.02, **{"from": "0", "to": "80+"}, style="big", accent=OR)
add("text", "red-collage", 15.02, 17.42, text="0 APPS", color=OR, lines="UNA TOMA.|80+ EFECTOS.|CERO APPS.", tag="EDITADO CON CLAUDE")
# 6 · revisión cuadro por cuadro
add("overlay", "place-in-grid", 17.42, 19.15, images="@0.4|@3.3|@5.0|@7.8|@11.5|@14.0|@16.0|@21.5", views="0:00|0:03|0:05|0:07|0:11|0:14|0:16|0:21|0:18")
add("overlay", "reject-stamp", 19.15, 20.55, text="APROBADO", color=VERDE, angle=-8, y=0.2)
# 7 · CTA
add("text", "text", 20.55, FIN, text="COMENTA «REEL»", font=FONT, size=0.11, anim="pop", pos="custom", x=0.5, y=0.155,
    color="#FFFFFF", bg="box", bg_color=OR, bg_opacity=1, out="none")
add("overlay-2", "comment-box", 20.9, FIN, text="REEL", handle="tu_usuario", reply="Te lo envío por DM", chip="REEL", layer_scale=0.95, layer_y=-0.06)
add("camera", "punch-in", 20.6, FIN, zoom=1.15, **{"in": 0.4})
# transiciones en los cortes
for t, n in [(2.867, "zoom-in"), (5.6, "flash"), (10.067, "zoom-through"), (13.267, "shake-cut"), (17.4, "crash-zoom"), (20.5, "light-leak")]:
    add("transitions", n, t - 0.22, t + 0.22, at=t)
# subtítulos promo palabra por palabra donde no hay otro texto grande
for s, e in [(2.95, 4.6), (5.95, 7.3), (10.3, 13.42)]:
    add("captions", "captions", s, e, words=os.path.abspath(f"{D}/words_out.json"), font=FONT, accent=OR, max=3, size=0.075, y=0.7)
for c in fx:
    if c["fx"] in ("kinetic", "spotlight", "messages", "reject-stamp", "counter", "red-collage", "timeline", "todo", "reel-frame", "place-in-grid", "split-screen"):
        c["sfx_gain"] = -4
plan = {"version": 2, "grade": "none", "sfx": True, "sfx_bank": True, "loudness": -14, "ceiling": -1.5,
        "music": {"file": os.path.abspath(f"{D}/assets/beat.mp3"), "under_voice": 18, "duck": 4, "carve": 4},
        "tracks": {"grade-2": {"kind": "grade", "order": 1}, "grade-3": {"kind": "grade", "order": 2}, "grade-4": {"kind": "grade", "order": 3},
                   "overlay-2": {"kind": "overlay", "order": 1}, "sfx": {"gain_db": -14}},
        "effects": fx}
json.dump(plan, open(f"{D}/plan.json", "w"), ensure_ascii=False, indent=1)
print(len(fx), "clips")
