# T07 · «Después viene la asistente»: el pedido a Claude Code (pegado), el script real que configura a la asistente y sus
# pantallas reales en el panel, cada una en su palabra: tono (Comportamiento), seña (Mensajes fijos › Pedir el abono),
# cuidados (Conocimiento) y la regla médica (Comportamiento › qué nunca hace y cuándo pasa a una persona).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vs_claude import *  # noqa: F403

c = lambda k: cj("07", k)  # noqa: E731
VS = vs_paso("07", "", TABS_R, modo="max")
capas = (cap3("c0", "serena3/horario.png")
         + cap3("c1", "serena3/ia_comportamiento.png", oculto=True, extra=resalte("h-tono", *c("tono")))
         + alta("c2", "serena3/ia_mensajes_agenda_alto.png", "serena3/ia_mensajes_agenda.png", extra=resalte("h-sena", *c("sena")))
         + alta("c3", "serena3/ia_conocimiento_alto.png", "serena3/ia_conocimiento.png", extra=resalte("h-cuid", *c("cuid")))
         + alta("c4", "serena3/ia_comportamiento_alto.png", "serena3/ia_comportamiento.png", extra=resalte("h-med", *c("med")) + resalte("h-per", *c("per"))))
cuerpo = escena("s", 0, duracion("07_asistente"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:19")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:19")}</div>'
    + f'<div class="app" id="sf-app">{safari_serena(capas)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 7 · La asistente: tono, seña, cuidados y reglas") + scr_js("07"))
escribir3("07_asistente", cuerpo, CSS_VS)
