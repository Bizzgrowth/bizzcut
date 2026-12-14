import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# Muestra de las piezas de comun4 (no es una escena del día).
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 4.0
ARBOL = arbol("ar", [(0, "propuestas/", "pr"), (1, "propuesta_casa_marea.html", "pcm"), (0, "CLAUDE.md", "cm"), (0, "empresa.md", "em"),
                     (0, "notas_reunion.md", "nr"), (0, "propuesta_ejemplo.md", "pe"), (0, "tarifas.md", "ta")])
FLOW = (cc_banner() + cc_user("u1", "Actúa como el director comercial de BizzGrowth…", False)
        + cc_tool("r1", "Read", "notas_reunion.md", "Read 32 lines", False) + cc_txt("x1", "Antes de escribir la propuesta necesito que me confirmes algunas cosas.", False)
        + cc_input("in"))
VS = vscode_dk("v", ARBOL, f'<div style="position:absolute;inset:0">{md_editor("ed", leer("notas_reunion.md"))}</div>', tab("notas_reunion.md", True), FLOW, panel_h=420)
CH = chrome("ch", "file:///Users/dayanne/Documents/BizzGrowth/propuestas/propuesta_casa_marea.html", pagina_img("pg", PROPUESTA_CM) + marca_ambar("m1", 200, 300, 600, 120), "Propuesta · Casa Marea", "B")
CUERPO = escena("s", 0, DUR, pantalla("cam", f'<div id="mbV">{barra("bV", "Code")}</div><div class="app" id="aV">{VS}</div>'
                                    f'<div class="app" id="aC" style="left:960px">{CH}</div>'))
escribir("zz_prueba", DUR, CUERPO, css_extra=CSS4 + "#v .h{display:none} #v-term.term{font-size:14px;line-height:18px;padding:6px 20px}")
