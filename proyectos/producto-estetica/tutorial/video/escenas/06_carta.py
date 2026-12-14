# T06 · «Ahora tu carta de servicios»: la foto de la carta en VS Code (masajes, faciales, manicure, precio, duración y
# paquetes, cada uno en su palabra), el pedido a Claude con la foto adjunta, el script que la carga y el resultado real en
# el panel: Servicios y el horario de cada profesional.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vs_claude import *  # noqa: F403

IW, IH = 600, 450
k = IW / 1600


def bx(bid, x0, y0, x1, y1):
    return resalte(bid, round(x0 * k), round(y0 * k), round((x1 - x0) * k), round((y1 - y0) * k))


HC = (bx("hc-mas", 395, 368, 788, 532) + bx("hc-fac", 390, 546, 782, 684) + bx("hc-man", 818, 380, 1208, 512)
      + bx("hc-pre", 688, 414, 788, 532) + bx("hc-dur", 520, 414, 668, 532) + bx("hc-paq", 394, 738, 1196, 998))
ED = visor("vi-carta", "assets/serena/carta-serena-foto.jpg", IW, IH, extra=HC)
VS = vs_paso("06", ED, tabs_img("carta"), sel="carta-serena.jpg", panel_h=118)
# en capturas (lógicos)
CAJAS = {k: cj("06", k) for k in ("serv", "prof", "hora")}
capas = (cap3("c0", "serena3/inicio.png") + cap3("c1", "serena3/servicios_activos.png", oculto=True, extra=resalte("hs-pre", *CAJAS["serv"]))
         + cap3("c2", "serena3/horario.png", oculto=True, extra=resalte("hh-1", *CAJAS["prof"]) + resalte("hh-2", *CAJAS["hora"])))
cuerpo = escena("s", 0, duracion("06_carta"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:17")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:17")}</div>'
    + f'<div class="app" id="sf-app">{safari_serena(capas)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 6 · Tu carta, tu equipo y sus horarios"))
escribir3("06_carta", cuerpo, CSS_VS)
