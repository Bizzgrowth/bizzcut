# 11 · Conectar lo real: el pedido a Claude → Evolution crea la instancia y el QR real se abre grande en VS Code →
# Safari: Inteligencia artificial › Modelo y claves, con DeepSeek elegido → Claude recomienda una base limpia y deja la
# clave en .env (enmascarada, nunca en el chat).
from sesion import *  # noqa: F403

MOD_HL = hl("hm1", 740, 446, 588, 196)   # «Servicios que puede usar la IA: DeepSeek» y «Proveedor principal: DeepSeek»

TABS = (tab("tb-tx", "precios-pinturas-medina.txt", icono=IC_TXT, activa=False)
        + tab("tb-svg", "isotipo.svg", icono=f'<i class="ci ic-svg">&#x{CI.get("file-media", CI.get("file", "eb60"))};</i>')
        + tab("tb-qr", "qr-medina.png", icono=f'<i class="ci ic-svg">&#x{CI.get("file-media", CI.get("file", "eb60"))};</i>', oculto=True) + TABS_R)
ED = editor_md("tx", "precios-pinturas-medina.txt", PRECIOS_TXT, 96) + vista_imagen("ip", "assets/favicon_medina.svg", "marca-medina › isotipo.svg", oculto=False) + vista_imagen("iq", "assets/qr-medina.png", "marca-medina › qr-medina.png")
TRANS = flujo(["instalar", "precios", "marca", "etapas", "agente"], ["conectar"], "conectar")
VS = vs_c(arbol_marca(sel="isotipo.svg", abierta=True), ED, TABS, TRANS, modo="rest").replace("{ } Markdown", "SVG")
capas = (cap3("c0", "m/ia_alto.png", fijo="m/ia.png") + cap3("c1", "m/ia_modelo.png", oculto=True, extra=MOD_HL))
cuerpo = escena("s", 0, duracion_t("t11_conectar"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA_T, hora="15:50")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="15:50")}</div>'
    + f'<div class="app" id="sf-app">{safari("sf", "localhost", capas, favicon=FAV_M)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 9 · WhatsApp real y clave de IA"))
escribir_t("t11_conectar", cuerpo, CSS_SES + CSS_IMG + "#iq img{width:320px;height:320px;image-rendering:pixelated}")
