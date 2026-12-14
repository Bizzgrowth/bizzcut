import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 06 · Pruébala (bloque 6): el pedido a Clínica Sonríe → la skill facturar se activa sola → Read de las fuentes →
# Write(facturas/FE-0143.html) → anota en el registro → resumen real (subtotal, IVA, retención, total) →
# FE-0143.html aparece en el explorador → Reveal in Finder → Safari con la captura real (fe-0143.png) y recorrido →
# de vuelta en VS Code: registro.csv con la fila nueva FE-0143.
# Transcript: corrida real run2 (capturas/corridas/run2.txt), acortada y adaptada a Mac (PowerShell → Bash).
import html as H  # noqa: E402

from componentes import *  # noqa: E402,F403

DUR = 65
FECHA, HORA = "mié 28 oct", "10:14"   # misma sesión que 05 (10:12) y 07–08
AQUI = os.path.dirname(os.path.abspath(__file__))
ND = os.path.join(AQUI, "..", "nodo-digital")
FE = open(os.path.join(ND, "facturas", "FE-0143.html"), encoding="utf-8").read().splitlines()
# registro tal como queda tras esta escena: el inicial (FE-0136 a FE-0142) + la fila FE-0143 que anota la skill
REG = open(os.path.join(AQUI, "..", "capturas", "registro_inicial.csv"), encoding="utf-8").read().splitlines()
REG += [l for l in open(os.path.join(ND, "facturas", "registro.csv"), encoding="utf-8").read().splitlines() if l.startswith("FE-0143")]

ASK_A = "Factura a Clínica Sonríe la gestión "
ASK_B = "de redes de octubre y 3 horas de soporte."
G = '<span class="gr">'
OK = '<span class="dot ok">●</span>'
CI.update({"markdown": "eb1d"})


def dot(i):
    """Punto de herramienta: gris mientras corre, verde al terminar (se cambia con M.clase)."""
    return f'<span class="dot run" id="{i}">●</span>'


def w(html, cls="", tid=""):
    """Línea que se ajusta al ancho de la terminal, con sangría colgante de 2 columnas (como el CLI)."""
    return tl_(html, ("w " + cls).strip(), tid)


# ---------------------------------------------------------------- explorador (árbol real de la carpeta)
MD_IC = ci("markdown", "ic-md")
HTML_IC = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CSV_IC = ('<svg class="ic-csv" width="14" height="14" viewBox="0 0 14 14" fill="none" stroke="#8dc149" stroke-width="1.4">'
          '<rect x="1.5" y="2" width="11" height="10" rx="1"/><path d="M1.5 5.5h11M1.5 8.7h11M5.5 2v10"/></svg>')
CHEV_D = f'<span class="tws">{ci("chev-d")}</span>'


def fila(fid, nivel, icono, nombre, extra="", oculto=False):
    oc = ' style="display:none"' if oculto else ""
    return f'<div class="ex-r n{nivel}{extra}" id="{fid}"{oc}>{icono}<span class="ex-n">{nombre}</span></div>'


CARPETA_SKILL = '.claude<span class="ex-sl">/</span>skills<span class="ex-sl">/</span>facturar'
ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
         '<div class="ex-tree">'
         + fila("x-cl", 0, CHEV_D, CARPETA_SKILL)
         + fila("x-pl", 1, HTML_IC, "plantilla.html") + fila("x-sk", 1, MD_IC, "SKILL.md")
         + fila("x-fa", 0, CHEV_D, "facturas")
         + fila("x-fe", 1, HTML_IC, "FE-0143.html", oculto=True)
         + fila("x-rg", 1, CSV_IC, "registro.csv")
         + fila("x-cs", 0, CSV_IC, "clientes.csv", " f")
         + fila("x-em", 0, MD_IC, "empresa.md", " f")
         + fila("x-ta", 0, MD_IC, "tarifas.md", " f")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

# ---------------------------------------------------------------- editor: registro.csv (texto plano, sin ajuste de línea)
FILAS_REG = "".join(f'<div class="ml{" cur" if i == len(REG) - 1 else ""}" id="rg-l{i + 1}"><span class="n">{i + 1}</span>'
                    f'<span class="t"><span class="ti">{H.escape(x)}</span></span></div>' for i, x in enumerate(REG))
MINI = "".join(f'<i style="width:{min(len(x), 150) * .6:.1f}px"></i>' for x in REG)
EDITOR = (f'<div class="ed2" id="rg"><div class="bc"><span>facturas</span><span class="bc-s">{ci("chev-r")}</span>'
          f'<span class="bc-f">{CSV_IC}registro.csv</span></div>'
          f'<div class="ed-view"><div class="mdc" id="rg-code">{FILAS_REG}</div><div class="mm">{MINI}</div></div></div>')
TABS = (f'<div class="v-tab on prev" id="tb-rg">{CSV_IC}<span>registro.csv</span><i class="ci tx">&#x{CI["close"]};</i></div>'
        f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')


# ---------------------------------------------------------------- Claude Code (transcript real de run2)
def herramienta(gid, nombre, arg, resultado, did=None, rid=None, rh=False):
    """Bloque de herramienta: línea en blanco + ● Nombre(arg) + └ resultado."""
    d = dot(did) if did else OK
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'{d} <b>{nombre}</b>({arg})', "", f"{gid}-1")
            + tl_(f'  {G}└</span>  {resultado}', "h" if rh else "", rid or f"{gid}-2") + '</div>')


def permiso_write(pid, ruta, nombre, preview):
    """Permiso real de Claude Code al crear un archivo (ruta relativa arriba, nombre en la pregunta)."""
    prev = "".join(tl_(f'  {G}{i + 1:>3}</span> {H.escape(x)}') for i, x in enumerate(preview))
    return (f'<div class="h" id="{pid}">' + tl_(f'<span style="color:#5769f7">{RULE}</span>') + tl_(' <b style="color:#5769f7">Create file</b>')
            + tl_(f' {ruta}') + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + prev + tl_(f'  {G}  …</span>')
            + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + tl_(f' Do you want to create <b>{nombre}</b>?', "", f"{pid}-q")
            + tl_('<span style="color:#5769f7"> ❯ 1. Yes</span>', "", f"{pid}-yes")
            + tl_('   2. Yes, allow all edits during this session <span style="color:#666">(shift+tab)</span>')
            + tl_('   3. No, and tell Claude what to do differently <span style="color:#666">(esc)</span>') + '</div>')


# ---------------------------------------------------------------- banner de Claude Code (v2.1.308, la de las corridas)
# Clawd dibujado en SVG con los mismos cuadrantes que el arte del CLI: con glifos de bloque quedaban rayas claras entre filas.
_Q = {" ": "0000", "█": "1111", "▐": "0101", "▌": "1010", "▛": "1110", "▜": "1101", "▝": "0100", "▘": "1000", "▀": "1100", "▄": "0011"}
_ARTE = [" ▐▛███▛█ ", "▝▜██████▀", " ▝▝   ▝▝ "]


def banner(version="2.1.308", ruta="~/Documents/ai-challenge"):
    rects = ""
    for f, linea in enumerate(_ARTE):
        for c, ch in enumerate(linea):
            q = _Q[ch]
            for k, (dx, dy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
                if q[k] == "1":
                    rects += f'<rect x="{2 * c + dx}" y="{2 * f + dy}" width="1.06" height="1.06"/>'
    svg = (f'<svg class="cl-svg" viewBox="0 0 18 6" preserveAspectRatio="none" shape-rendering="crispEdges" fill="#d77757">{rects}</svg>')
    gr = '<span style="color:#666">'
    return (tl_("") + tl_(f'<span class="cl-logo">{svg}</span>{" " * 11}<b>Claude Code</b> {gr}v{version}</span>')
            + tl_(f'{" " * 11}{gr}Opus 5.5 · Claude Pro</span>') + tl_(f'{" " * 11}{gr}{ruta}</span>'))


FE_RUTA = "facturas/FE-0143.html"
BASH = 'echo "FE-0143,2026-10-28,900123456,Clínica Sonríe S.A.S.,…" &gt;&gt; facturas/registro.csv &amp;&amp; tail -n 2 facturas/registro.csv'
TAIL1 = H.escape(REG[-2][:92]) + "…"
TAIL2 = H.escape(REG[-1][:92]) + "…"
CC = lambda t: f'<span class="icode">{t}</span>'


# tabla real del resumen, como la dibuja el CLI (marco continuo: con caracteres de caja quedaban huecos entre filas)
def tabla():
    filas = [("a-sub", "Subtotal", "$2.085.000", False), ("a-iva", "IVA (19 %)", "$396.150", False),
             ("a-ret", "Retención en la fuente (4 %)", "− $83.400", False), ("a-tot", "Total a pagar", "$2.397.750", True)]
    cuerpo = "".join(f'<tr id="{i}"><td>{"<b>" + a + "</b>" if n else a}</td><td>{"<b>" + b + "</b>" if n else b}</td></tr>'
                     for i, a, b, n in filas)
    return ('<div class="tr" id="a-tab"><table class="cct"><thead><tr><th>Concepto</th><th>Valor</th></tr></thead>'
            f'<tbody>{cuerpo}</tbody></table></div>')


TRANS = (banner() + tl_("")
         + tl_(f'<span class="umsg" id="t-umsg">❯ {ASK_A}{ASK_B}</span>', "h", "t-u")
         # 0 · decide usar la skill (texto real)
         + '<div class="h" id="g-tx">' + tl_("") + tl_('● Voy a invocar la skill de facturación para generar la factura a Clínica Sonríe.', "", "t-tx") + '</div>'
         # 1 · la skill se activa sola
         + herramienta("g-sk", "Skill", "facturar", f"{G}Successfully loaded skill</span>")
         # 2 · lee las fuentes y la plantilla
         + herramienta("g-r1", "Read", "empresa.md", f"{G}Read 18 lines</span>")
         + herramienta("g-r2", "Read", "clientes.csv", f"{G}Read 6 lines</span>")
         + herramienta("g-r3", "Read", "tarifas.md", f"{G}Read 23 lines</span>")
         + herramienta("g-r4", "Read", "facturas/registro.csv", f"{G}Read 8 lines</span>")
         + herramienta("g-r5", "Read", ".claude/skills/facturar/plantilla.html", f"{G}Read 138 lines</span>")
         # 3 · escribe la factura (con permiso)
         + '<div class="h" id="g-wr">' + tl_("") + tl_(f'{dot("d-wr")} <b>Write</b>({FE_RUTA})', "", "t-wr1")
         + permiso_write("t-perm", FE_RUTA, "FE-0143.html", FE[:6])
         + tl_(f'  {G}└  Wrote {len(FE)} lines to {FE_RUTA}</span>', "h", "t-wr2") + '</div>'
         # 4 · anota la fila en el registro
         + '<div class="h" id="g-bs">' + tl_("") + tl_(f'{dot("d-bs")} <b>Bash</b>({BASH})', "", "t-bs1")
         + '<div class="h" id="t-bs2">' + tl_(f'  {G}└</span>  {TAIL1}') + tl_(f'     {TAIL2}', "", "t-bs3") + '</div></div>'
         # 5 · resumen (texto real, acortado)
         + '<div class="h" id="g-ans">' + tl_("")
         + tl_(f'● Factura emitida: <b>FE-0143</b> a Clínica Sonríe S.A.S.', "", "a-0") + tl_("")
         + tl_('  - <b>Fecha:</b> 28 de octubre de 2026. <b>Vencimiento:</b> 27 de noviembre de 2026 (plazo de 30 días).', "", "a-1")
         + tl_('  - <b>Ítems:</b>', "", "a-2")
         + tl_('    - Gestión de redes sociales · octubre 2026: 1 mes × $1.800.000 = $1.800.000', "", "a-3")
         + tl_('    - Soporte técnico · 3 horas: 3 × $95.000 = $285.000', "", "a-4")
         + tl_("") + tabla() + tl_("")
         + w(f'  Archivo guardado en {CC(FE_RUTA)} y fila añadida a {CC("facturas/registro.csv")} con estado pendiente. '
             f'El cliente aplica retención según {CC("clientes.csv")}, por eso se descontó el 4 %.', "", "a-5")
         + '</div>'
         # spinner (sigue a la última línea) y caja del prompt
         + f'<div class="h" id="t-spin">{tl_("")}{tl_(spinner("sp", "Calculating… <span class=gr>(esc to interrupt)</span>"))}</div>'
         + '<div id="t-inw">' + tl_("")
         + input_box(f'❯ <span class="tw" id="t-askA">{ASK_A}</span><span class="tw" id="t-askB">{ASK_B}</span><span class="caret"></span>', "t-in")
         + '</div>')
TERM = f'<div class="scr" id="t-scr" style="display:flex">{TRANS}</div>'

# ---------------------------------------------------------------- Finder y Safari
_CH = '<svg width="8" height="5" viewBox="0 0 8 5" fill="none" stroke="#7a7a7a" stroke-width="1.3"><path d="M1 1l3 3 3-3"/></svg>'
_ST = 'fill="none" stroke="#5f5f5f" stroke-width="1.3"'
FD_VISTA = (f'<span class="fdb"><svg width="17" height="17" viewBox="0 0 17 17" {_ST}><rect x="1" y="1" width="6" height="6" rx="1.3"/>'
            '<rect x="10" y="1" width="6" height="6" rx="1.3"/><rect x="1" y="10" width="6" height="6" rx="1.3"/><rect x="10" y="10" width="6" height="6" rx="1.3"/></svg>' + _CH + '</span>')
FD_AGRUPAR = (f'<span class="fdb"><svg width="19" height="17" viewBox="0 0 19 17" {_ST}><rect x="1" y="1" width="4.5" height="4.5" rx="1"/>'
              '<rect x="7.25" y="1" width="4.5" height="4.5" rx="1"/><rect x="13.5" y="1" width="4.5" height="4.5" rx="1"/><path d="M1 8.5h17"/>'
              '<rect x="1" y="11.5" width="4.5" height="4.5" rx="1"/><rect x="7.25" y="11.5" width="4.5" height="4.5" rx="1"/></svg>' + _CH + '</span>')
FD_TAG = (f'<svg width="18" height="17" viewBox="0 0 18 17" {_ST}><path d="M1.5 3.2v4.7l8 7.7 6.6-6.6-7.7-8H3.7a2.2 2.2 0 00-2.2 2.2z"/>'
          '<circle cx="5.2" cy="5.2" r="1.3"/></svg>')
FD_MAS = (f'<svg width="20" height="20" viewBox="0 0 20 20" {_ST}><circle cx="10" cy="10" r="8.3"/>'
          '<circle cx="6.2" cy="10" r="1" fill="#5f5f5f" stroke="none"/><circle cx="10" cy="10" r="1" fill="#5f5f5f" stroke="none"/>'
          '<circle cx="13.8" cy="10" r="1" fill="#5f5f5f" stroke="none"/></svg>')
# documento CSV de Finder (mismo dibujo que HTML_DOC, con la etiqueta del tipo)
CSV_DOC = ('<svg width="64" height="78" viewBox="0 0 64 78"><path d="M3 1h40l18 18v55a3 3 0 01-3 3H3a3 3 0 01-3-3V4a3 3 0 013-3z" fill="#fff" stroke="#cfcfcf" stroke-width="1.5"/>'
           '<path d="M43 1v15a3 3 0 003 3h15" fill="#f1f1f1" stroke="#cfcfcf" stroke-width="1.5"/>'
           '<g stroke="#b9b9b9" stroke-width="1.2"><path d="M12 30h37M12 37h37M12 44h37M12 51h37M24 30v21M37 30v21"/></g>'
           '<text x="31" y="68" text-anchor="middle" font-family="SF" font-weight="700" font-size="9" fill="#8a8a8a">CSV</text></svg>')
FINDER = finder("fd", "facturas", "", finder_iconos("fd-v", [("fd-fe", HTML_DOC, "FE-0143.html"), ("fd-rg", CSV_DOC, "registro.csv")])).replace(
    '<span class="fd-r">', f'<span class="fd-r">{FD_VISTA}{FD_AGRUPAR}{SHARE}{FD_TAG}{FD_MAS}', 1)
# menú contextual real de un ARCHIVO en el Explorer de VS Code ("Reveal in Finder" = #ctx-i2)
CTX = macmenu("ctx", 0, ["Open to the Side|⌃↩", "Open With...|", "Reveal in Finder|⌥⌘R", "Open in Integrated Terminal|", "-",
                         "Select for Compare|", "-", "Open Timeline|", "-", "Cut|⌘X", "Copy|⌘C", "-",
                         "Copy Path|⌥⌘C", "Copy Relative Path|⌥⇧⌘C", "-", "Rename...|↩", "Delete|⌘⌫"])
# captura real (3072 px = 1536 lógicos x2); zonas medidas sobre la imagen, en px lógicos
PAG = ('<div id="fac" class="fac"><img src="assets/fe-0143.png" alt=""/>'
       '<div class="hot" id="h-num" style="left:814px;top:77px;width:307px;height:138px"></div>'
       '<div class="hot" id="h-emp" style="left:415px;top:81px;width:300px;height:110px"></div>'
       '<div class="hot" id="h-cli" style="left:415px;top:269px;width:300px;height:123px"></div>'
       '<div class="hot" id="h-res" style="left:783px;top:269px;width:338px;height:100px"></div>'
       '<div class="hot" id="h-items" style="left:415px;top:419px;width:706px;height:128px"></div>'
       '<div class="hot" id="h-tot" style="left:799px;top:564px;width:322px;height:135px"></div>'
       '<div class="hot" id="h-pago" style="left:415px;top:737px;width:706px;height:100px"></div>'
       '<div class="hot" id="h-card" style="left:358px;top:32px;width:820px;height:941px"></div></div>')
URL = "file:///Users/dayanne/Documents/ai-challenge/facturas/FE-0143.html"

VS = vscode("v", ARBOL, EDITOR, TABS, panel_html=TERM, maxed=True).replace("<em>zsh</em>", "<em>claude</em>")

cuerpo = escena("s", 0, DUR, pantalla("cam",
    f'<div id="mb-c">{menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>'
    + CTX
    + f'<div id="mb-f">{menubar("mf", "Finder", FINDER_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-fd">{FINDER}</div>'
    + f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-sf">{safari("sf", URL, PAG, tinte="#f5f7fa")}</div>'
    + CURSOR("cur")))

CSS = """
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.n0 { padding-left: 4px; } .ex-r.n0.f { padding-left: 22px; } .ex-r.n1 { padding-left: 30px; }
.ex-r .ci { font-size: 16px; }
.ex-r .tws { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ex-sl { color: #8a8a8a; margin: 0 1px; }
.ex-r.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
.ex-r.act { background: #e4e6f1; }
.ic-md { color: #519aba; font-size: 15px !important; }
.ic-csv { flex: none; }
.v-tab { position: relative; }
.v-tab.prev span { font-style: italic; }
.v-tabs-r { margin-left: auto; display: flex; align-items: center; gap: 14px; padding: 0 14px; color: #616161; }
.v-tabs-r .ci { font-size: 15px; }
.ed2 { position: absolute; inset: 0; background: #fff; }
.bc { height: 22px; display: flex; align-items: center; gap: 4px; padding-left: 18px; font-size: 12px; color: #616161; }
.bc .ci { font-size: 12px; } .bc-s { display: inline-flex; padding: 0 1px; color: #8a8a8a; }
.bc-f { display: inline-flex; align-items: center; gap: 5px; }
.ed-view { position: absolute; left: 0; right: 0; top: 22px; bottom: 0; overflow: hidden; }
.mdc { position: absolute; left: 0; top: 0; font-family: var(--mono); font-size: 12px; line-height: 18px; color: #3b3b3b; }
.ml { display: flex; white-space: pre; }
#rg-code { right: 0; }
.ml .t { flex: 1; min-width: 0; overflow: hidden; margin-right: 106px; } .ml .ti { display: inline-block; }
.ml .n { width: 66px; flex: none; padding-right: 26px; text-align: right; color: #6e7681; }
.ml.cur { background: #f3f3f3; }
.ml.cur .n { color: #171184; }
.mm { position: absolute; right: 14px; top: 0; width: 92px; padding-top: 2px; background: #fff; }
.mm i { display: block; height: 2px; background: #c9c9c9; opacity: .8; }
.gr { color: #8a8a8a; }
.dot.ok { color: #2c7a39; } .dot.run { color: #8a8a8a; }
.icode { color: #5769f7; }
.cct { margin-left: 2ch; border-collapse: collapse; border: 1px solid #3b3b3b; font: inherit; line-height: 15px; }
.cct th, .cct td { padding: 0 1ch; text-align: left; font-weight: 400; white-space: pre; }
.cct td:first-child, .cct th:first-child { width: 28ch; border-right: 1px solid #3b3b3b; } .cct td:last-child, .cct th:last-child { width: 12ch; }
.cct th { font-weight: 700; padding-top: 7px; padding-bottom: 7px; border-bottom: 1px solid #3b3b3b; }
.cct tbody tr:first-child td { padding-top: 7px; } .cct tbody tr:last-child td { padding-bottom: 7px; }
.cl-logo { position: relative; display: inline-block; width: 0; height: 15px; vertical-align: top; }
.cl-svg { position: absolute; left: 0; top: 0; width: 9ch; height: 45px; }
.term .w { white-space: pre-wrap; width: 140ch; padding-left: 2ch; text-indent: -2ch; overflow-wrap: anywhere; }
.fac { position: absolute; left: 0; top: 0; width: 1536px; background: #f5f7fa; }
.fac img { width: 1536px; display: block; }
.hot { position: absolute; }
#a-sf .sf-addr { font-size: 12px; }
#ctx { background: #f6f6f6; }
.fdb { display: inline-flex; align-items: center; gap: 5px; }
"""
escribir("06_probar", DUR, cuerpo, css_extra=CSS)
