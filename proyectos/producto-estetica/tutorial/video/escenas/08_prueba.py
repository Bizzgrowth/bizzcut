# T08 · «Y la ponemos a prueba»: IA › Probar en el panel real de Serena. Se escribe el mensaje de la voz en la caja del
# cliente, se envía y aparece la respuesta, armada con datos reales: precio y paquete del catálogo, las horas libres del
# sábado en la mañana que da la agenda de la IA (9:00 y 11:30) y el mensaje fijo de la seña.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vs_claude import *  # noqa: F403

c = lambda k: cj("08", k)  # noqa: E731
x, y, w_, h_ = c("caja")
TECLEO = (f'<div class="tecleo" style="left:{x}px;top:{y}px;width:{w_}px;height:{h_}px">'
          f'<span class="tw" id="tw-cli">Quiero un masaje relajante el sábado en la mañana</span><span class="caret" id="k-cli"></span></div>')
capas = (cap3("c1", "serena3/ia_probar.png", extra=TECLEO + caja("btn", *c("enviar")))
         + alta("c2", "serena3/ia_probar_alto.png", "serena3/ia_probar.png",
                extra=resalte("h-pre", *c("precio")) + resalte("h-hor", *c("horas")) + resalte("h-sen", *c("sena"))))
cuerpo = escena("s", 0, duracion("08_prueba"), pantalla("cam",
    menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:21")
    + f'<div class="app" id="sf-app">{safari_serena(capas)}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 8 · Probar a la asistente") + scr_js("08"))
CSS = CSS_VS + """
.tecleo { position: absolute; z-index: 12; padding: 10px 12px; font: 400 14.5px Inter, -apple-system, sans-serif; color: #1f2937;
          line-height: 1.45; background: #fff; border-radius: 10px; }
.tecleo .caret { display: inline-block; width: 1.5px; height: 17px; background: #1f2937; vertical-align: -3px; margin-left: 1px; }
.fx { position: absolute; opacity: 0; }
"""
escribir3("08_prueba", cuerpo, CSS)
