# 06 · Pinturas Medina: la lista de precios tal como la tiene el pintor (un .txt) abierta en VS Code; se le pasa a Claude
# con @ y se le pide reemplazar las partidas de ejemplo. (El resultado aparece en la escena siguiente, mientras se escribe
# el pedido de la marca, como en Claude Code real.)
from sesion import *  # noqa: F403

TABS = tab("tb-tx", "precios-pinturas-medina.txt", icono=IC_TXT) + TABS_R
TRANS = flujo(["instalar"], [], "precios")
VS = vs_c(arbol_c(extra=EXTRA_C, sel="precios-pinturas-medina.txt"), editor_md("tx", "precios-pinturas-medina.txt", PRECIOS_TXT, 96), TABS, TRANS, modo="rest")
VS = partir_pedido(VS, PEDIDOS["precios"], len("@precios-pinturas-medina.txt "))
VS = VS.replace("{ } Markdown", "Plain Text")
capas = cap3("c0", "h/servicios.png")
cuerpo = escena("s", 0, duracion_t("t06_precios"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA_T, hora="15:44")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="15:44")}</div>'
    + f'<div class="app" id="sf-app">{safari("sf", "localhost", capas, favicon=FAV_H)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 4 · Tus partidas y precios"))
escribir_t("t06_precios", cuerpo, CSS_SES + "#tx .mdc { font-size: 15.5px; line-height: 23px; }")
