# T02 · Terminal en ventana sobre Safari (el README detrás, con la dirección seleccionada): git clone con la salida real
# de este repo → cd + code . → VS Code con el README abierto.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

E = 1.25
def L(v): return round(v * E, 1)
README = readme_lineas(60)
TABS = tab("tb-rd", "README.md") + TABS_R
VS = armar_vs(arbol_repo(sel="README.md"), editor_md("rd", "README.md", README), TABS, modo="sin").replace("<span>ai-challenge</span>", "<span>bizzgrowth-estetica</span>")
SEL = f'<div class="selx" id="sel2" style="left:{L(162)}px;top:{L(4541)}px;height:{L(19)}px;width:{L(433)}px"></div>'
cuerpo = escena("s", 0, duracion("02_clonar"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:12")}</div>'
    + f'<div id="mb-t" style="opacity:0">{menubar("mt", "Terminal", TERMINAL_MENUS, fecha=FECHA3, hora="9:12")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:12")}</div>'
    + f'<div class="app" id="sf-fondo">{safari("sf", GH_URL, cap3("c2", "github/gh_larga.png", extra=SEL), favicon=GH_FAV)}</div>'
    + terminal("tm", caja=(250, 170, 1100, 430), fs=20, ultimo_acceso=LOGIN)
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 2 · Clonar el proyecto"))
escribir3("02_clonar", cuerpo, f"#c2-s{{transform:translateY(-{L(4400)}px)}} .selx{{position:absolute;background:#b3d7ff;mix-blend-mode:multiply;border-radius:2px}}")
