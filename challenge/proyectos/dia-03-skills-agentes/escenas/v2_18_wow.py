import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_18 · El wow: la skill factura y el auditor la frena (15:32.7–16:20.6 del montaje, 47.87 s)
# VS Code oscuro, misma sesión que v2_16 (auditor.md abierto): prompt → Skill(facturar) → Write FOL-2026-0018 →
# auditor(Auditar factura FOL-2026-0018) → ⛔ duplicado con FOL-2026-0012 (zoom sostenido) → Chrome con la factura
# y la fila del mantenimiento en rojo → vuelve: propuesta de Claude → segundo prompt → Update → auditor → ✅ $747.500.
# Textos de Claude adaptados de capturas/corridas/run4.txt y run5.txt.
import html as H

from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 47.87
AUD = leer(".claude/agents/auditor.md")

P1 = ["Factura a Clínica Sonríe el mantenimiento web de octubre y la renovación del hosting. ",
      "Después envía la factura al agente auditor para que la revise."]
P2 = ["Elimina el mantenimiento de octubre ",
      "y conserva únicamente la renovación del hosting. ",
      "Genera nuevamente la factura ",
      "y pásala al auditor."]
TW = ("".join(f'<span class="tw" id="a{k}">{H.escape(s)}</span>' for k, s in enumerate(P1))
      + "".join(f'<span class="tw" id="b{k}">{H.escape(s)}</span>' for k, s in enumerate(P2)))

# ================================================================ VS Code (estado al final de v2_16)
ARB = arbol("v", [(0, ".claude/", "cl"), (1, "agents/", "ag"), (2, "auditor.md", "au"), (1, "skills/", "sk"),
                  (2, "facturar/", "fa"), (3, "plantilla.html", "pl"), (3, "SKILL.md", "skm"),
                  (0, "docs/", "docs"), (1, "contexto-inicial.md", "ctx"),
                  (0, "facturas/", "fac"), (1, "FOL-2026-0017.html", "f17"), (1, "FOL-2026-0018.html", "f18", True),
                  (1, "registro.csv", "reg"),
                  (0, "CLAUDE.md", "cmd"), (0, "clientes.csv", "cli"), (0, "empresa.md", "emp"),
                  (0, "Facturacion.md", "fmd"), (0, "tarifas.md", "tar")])
TABS = tab("registro.csv", False) + tab("auditor.md", True).replace('class="v-tab on"', 'class="v-tab on prev"')
EDITOR = md_editor("ea", AUD.strip())

PROMPT16 = ("Crea un agente llamado auditor. Su única función será revisar las facturas antes de que sean enviadas. "
            "Debe verificar que la numeración sea consecutiva, que esté dentro del rango autorizado, que los datos del cliente "
            "coincidan con clientes.csv, que los precios y los impuestos sean correctos según tarifas.md y que no existan cobros "
            "duplicados. Solo puede leer la información: no tiene permiso de modificar ni eliminar nada. Si encuentra algún error, "
            "debe generar un reporte explicando qué está mal y cómo corregirlo.")


def leido(tid, n, oculto=True):
    return cc_txt(tid, f'Read {n} files <span class="ccg">(ctrl+o to expand)</span>', oculto).replace("dot blanco", "dot verde")


def sub(sid, html, primera=False):
    """Línea interna del subagente (⎿ en la primera, sangría en las demás)."""
    marca = "  ⎿  " if primera else "     "
    return f'<div class="ccr h" id="{sid}"><span class="ccg">{marca}</span>{html}</div>'


HIST = (cc_banner() + cc_user("h0", H.escape(PROMPT16), False)
        + cc_txt("h1", "Voy a revisar cómo está organizado el proyecto para que el auditor sepa exactamente qué verificar.", False)
        + leido("h2", 6, False)
        + cc_tool("h3", "Write", ".claude/agents/auditor.md", "Wrote 111 lines to <b>.claude/agents/auditor.md</b>", False)
        + cc_txt("h4", "Listo. Creé el agente en <code>.claude/agents/auditor.md</code>. Solo tiene las herramientas Read, Glob y Grep: "
                       "puede revisar todo, pero no escribir, editar ni borrar archivos.", False))

REPORTE = ('<div class="rl"><b>⛔ FOL-2026-0018 no se debe enviar. 1 problema:</b></div>'
           '<div class="rl">1. <b>Duplicado:</b> "Mantenimiento mensual del sitio web · octubre 2026" ya se facturó</div>'
           '<div class="rl">   a Clínica Sonríe en la <b>FOL-2026-0012</b> del 2026-10-01 → hay que quitar ese ítem.</div>'
           '<div class="rl gr">Lo demás está bien: consecutivo, rango, datos del cliente, precios e impuestos.</div>')
PROPUESTA = ('<div class="rl">No modifiqué la factura. Si confirmas, la corrijo dejando solo el hosting:</div>'
             '<div class="rl">subtotal $650.000 · IVA $123.500 · retención −$26.000 · <b>total $747.500</b>.</div>')
OK = ('<div class="rl"><b>✅ FOL-2026-0018 lista para enviar.</b></div>'
      '<div class="rl">Clínica Sonríe S.A.S. · 30-oct-2026 · total a pagar <b>$747.500</b>. Sin observaciones.</div>')

NUEVO = (cc_user("u1", H.escape("".join(P1)))
         + cc_txt("y1", "Voy a generar la factura con la skill <code>facturar</code> y luego se la paso al agente auditor.")
         + cc_tool("y2", "Skill", "facturar", "Successfully loaded skill")
         + leido("y3", 5)
         + cc_tool("y4", "Write", "facturas/FOL-2026-0018.html", "Wrote 142 lines to <b>facturas/FOL-2026-0018.html</b>")
         + cc_tool("y5", "Update", "facturas/registro.csv", "Added 1 line")
         + cc_txt("y6", "Factura <b>FOL-2026-0018</b> generada y anotada en el registro. Ahora se la paso al auditor.")
         + cc_tool("y7", "auditor", "Auditar factura FOL-2026-0018", None, punto="gris")
         + sub("y7a", "Read(facturas/FOL-2026-0018.html)", True)
         + sub("y7b", 'Search(pattern: "900123456", path: "facturas/registro.csv")')
         + sub("y7c", '<span class="ccg">+4 more tool uses</span>')
         + sub("y7d", "Done (6 tool uses · 14.2k tokens · 38s)", True)
         + cc_txt("y8", REPORTE)
         + cc_txt("y9", PROPUESTA)
         + cc_user("u2", H.escape("".join(P2)))
         + cc_tool("z1", "Update", "facturas/FOL-2026-0018.html", "Updated <b>facturas/FOL-2026-0018.html</b> with 4 additions and 9 removals")
         + cc_tool("z2", "Update", "facturas/registro.csv", "Updated <b>facturas/registro.csv</b> with 1 addition and 1 removal")
         + cc_tool("z3", "auditor", "Revisar de nuevo FOL-2026-0018", "Done (5 tool uses · 11.6k tokens · 24s)", punto="gris")
         + cc_txt("z4", OK)
         + f'<div class="ccsp h" id="spw">{spinner("sp", "Thinking…")} <span class="ccg">(esc to interrupt)</span></div>')
TERM = f'<div class="tmask" id="tmask"></div><div class="flow" id="flow">{HIST}{NUEVO}{cc_input("in", TW)}</div>'
VS = vscode_dk("v", ARB, EDITOR, TABS, TERM, panel_h=430)
L1 = f'<div class="lay" id="l1">{pantalla("c1", barra("b1") + app(VS))}</div>'

# ================================================================ Chrome con la factura FOL-2026-0018
URL = f"file:///Users/dayanne/Documents/{CARPETA}/facturas/FOL-2026-0018.html"
L2 = f'<div class="lay" id="l2">{pantalla("c2", barra("b2", "Chrome") + app(chrome("ch", URL, factura("fx", **F18_ERR), "FOL-2026-0018.html", None)))}</div>'

CSS = r"""
.lay { position:absolute; inset:0; }
.dk .term { justify-content:flex-end; }
.flow { flex:none; }
.tmask { position:absolute; left:0; right:0; top:0; height:0; background:#181818; z-index:3; }
.v-tab.prev { font-style:italic; }
.ccsp { margin-top:10px; color:#d77757; }
.ccin-b .tw .c { white-space:pre-wrap; }
.ccx.h, .ar-f.h, .v-tab.h, .ccsp.h { display:none; }
.rl { white-space:pre; } .rl.gr { color:#a8a8a8; }
.fx-it { transition:none; }
.ch-page { background:#f4f2fb; }
"""

cuerpo = escena("s", 0, DUR, L1 + L2)
escribir("v2_18_wow", DUR, cuerpo, css_extra=CSS3 + CSS)
