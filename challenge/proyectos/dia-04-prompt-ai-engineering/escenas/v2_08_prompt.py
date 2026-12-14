import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_08 · El prompt (tramo 261.00–297.60 del montaje · 36.60 s) · Esquina de Dayanne: TR
# VS Code oscuro con la carpeta BizzGrowth (los 4 archivos, aún sin propuestas/ ni CLAUDE.md) y Claude Code en la terminal
# (sesión nueva, panel grande). Se escribe el prompt EXACTO de v2_run1, tramo a tramo, al ritmo en que ella lo describe,
# con la cámara siguiendo el texto. La última frase ("Si te falta información, pregúntame antes de escribir.") queda
# resaltada en oro (fondo suave + subrayado) con un zoom grande y sostenido mientras ella insiste (24–36.6). No se envía.
import json

from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 36.60
AQUI = os.path.dirname(os.path.abspath(__file__))
PROMPT_REAL = json.load(open(os.path.join(AQUI, "..", "capturas", "corridas", "v2_prompts.json"), encoding="utf-8"))["v2_run1"]

# el prompt real, partido en los tramos que ella va nombrando (unidos dan el texto exacto)
TRAMOS = ["Actúa como el director comercial de BizzGrowth, nuestra agencia de automatizaciones e inteligencia artificial. ",
          "En notas_reunion.md está la información del cliente: Casa Marea, un hotel boutique en Cartagena, "
          "lo que necesita y lo que queremos conseguir con esta propuesta. ",
          "Usa nuestra propuesta anterior, propuesta_ejemplo.md, como referencia, ",
          "consulta las tarifas en tarifas.md y los datos de empresa.md, ",
          "y genera una propuesta profesional con nuestra marca, como página web, en la carpeta propuestas. ",
          "No inventes precios ni ofrezcas servicios que no vendemos. ",
          "Si te falta información, pregúntame antes de escribir."]
assert "".join(TRAMOS) == PROMPT_REAL, "el prompt debe ser exactamente v2_run1"

# ---------------------------------------------------------------- VS Code: carpeta BizzGrowth con sus 4 archivos
ARBOL = arbol("ar", [(0, "empresa.md", "em"), (0, "notas_reunion.md", "nr"), (0, "propuesta_ejemplo.md", "pe"), (0, "tarifas.md", "ta")])
assert 'class="ar-f" id="ar-nr"' in ARBOL
ARBOL = ARBOL.replace('class="ar-f" id="ar-nr"', 'class="ar-f e08-act" id="ar-nr"', 1)   # el archivo abierto en el editor
TABS = (tab("notas_reunion.md", True, "tb-nr") + tab("tarifas.md", False, "tb-ta") + tab("empresa.md", False, "tb-em")
        + tab("propuesta_ejemplo.md", False, "tb-pe"))
EDITOR = f'<div class="e08-ed">{md_editor("ed", leer("notas_reunion.md").rstrip(chr(10)))}</div>'

# ---------------------------------------------------------------- Claude Code: sesión nueva, la caja del prompt
PIEZAS = "".join(
    (f'<span class="e08-oro" id="oro"><span class="tw" id="p{k}">{t}</span></span>' if k == len(TRAMOS) - 1
     else f'<span class="tw" id="p{k}">{t}</span>')
    for k, t in enumerate(TRAMOS))
ENTRADA = (f'<div class="ccin e08-in" id="in"><div class="ccin-b e08-inb"><span class="ccg e08-pr">❯</span>'
           f'<span class="e08-txt" id="in-txt"><span class="caret e08-ca" id="in-c0"></span>'
           f'<span id="in-ph" class="ccg">Try "how does &lt;filepath&gt; work?"</span>'
           f'{PIEZAS}<span class="caret e08-ca e08-h" id="in-c"></span></span></div>'
           '<div class="ccin-h"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div></div>')
FLOW = f'<div id="flow">{cc_banner()}{ENTRADA}</div>'

VS = vscode_dk("v", ARBOL, EDITOR, TABS, FLOW, panel_h=470).replace("<em>zsh</em>", "<em>claude</em>", 1)
assert "<em>claude</em>" in VS

CUERPO = escena("s", 0, DUR, pantalla("cam", f'{barra("bV", "Code")}<div class="app" id="aV">{VS}</div>' + CURSOR("cur"))
                + nota_desc("pdesc"))

CSS_PROPIO = r"""
/* terminal más grande (Dayanne la tiene así para grabar): ~26 px reales con el zoom de escritura.
   Con 17 px y el explorador a 280 px, la frase de oro cae entera en el último renglón, cerca del borde izquierdo. */
#v-term.term { font-size:17px; line-height:22px; padding:8px 20px; }
#v .v-side { width:280px; flex:none; }
#flow { position:relative; }
#v-term .ccin-h { font-size:13px; }
.e08-inb { display:flex; gap:1ch; }
.e08-pr { flex:none; }
.e08-txt { flex:1; white-space:pre-wrap; }
.e08-h { display:none; }
#v-term .e08-ca { width:9px; height:19px; vertical-align:-4px; margin-left:0; }
.e08-ed { position:absolute; inset:0; overflow:hidden; }
.ar-f.e08-act { background:#37373d; }
/* la frase de oro: fondo suave + subrayado que se dibujan de izquierda a derecha (--p de 0 a 100) */
.e08-oro { --p:0; background-repeat:no-repeat; background-position:0 100%, 0 0;
  background-image: linear-gradient(#e2a535,#e2a535), linear-gradient(rgba(226,165,53,.30),rgba(226,165,53,.30));
  background-size: calc(var(--p) * 1%) 3px, calc(var(--p) * 1%) 100%;
  -webkit-box-decoration-break:clone; box-decoration-break:clone; padding:1px 0 3px; }
.e08-oro.e08-b { color:#ffe7b3; }
/* nota de la descripción: abajo a la derecha, lejos de la esquina de Dayanne (arriba a la derecha) */
#pdesc { top:auto; bottom:40px; right:40px; }
"""

escribir("v2_08_prompt", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
