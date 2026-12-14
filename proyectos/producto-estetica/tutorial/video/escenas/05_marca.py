# T05 · «Pero tú no tienes una clínica que se llame Aura…»: del Inicio de Aura a VS Code (carpeta marca-serena/ con el logo y
# los tonos), el pedido de la voz escrito en Claude Code con el logo y los tonos adjuntos, los archivos que cambió de verdad
# en el clon local (git diff real) y el panel reconstruido: el Inicio de Serena Spa.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vs_claude import *  # noqa: F403

FAV_AURA = '<img src="assets/fav-aura.svg" style="width:14px;height:14px" alt=""/>'
FAV_SERENA = '<img src="assets/fav-serena.svg" style="width:14px;height:14px" alt=""/>'
ED = visor("vi-logo", "assets/serena/logo-serena-horizontal.svg", 520, 160) + visor("vi-tonos", "assets/serena/tonos-serena.png", 700, 309, oculto=True)
VS = vs_paso("05", ED, tabs_img("logo").replace('id="tb-tonos" style="display:none"', 'id="tb-tonos" style="display:none"'), sel="logo-serena.svg")
# el pedido en tres tramos, para que cada uno caiga en su palabra
S1 = "Cambia la marca a Serena Spa, con este logo y estos tonos "
S2 = "@marca-serena/logo-serena.svg @marca-serena/tonos-serena.png. "
S3 = "Donde dice tratamientos, pon servicios, y quita los módulos que no voy a usar"
assert S1 + S2 + S3 == P05
viejo = f'<span class="tw" id="tw-p">{H.escape(P05)}</span>'
assert viejo in VS
VS = VS.replace(viejo, f'<span class="tw" id="tw-p1">{H.escape(S1)}</span><span class="tw at" id="tw-p2">{H.escape(S2)}</span>'
                       f'<span class="tw" id="tw-p3">{H.escape(S3)}</span>')
HLA = resalte("ha", *cj("05", "ha"))
HLS = resalte("hs1", *cj("05", "hs1"))
capas = cap3("c1", "aura3/inicio.png", extra=HLA) + cap3("c2", "serena3/inicio.png", oculto=True, extra=HLS)
cuerpo = escena("s", 0, duracion("05_marca"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:15")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:15")}</div>'
    + f'<div class="app" id="sf-app">{safari("sf", "localhost", capas, favicon=f"<span id=fv1>{FAV_AURA}</span><span id=fv2 style=display:none>{FAV_SERENA}</span>")}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 5 · Tu marca con Claude Code"))
escribir3("05_marca", cuerpo, CSS_VS + ".at{color:#4aa3ff}")
