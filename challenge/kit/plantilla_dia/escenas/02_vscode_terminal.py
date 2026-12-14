# Escena 02 · VS Code: escribir `claude` en la terminal y ver el banner real. (ejemplo de app a pantalla completa)
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F403

DUR = 8
TERM = (tl_(f'{PROMPT} <span class="tw" id="t-cmd">claude</span><span class="caret" id="t-k"></span>', "", "t-p")
        + f'<div class="h" id="t-b">{banner_claude()}</div>')
TAB = f'<div class="v-tab on">{CODE_ICON}Welcome{ci("close")}</div>'
escribir("02_vscode_terminal", DUR, escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Code", VSCODE_MENUS)
    + f'<div class="app">{vscode("v", explorer("folder"), WELCOME, TAB, panel_html=TERM, panel_h=300)}</div>'
    + CURSOR("cur"))))
