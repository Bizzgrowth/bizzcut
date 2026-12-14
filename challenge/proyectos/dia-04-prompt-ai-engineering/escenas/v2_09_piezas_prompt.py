import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_09 · Las piezas del prompt (tramo 297.60–315.30 del montaje · 17.70 s) · Esquina de Dayanne: TR
# Continúa justo donde termina v2_08: el mismo VS Code oscuro (BizzGrowth, notas_reunion.md abierto) con Claude Code en el
# panel grande y el prompt EXACTO de v2_run1 escrito completo en la caja, sin Enter. En el fotograma 0 la cámara ya
# encuadra el prompt entero (zoom ~1.35, ~29 px reales). Las líneas del prompt se separan un poco para dejar sitio a las
# etiquetas, y cada pieza se subraya con su color (PIEZA) y una etiqueta pequeña cuando ella la nombra:
# Rol (3.45) · Contexto (5.2, y el negocio a las 6.45) · Tarea (8.0) · Formato (11.15, y la referencia a las 11.9) ·
# Límites (14.15). La frase de oro de v2_08 se queda suave. Calma final con las cinco piezas (15.2–17.7).
# Reutiliza (copiado, no importado) el armado de v2_08.
import json

from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 17.70
AQUI = os.path.dirname(os.path.abspath(__file__))
PROMPT_REAL = json.load(open(os.path.join(AQUI, "..", "capturas", "corridas", "v2_prompts.json"), encoding="utf-8"))["v2_run1"]

# ---------------------------------------------------------------- el prompt real, partido por piezas (unidos = texto exacto)
# (clave, texto, pieza de PIEZA o None, etiqueta visible)
SEG = [
    ("rol", "Actúa como el director comercial de BizzGrowth, nuestra agencia de automatizaciones e inteligencia artificial.", "rol", True),
    (None, " ", None, False),
    ("ctx", "En notas_reunion.md está la información del cliente: Casa Marea, un hotel boutique en Cartagena, "
            "lo que necesita y lo que queremos conseguir con esta propuesta.", "contexto", True),
    (None, " ", None, False),
    ("ref", "Usa nuestra propuesta anterior, propuesta_ejemplo.md, como referencia,", "formato", False),
    (None, " ", None, False),
    ("ctx2", "consulta las tarifas en tarifas.md y los datos de empresa.md,", "contexto", False),
    (None, " y ", None, False),
    ("tar", "genera una propuesta", "tarea", True),
    (None, " ", None, False),
    ("fmt", "profesional con nuestra marca, como página web, en la carpeta propuestas.", "formato", True),
    (None, " ", None, False),
    ("lim", "No inventes precios ni ofrezcas servicios que no vendemos.", "limites", True),
    (None, " ", None, False),
    ("oro", "Si te falta información, pregúntame antes de escribir.", None, False),
]
assert "".join(s[1] for s in SEG) == PROMPT_REAL, "el prompt debe ser exactamente v2_run1"


def _mezcla(hexc, f):
    """Aclara un color hacia el blanco (f = 0…1): el subrayado se ve sobre la terminal oscura sin cambiar de tono."""
    n = int(hexc[1:], 16)
    r, g, b = (n >> 16) & 255, (n >> 8) & 255, n & 255
    return "#%02x%02x%02x" % tuple(round(c + (255 - c) * f) for c in (r, g, b))


def _rgba(hexc, a):
    n = int(hexc[1:], 16)
    return f"rgba({(n >> 16) & 255},{(n >> 8) & 255},{n & 255},{a})"


TXT = ""
k_sp = 0
for clave, texto, pieza, _ in SEG:
    if clave == "oro":
        TXT += f'<span class="e09-oro" id="oro">{texto}</span>'
    elif clave:
        TXT += f'<span class="e09-pz e09-{pieza} e09-k-{clave}" id="pz-{clave}">{texto}</span>'
    else:
        TXT += f'<span class="e09-sp" id="sp{k_sp}">{texto}</span>'
        k_sp += 1

ETIQUETAS = "".join(f'<span class="e09-lb e09-lb-{pieza}" id="lb-{clave}">{PIEZA[pieza][0]}</span>'
                    for clave, _, pieza, lab in SEG if lab)

# ---------------------------------------------------------------- VS Code: carpeta BizzGrowth con sus 4 archivos (igual que v2_08)
ARBOL = arbol("ar", [(0, "empresa.md", "em"), (0, "notas_reunion.md", "nr"), (0, "propuesta_ejemplo.md", "pe"), (0, "tarifas.md", "ta")])
assert 'class="ar-f" id="ar-nr"' in ARBOL
ARBOL = ARBOL.replace('class="ar-f" id="ar-nr"', 'class="ar-f e09-act" id="ar-nr"', 1)
TABS = (tab("notas_reunion.md", True, "tb-nr") + tab("tarifas.md", False, "tb-ta") + tab("empresa.md", False, "tb-em")
        + tab("propuesta_ejemplo.md", False, "tb-pe"))
EDITOR = f'<div class="e09-ed">{md_editor("ed", leer("notas_reunion.md").rstrip(chr(10)))}</div>'

# ---------------------------------------------------------------- Claude Code: la caja con el prompt completo (sin enviar)
ENTRADA = (f'<div class="ccin e09-in" id="in"><div class="ccin-b e09-inb" id="inb"><span class="ccg e09-pr">❯</span>'
           f'<span class="e09-txt" id="in-txt">{TXT}<span class="caret e09-ca" id="in-c"></span></span></div>'
           '<div class="ccin-h"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div></div>')
FLOW = f'<div id="flow">{cc_banner()}{ENTRADA}{ETIQUETAS}</div>'

VS = vscode_dk("v", ARBOL, EDITOR, TABS, FLOW, panel_h=470).replace("<em>zsh</em>", "<em>claude</em>", 1)
assert "<em>claude</em>" in VS

CUERPO = escena("s", 0, DUR, pantalla("cam", f'{barra("bV", "Code")}<div class="app" id="aV">{VS}</div>') + nota_desc("pdesc"))

COLORES = "".join(
    f".e09-pz.e09-{k} {{ --u:{_mezcla(c, .25 if k != 'limites' else .45)}; --bg:{_rgba(c, .20 if k != 'limites' else .30)}; }}\n"
    f".e09-lb-{k} {{ background:{c}; }}\n"
    for k, (_, c) in PIEZA.items() if k in ("rol", "contexto", "tarea", "formato", "limites"))

CSS_PROPIO = r"""
/* igual que v2_08: terminal grande (17 px) y explorador a 280 px → el prompt parte sus renglones en los mismos sitios */
#v-term.term { font-size:17px; line-height:22px; padding:8px 20px; }
#v .v-side { width:280px; flex:none; }
#flow { position:relative; }
#v-term .ccin-h { font-size:13px; }
.e09-inb { display:flex; gap:1ch; }
.e09-pr { flex:none; }
.e09-txt { flex:1; white-space:pre-wrap; }
#v-term .e09-ca { width:9px; height:19px; vertical-align:-4px; margin-left:0; display:inline-block; }
.e09-ed { position:absolute; inset:0; overflow:hidden; }
.ar-f.e09-act { background:#37373d; }
/* texto atenuado como al final de v2_08; cada pieza sube a 1 cuando se nombra */
.e09-pz, .e09-sp { opacity:.62; }
/* subrayado por pieza: barra de 3 px + fondo suave que se dibujan de izquierda a derecha (--p 0→100) */
.e09-pz { --p:0; background-repeat:no-repeat; background-position:0 100%, 0 0;
  background-image: linear-gradient(var(--u),var(--u)), linear-gradient(var(--bg),var(--bg));
  background-size: calc(var(--p) * 1%) 3px, calc(var(--p) * 1%) 100%;
  -webkit-box-decoration-break:clone; box-decoration-break:clone; padding:1px 0 3px; }
/* la frase de oro: arranca como termina v2_08 y se suaviza (--a 0.30 → 0.10) */
.e09-oro { --a:.30; color:#ffe7b3; background-repeat:no-repeat; background-position:0 100%, 0 0;
  background-image: linear-gradient(#e2a535,#e2a535), linear-gradient(rgba(226,165,53,var(--a)),rgba(226,165,53,var(--a)));
  background-size: 100% 3px, 100% 100%;
  -webkit-box-decoration-break:clone; box-decoration-break:clone; padding:1px 0 3px; }
/* etiquetas: pastilla pequeña con el nombre de la pieza, encima del inicio de su subrayado (posición medida en el .js) */
.e09-lb { position:absolute; left:0; top:0; opacity:0; font:700 12.5px/18px var(--font); color:#fff; padding:0 8px;
  border-radius:6px; white-space:nowrap; letter-spacing:.01em; transform-origin:0 100%;
  box-shadow:0 0 0 1px rgba(255,255,255,.14); }
/* nota de la descripción: misma posición que en v2_08 (abajo a la derecha, lejos de la esquina de Dayanne) */
#pdesc { top:auto; bottom:40px; right:40px; opacity:1; }
""" + COLORES

escribir("v2_09_piezas_prompt", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
