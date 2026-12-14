import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_16 · ¿Quién revisa antes de enviar? → crear el agente auditor (14:25.6–15:06.0 del montaje, 40.4 s)
# 0–10.6  gráfica: factura → (hueco con "?") → cliente; el hueco se llena con Clawd "Agente"
# 10.6–   VS Code oscuro, misma sesión: se escribe el prompt del auditor al ritmo de su voz → Read → Write
#         .claude/agents/auditor.md → aparece en el explorador → se abre (contenido real, 111 líneas) → zoom a
#         tools: Read, Glob, Grep y "Solo lees; no creas, editas ni borras nada."
import html as H

from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 40.4
AUD = leer(".claude/agents/auditor.md")
assert len(AUD.strip().split("\n")) == 111
REG = leer("facturas/registro.csv").strip() + "\nFOL-2026-0017,2026-10-30,900123456,Clínica Sonríe S.A.S.,Gestión de redes sociales · octubre 2026 + Soporte técnico · 3 horas,2085000,396150,83400,2397750,2026-11-29,pendiente"

# prompt limpio, por tramos (cada tramo se escribe cuando ella lo dice)
PROMPT = [
    "Crea un agente llamado auditor. ",
    "Su única función será revisar las facturas antes de que sean enviadas. ",
    "Debe verificar que la numeración sea consecutiva, ",
    "que esté dentro del rango autorizado, ",
    "que los datos del cliente coincidan con clientes.csv, ",
    "que los precios y los impuestos sean correctos según tarifas.md ",
    "y que no existan cobros duplicados. ",
    "Solo puede leer la información: no tiene permiso de modificar ni eliminar nada. ",
    "Si encuentra algún error, debe generar un reporte explicando qué está mal y cómo corregirlo.",
]
TW = "".join(f'<span class="tw" id="p{k}">{H.escape(s)}</span>' for k, s in enumerate(PROMPT))


# ================================================================ gráfica inicial
def mini_factura():
    lineas = "".join(f'<i style="width:{w}%"></i>' for w in (88, 64, 76))
    return (f'<div class="g-fx" id="gfx">'
            f'<div class="g-fx-h"><b class="g-logo">F</b><div><small>FACTURA</small><span>FOL-2026-0017</span></div></div>'
            f'<div class="g-fx-c">Clínica Sonríe S.A.S.</div><div class="g-fx-l">{lineas}</div>'
            f'<div class="g-fx-t"><span>Total</span><b>$ 2.397.750</b></div></div>')


SOBRE = ('<svg width="64" height="48" viewBox="0 0 64 48"><rect x="2" y="2" width="60" height="44" rx="8" fill="#ece8ff" stroke="#5b3fd9" stroke-width="3"/>'
         '<path d="M6 8l26 20 26-20" fill="none" stroke="#5b3fd9" stroke-width="3" stroke-linejoin="round"/></svg>')
AVION = ('<svg width="30" height="30" viewBox="0 0 24 24"><path d="M2 11.5L21 3l-6.5 18-3.2-7.3z" fill="#5b3fd9"/>'
         '<path d="M11.3 13.7L21 3" stroke="#fff" stroke-width="1.4"/></svg>')
LUPA = ('<svg width="70" height="70" viewBox="0 0 40 40"><circle cx="16" cy="16" r="11" fill="rgba(255,255,255,.65)" stroke="#1e2229" stroke-width="3.4"/>'
        '<path d="M24.5 24.5L36 36" stroke="#1e2229" stroke-width="5" stroke-linecap="round"/></svg>')

GRAF = (f'<div class="layer g" id="lg"><div class="g-in">'
        f'<div class="g-pila" id="gp2">{mini_factura().replace("gfx", "gfx2")}</div>'
        f'<div class="g-pila" id="gp1">{mini_factura().replace("gfx", "gfx1")}</div>'
        f'<div class="g-main">{mini_factura()}</div>'
        f'<div class="g-linea" id="gl"></div><div class="g-punta" id="gpt"></div>'
        f'<div class="g-env" id="genv">{AVION}<span>Enviar</span></div>'
        f'<div class="g-slot" id="gslot"><div class="g-q" id="gq">?</div>'
        f'<div class="g-ag" id="gag"><div class="g-cl" id="gclw">{clawd("gcl", 13)}</div><div class="g-lupa" id="glupa">{LUPA}</div></div>'
        f'<div class="g-lab" id="glab">Agente</div></div>'
        f'<div class="g-cli" id="gcli">{SOBRE}<b>Clínica Sonríe</b><span>cliente</span></div>'
        f'</div></div>')

# ================================================================ VS Code
ARB = arbol("v", [(0, ".claude/", "cl"), (1, "agents/", "ag", True), (2, "auditor.md", "au", True), (1, "skills/", "sk"),
                  (2, "facturar/", "fa"), (3, "plantilla.html", "pl"), (3, "SKILL.md", "skm"),
                  (0, "docs/", "docs"), (1, "contexto-inicial.md", "ctx"),
                  (0, "facturas/", "fac"), (1, "FOL-2026-0017.html", "f17"), (1, "registro.csv", "reg"),
                  (0, "CLAUDE.md", "cmd"), (0, "clientes.csv", "cli"), (0, "empresa.md", "emp"),
                  (0, "Facturacion.md", "fmd"), (0, "tarifas.md", "tar")])
TABS = tab("registro.csv", True, "tb-reg") + tab("auditor.md", True, "tb-au").replace('class="v-tab on"', 'class="v-tab on prev h"')
EDITOR = (f'<div class="edw" id="ed-reg">{csv_editor("er", REG)}</div>'
          f'<div class="edw h" id="ed-au">{md_editor("ea", AUD.strip())}</div>')

# historia de la sesión (final de v2_14: la FOL-2026-0017)
TABLA = ('<table><tr><td>Subtotal</td><td>$2.085.000</td></tr><tr><td>IVA 19 %</td><td>$396.150</td></tr>'
         '<tr><td>Retención 4 %</td><td>−$83.400</td></tr><tr><td><b>Total a pagar</b></td><td><b>$2.397.750</b></td></tr></table>')
HIST = (cc_banner()
        + cc_user("h0", "Factura a Clínica Sonríe la gestión de redes sociales de octubre y tres horas de soporte técnico.", False)
        + cc_tool("h1", "Skill", "facturar", "Successfully loaded skill", False)
        + cc_txt("h2", 'Read 5 files <span class="ccg">(ctrl+o to expand)</span>', False).replace("dot blanco", "dot verde")
        + cc_tool("h3", "Write", "facturas/FOL-2026-0017.html", "Wrote 138 lines to <b>facturas/FOL-2026-0017.html</b>", False)
        + cc_tool("h4", "Update", "facturas/registro.csv", "Added 1 line", False)
        + cc_txt("h5", "Listo. Emití la <b>FOL-2026-0017</b> a Clínica Sonríe S.A.S. · emisión 30 oct 2026 · vence 29 nov 2026."
                 + TABLA + "Quedó guardada en <code>facturas/FOL-2026-0017.html</code> y anotada en el registro.", False))

PROMPT_LIMPIO = H.escape("".join(PROMPT))
NUEVO = (cc_user("u1", PROMPT_LIMPIO)
         + cc_txt("x1", "Voy a revisar cómo está organizado el proyecto para que el auditor sepa exactamente qué verificar.")
         + cc_txt("x2", 'Read 6 files <span class="ccg">(ctrl+o to expand)</span>').replace("dot blanco", "dot verde")
         + cc_tool("w1", "Write", ".claude/agents/auditor.md", "Wrote 111 lines to <b>.claude/agents/auditor.md</b>")
         + cc_txt("x3", "Listo. Creé el agente en <code>.claude/agents/auditor.md</code>. Solo tiene las herramientas Read, Glob y Grep: "
                        "puede revisar todo, pero no escribir, editar ni borrar archivos.")
         + f'<div class="ccsp h" id="spw">{spinner("sp", "Thinking…")} <span class="ccg">(esc to interrupt)</span></div>')
TERM = f'<div class="tmask" id="tmask"></div><div class="flow" id="flow">{HIST}{NUEVO}{cc_input("in", TW)}</div>'

VS = vscode_dk("v", ARB, EDITOR, TABS, TERM, panel_h=430)
L1 = f'<div class="lay" id="l1">{pantalla("c1", barra("b1") + app(VS) + CURSOR("cur"))}</div>'

CSS = r"""
/* ---------- gráfica ---------- */
.lay { position:absolute; inset:0; }
.layer.g { display:block; background:#f6f3ec; }
.g-fx { position:absolute; width:300px; height:370px; background:#fff; border-radius:18px; border:1px solid #e7e3f6;
  box-shadow:0 18px 40px rgba(40,30,90,.10); padding:26px 26px 22px; font-family:var(--ui); overflow:hidden; }
.g-fx::before { content:""; position:absolute; left:0; right:0; top:0; height:7px; background:linear-gradient(90deg,#5b3fd9,#a891f5); }
.g-main .g-fx { left:220px; top:305px; }
.g-pila { position:absolute; inset:0; }
#gp1 .g-fx { left:220px; top:305px; } #gp2 .g-fx { left:220px; top:305px; }
.g-fx-h { display:flex; gap:12px; align-items:center; }
.g-logo { width:44px; height:44px; border-radius:50%; background:#5b3fd9; color:#fff; font:italic 500 24px "Serif",serif; display:grid; place-items:center; }
.g-fx-h small { display:block; font:800 12px var(--font); letter-spacing:.14em; color:#6b6880; }
.g-fx-h span { font:600 21px var(--mono); color:#4a33c4; }
.g-fx-c { margin-top:30px; font:700 19px var(--ui); color:#151229; }
.g-fx-l { margin-top:22px; display:flex; flex-direction:column; gap:14px; }
.g-fx-l i { display:block; height:10px; border-radius:5px; background:#ece8f8; }
.g-fx-t { position:absolute; left:26px; right:26px; bottom:24px; display:flex; justify-content:space-between; align-items:center;
  background:#5b3fd9; color:#fff; border-radius:12px; padding:12px 14px; font:600 15px var(--ui); }
.g-fx-t b { font:600 18px var(--mono); }
.g-linea { position:absolute; left:545px; top:488px; width:780px; height:6px; border-radius:3px; background:#cfc8ec; }
.g-punta { position:absolute; left:1318px; top:477px; width:0; height:0; border-left:24px solid #cfc8ec; border-top:14px solid transparent; border-bottom:14px solid transparent; }
.g-env { position:absolute; left:1110px; top:420px; display:flex; align-items:center; gap:8px; font:800 24px var(--font); color:#5b3fd9; opacity:0; }
.g-cli { position:absolute; left:1365px; top:360px; width:250px; height:262px; background:#fff; border-radius:22px; border:1px solid #e7e3f6;
  box-shadow:0 18px 40px rgba(40,30,90,.10); display:flex; flex-direction:column; align-items:center; justify-content:center; gap:10px; }
.g-cli b { font:800 26px var(--font); color:#1e2229; letter-spacing:-.01em; margin-top:10px; }
.g-cli span { font:600 19px var(--font); color:#6b7078; }
.g-slot { position:absolute; left:760px; top:340px; width:300px; height:300px; border-radius:30px; border:4px dashed #b9b0dc;
  background:#f6f3ec; opacity:0; }
.g-slot.lleno { border:4px solid #5b3fd9; background:#fff; box-shadow:0 22px 50px rgba(91,63,217,.16); }
.g-q { position:absolute; inset:0; display:grid; place-items:center; font:800 190px/1 var(--font); color:#5b3fd9; opacity:0; padding-bottom:10px; }
.g-ag { position:absolute; inset:0; }
.g-cl { position:absolute; left:79px; top:62px; }
.g-lupa { position:absolute; left:178px; top:120px; opacity:0; }
.g-lab { position:absolute; left:0; right:0; bottom:28px; text-align:center; font:800 34px var(--font); color:#1e2229; letter-spacing:-.01em; opacity:0; }
/* ---------- VS Code ---------- */
.edw { position:absolute; inset:0; }
.dk .term { justify-content:flex-end; }
.flow { flex:none; }
.tmask { position:absolute; left:0; right:0; top:0; height:0; background:#181818; z-index:3; }
.v-tab.prev { font-style:italic; }
.v-tab.off { background:#181818 !important; color:#9d9d9d !important; box-shadow:none !important; }
.ccsp { margin-top:10px; color:#d77757; }
.ccsp .spin { color:#d77757; }
.ccin-b .tw .c { white-space:pre-wrap; }
.ccx.h, .ar-f.h, .v-tab.h, .ccsp.h { display:none; }
.g-in { position:absolute; inset:0; transform:translateY(34px) scale(1.1); transform-origin:918px 490px; }
"""

cuerpo = escena("s", 0, DUR, L1 + GRAF)
escribir("v2_16_auditor", DUR, cuerpo, css_extra=CSS3 + CSS)
