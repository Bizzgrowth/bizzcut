import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_14 · CLAUDE.md, el manual del proyecto · tramo 401.27–425.43 del montaje · 24.16 s · corridas v4
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048) de 0 a 16.83 · TR (x 1420–1888, y 32–382) desde 16.83.
#  Gráfica (0–16.83, fondo liso):
#    0     "Un solo archivo": el contorno punteado de un archivo, todavía sin nombre
#    2.20  "CLAUDE.md": el archivo se llena (M↓) y aparece su nombre grande
#    5.20  "manual de instrucciones de tu proyecto": el archivo se va a la columna derecha y se abre el manual con las
#          partes REALES de bizzgrowth/CLAUDE.md (v4, 34 líneas) en su orden, todavía en gris
#    8.30  quiénes somos → la intro · 9.08 cómo funciona → "Entregas por fases cortas" (Cómo queremos que trabajes) ·
#   10.44  qué servicios → fuentes de verdad, @tarifas.md · 11.48 cuánto cobramos → regla 1 "Precios solo de tarifas.md" ·
#   12.50  cómo queremos que trabaje → Cómo queremos que trabajes · 13.40 Propuestas comerciales ·
#   14.70  reglas → Reglas que siempre se respetan (las 5, en oro, queda marcada)
#  VS Code oscuro (16.83–24.16, el mismo de v2_10; la sesión de Casa Marea sigue abierta):
#   17.15  se escribe rápido el prompt EXACTO de v4_run3 · 20.55 Enter · spinner
#   21.45  Write(CLAUDE.md) · "Wrote 34 lines to CLAUDE.md" (34 = líneas reales del archivo)
#   21.90  CLAUDE.md aparece en el explorador, resaltado · 22.45 la primera frase real del resumen de v4_run3
#   quieta desde 22.6 hasta el final
import json

from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 24.16
CORTE = 16.83
AQUI = os.path.dirname(os.path.abspath(__file__))
E = H.escape

# ================================================================ datos reales (corridas v4)
CMD = leer("CLAUDE.md")
TITULOS_REALES = ["Reglas que siempre se respetan", "Cómo queremos que trabajes", "Propuestas comerciales"]
assert [l[3:] for l in CMD.split("\n") if l.startswith("## ")] == TITULOS_REALES, "las secciones deben ser las reales"
H1 = "BizzGrowth · Guía para trabajar con nosotros"
assert CMD.startswith("# " + H1)
N_LINEAS = len(CMD.rstrip("\n").split("\n"))
assert N_LINEAS == 34
for frag in ["agencia de automatizaciones e inteligencia artificial para negocios pequeños y medianos", "Las fuentes de verdad",
             "@empresa.md", "**Servicios y precios:** @tarifas.md", "`propuesta_ejemplo.md`", "1. **Precios solo de `tarifas.md`.**",
             "2. **Nunca ofrezcas servicios que no vendemos.**", "3. **Si falta información, pregunta antes de escribir.**",
             "4. **No inventes datos del cliente.**", "5. **Fechas reales.**", "**En español**, con tono cercano, claro y directo",
             "**Revisa las cuentas**", "**Entregas por fases cortas**", "en `propuestas/`, como un solo archivo HTML",
             "\"Cómo se ven nuestras propuestas\" en `empresa.md`", "**Firma:** \"Equipo BizzGrowth\""]:
    assert frag in CMD, frag
CORR = os.path.join(AQUI, "..", "capturas", "corridas")
_P = json.load(open(os.path.join(CORR, "v4_prompts.json"), encoding="utf-8"))
PROMPT_REAL, RESP_ANTERIOR = _P["v4_run3"], _P["v4_run2"]
RUN2 = open(os.path.join(CORR, "v4_run2.txt"), encoding="utf-8").read()
RUN3 = open(os.path.join(CORR, "v4_run3.txt"), encoding="utf-8").read()
N_PROP = len(open(os.path.join(DATOS, "propuestas", "propuesta-casa-marea.html"), encoding="utf-8").read().rstrip("\n").split("\n"))
assert N_PROP == 469

# ================================================================ gráfica
S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=40):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S}>{paths}</g></svg>'


I_REGLAS = '<path d="M24 5l15 6v11c0 10-6.5 17-15 21-8.5-4-15-11-15-21V11z"/><path d="M17 24l5 5 9-10"/>'
I_SOMOS = ('<circle cx="17" cy="16" r="6.5"/><path d="M5 40c1-8 5.6-12 12-12s11 4 12 12"/>'
           '<circle cx="33" cy="17" r="5.5"/><path d="M32 28.5c6 .2 10 3.6 11 11.5"/>')
I_TRABAJO = '<rect x="8" y="7" width="32" height="36" rx="4"/><path d="M18 7v-2h12v2"/><path d="M15 20l3 3 6-6M15 32l3 3 6-6M28 21h6M28 33h6"/>'
I_PROPUESTAS = '<rect x="5" y="8" width="38" height="31" rx="4"/><path d="M5 16h38"/><path d="M11 12h.1M15 12h.1M19 12h.1"/><path d="M12 24h18M12 31h12"/>'


def c(t):
    return f'<code class="e14-code">{t}</code>'


def it(iid, html, cls=""):
    """Una parte del archivo: esqueleto gris del mismo tamaño (.e14-sk) → texto (.e14-iv); .e14-mk la marca."""
    return (f'<span class="e14-it {cls}" id="e14-it-{iid}"><i class="e14-mk"></i><i class="e14-sk"></i>'
            f'<span class="e14-iv">{html}</span></span>')


def bloque(bid, icono, inner, oro=False):
    return (f'<div class="e14-bl{" e14-oro" if oro else ""}" id="e14-bl-{bid}"><i class="e14-hl" id="e14-hl-{bid}"></i>'
            f'<div class="e14-ic"><span class="e14-ph"></span><span class="e14-icf" id="e14-ic-{bid}">{ico(icono)}</span></div>'
            f'<div class="e14-bc">{inner}</div></div>')


HH = lambda n: f'<span class="e14-hh">{"#" * n}</span>'
INTRO = (f'<div class="e14-l">{it("in-t", HH(1) + H1, "e14-ttl")}</div>'
         f'<div class="e14-l">{it("in-l", "Agencia de automatizaciones e IA para negocios pequeños y medianos", "e14-txt")}</div>'
         f'<div class="e14-l e14-chips">{it("in-f", "Fuentes de verdad", "e14-lab")}'
         f'{it("in-f1", c("@empresa.md"), "e14-chip")}{it("in-f2", c("@tarifas.md") + " servicios y precios", "e14-chip")}'
         f'{it("in-f3", c("propuesta_ejemplo.md"), "e14-chip")}</div>')
REGLAS_TX = [f'Precios solo de {c("tarifas.md")}', "Nunca servicios que no vendemos", "Si falta información, pregunta",
             "No inventes datos del cliente", "Fechas reales"]
REGLAS = (f'<div class="e14-l">{it("rg-t", HH(2) + TITULOS_REALES[0], "e14-ttl")}</div><div class="e14-grid">'
          + "".join(it(f"rg-{k}", f'<b class="e14-n">{k}</b>{t}', "e14-txt") for k, t in enumerate(REGLAS_TX, 1)) + "</div>")
TRABAJO = (f'<div class="e14-l">{it("tr-t", HH(2) + TITULOS_REALES[1], "e14-ttl")}</div>'
           f'<div class="e14-l e14-chips">{it("tr-1", "En español, cercano y directo", "e14-chip")}'
           f'{it("tr-2", "Revisa las cuentas", "e14-chip")}{it("tr-3", "Entregas por fases cortas", "e14-chip")}</div>')
PROPUESTAS = (f'<div class="e14-l">{it("pc-t", HH(2) + TITULOS_REALES[2], "e14-ttl")}</div>'
              f'<div class="e14-l e14-chips">{it("pc-1", "Un HTML en " + c("propuestas/"), "e14-chip")}'
              f'{it("pc-2", "Formato de " + c("empresa.md"), "e14-chip")}{it("pc-3", "Firma “Equipo BizzGrowth”", "e14-chip")}</div>')

MANUAL = (f'<div class="e14-man" id="e14-man">'
          f'<div class="e14-mh" id="e14-mh"><span class="e14-mdi">M↓</span><b>CLAUDE.md</b>'
          f'<span class="e14-mtag">manual del proyecto</span><span class="e14-mlin"><b>{N_LINEAS}</b> líneas</span></div>'
          f'<div class="e14-mrule"></div><div class="e14-bls">'
          + bloque("in", I_SOMOS, INTRO) + bloque("rg", I_REGLAS, REGLAS, oro=True)
          + bloque("tr", I_TRABAJO, TRABAJO) + bloque("pc", I_PROPUESTAS, PROPUESTAS) + '</div></div>')

# archivo grande: contorno punteado (fotograma 0) → archivo lleno con su nombre (2.20)
DOC_LINEAS = "".join(f'<i style="width:{w}%"></i>' for w in (78, 92, 64, 88, 70, 84, 52))
ARCHIVO = f'''<div class="e14-fw" id="e14-fw">
  <div class="e14-doc e14-vacio" id="e14-dv"><span class="e14-q">?</span></div>
  <div class="e14-doc e14-lleno" id="e14-dl"><span class="e14-fold"></span><span class="e14-dmd">M↓</span><div class="e14-dls">{DOC_LINEAS}</div></div>
  <div class="e14-name" id="e14-name"><span>CLAUDE</span><em>.md</em></div>
</div>
<div class="e14-fslot" id="e14-fslot"></div>'''

TITULOS = [("e14-t0", 'Un solo <em>archivo</em>'), ("e14-t1", 'El <em>manual</em> del proyecto')]
HEAD = ('<div class="e14-head"><span class="e14-k">AI ENGINEERING</span><div class="e14-tw">'
        + "".join(f'<div class="e14-t" id="{i}">{h}</div>' for i, h in TITULOS) + '</div></div>')

GRAF = f'{HEAD}{MANUAL}{ARCHIVO}'

# ================================================================ VS Code (igual que v2_10, la carpeta ya tiene la propuesta)
ARBOL = arbol("ar", [(0, "propuestas/", "pr"), (1, "propuesta-casa-marea.html", "cm"), (0, "CLAUDE.md", "cl", True),
                     (0, "empresa.md", "em"), (0, "notas_reunion.md", "nr"), (0, "propuesta_ejemplo.md", "pe"), (0, "tarifas.md", "ta")])
assert 'class="ar-f" id="ar-nr"' in ARBOL
ARBOL = ARBOL.replace('class="ar-f" id="ar-nr"', 'class="ar-f e14-act" id="ar-nr"', 1)
TABS = (tab("notas_reunion.md", True, "tb-nr") + tab("tarifas.md", False, "tb-ta") + tab("empresa.md", False, "tb-em")
        + tab("propuesta_ejemplo.md", False, "tb-pe"))
EDITOR = f'<div class="e14-ed">{md_editor("ed", leer("notas_reunion.md").rstrip(chr(10)))}</div>'

# lo último de la sesión de Casa Marea (v4_run2): su Write y la primera frase del resumen
RES2 = "La propuesta está en <b><code>propuestas/propuesta-casa-marea.html</code></b>."
assert "La propuesta está en **`propuestas/propuesta-casa-marea.html`**." in RUN2
# resumen real de v4_run3: la primera frase
RES3 = ("Creé el <code>CLAUDE.md</code> en la raíz del proyecto, armado con empresa.md, tarifas.md, la propuesta de ejemplo "
        "y lo que aprendimos con la de Casa Marea.")
assert "Creé el `CLAUDE.md` en la raíz del proyecto, armado con empresa.md, tarifas.md, la propuesta de ejemplo y lo que aprendimos con la de Casa Marea." in RUN3

SPIN = (f'<div class="e14-spin h" id="spl">{spinner("sp", "Cogitating…")}'
        ' <span class="ccg">(esc to interrupt)</span></div>')


def usuario(uid, texto, oculto=True):
    """Mensaje del usuario ya enviado (fondo gris), con sangría colgante como el CLI."""
    return f'<div class="ccu e14-u{" h" if oculto else ""}" id="{uid}"><span class="ccg">❯</span><span class="e14-ut">{E(texto)}</span></div>'


ENTRADA = (f'<div class="ccin e14-in" id="in"><div class="ccin-b e14-inb" id="inb"><span class="ccg e14-pr">❯</span>'
           f'<span class="e14-txt" id="in-txt"><span class="tw" id="in-a">{E(PROMPT_REAL)}</span><span class="caret e14-ca" id="in-c"></span></span></div>'
           '<div class="ccin-h"><span class="ccbp">⏵⏵ bypass permissions on</span> <span class="ccg">(shift+tab to cycle)</span></div></div>')

FLOW = ('<div id="flow">' + cc_banner()
        + usuario("u0", RESP_ANTERIOR, oculto=False)
        + cc_tool("w0", "Write", "propuestas/propuesta-casa-marea.html", f"Wrote {N_PROP} lines to <b>propuestas/propuesta-casa-marea.html</b>", oculto=False)
        + cc_txt("a0", RES2, oculto=False)
        + usuario("u1", PROMPT_REAL)
        + cc_tool("w1", "Write", "CLAUDE.md", f"Wrote {N_LINEAS} lines to <b>CLAUDE.md</b>")
        + cc_txt("a1", RES3)
        + SPIN + ENTRADA + "</div>")

VS = vscode_dk("v", ARBOL, EDITOR, TABS, FLOW, panel_h=470).replace("<em>zsh</em>", "<em>claude</em>", 1)
assert "<em>claude</em>" in VS

PANTALLA = pantalla("cam", f'{barra("bV", "Code")}<div class="app" id="aV">{VS}</div>')

CUERPO = (escena("s1", 0, CORTE, GRAF, grafica=True)
          + escena("s2", CORTE, round(DUR - CORTE, 2), PANTALLA + nota_desc("pdesc")))

CSS_PROPIO = r"""
/* ======================= gráfica ======================= */
.e14-head { position: absolute; left: 96px; top: 54px; z-index: 5; }
.e14-k { display: inline-flex; padding: 12px 26px; border-radius: 999px; background: #eceeff; color: #4a52c9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.e14-tw { position: relative; margin-top: 16px; height: 110px; }
.e14-t { position: absolute; left: 0; top: 0; font: 800 104px/1 var(--font); letter-spacing: -.04em; color: var(--ink); white-space: nowrap; opacity: 0; }
.e14-t em { font-style: normal; color: #5a63e8; }
#e14-t0 { opacity: 1; }
/* el archivo grande */
.e14-fw { position: absolute; left: 670px; top: 268px; width: 580px; height: 590px; z-index: 6; transform-origin: 0 0; }
.e14-doc { position: absolute; left: 115px; top: 0; width: 350px; height: 450px; border-radius: 34px; }
.e14-vacio { border: 4px dashed #d6cdbb; display: grid; place-items: center; }
.e14-q { font: 800 150px var(--font); color: #dcd4c5; }
.e14-lleno { background: #fff; border: 2px solid #ebe5da; opacity: 0; overflow: hidden;
  box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 30px 56px -24px rgba(52,58,150,.35); }
.e14-fold { position: absolute; right: 0; top: 0; width: 92px; height: 92px; background: linear-gradient(225deg, #f6f3ec 50%, #e3e0f6 50%);
  border-bottom-left-radius: 18px; }
.e14-dmd { position: absolute; left: 42px; top: 46px; padding: 9px 18px; border-radius: 16px; background: #5a63e8; color: #fff;
  font: 800 48px var(--font); letter-spacing: -.02em; }
.e14-dls { position: absolute; left: 42px; right: 42px; top: 156px; display: flex; flex-direction: column; gap: 22px; }
.e14-dls i { display: block; height: 16px; border-radius: 8px; background: #edeaf6; }
.e14-dls i:nth-child(1), .e14-dls i:nth-child(5) { background: #c9ccf6; height: 18px; }
.e14-name { position: absolute; left: 0; right: 0; top: 490px; text-align: center; font: 700 100px/1 var(--mono); letter-spacing: -.03em;
  color: var(--ink); white-space: nowrap; opacity: 0; }
.e14-name em { font-style: normal; color: #5a63e8; }
.e14-fslot { position: absolute; left: 1420px; top: 262px; width: 468px; height: 436px; visibility: hidden; }
/* el manual */
.e14-man { position: absolute; left: 96px; top: 262px; width: 1300px; height: 780px; padding: 24px 34px 18px; background: #fff;
  border: 2px solid #ebe5da; border-radius: 32px; box-shadow: 0 2px 0 rgba(30,34,41,.03), 0 26px 50px -22px rgba(52,58,150,.26);
  opacity: 0; z-index: 4; transform-origin: 100% 12%; }
.e14-mh { display: flex; align-items: center; gap: 18px; height: 60px; padding: 0 10px; white-space: nowrap; }
.e14-mdi { padding: 4px 12px; border-radius: 10px; background: #5a63e8; color: #fff; font: 800 26px var(--font); }
.e14-mh > b { font: 700 40px var(--mono); letter-spacing: -.03em; color: var(--ink); }
.e14-mtag { padding: 8px 18px; border-radius: 999px; background: #eceeff; color: #4a52c9; font: 800 24px var(--font); letter-spacing: .02em; }
.e14-mlin { margin-left: auto; font: 600 26px var(--font); color: #6b7078; }
.e14-mlin b { font: 700 28px var(--mono); color: var(--ink); }
.e14-mrule { height: 3px; margin: 12px 0 4px; border-top: 3px dashed #e6e3f3; }
.e14-bls { display: flex; flex-direction: column; gap: 12px; margin-top: 6px; }
.e14-bl { position: relative; display: flex; gap: 26px; padding: 14px 22px; }
.e14-hl { position: absolute; inset: 0; border-radius: 22px; background: #f1f2ff; box-shadow: inset 6px 0 0 #5a63e8; opacity: 0; }
.e14-bl.e14-oro .e14-hl { background: #fdf5e3; box-shadow: inset 6px 0 0 #e2a535; }
.e14-ic { position: relative; width: 64px; height: 64px; flex: none; margin-top: 2px; }
.e14-ph { position: absolute; inset: 0; border-radius: 19px; border: 3px dashed #dcd8ea; }
.e14-icf { position: absolute; inset: 0; border-radius: 19px; background: #eceeff; color: #5a63e8; display: grid; place-items: center; opacity: 0; }
.e14-bl.e14-oro .e14-icf { background: #e2a535; color: #fff; box-shadow: 0 10px 20px -8px rgba(176,137,58,.7); }
.e14-icf svg { display: block; }
.e14-bc { position: relative; flex: 1; min-width: 0; }
.e14-l { display: flex; align-items: center; gap: 12px; white-space: nowrap; }
.e14-l + .e14-l { margin-top: 8px; }
.e14-chips { gap: 12px; }
.e14-grid { display: grid; grid-template-columns: auto auto; justify-content: start; column-gap: 40px; row-gap: 6px; margin-top: 8px; }
/* cada parte: esqueleto gris del mismo tamaño → texto */
.e14-it { position: relative; display: inline-block; white-space: nowrap; }
.e14-sk { position: absolute; left: 0; right: 0; top: 20%; bottom: 20%; border-radius: 12px; background: #efedf6; transform-origin: 0 50%; }
.e14-chip .e14-sk { top: 0; bottom: 0; border-radius: 999px; background: #e9e8f2; }
.e14-mk { position: absolute; inset: -3px -10px; border-radius: 12px; background: rgba(90,99,232,.13); box-shadow: inset 0 -4px 0 #5a63e8; opacity: 0; }
.e14-chip .e14-mk { inset: -4px; border-radius: 999px; background: rgba(90,99,232,.16); box-shadow: 0 0 0 3px #5a63e8; }
.e14-oro .e14-mk { background: rgba(226,165,53,.22); box-shadow: inset 0 -4px 0 #e2a535; }
.e14-iv { position: relative; display: inline-flex; align-items: center; gap: 10px; opacity: 0; }
.e14-ttl .e14-iv { font: 800 38px/46px var(--font); letter-spacing: -.03em; color: var(--ink); }
.e14-txt .e14-iv { font: 600 26px/36px var(--font); color: #4b5060; }
.e14-lab .e14-iv { font: 700 24px/42px var(--font); color: #6b7078; }
.e14-chip .e14-iv { height: 42px; padding: 0 16px; border-radius: 999px; background: #f4f4fb; border: 2px solid #e8e8f6;
  font: 700 23px var(--font); color: #3e4350; }
.e14-hh { font: 700 30px var(--mono); color: #9aa0f0; margin-right: 4px; letter-spacing: -.04em; }
.e14-oro .e14-hh { color: #e2a535; }
.e14-n { display: inline-grid; place-items: center; width: 32px; height: 32px; border-radius: 50%; background: #fbeed1; color: #8a6620;
  font: 800 19px var(--font); flex: none; }
.e14-code { font: 700 22px var(--mono); color: #4a52c9; background: #eceeff; padding: 1px 8px; border-radius: 7px; letter-spacing: -.02em; }
.e14-chip .e14-code { background: none; padding: 0; }
.e14-oro .e14-code { color: #8a6620; background: #f8ebc9; }
/* ======================= VS Code (igual que v2_10) ======================= */
#v-term.term { font-size:17px; line-height:22px; padding:8px 20px; }
#v .v-side { width:280px; flex:none; }
#flow { position:relative; will-change:transform; }
#v-term .ccin-h { font-size:13px; }
.e14-inb { display:flex; gap:1ch; }
.e14-pr { flex:none; }
.e14-txt { flex:1; white-space:pre-wrap; }
#v-term .e14-ca { width:9px; height:19px; vertical-align:-4px; margin-left:0; display:inline-block; }
.e14-ed { position:absolute; inset:0; overflow:hidden; }
.ar-f.e14-act { background:#37373d; }
.ar-f.e14-nuevo { background:rgba(115,201,145,.16); box-shadow: inset 2px 0 0 #73c991; }
.ar-f.e14-nuevo span { color:#73c991; }
.e14-u { display:flex; gap:1ch; }
.e14-u.h { display:none; }
.e14-u > .ccg { flex:none; }
.e14-ut { flex:1; white-space:pre-wrap; }
#v-term .ccu { margin:10px 0 6px; }
#v-term .cct { margin-top:10px; }
#v-term .ccx { line-height:22px; margin-top:10px; }
#v-term .ccx code { color:#b9a6ff; }
.e14-spin { margin-top:10px; display:flex; gap:6px; align-items:center; }
.e14-spin.h { display:none; }
#spl .sgw { width:12px; height:22px; } #spl .sg { font-size:17px; line-height:22px; }
/* nota de la descripción: arriba, sobre el editor (abajo tapaba el prompt; arriba a la derecha está Dayanne) */
#pdesc { top:112px; left:560px; right:auto; opacity:1; }
"""

escribir("v2_14_claude_md", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
