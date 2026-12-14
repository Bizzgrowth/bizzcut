# 05 · Personalizar con Claude Code (vista natural de VS Code; se maximiza la terminal cuando la salida la llena): el pedido, los archivos que toca con su diff real
# (git diff del clon local: theme.css, catalog-hero.tsx, property-detail-page.tsx, logo nuevo) y el resumen final.
from v3 import *  # noqa: F403
from vs import *  # noqa: F403
T = "05_adaptar"
DUR = voz(T, 0)
from cc_adaptar import ASK, PREVIO, COLA  # noqa: E402
TRANS = PREVIO + COLA
TERM = f'<div id="t-scr" style="flex:none">{TRANS}</div><div style="flex:1 1 0"></div>'
README = open("../repo/README.md", encoding="utf-8").read().splitlines()[:40]
VS = vscode("v", arbol(sel="README.md"), editor_texto("rd", [], "README.md", README), tab("tb", "README.md"), panel_html=TERM,
            panel_h=390, title="bizzgrowth-arm").replace("<em>zsh</em>", "<em>claude</em>")
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora="8:06 p. m.") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + rotulo("r5", 5, "Personalizar"))
escribir_v3("05_adaptar", T, cuerpo, css=CSS_VS + CSS_CC)
