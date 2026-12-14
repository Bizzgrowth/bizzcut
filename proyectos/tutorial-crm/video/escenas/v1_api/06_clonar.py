# 06 · Paso 2: git clone real (salida real) en la app Terminal → cd + code . → VS Code con el repo y el README.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

README = readme_lineas(60)
TABS = tab("tb-rd", "README.md") + TABS_R
VS = armar_vs(arbol_repo(sel="README.md"), editor_md("rd", "README.md", README), TABS, modo="sin").replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
cuerpo = escena("s", 0, duracion("06_clonar", 0.9, 1.4), pantalla("cam",
    f'<div id="mb-t">{menubar("mt", "Terminal", TERMINAL_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + terminal("tm", caja=(150, 92, 1236, 640), fs=15, ultimo_acceso=LOGIN)
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + titulo("tt", "PASO 2", "Clónalo en tu computador"))
escribir_escena("06_clonar", cuerpo, "", cola=0.9, voz0=1.4)
