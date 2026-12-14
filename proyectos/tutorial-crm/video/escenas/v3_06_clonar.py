# v3 · 06 · Paso 2: Terminal en ventana sobre Safari (GitHub detrás, como queda tras copiar), letra grande: git clone con su salida real → cd + code . → VS Code.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

README = readme_lineas(60)
TABS = tab("tb-rd", "README.md") + TABS_R
VS = armar_vs(arbol_repo(sel="README.md"), editor_md("rd", "README.md", README), TABS, modo="sin").replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
cuerpo = escena("s", 0, duracion("v3_06_clonar"), pantalla("cam",
    f'<div id="mb-t">{menubar("mt", "Terminal", TERMINAL_MENUS, fecha=FECHA3, hora=HORA3)}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora=HORA3)}</div>'
    + f'<div class="app" id="sf-fondo">{safari("sf", GH_URL, cap3("c2", "v3/github/gh_code.png"), favicon=GH_FAV)}</div>'
    + terminal("tm", caja=(250, 170, 1100, 430), fs=20, ultimo_acceso="Last login: Sun Dec 13 00:09:41 on ttys000")
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 2 · Clonar el proyecto"))
escribir3("v3_06_clonar", cuerpo)
