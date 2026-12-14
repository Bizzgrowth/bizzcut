# Escena 08 · Momento wow: todo junto. Bloque 8 del guion (09:45 – 11:45).
# VS Code (AI-CHALLENGE) con Claude Code en la terminal: pedido de Ferretería El Tornillo → Skill(facturar) → Read →
# tail del registro → Write FE-0144 → anota en el registro → auditor → ⛔ duplicado (FE-0141) → Safari con la FE-0144
# errada ($2.201.500) → "quita el mantenimiento y deja solo el hosting" → Update ×2 → registro → auditor otra vez →
# ✅ lista para enviar → Safari recarga la FE-0144 corregida ($773.500).
# Texto de Claude Code tomado de capturas/corridas/run4 y run5 (acortado). PowerShell → Bash equivalente de Mac.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
import re
from componentes import *  # noqa: E402,F403

DUR = 100
FECHA, HORA = "mié 28 oct", "10:20"   # misma sesión que 05–07 (10:12 → 10:20)
PEDIDO = ("Factura a Ferretería El Tornillo el mantenimiento web de octubre y la renovación del hosting. "
          "Después pásasela al auditor.")
QUITA = "quita el mantenimiento y deja solo el hosting"
FE = "facturas/FE-0144.html"

GRIS, VERDE, TINTA, ROJO = "#8a8a8a", "#2c7a39", "#3b3b3b", "#c4322b"


def g(s):
    return f'<span style="color:{GRIS}">{s}</span>'


def dot(did="", color=VERDE):
    i = f' id="{did}"' if did else ""
    return f'<span{i} style="color:{color}">⏺</span>'


def bloque(bid, *lineas):
    """Bloque del transcript que aparece de una vez (#bid, oculto con .h). Termina con una línea en blanco."""
    return f'<div class="h" id="{bid}">' + "".join(lineas) + tl_("") + '</div>'


def herramienta(bid, nombre, args, *resultado):
    ls = [tl_(f'{dot()} <b>{nombre}</b>({args})')]
    ls += [tl_(f'  {g("⎿")}  {g(r)}' if k == 0 else f'     {g(r)}') for k, r in enumerate(resultado)]
    return bloque(bid, *ls)


def texto(bid, *parrafo):
    """Texto de Claude: punto en la primera línea, sangría de 2 en las siguientes."""
    ls = [tl_(f'{dot(color=TINTA)} {parrafo[0]}')] + [tl_(f'  {p}') for p in parrafo[1:]]
    return bloque(bid, *ls)


def usuario(bid, *lineas):
    ls = [tl_(f'<span class="umsg">❯ {lineas[0]} </span>')] + [tl_(f'<span class="umsg">  {x} </span>') for x in lineas[1:]]
    return bloque(bid, *ls)


# ---------------------------------------------------------------- banner de Claude Code (v2.1.308, la de las corridas)
# Clawd en SVG (shape-rendering crispEdges, celdas pegadas): el arte con caracteres de bloque dejaba rayas blancas.
_ojos = clawd("w-clawd", 6, eyes="#f8f8f8")
BANNER = (tl_("") + '<div class="cc-ban">' + _ojos + '<div>'
          + tl_('<b>Claude Code</b> <span style="color:#666">v2.1.308</span>')
          + tl_('<span style="color:#666">Opus 5.5 · Claude Pro</span>')
          + tl_('<span style="color:#666">~/Documents/ai-challenge</span>') + '</div></div>')


# ---------------------------------------------------------------- diffs reales de run5 (Edit ×2)
def diff(pref, filas):
    return "".join(tl_(f'       {g(n)} {s} {c}', {"-": "del", "+": "add"}.get(s, ""), f"{pref}{k}")
                   for k, (n, s, c) in enumerate(filas))


D1 = diff("w-da", [
    ("104", " ", '    &lt;tbody&gt;'),
    ("105", "-", '      &lt;tr&gt;'),
    ("106", "-", '        &lt;td&gt;Mantenimiento mensual del sitio web · octubre 2026&lt;/td&gt;'),
    ("107", "-", '        &lt;td class="cant"&gt;1 mes&lt;/td&gt;'),
    ("108", "-", '        &lt;td class="num"&gt;$1.200.000&lt;/td&gt;'),
    ("109", "-", '        &lt;td class="num"&gt;$1.200.000&lt;/td&gt;'),
    ("110", "-", '      &lt;/tr&gt;'),
    ("105", " ", '      &lt;tr&gt;'),
    ("106", " ", '        &lt;td&gt;Hosting y dominio · oct 2026 a sep 2027&lt;/td&gt;')])
D2 = diff("w-db", [
    ("116", "-", '      &lt;tr&gt;&lt;td&gt;Subtotal&lt;/td&gt;&lt;td&gt;$1.850.000&lt;/td&gt;&lt;/tr&gt;'),
    ("117", "-", '      &lt;tr&gt;&lt;td&gt;IVA (19%)&lt;/td&gt;&lt;td&gt;$351.500&lt;/td&gt;&lt;/tr&gt;'),
    ("116", "+", '      &lt;tr&gt;&lt;td&gt;Subtotal&lt;/td&gt;&lt;td&gt;$650.000&lt;/td&gt;&lt;/tr&gt;'),
    ("117", "+", '      &lt;tr&gt;&lt;td&gt;IVA (19%)&lt;/td&gt;&lt;td&gt;$123.500&lt;/td&gt;&lt;/tr&gt;'),
    ("118", " ", '      &lt;tr&gt;&lt;td&gt;Retención en la fuente (0%)&lt;/td&gt;&lt;td&gt;− $0&lt;/td&gt;&lt;/tr&gt;'),
    ("119", "-", '      &lt;tr class="total"&gt;&lt;td&gt;Total a pagar&lt;/td&gt;&lt;td&gt;$2.201.500&lt;/td&gt;&lt;/tr&gt;'),
    ("119", "+", '      &lt;tr class="total"&gt;&lt;td&gt;Total a pagar&lt;/td&gt;&lt;td&gt;$773.500&lt;/td&gt;&lt;/tr&gt;')])

AUD1 = ["Read(empresa.md)", "Read(clientes.csv)", "Read(tarifas.md)", "Read(facturas/registro.csv)",
        f"Read({FE})", "Glob(facturas/*.html)"]
AUD2 = [f"Read({FE})", "Read(facturas/registro.csv)", "Glob(facturas/*.html)"]


def sub(pref, pasos):
    return [tl_(f'  {g("⎿") if k == 0 else " "}  {g(p)}', "h", f"{pref}{k}") for k, p in enumerate(pasos)]


T = (BANNER + tl_("")
     # ---- pedido de Ferretería El Tornillo (run4)
     + usuario("w-u1", "Factura a Ferretería El Tornillo el mantenimiento web de octubre y la renovación del hosting.",
               "Después pásasela al auditor.")
     + texto("w-t0", "Voy a generar la factura con la skill <b>facturar</b> y luego se la paso al agente auditor.")
     + herramienta("w-skill", "Skill", "facturar", "Successfully loaded skill")
     + herramienta("w-rd1", "Read", "empresa.md", "Read 18 lines")
     + herramienta("w-rd2", "Read", "clientes.csv", "Read 6 lines")
     + herramienta("w-rd3", "Read", "tarifas.md", "Read 23 lines")
     + herramienta("w-rd4", "Read", ".claude/skills/facturar/plantilla.html", "Read 138 lines")
     + bloque("w-tail",
              tl_(f'{dot()} <b>Bash</b>(tail -n 1 facturas/registro.csv; ls facturas)'),
              tl_(f'  {g("⎿")}  FE-0143,2026-10-28,900123456,Clínica Sonríe S.A.S.,Gestión de redes sociales · octubre 2026 …', "", "w-tail-r"),
              tl_('     FE-0143.html'), tl_('     registro.csv'))
     + herramienta("w-write", "Write", FE, f"Wrote 142 lines to {FE}")
     + bloque("w-reg",
              tl_(f'{dot()} <b>Bash</b>(echo "FE-0144,2026-10-28,830054291,Ferretería El Tornillo Ltda.,…,1850000,351500,0,2201500,'),
              tl_('      2026-11-12,pendiente" &gt;&gt; facturas/registro.csv &amp;&amp; tail -n 1 facturas/registro.csv)'),
              tl_(f'  {g("⎿")}  FE-0144,2026-10-28,830054291,Ferretería El Tornillo Ltda.,Mantenimiento mensual del sitio web · …'))
     + texto("w-t1", "Factura FE-0144 generada y registrada. Ahora se la paso al auditor.")
     + bloque("w-aud",
              tl_(f'{dot("w-aud-dot", GRIS)} <b>auditor</b>(Auditar factura FE-0144)'),
              *sub("w-a1-", AUD1),
              tl_(f'     {g("Done (6 tool uses · 15.1k tokens · 36s)")}', "h", "w-a1-done"))
     # ---- reporte del auditor (texto real del subagente, acortado)
     + bloque("w-rep",
              tl_(f'  <span class="stop">⛔ <b>FE-0144 no se debe enviar.</b> 1 problema:</span>', "", "w-rep0"),
              tl_(""),
              tl_(f'  1. <b class="rojo">Duplicado (bloqueante):</b> "Mantenimiento mensual del sitio web · octubre 2026"', "", "w-rep1"),
              tl_('     ya se facturó a Ferretería El Tornillo Ltda. (NIT 830054291) en <b>FE-0141</b> del <b>2026-10-01</b>', "", "w-rep2"),
              tl_('     (estado: pagada; que esté pagada no cambia nada).', "", "w-rep3"),
              tl_(""),
              tl_('  <b>Lo demás está correcto</b> (sin observaciones):', "", "w-rep4"),
              tl_(f'  - {g("✓")} <b>Número y resolución:</b> FE-0144 = FE-0143 + 1, dentro del rango FE-0001 a FE-0500.', "", "w-rep5"),
              tl_(f'  - {g("✓")} <b>Cliente:</b> NIT 830054291-1, vencimiento 2026-11-12 = 2026-10-28 + 15 días.'),
              tl_(f'  - {g("✓")} <b>Precios e impuestos:</b> subtotal $1.850.000, IVA 19 % = $351.500, total $2.201.500.', "", "w-rep7"))
     + bloque("w-r1",
              tl_(f'{dot(color=TINTA)} Emití la factura FE-0144 y el auditor la rechazó: el mantenimiento de octubre ya se le cobró'),
              tl_('  a Ferretería El Tornillo.'), tl_(""),
              tl_('  <b>Resultado de la auditoría: no apta para enviar.</b>'), tl_(""),
              tl_('  <b>Qué sigue:</b> no modifiqué la factura porque quitar el ítem cambia lo que pediste. Si confirmas,'),
              tl_('  la corrijo dejando solo el hosting (subtotal $650.000, IVA $123.500, total $773.500).'))
     # ---- "quita el mantenimiento y deja solo el hosting" (run5)
     + usuario("w-u2", QUITA)
     + texto("w-t2", "Corrijo la FE-0144 dejando solo el hosting y ajusto su fila en el registro.")
     + bloque("w-up1",
              tl_(f'{dot()} <b>Update</b>({FE})'),
              tl_(f'  {g("⎿")}  Updated <b>{FE}</b> with <b>6</b> removals'),
              D1)
     + bloque("w-up2",
              tl_(f'{dot()} <b>Update</b>({FE})'),
              tl_(f'  {g("⎿")}  Updated <b>{FE}</b> with <b>3</b> additions and <b>3</b> removals'),
              D2)
     + bloque("w-reg2",
              tl_(f"{dot()} <b>Bash</b>(sed -i '' 's/^FE-0144,.*/FE-0144,2026-10-28,830054291,…,650000,123500,0,773500,2026-11-12,"),
              tl_("      pendiente/' facturas/registro.csv &amp;&amp; tail -n 1 facturas/registro.csv)"),
              tl_(f'  {g("⎿")}  FE-0144,2026-10-28,830054291,Ferretería El Tornillo Ltda.,Hosting y dominio · oct 2026 a sep 2027,…'))
     + texto("w-t3", "Factura y registro corregidos. Se la vuelvo a pasar al auditor para confirmar que ya queda apta.")
     + bloque("w-aud2",
              tl_(f'{dot("w-aud2-dot", GRIS)} <b>auditor</b>(Re-auditar FE-0144 corregida)'),
              *sub("w-a2-", AUD2),
              tl_(f'     {g("Done (3 tool uses)")}', "h", "w-a2-done"))
     + bloque("w-ok",
              tl_('  <span class="okv">✅ <b>FE-0144 lista para enviar.</b></span>', "", "w-ok0"),
              tl_('  Ferretería El Tornillo Ltda. · 28-oct-2026 · total a pagar <b>$773.500</b>. Sin observaciones.', "", "w-ok1"))
     + texto("w-t4", "La FE-0144 quedó corregida y el auditor la aprobó: <b>lista para enviar</b>, sin observaciones.")
     # ---- spinner + caja de entrada
     + f'<div class="h" id="w-spin">{tl_(spinner("w-sp", "Thinking… " + g("(esc to interrupt)")))}</div>'
     + input_box(f'❯ <span class="tw" id="w-ask">{PEDIDO}</span><span class="tw" id="w-ask2">{QUITA}</span><span class="caret" id="w-k"></span>',
                 "w-in", hint='<span style="color:#8700ff">⏵⏵ accept edits on</span> <span style="color:#8a8a8a">(shift+tab to cycle)</span>')
     + '<div class="w-fill"></div>')

# ---------------------------------------------------------------- explorador con el árbol real de nodo-digital/
MD = '<i class="ci" style="color:#519aba">&#xea74;</i>'
HT = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CSV = ('<svg class="ic-csv" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8dc149" stroke-width="1.4">'
       '<rect x="1.5" y="2" width="11" height="10" rx="1"/><path d="M1.5 5.5h11M1.5 8.7h11M5.5 2v10"/></svg>')   # igual que en 06


def carpeta(nombre, nivel, rid=""):
    i = f' id="{rid}"' if rid else ""
    return f'<div class="tx"{i} style="padding-left:{8 + nivel * 8}px">{ci("chev-d")}<span>{nombre}</span></div>'


def archivo(nombre, nivel, icono, rid="", cls=""):
    i = f' id="{rid}"' if rid else ""
    return f'<div class="tx tf {cls}"{i} style="padding-left:{8 + nivel * 8 + 16}px">{icono}<span>{nombre}</span></div>'


ARBOL = (carpeta(".claude", 0) + carpeta("agents", 1) + archivo("auditor.md", 2, MD)
         + carpeta("skills / facturar", 1) + archivo("plantilla.html", 2, HT) + archivo("SKILL.md", 2, MD)
         + carpeta("facturas", 0) + archivo("FE-0143.html", 1, HT)
         + archivo("FE-0144.html", 1, HT, "w-f144", "h") + archivo("registro.csv", 1, CSV)
         + archivo("clientes.csv", 0, CSV) + archivo("empresa.md", 0, MD) + archivo("tarifas.md", 0, MD))
EXPLORER = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
            f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
            f'<div class="ex-files">{ARBOL}</div>'
            f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

# ---------------------------------------------------------------- Finder (facturas) y Safari (capturas reales)
CSV_DOC = ('<svg width="64" height="78" viewBox="0 0 64 78"><path d="M3 1h40l18 18v55a3 3 0 01-3 3H3a3 3 0 01-3-3V4a3 3 0 013-3z" fill="#fff" stroke="#cfcfcf" stroke-width="1.5"/>'
           '<path d="M43 1v15a3 3 0 003 3h15" fill="#f1f1f1" stroke="#cfcfcf" stroke-width="1.5"/>'
           '<path d="M10 28h42M10 36h42M10 44h42M10 52h42M24 28v24M38 28v24" stroke="#b9b9b9" stroke-width="1.3"/>'
           '<text x="31" y="68" text-anchor="middle" font-family="SF" font-weight="700" font-size="9" fill="#8a8a8a">CSV</text></svg>')
FINDER = finder("w-fd", "facturas", "Documentos",
                finder_iconos("w-fv", [("w-fa", HTML_DOC, "FE-0143.html"), ("w-fc", HTML_DOC, "FE-0144.html"),
                                       ("w-fr", CSV_DOC, "registro.csv")]))


# capturas reales 3072 px → 1536 lógicos (x0,5). Zonas medibles (en lógicos) sobre cada captura.
def hot(hid, l, t, w, h):
    return f'<div class="hot" id="{hid}" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px"></div>'


SITE = ('<div id="w-site" style="position:absolute;left:0;top:0;width:1536px">'
        '<div id="w-pg1" style="position:absolute;left:0;top:0;width:1536px">'
        '<img src="assets/fe-0144-antes.png" alt="" style="width:1536px;display:block"/>'
        + hot("w-h1-num", 991, 81, 130, 53) + hot("w-h1-items", 415, 457, 706, 89)
        + hot("w-h1-mant", 415, 457, 706, 44) + hot("w-h1-tot", 801, 668, 320, 35)
        + hot("w-h1-tots", 801, 570, 320, 133) + hot("w-h1-all", 415, 420, 706, 290) + '</div>'
        '<div id="w-pg2" style="position:absolute;left:0;top:0;width:1536px;opacity:0">'
        '<img src="assets/fe-0144.png" alt="" style="width:1536px;display:block"/>'
        + hot("w-h2-row", 415, 457, 706, 44) + hot("w-h2-tot", 801, 624, 320, 33)
        + hot("w-h2-tots", 801, 524, 320, 133) + hot("w-h2-head", 991, 81, 130, 53) + hot("w-h2-all", 415, 420, 706, 245) + '</div></div>')

CTX = macmenu("w-ctx", 0, ["Open to the Side|⌃↩", "Open With...|", "Reveal in Finder|⌥⌘R", "Open in Integrated Terminal|", "-",
                           "Select for Compare|", "-", "Open Timeline|", "-", "Cut|⌘X", "Copy|⌘C", "-",
                           "Copy Path|⌥⌘C", "Copy Relative Path|⌥⇧⌘C", "-", "Rename...|↩", "Delete|⌘⌫"])
_st = 'fill="none" stroke="#5f5f5f" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"'
FD_BTNS = ('<span class="fd-r">'
           f'<span class="fd-b"><svg width="17" height="15" viewBox="0 0 17 15" {_st}><rect x="1" y="1" width="6" height="5.5" rx="1.2"/><rect x="10" y="1" width="6" height="5.5" rx="1.2"/>'
           '<rect x="1" y="8.5" width="6" height="5.5" rx="1.2"/><rect x="10" y="8.5" width="6" height="5.5" rx="1.2"/></svg>'
           f'<svg width="9" height="6" viewBox="0 0 9 6" {_st}><path d="M1.5 1.5L4.5 4.5 7.5 1.5"/></svg></span>'
           f'<span class="fd-b"><svg width="18" height="15" viewBox="0 0 18 15" {_st}><rect x="1" y="1" width="7" height="5.5" rx="1.2"/><rect x="10" y="1" width="7" height="5.5" rx="1.2"/>'
           '<path d="M1 10.5h16M1 13.5h16"/></svg>'
           f'<svg width="9" height="6" viewBox="0 0 9 6" {_st}><path d="M1.5 1.5L4.5 4.5 7.5 1.5"/></svg></span>'
           f'{SHARE}'
           f'<svg width="17" height="16" viewBox="0 0 17 16" {_st}><path d="M1.5 2.5v5.2l7.3 7.3 6.2-6.2-7.3-7.3H2.5a1 1 0 00-1 1z"/><circle cx="5" cy="5" r="1.2"/></svg>'
           f'<svg width="15" height="15" viewBox="0 0 16 16" {_st}><circle cx="6.5" cy="6.5" r="5"/><path d="M10.5 10.5L15 15"/></svg>'
           '</span>')
FINDER = re.sub(r'<span class="fd-r">.*?</span></div>', lambda m: FD_BTNS + '</div>', FINDER, count=1, flags=re.S)
URL = "file:///Users/dayanne/Documents/ai-challenge/facturas/FE-0144.html"

cuerpo = pantalla("cam",
    f'<div id="w-mbC">{menubar("w-mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div id="w-mbF" style="opacity:0">{menubar("w-mf", "Finder", FINDER_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div id="w-mbS" style="opacity:0">{menubar("w-ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="w-vs">{vscode("w-v", EXPLORER, "", "", panel_html=T, maxed=True)}</div>'
    + CTX
    + f'<div class="app" id="w-fdapp" style="opacity:0">{FINDER}</div>'
    + f'<div class="app" id="w-sfapp" style="opacity:0">{safari("w-sf", URL, SITE, tinte="#f4f6f9")}</div>'
    + CURSOR("w-cur"))

CSS = """
/* terminal anclada abajo: cuando el transcript no cabe, lo viejo sube (como una terminal real) */
#w-v-term { justify-content: flex-end; }
#w-v-term > * { flex-shrink: 0; }
#w-v-term > .w-fill { flex: 1 0 0; }
#w-v-term .del { background: #fde0e0; }
#w-v-term .add { background: #d9f4dc; }
#w-v-term .rojo { color: #c4322b; }
#w-v-term .stop { color: #c4322b; }
#w-v-term .okv { color: #2c7a39; }
.tx { height: 22px; display: flex; align-items: center; gap: 4px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.tx .ci { font-size: 16px; width: 16px; flex: none; }
.tx.tf { gap: 6px; }
.tx.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
#w-ctx { opacity: 0; background: #f6f6f6; backdrop-filter: none; }   /* opaco: no deja ver la terminal */
.tx.h { display: none; }   /* FE-0144.html no ocupa espacio hasta que existe */
.ic-csv { flex: none; }
.cc-ban { display: flex; align-items: center; gap: 14px; padding: 4px 0 2px 2px; }
.cc-ban .clawd { flex: none; }
#w-cur { opacity: 0; }
#w-fd .fd-r { gap: 20px; }
.fd-b { display: flex; align-items: center; gap: 4px; }
#w-sf .sf-addr { width: 640px; margin-left: -320px; }
"""

escribir("08_wow", DUR, escena("s8", 0, DUR, cuerpo), css_extra=CSS)
