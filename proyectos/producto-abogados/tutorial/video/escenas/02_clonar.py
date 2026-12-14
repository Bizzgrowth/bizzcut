# 02 · Terminal en ventana sobre Safari (el README detrás, con la línea copiada): git clone con la salida real del clon →
# cd + code . → VS Code con el repo y su README.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

TABS = tab("tb-rd", "README.md") + TABS_R
VS = vs_ab(arbol_ab(sel="README.md"), editor_md("rd", "README.md", readme_ab(70)), TABS, modo="sin")
cuerpo = escena("s", 0, dur_de("02_clonar"), pantalla("cam",
    f'<div id="mb-t">{menubar("mt", "Terminal", TERMINAL_MENUS, fecha=FECHA_T, hora="9:03")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="9:03")}</div>'
    + f'<div class="app" id="sf-fondo">{safari("sf", GH_AB, cap3("c2", "github/gh_copiar_sel.png"), favicon=GH_FAV)}</div>'
    + terminal("tm", caja=(250, 170, 1100, 430), fs=20, ultimo_acceso="Last login: Mon Dec 14 08:57:12 on ttys000")
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur")))
escribir_t("02_clonar", cuerpo)
