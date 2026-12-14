# 02 · Terminal en ventana sobre Safari (GitHub detrás, en el README, tal como quedó al copiar): git clone con su salida → cd + code . → VS Code.
from base import *  # noqa: F403

# GitHub detrás tal como quedó: README en «Instalación rápida», con la dirección del git clone seleccionada
SEL_GH = f'<div class="selx" style="left:{L(162)}px;top:{L(4937)}px;height:{L(19)}px;width:{L(466)}px"></div>'

TABS = tab("tb-rd", "README.md") + TABS_R
VS = vs_c(arbol_c(sel="README.md"), editor_md("rd", "README.md", README_C[:70]), TABS, modo="sin")
cuerpo = escena("s", 0, duracion_t("t02_clonar"), pantalla("cam",
    f'<div id="mb-t">{menubar("mt", "Terminal", TERMINAL_MENUS, fecha=FECHA_T, hora="15:31")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="15:31")}</div>'
    + f'<div class="app" id="sf-fondo">{safari("sf", GH_URL_C, cap3("c2", "github/gh_larga.png", extra=SEL_GH), favicon=GH_FAV)}</div>'
    + terminal("tm", caja=(250, 170, 1100, 430), fs=20, ultimo_acceso="Last login: Mon Dec 14 15:24:09 on ttys000")
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 2 · Clonar el proyecto"))
escribir_t("t02_clonar", cuerpo, ".selx{position:absolute;background:#b3d7ff;mix-blend-mode:multiply;border-radius:2px;z-index:15}")
