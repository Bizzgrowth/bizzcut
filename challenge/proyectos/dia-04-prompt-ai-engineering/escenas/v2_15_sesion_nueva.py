import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_15 · Sesión nueva: Claude ya conoce la empresa · tramo 425.43–463.00 del montaje · 37.57 s · corridas v4
# Esquina de Dayanne: TR (x 1420–1888, y 32–382) de 0 a 26.70 · BR (x 1420–1888, y 698–1048) desde 26.70.
#  VS Code oscuro (0–26.70), el mismo estado en que termina v2_14 (CLAUDE.md recién creado, sesión de Casa Marea abierta):
#    0.85  clic en CLAUDE.md → se abre (pestaña de vista previa) con su contenido real (34 líneas); zoom al editor,
#          baja a "## Reglas que siempre se respetan" (marcada a 2.2, "automáticamente") y recorre las cinco reglas
#    6.85  la cámara baja a la terminal · /exit (7.6) → Enter (8.30) → la terminal queda limpia, prompt de zsh
#    8.70  se escribe `claude` → Enter (9.40) → banner nuevo, recuadrado (sesión nueva), con CLAUDE.md arriba
#   10.00  se escribe la frase EXACTA de v4_run4 → Enter (15.20, "instrucción") → spinner
#   16.30  "¿Y qué pasó?": Bash(ls -la) · Bash(cat CLAUDE.md tarifas.md …) · 17.15 la respuesta real de v4_run4, acortada
#   18.75  "conoce nuestra empresa" → subraya `cat CLAUDE.md` · 19.97 "las tarifas" → "(AG, $3.800.000)"
#   21.11  "respeta nuestras reglas" → "Para no inventar datos del cliente…"
#   22.30  se pega la respuesta EXACTA de v4_run6 → Enter (22.75) → Bash(cat > propuestas/propuesta-puente-norte.html …)
#   23.75  aparece en el explorador (pantalla entera) · 24.30 las dos primeras frases reales del resumen
#  Chrome (26.70–37.57, corte seco): la propuesta real y clara de la academia (assets/bg_propuesta-academia.png)
#   26.70 encabezado · 28.20 ⑥ Inversión (tabla) · 30.40 recuadro $9.520.000 / $2.737.000 al mes ·
#   32.50 "Gracias por la confianza, Camila…" hasta el final
import json

from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 37.57
CORTE = 26.70
AQUI = os.path.dirname(os.path.abspath(__file__))
E = H.escape

# ================================================================ datos reales (corridas v4)
CORR = os.path.join(AQUI, "..", "capturas", "corridas")
_P = json.load(open(os.path.join(CORR, "v4_prompts.json"), encoding="utf-8"))
PROMPT_RUN3, RESP_RUN2, PROMPT_RUN4, RESP_RUN6 = _P["v4_run3"], _P["v4_run2"], _P["v4_run4"], _P["v4_run6"]
RUN2, RUN3, RUN4, RUN6 = (open(os.path.join(CORR, f"v4_run{n}.txt"), encoding="utf-8").read() for n in (2, 3, 4, 6))
CMD = leer("CLAUDE.md").rstrip("\n")
L_REGLAS = CMD.split("\n").index("## Reglas que siempre se respetan") + 1          # n.º de línea en el editor
N_CMD = len(CMD.split("\n"))
_nl = lambda f: open(os.path.join(AQUI, "..", "bizzgrowth", "propuestas", f), encoding="utf-8").read().count("\n")
N_CM = _nl("propuesta-casa-marea.html")
assert (N_CMD, N_CM, L_REGLAS) == (34, 469, 11), (N_CMD, N_CM, L_REGLAS)

# ================================================================ VS Code (igual que el final de v2_14)
ARBOL = arbol("ar", [(0, "propuestas/", "pr"), (1, "propuesta-casa-marea.html", "cm"), (1, "propuesta-puente-norte.html", "ap", True),
                     (0, "CLAUDE.md", "cl"), (0, "empresa.md", "em"), (0, "notas_reunion.md", "nr"),
                     (0, "propuesta_ejemplo.md", "pe"), (0, "tarifas.md", "ta")])
for fid, cls in (("nr", "e15-act"), ("cl", "e15-nuevo")):
    assert f'class="ar-f" id="ar-{fid}"' in ARBOL
    ARBOL = ARBOL.replace(f'class="ar-f" id="ar-{fid}"', f'class="ar-f {cls}" id="ar-{fid}"', 1)
TABS = (tab("notas_reunion.md", True, "tb-nr") + tab("tarifas.md", False, "tb-ta") + tab("empresa.md", False, "tb-em")
        + tab("propuesta_ejemplo.md", False, "tb-pe") + tab("CLAUDE.md", False, "tb-cl").replace('class="v-tab"', 'class="v-tab h e15-prev"', 1))
EDITOR = (f'<div class="e15-ed" id="ed1">{md_editor("ed", leer("notas_reunion.md").rstrip(chr(10)))}</div>'
          f'<div class="e15-ed e15-wrap" id="ed2" style="display:none">{md_editor("ec", CMD)}</div>')

# ---------------------------------------------------------------- Claude Code: la sesión anterior (lo último de v2_14)
RES2 = "La propuesta está en <b><code>propuestas/propuesta-casa-marea.html</code></b>."
RES3 = ("Creé el <code>CLAUDE.md</code> en la raíz del proyecto, armado con empresa.md, tarifas.md, la propuesta de ejemplo "
        "y lo que aprendimos con la de Casa Marea.")
assert "La propuesta está en **`propuestas/propuesta-casa-marea.html`**." in RUN2
assert ("Creé el `CLAUDE.md` en la raíz del proyecto, armado con empresa.md, tarifas.md, la propuesta de ejemplo y lo que "
        "aprendimos con la de Casa Marea.") in RUN3


def usuario(uid, texto, oculto=True, inner=None):
    """Mensaje del usuario ya enviado (fondo gris), con sangría colgante como el CLI."""
    return (f'<div class="ccu e15-u{" h" if oculto else ""}" id="{uid}"><span class="ccg">❯</span>'
            f'<span class="e15-ut">{inner if inner is not None else E(texto)}</span></div>')


def caja(iid, cuerpo, hint_id, extra=""):
    return (f'<div class="ccin e15-in" id="{iid}"><div class="ccin-b e15-inb"><span class="ccg e15-pr">❯</span>'
            f'<span class="e15-txt">{cuerpo}</span></div>'
            f'<div class="ccin-h" id="{hint_id}"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div>'
            f'{extra}</div>')


SUG = '<div class="e15-sug" id="sug" style="display:none"><span class="e15-sugc">/exit</span><span class="e15-sugd">Exit the REPL</span></div>'
FLOW1 = ('<div id="flow">' + cc_banner()
         + usuario("o0", RESP_RUN2, oculto=False)
         + cc_tool("ow0", "Write", "propuestas/propuesta-casa-marea.html", f"Wrote {N_CM} lines to <b>propuestas/propuesta-casa-marea.html</b>", oculto=False)
         + cc_txt("oa0", RES2, oculto=False)
         + usuario("o1", PROMPT_RUN3, oculto=False)
         + cc_tool("ow1", "Write", "CLAUDE.md", f"Wrote {N_CMD} lines to <b>CLAUDE.md</b>", oculto=False)
         + cc_txt("oa1", RES3, oculto=False)
         + caja("in1", '<span class="tw" id="in1-a">/exit</span><span class="caret e15-ca" id="in1-c"></span>', "in1-h", SUG)
         + "</div>")

# ---------------------------------------------------------------- la sesión nueva
ZSH = (f'<div class="e15-zsh" id="zs"><span class="e15-zp">dayanne@MacBook-Pro {CARPETA} %</span> '
       '<span class="tw" id="zs-a">claude</span><span class="caret e15-ca" id="zs-c"></span></div>')
BANNER = f'<div class="e15-nb" id="nb" style="display:none"><i class="e15-nbox" id="nbox"></i>{cc_banner()}</div>'

# respuesta real de v4_run4, acortada (capturas/corridas/v4_run4.txt): la intro sin la frase de las notas de Casa Marea,
# las preguntas 1–6 solo con su título real (sin el cuerpo), sin la 7 ("dos fechas en el sistema") y el cierre recortado
INTRO_A = "Antes de redactar necesito algunos datos, porque no tengo información de Academia Puente Norte."
INTRO_M = "Para no inventar datos del cliente"
INTRO_B = ", te dejo todas las preguntas juntas, cada una con una opción propuesta:"
TITULOS = ["Notas de la reunión (lo más importante)", "Cómo funcionan las inscripciones en la web", "Agente de IA (AG, $3.800.000)",
           "Servicios mensuales", "Dominio y hosting", "Presupuesto e IVA"]
CIERRE = "Con tus respuestas la escribo en `propuestas/propuesta-puente-norte.html`, con el mismo formato de la de Casa Marea"
assert INTRO_A in RUN4 and INTRO_M + INTRO_B in RUN4
for k, t in enumerate(TITULOS, 1):
    assert f"**{k}. {t}**" in RUN4, t
assert "**7. Fecha y firma**" in RUN4 and CIERRE + ", y reviso" in RUN4


def codigo(t):
    """`x` → <code>x</code> (sin escapar dos veces)."""
    partes = E(t).split("`")
    return "".join(f"<code>{x}</code>" if i % 2 else x for i, x in enumerate(partes))


T3 = TITULOS[2].replace("(AG, $3.800.000)", '<span class="e15-mk" id="mk-ta">(AG, $3.800.000)</span>')
RESP4 = (f'<div class="e15-p">{INTRO_A} <span class="e15-mk" id="mk-re">{INTRO_M}</span>{INTRO_B}</div>'
         + '<div class="e15-qs">'
         + "".join(f'<div class="e15-q"><b>{k}. {T3 if k == 3 else E(t)}</b></div>' for k, t in enumerate(TITULOS, 1)) + "</div>"
         + f'<div class="e15-p e15-ci">{codigo(CIERRE)}…</div>')

# v4_run6: escribió el archivo con Bash (cat > … <<EOF, y lo pasó a PDF en el mismo comando: 17 líneas de salida)
RES_W = 'Pages:           7\n     <span class="ccg">… +16 lines (ctrl+o to expand)</span>'
assert "cat /tmp/head.html - > propuesta-puente-norte.html <<'EOF'" in open(os.path.join(CORR, "v4_run6_herramientas.md"), encoding="utf-8").read()
# resumen real de v4_run6, las dos primeras frases
RES6 = ("La propuesta está lista en <b><code>propuestas/propuesta-puente-norte.html</code></b>. Tiene el mismo formato que la de "
        "Casa Marea, está fechada el viernes 30 de octubre de 2026 y vale hasta el 14 de noviembre.")
assert ("La propuesta está lista en `propuestas/propuesta-puente-norte.html`. Tiene el mismo formato que la de Casa Marea, está "
        "fechada el viernes 30 de octubre de 2026 y vale hasta el 14 de noviembre.") in RUN6

SPIN = (f'<div class="e15-spin" id="spl" style="display:none">{spinner("sp", "<span id=sp-a>Pondering…</span><span id=sp-b style=display:none>Crafting…</span>")}'
        ' <span class="ccg">(esc to interrupt)</span></div>')
PH = '<span class="e15-ph" id="in2-ph">Try "how does &lt;filepath&gt; work?"</span>'
ENTRADA2 = caja("in2", f'<span class="caret e15-ca" id="in2-c"></span>{PH}<span class="tw" id="in2-a">{E(PROMPT_RUN4)}</span>'
                       f'<span id="in2-b" style="display:none">{E(RESP_RUN6)}</span><span class="caret e15-ca" id="in2-c2"></span>', "in2-h")

# ls -la y el cat de los cinco archivos (164 líneas reales de salida con los archivos v4), acortados
BASH_CAT = '<span class="e15-mk" id="mk-em">cat CLAUDE.md</span> tarifas.md …'
FLOW2 = ('<div id="flow2" style="display:none">' + ZSH + BANNER
         + usuario("u2", PROMPT_RUN4)
         + cc_tool("b1", "Bash", "ls -la", 'total 32\n     <span class="ccg">… +8 lines (ctrl+o to expand)</span>')
         + cc_tool("b2", "Bash", BASH_CAT, '=== CLAUDE.md\n     <span class="ccg">… +163 lines (ctrl+o to expand)</span>')
         + cc_txt("ans", RESP4)
         + usuario("u3", RESP_RUN6)
         + cc_tool("w2", "Bash", "cat &gt; propuestas/propuesta-puente-norte.html …", RES_W)
         + cc_txt("a2", RES6)
         + SPIN + ENTRADA2 + "</div>")

VS = vscode_dk("v", ARBOL, EDITOR, TABS, FLOW1 + FLOW2, panel_h=470).replace(
    "<em>zsh</em>", '<em id="tlbl"><span id="tl-c">claude</span><span id="tl-z" style="display:none">zsh</span></em>', 1)
assert 'id="tlbl"' in VS

PANTALLA = pantalla("cam", f'{barra("bV", "Code")}<div class="app" id="aV">{VS}</div>' + CURSOR("cur"))

# ================================================================ Chrome con la propuesta real de la academia
URL = f"file:///Users/dayanne/Documents/{CARPETA}/propuestas/propuesta-puente-norte.html"
CH = chrome("e15-ch", URL, pagina_img("e15-pg", PROPUESTA_AC, 1536), "Propuesta comercial · Academia Puente Norte · BizzGrowth", "B")
PANTALLA2 = pantalla("e15-c2", barra("e15-b", "Chrome") + app(CH))

CUERPO = (escena("s1", 0, CORTE, PANTALLA + nota_desc("pdesc"))
          + escena("s2", CORTE, round(DUR - CORTE, 2), PANTALLA2))

CSS_PROPIO = r"""
/* terminal grande (17 px) y explorador a 280 px, como v2_10/v2_14 */
#v-term.term { font-size:17px; line-height:22px; padding:8px 20px; }
#v .v-side { width:280px; flex:none; }
#flow, #flow2 { position:relative; will-change:transform; }
#v-term .ccin-h { font-size:13px; }
.e15-inb { display:flex; gap:1ch; }
.e15-pr { flex:none; }
.e15-txt { flex:1; white-space:pre-wrap; word-break:break-word; }
#v-term .e15-ca { width:9px; height:19px; vertical-align:-4px; margin-left:0; display:inline-block; }
.e15-ph { color:#7a7a7a; }
.e15-ed { position:absolute; inset:0; overflow:hidden; }
/* CLAUDE.md con ajuste de línea (editor.wordWrap: wordWrapColumn) */
.e15-wrap .cl > span:last-child { white-space:pre-wrap; max-width:105ch; }
.e15-wrap .code { will-change:transform; }
.ar-f.e15-act { background:#37373d; }
.ar-f.e15-sel { background:#04395e; box-shadow: inset 0 0 0 1px #0078d4; }
.ar-f.e15-nuevo { background:rgba(115,201,145,.16); box-shadow: inset 2px 0 0 #73c991; }
.ar-f.e15-nuevo span { color:#73c991; }
.v-tab.e15-prev { font-style:italic; }
.v-tab.h { display:none; }
/* historial */
.e15-u { display:flex; gap:1ch; }
.e15-u.h { display:none; }
.e15-u > .ccg { flex:none; }
.e15-ut { flex:1; white-space:pre-wrap; }
#v-term .ccu { margin:10px 0 6px; }
#v-term .cct { margin-top:10px; }
#v-term .ccx { line-height:22px; margin-top:10px; }
#v-term .ccx code { color:#b9a6ff; }
.e15-p { white-space:normal; }
.e15-qs { margin-top:8px; }
.e15-q { white-space:nowrap; margin-top:2px; }
.e15-q b { color:#ffffff; }
.e15-ci { margin-top:8px; }
.e15-spin { margin-top:10px; display:flex; gap:6px; align-items:center; }
#spl .sgw { width:12px; height:22px; } #spl .sg { font-size:17px; line-height:22px; }
/* sugerencia del comando /exit (reemplaza la ayuda bajo la caja) */
.e15-sug { display:flex; gap:28px; padding:3px 2px; font-size:15px; }
.e15-sugc { color:#b1b9f9; } .e15-sugd { color:#b1b9f9; }
/* zsh y banner de la sesión nueva */
.e15-zsh { white-space:pre; }
.e15-zp { color:#cccccc; }
.e15-nb { position:relative; width:fit-content; }
.e15-nbox { position:absolute; left:-8px; right:-18px; top:17px; bottom:17px; border-radius:10px; border:2px solid #e2a535;
  background:rgba(226,165,53,.08); opacity:0; }
/* marcas: fondo suave + subrayado en oro que se dibujan de izquierda a derecha (--p 0→100), como v2_10 */
.e15-mk { --p:0; --a:.28; background-repeat:no-repeat; background-position:0 100%, 0 0;
  background-image: linear-gradient(#e2a535,#e2a535), linear-gradient(rgba(226,165,53,var(--a)),rgba(226,165,53,var(--a)));
  background-size: calc(var(--p) * 1%) 3px, calc(var(--p) * 1%) 100%;
  -webkit-box-decoration-break:clone; box-decoration-break:clone; padding:1px 0 3px; }
/* nota de la descripción: abajo a la derecha (lejos de la esquina TR de Dayanne) */
#pdesc { top:auto; bottom:40px; right:40px; opacity:1; }
/* Chrome */
#e15-ch .ch-page, #e15-ch .pimg-w { background:#f6f3ec; }
#e15-ch-tt { flex:1; min-width:0; overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
"""

escribir("v2_15_sesion_nueva", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
