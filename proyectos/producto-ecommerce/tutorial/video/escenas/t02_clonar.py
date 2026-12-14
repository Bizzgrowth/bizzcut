# 02 · Clonar: Terminal en ventana sobre Safari (detrás, el README en «Instalación rápida» con la dirección seleccionada, como quedó al copiar): git clone con su
# salida real (clon de prueba del 14 dic) → cd + code . → VS Code con el repo.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

README = readme_lineas(60)
E = 1.25
SEL = f'<div class="selx" style="left:{162.5 * E}px;top:{5021 * E}px;height:{20 * E}px;width:{440.3 * E}px"></div>'   # la URL copiada en la 01
TABS = tab("tb-rd", "README.md") + TABS_R
VS = armar_vs(arbol_repo(sel="README.md"), editor_md("rd", "README.md", README), TABS, modo="sin").replace("<span>ai-challenge</span>", "<span>bizzgrowth-ecommerce</span>")
cuerpo = escena("s", 0, duracion3("t02_clonar"), pantalla("cam",
    f'<div id="mb-t">{menubar("mt", "Terminal", TERMINAL_MENUS, fecha=FECHA3, hora=HORA3)}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora=HORA3)}</div>'
    + f'<div class="app" id="sf-fondo">{safari("sf", GH_URL, cap3("c2", "github/gh_larga.png", extra=SEL), favicon=GH_FAV)}</div>'
    + terminal("tm", caja=(250, 170, 1100, 430), fs=20, ultimo_acceso="Last login: Mon Dec 14 09:08:51 on ttys000")
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 2 · Clonar el proyecto"))
escribir3("t02_clonar", cuerpo, ".selx{position:absolute;background:#b3d7ff;mix-blend-mode:multiply;border-radius:2px;z-index:15}")
