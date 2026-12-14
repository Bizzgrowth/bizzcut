# 10 · El agente que atiende a los clientes: el pedido a Claude → actualiza las instrucciones de Lina (la asistente) en
# scripts/medina/configurar.mjs y las publica → Safari: Inteligencia artificial › Comportamiento de Pinturas Medina, con
# lo que pide, las zonas y cómo agenda resaltados al ritmo de la voz.
from sesion import *  # noqa: F403

IA_HL = hl("ha1", 752, 874, 726, 268) + hl("ha2", 752, 1738, 726, 92) + hl("ha3", 752, 1826, 726, 124)
PDF0 = ('<div class="cap" id="pdf"><div class="cap-s" id="pdf-s" style="height:1900px;background:#8a8a8a"><img src="' + PDF_IMG + '" id="pdf-img" alt=""/>' + hl("hpdf", *PDF_LOGO_HL) + '</div></div>')

TABS = (tab("tb-tx", "precios-pinturas-medina.txt", icono=IC_TXT, activa=False)
        + tab("tb-svg", "isotipo.svg", icono=f'<i class="ci ic-svg">&#x{CI.get("file-media", CI.get("file", "eb60"))};</i>') + TABS_R)
ED = editor_md("tx", "precios-pinturas-medina.txt", PRECIOS_TXT, 96) + vista_imagen("ip", "assets/favicon_medina.svg", "marca-medina › isotipo.svg", oculto=False)
TRANS = flujo(["instalar", "precios", "marca", "etapas"], ["agente"], "agente")
VS = vs_c(arbol_marca(sel="isotipo.svg", abierta=True), ED, TABS, TRANS, modo="rest").replace("{ } Markdown", "SVG")
capas = (PDF0 + cap3("c1", "m/ia_alto.png", oculto=True, extra=IA_HL, fijo="m/ia.png"))
cuerpo = escena("s", 0, duracion_t("t10_agente"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA_T, hora="15:49")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="15:49")}</div>'
    + f'<div class="app" id="sf-app">{safari("sf", "localhost", capas, favicon=FAV_M)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 8 · El agente de WhatsApp"))
escribir_t("t10_agente", cuerpo, CSS_SES + CSS_IMG + "#pdf-img { position: absolute; left: 318px; top: 24px; width: 900px; box-shadow: 0 3px 14px rgba(0,0,0,.35); }")
