# T09 · «Para salir en vivo»: el pedido a Claude Code; sobre una base nueva conecta el número por QR (Evolution crea la
# instancia y la bandeja de Chatwoot; el QR real se abre en VS Code), la API oficial de Meta en CRM › Conexiones y la clave
# del modelo en IA › Proveedores y claves (la clave va en .env: nunca se ve).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vs_claude import *  # noqa: F403

c = lambda k: cj("09", k)  # noqa: E731
IW, IH = 600, 450
ED = visor("vi-carta", "assets/serena/carta-serena-foto.jpg", IW, IH) + visor("vi-qr", "assets/serena/qr-serena.png", 300, 300, oculto=True)
VS = vs_paso("09", ED, tabs_img("carta"), sel="carta-serena.jpg", panel_h=330)
capas = (alta("c0", "serena3/ia_probar_alto.png", "serena3/ia_probar.png", oculto=False)
         + cap3("c1", "serena3/conexiones.png", oculto=True, extra=resalte("h-meta", *c("meta")))
         + alta("c2", "serena3/ia_claves_alto.png", "serena3/ia_claves.png", extra=resalte("h-clave", *c("clave"))))
cuerpo = escena("s", 0, duracion("09_whatsapp"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:23")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:23")}</div>'
    + f'<div class="app" id="sf-app">{safari_serena(capas)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 9 · WhatsApp y la clave del modelo") + scr_js("09"))
escribir3("09_whatsapp", cuerpo, CSS_VS + ".vimg img{image-rendering:pixelated}")
