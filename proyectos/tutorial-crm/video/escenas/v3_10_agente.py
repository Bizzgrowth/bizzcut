# v3 · 10 · Paso 5: el agente de IA (Luz) en el panel ya personalizado: Comportamiento (nombre, tono, identidad) →
# El negocio (datos de Agencia Faro) → Conocimiento (los temas que sabe, servicios incluidos). Capturas reales al 125 %.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

D = "v3/despues/"
capas = (cap3("c1", D + "07_ia.png", extra=resalte("h1", 744, 530, 738, 70))
         + cap3("c2", D + "10_ia_negocio.png", oculto=True) + cap3("c3", D + "11_ia_conocimiento.png", oculto=True))
import importlib
VS = importlib.import_module("v3_09_personalizar").VS   # la sesión de Claude Code tal como quedó en el paso 4
cuerpo = escena("s", 0, duracion("v3_10_agente"), pantalla("cam",
    f'<div id="mb-s" style="opacity:0">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="0:28")}</div>'
    + f'<div id="mb-v">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="0:28")}</div>'
    + f'<div class="app" id="sf-app" style="opacity:0">{safari("sf", "localhost", capas, favicon=FAV_FARO)}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>'
    + CURSOR("cur"))
    + rotulo("rot", "Paso 5 · El agente de IA"))
escribir3("v3_10_agente", cuerpo, """
#rot { left: 318px; }
#v-term { zoom: 1.2; padding: 4px 12px; }
#v-term .w { width: auto !important; }
#flow { left: 12px; right: 12px; }
.dif-q, .dif-a { display: inline-block; min-width: 62ch; }
""")
