# 07 · La marca. Mientras Claude carga las partidas (resultado del pedido anterior), se abre el logo (marca-medina/isotipo.svg)
# y se escribe el pedido de la marca. El resultado aparece en la escena siguiente.
from sesion import *  # noqa: F403

TABS = (tab("tb-tx", "precios-pinturas-medina.txt", icono=IC_TXT, activa=True)
        + tab("tb-svg", "isotipo.svg", icono=f'<i class="ci ic-svg">&#x{CI.get("file-media", CI.get("file", "eb60"))};</i>', oculto=True) + TABS_R)
ED = editor_md("tx", "precios-pinturas-medina.txt", PRECIOS_TXT, 96) + vista_imagen("ip", "assets/favicon_medina.svg", "marca-medina › isotipo.svg")
TRANS = flujo(["instalar"], ["precios"], "marca")
VS = vs_c(arbol_marca(sel="precios-pinturas-medina.txt", abierta=True), ED, TABS, TRANS, modo="rest").replace("{ } Markdown", '<span id="lg-tx">Plain Text</span><span id="lg-svg" style="display:none">SVG</span>')
cuerpo = escena("s", 0, duracion_t("t07_marca"), pantalla("cam",
    menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="15:45") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 5 · Tu marca"))
escribir_t("t07_marca", cuerpo, CSS_SES + CSS_IMG + "#tx .mdc { font-size: 15.5px; line-height: 23px; }")
