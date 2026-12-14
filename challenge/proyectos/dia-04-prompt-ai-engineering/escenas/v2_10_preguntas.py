import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_10 · Claude pregunta antes de escribir (tramo 315.30–325.93 del montaje · 10.63 s) · Esquina de Dayanne: TR
# Continúa el mismo VS Code oscuro de v2_08/v2_09 (BizzGrowth con sus 4 archivos, notas_reunion.md abierto, Claude Code en
# el panel grande a 17 px) con el prompt EXACTO de v4_run1 escrito en la caja, sin subrayados. (Corridas v4: MAPA_V2.md)
#  0.20  Enter → el prompt pasa al historial → "✻ Percolating…" → Bash(ls -la && for f in *.md …) con su salida colapsada
#  1.20  la respuesta real de v4_run1, acortada: la intro + las 5 preguntas (título en negrita + una línea real recortada)
#        zoom sostenido a la intro; "Antes de escribir la propuesta necesito que me confirmes cinco cosas" en oro (1.75)
#  3.15  "hacernos preguntas": las cinco preguntas se marcan una a una
#  5.47  "vamos a responderle": se escribe rápido la respuesta EXACTA de v4_run2 → Enter (7.95) → "✻ Crafting…"
#  8.55  Write(propuestas/propuesta-casa-marea.html) · "Wrote 469 lines…" (469 = líneas reales del archivo)
#  8.75  en el explorador aparecen propuestas/ y propuesta-casa-marea.html (resaltado nuevo) · calma hasta el final
# Reutiliza (copiado, no importado) el armado de v2_08/v2_09.
import json

from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 10.63
AQUI = os.path.dirname(os.path.abspath(__file__))
_P = json.load(open(os.path.join(AQUI, "..", "capturas", "corridas", "v4_prompts.json"), encoding="utf-8"))
PROMPT_REAL, RESPUESTA = _P["v4_run1"], _P["v4_run2"]
E = H.escape

# ---------------------------------------------------------------- VS Code: carpeta BizzGrowth (igual que v2_08/v2_09)
ARBOL = arbol("ar", [(0, "propuestas/", "pr", True), (1, "propuesta-casa-marea.html", "cm", True),
                     (0, "empresa.md", "em"), (0, "notas_reunion.md", "nr"), (0, "propuesta_ejemplo.md", "pe"), (0, "tarifas.md", "ta")])
assert 'class="ar-f" id="ar-nr"' in ARBOL
ARBOL = ARBOL.replace('class="ar-f" id="ar-nr"', 'class="ar-f e10-act" id="ar-nr"', 1)
TABS = (tab("notas_reunion.md", True, "tb-nr") + tab("tarifas.md", False, "tb-ta") + tab("empresa.md", False, "tb-em")
        + tab("propuesta_ejemplo.md", False, "tb-pe"))
EDITOR = f'<div class="e10-ed">{md_editor("ed", leer("notas_reunion.md").rstrip(chr(10)))}</div>'

# ---------------------------------------------------------------- Claude Code
# respuesta real de v4_run1, acortada (capturas/corridas/v4_run1.txt): intro completa + cada pregunta (título real en
# negrita) con una oración corta real de su párrafo, en el mismo renglón
CLAVE = "Antes de escribir la propuesta necesito que me confirmes cinco cosas"
INTRO = "Ya revisé los cinco archivos. " + CLAVE + ". Sin ellas tendría que inventar datos o dejar huecos."
PREGUNTAS = [
    ("1. Presupuesto: ¿los 8 millones son con o sin IVA?", "Con IVA son $9.520.000."),
    ("2. Mensualidad: ¿qué servicios incluimos?", "$2.300.000 + IVA = $2.737.000 al mes."),
    ("3. Motor de reservas", "No lo vendemos, y no sabemos si ya tienen uno."),
    ("4. Dominio y hosting", "Tampoco sabemos quién los maneja hoy."),
    ("5. Firma y contacto de BizzGrowth", "¿Qué datos pongo en \"De\" y en \"Siguientes pasos\"?"),
]
CIERRE = "Con tus respuestas genero el archivo HTML en <code>propuestas/</code>."
REAL = open(os.path.join(AQUI, "..", "capturas", "corridas", "v4_run1.txt"), encoding="utf-8").read()
assert INTRO in REAL and "Con tus respuestas genero el archivo HTML en `propuestas/`." in REAL
assert all(f"**{t}**" in REAL and x in REAL for t, x in PREGUNTAS), "títulos y líneas deben ser los reales de v4_run1"

RESP = (f'<div class="e10-p" id="a-in">Ya revisé los cinco archivos. <span class="e10-oro" id="oro">{CLAVE}</span>'
        f'. Sin ellas tendría que inventar datos o dejar huecos.</div>'
        + '<div class="e10-qs">'
        + "".join(f'<div class="e10-q" id="q{k}"><b>{t}</b>  <span class="e10-qx">{E(x)}</span></div>' for k, (t, x) in enumerate(PREGUNTAS, 1)) + "</div>"
        + f'<div class="e10-p e10-cierre" id="a-ci">{CIERRE}</div>')

ARG_BASH = "ls -la &amp;&amp; for f in *.md …"   # real: ls -la && for f in *.md; do echo …; cat …; done; ls -R propuestas
RES_BASH = 'total 28\n     <span class="ccg">… +135 lines (ctrl+o to expand)</span>'   # 136 líneas reales de salida

SPIN = (f'<div class="e10-spin h" id="spl">{spinner("sp", "<span id=sp-a>Percolating…</span><span id=sp-b class=h>Crafting…</span>")}'
        ' <span class="ccg">(esc to interrupt)</span></div>')


def usuario(uid, texto):
    """Mensaje del usuario ya enviado (fondo gris), con sangría colgante como el CLI."""
    return f'<div class="ccu e10-u h" id="{uid}"><span class="ccg">❯</span><span class="e10-ut">{E(texto)}</span></div>'


ENTRADA = (f'<div class="ccin e10-in" id="in"><div class="ccin-b e10-inb" id="inb"><span class="ccg e10-pr">❯</span>'
           f'<span class="e10-txt" id="in-txt"><span id="in-p">{E(PROMPT_REAL)}</span>'
           f'<span class="tw" id="in-a">{E(RESPUESTA)}</span><span class="caret e10-ca" id="in-c"></span></span></div>'
           '<div class="ccin-h"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div></div>')

FLOW = ('<div id="flow">' + cc_banner()
        + usuario("u1", PROMPT_REAL)
        + cc_tool("b1", "Bash", ARG_BASH, RES_BASH)
        + cc_txt("ans", RESP)
        + usuario("u2", RESPUESTA)
        + cc_tool("w1", "Write", "propuestas/propuesta-casa-marea.html", "Wrote 469 lines to <b>propuestas/propuesta-casa-marea.html</b>")
        + SPIN + ENTRADA + "</div>")

VS = vscode_dk("v", ARBOL, EDITOR, TABS, FLOW, panel_h=470).replace("<em>zsh</em>", "<em>claude</em>", 1)
assert "<em>claude</em>" in VS

CUERPO = escena("s", 0, DUR, pantalla("cam", f'{barra("bV", "Code")}<div class="app" id="aV">{VS}</div>') + nota_desc("pdesc"))

CSS_PROPIO = r"""
/* igual que v2_08/v2_09: terminal grande (17 px) y explorador a 280 px */
#v-term.term { font-size:17px; line-height:22px; padding:8px 20px; }
#v .v-side { width:280px; flex:none; }
#flow { position:relative; will-change:transform; }
#v-term .ccin-h { font-size:13px; }
.e10-inb { display:flex; gap:1ch; }
.e10-pr { flex:none; }
.e10-txt { flex:1; white-space:pre-wrap; }
#v-term .e10-ca { width:9px; height:19px; vertical-align:-4px; margin-left:0; display:inline-block; }
.e10-ed { position:absolute; inset:0; overflow:hidden; }
.ar-f.e10-act { background:#37373d; }
.ar-f.e10-nuevo { background:rgba(115,201,145,.16); box-shadow: inset 2px 0 0 #73c991; }
.ar-f.e10-nuevo span { color:#73c991; }
/* historial: mensaje del usuario con sangría colgante */
.e10-u { display:flex; gap:1ch; }
.e10-u.h { display:none; }
.e10-u > .ccg { flex:none; }
.e10-ut { flex:1; white-space:pre-wrap; }
#v-term .ccu { margin:10px 0 6px; }
#v-term .cct { margin-top:10px; }
#v-term .ccx { line-height:22px; margin-top:10px; }
#v-term .ccx code { color:#b9a6ff; }
/* respuesta: párrafos y preguntas */
.e10-p { white-space:normal; }
.e10-qs { width:fit-content; margin-top:10px; }
.e10-q { position:relative; margin-top:4px; white-space:nowrap; }
.e10-q:first-child { margin-top:0; }
.e10-cierre { margin-top:10px; }
.e10-q::before { content:""; position:absolute; left:-12px; right:-12px; top:-1px; bottom:-1px; border-radius:4px;
  background:rgba(226,165,53,.13); box-shadow: inset 3px 0 0 #e2a535; opacity:var(--q, 0); }
.e10-q > * { position:relative; }
.e10-q b { color:#ffffff; }
.e10-qx { color:#c8c8c8; }
.e10-spin { margin-top:10px; display:flex; gap:6px; align-items:center; }
.e10-spin.h { display:none; }
#spl .sgw { width:12px; height:22px; } #spl .sg { font-size:17px; line-height:22px; }
#sp-b.h { display:none; }
/* la frase clave: fondo suave + subrayado en oro que se dibujan de izquierda a derecha (--p de 0 a 100), como v2_08 */
.e10-oro { --p:0; --a:.30; background-repeat:no-repeat; background-position:0 100%, 0 0;
  background-image: linear-gradient(#e2a535,#e2a535), linear-gradient(rgba(226,165,53,var(--a)),rgba(226,165,53,var(--a)));
  background-size: calc(var(--p) * 1%) 3px, calc(var(--p) * 1%) 100%;
  -webkit-box-decoration-break:clone; box-decoration-break:clone; padding:1px 0 3px; }
/* nota de la descripción: misma posición que en v2_08 (abajo a la derecha, lejos de la esquina de Dayanne) */
#pdesc { top:auto; bottom:40px; right:40px; opacity:1; }
"""

escribir("v2_10_preguntas", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
