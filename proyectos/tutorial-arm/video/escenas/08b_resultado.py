# 08b · El resultado, en tres planos (cortes en los cambios de frase): Citas agendadas por el Empleado IA (Safari) → el
# portal con la marca de Ceiba (catálogo → «¿Por qué Ceiba Propiedades?» → pie de página) → Claude Code con un pedido nuevo escribiéndose (el proyecto se puede seguir modificando).
from v3 import *  # noqa: F403
from vs import *  # noqa: F403
T = "08b_resultado"
DUR = voz(T, 0)
FAV = '<img src="assets/ceiba-logo.svg" style="width:15px;height:15px;border-radius:4px;display:block" alt=""/>'
ASK = ("Agrega al portal una sección de proyectos sobre planos y avísame por WhatsApp cuando llegue un lead "
       "calificado que busque en Envigado.")
from cc_adaptar import PREVIO  # noqa: E402
# misma sesión de Claude Code de la personalización (ya terminada) y, debajo, un pedido nuevo
TRANS = (PREVIO.replace('class="dot run"', 'class="dot ok"') + '<div id="t-inw">' + tl_("")
         + input_box(f'❯ <span class="tw" id="t-ask">{ASK}</span><span class="caret"></span>', "t-in") + '</div>')
TERM = f'<div id="t-scr" style="flex:none">{TRANS}</div><div style="flex:1 1 0"></div>'
VS = vscode("v", arbol(sel="README.md"), "", "", panel_html=TERM, maxed=True, title="bizzgrowth-arm").replace("<em>zsh</em>", "<em>claude</em>")
A = mac_safari("localhost", img("ci", "v3_citas") + hl3("h-ci", 354, 170, 488, 38, 8), "8:09 p. m.")
CAB = (f'<div style="position:absolute;left:0;right:0;top:0;height:81px;overflow:hidden;z-index:2">'
       f'<img src="{V3}/v3_portal.png" style="position:absolute;left:0;top:0;width:1536px" alt=""/></div>')  # cabecera fija (sticky)
B = pantalla("cam2", menubar("m2", "Safari", SAFARI_MENUS, fecha=FECHA, hora="8:09 p. m.")
             + f'<div class="app">{safari("sf2", "localhost", img("po", "v3_portal") + CAB, favicon=FAV)}</div>' + CURSOR("cur2"))
C = pantalla("cam3", menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora="8:10 p. m.") + f'<div class="app">{VS}</div>')
cuerpo = escena("s", 0, DUR, f'<div id="sa">{A}</div><div id="sb">{B}</div><div id="sc">{C}</div>')
escribir_v3("08b_resultado", T, cuerpo, css=CSS_VS + CSS_CC + """
#sa, #sb, #sc { position:absolute; inset:0; } #sb, #sc { display:none; }
#sc .h { display: block; }
""")
