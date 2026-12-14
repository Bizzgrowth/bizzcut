import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_02 · La propuesta rápida. Tramo 17.57–37.93 del montaje → 20.36 s. Esquina de Dayanne: TR.
# VS Code oscuro con la carpeta vacía "prueba" y Claude Code → "Hazme una propuesta para un hotel." → Write(propuesta_hotel.md)
# → clic en el archivo: pestaña "Preview propuesta_hotel.md" con la captura real (assets/propuesta-rapida.png) → se cierra el panel
# → recorrido con marcas ámbar "tuvo que suponer": plan de 10 semanas (11.3) · "Conserje IA" (12.6) · "hotel de 40–120 habitaciones"
#   (14.6) → zoom sostenido a "Implementación única $28.000.000" (16 → final).
# Material real: run0_rapido (prompt, Write de 134 líneas, primera frase de la respuesta, acortada sin la empresa de la cuenta)
# y la vista previa real de la propuesta. Coordenadas de las marcas medidas sobre la imagen (px lógicos: imagen / 2).
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 20.36
ASK = "Hazme una propuesta para un hotel."
CARP = "prueba"
CI.update({"preview": "eb2f"})

# ---------------------------------------------------------------- explorador: carpeta vacía (el archivo aparece después)
ARBOL = arbol("e02x", [(0, "propuesta_hotel.md", "ph", True)], carpeta=CARP)

# ---------------------------------------------------------------- editor: vacío (watermark) → vista previa real
PREVIEW = ('<div class="e02-pv" id="e02-pv"><div class="e02-pr" id="e02-pr"><img src="assets/propuesta-rapida.png" alt=""/>'
           # 11.3 · "procesos inventados": 5. Plan de implementación (10 semanas) + su tabla
           + marca_ambar("e02-m1", 306, 2622, 924, 386)
           # 12.6 · "servicios que ni siquiera vendía": "Conserje IA"
           + marca_ambar("e02-m2", 527, 321, 122, 28)
           # 14.6 · "no sabía absolutamente nada del hotel": "hotel de 40–120 habitaciones"
           + marca_ambar("e02-m3", 556, 3127, 246, 28)
           # 16 → final · "Implementación única (fases 1–5) · $28.000.000"
           + marca_ambar("e02-m4", 310, 3207, 916, 52)
           + '</div></div>')
EDITOR = f'<div class="e02-wm" id="e02-wm">{WATERMARK}</div>{PREVIEW}'
TABS = (f'<div class="v-tab on e02-prev" id="e02-tab"><i class="ci e02-icpv">&#x{CI["preview"]};</i><span>Preview propuesta_hotel.md</span>'
        f'{ci("close")}</div><span class="e02-tabs-r">{ci("split")}{ci("ellipsis")}</span>')

# ---------------------------------------------------------------- Claude Code (run0_rapido, acortado)
C = lambda t: f"<code>{t}</code>"
ENTRADA = (f'<div class="ccin" id="e02-in"><div class="ccin-b"><span class="ccg">❯</span> '
           f'<span class="tw" id="e02-ask">{ASK}</span><span class="caret" id="e02-in-c"></span>'
           f'<span id="e02-ph" class="ccg">Try "how does &lt;filepath&gt; work?"</span></div>'
           '<div class="ccin-h"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div></div>')
SPIN = (f'<div class="e02-spin h" id="e02-spl">{spinner("e02-sp", "Crafting…")} <span class="ccg">(esc to interrupt)</span></div>')
FLOW = (f'<div id="e02-flow">' + cc_banner().replace(RUTA, f"~/Documents/{CARP}")
        + cc_user("e02-u", ASK)
        + cc_tool("e02-w", "Write", "propuesta_hotel.md", "Wrote 134 lines to propuesta_hotel.md")
        + cc_txt("e02-x", f'Como no indicaste el tipo de propuesta, supuse que es <b>comercial</b>. La dejé en {C("propuesta_hotel.md")}.')
        + SPIN + ENTRADA + '</div>')

VS = (vscode("e02v", ARBOL, EDITOR, TABS, FLOW, panel_h=500, title=CARP, oscuro=True)
      .replace("<em>zsh</em>", "<em>claude</em>")
      .replace('<div class="v-tabs">', '<div class="v-tabs" id="e02-tabs" style="display:none">', 1))

CUERPO = escena("s", 0, DUR, pantalla("cam", f'<div id="e02-mb">{barra("e02b", "Code")}</div>'
                                            f'<div class="app" id="e02-app">{VS}</div>' + CURSOR("e02-cur")))

CSS_PROPIO = r"""
#e02v .h { display:none; }
#e02v-term.term { font-size:14px; line-height:18px; padding:6px 20px; }
#e02v-term .ccin-h { font-size:12.5px; }
#e02v-term .ccu { margin:10px 0 6px; }
#e02v-term code { color:#b9a6ff; font-family:var(--mono); }
.e02-spin { margin-top:10px; display:flex; gap:6px; align-items:center; }
.e02-wm { position:absolute; inset:0; }
.e02-wm .wm img { filter:grayscale(1) brightness(1.6); opacity:.07; }
.e02-wm .wm-k { color:#8b8b8b; }
.e02-tabs-r { margin-left:auto; display:flex; align-items:center; gap:14px; padding:0 14px; color:#9d9d9d; }
.e02-tabs-r .ci { font-size:15px; }
.e02-prev span { font-style:italic; }
.e02-icpv { color:#519aba; font-size:14px; }
.e02-pv { position:absolute; inset:0; background:#fff; overflow:hidden; display:none; }
.e02-pr { position:absolute; left:50%; top:0; width:1536px; margin-left:-768px; will-change:transform; }
.e02-pr img { width:1536px; display:block; }
.e02-pr .mamb { border-width:3px; }
.e02-pr .mamb span { font-size:17px; top:-33px; }
#e02-m2 span { left:52px; }
"""

escribir("v2_02_rapida", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
