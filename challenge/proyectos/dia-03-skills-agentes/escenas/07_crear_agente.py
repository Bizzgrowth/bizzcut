import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 07 · Crea tu agente auditor (bloque 7 del guion, 08:00–09:45) · sistema de facturación de Nodo Digital
# VS Code a pantalla completa (misma sesión de 05–06: registro.csv abierto) + Claude Code en el panel de la terminal:
# prompt del auditor (texto del guion) → "Voy a revisar primero…" → Bash (ls) → Read de las fuentes, FE-0143 y la skill
# → permiso → Write(.claude/agents/auditor.md) → resumen real acortado (corrida run3, sin la prueba con general-purpose)
# → aparece .claude/agents/auditor.md → se abre (contenido real) → zooms: encabezado + tools · "Solo lees…" · ## Paso 5.
import html as H
import re

from componentes import *  # noqa: E402,F403

DUR = 67
AQUI = os.path.dirname(os.path.abspath(__file__))
ND = os.path.join(AQUI, "..", "nodo-digital")
AUD = open(os.path.join(ND, ".claude", "agents", "auditor.md"), encoding="utf-8").read().splitlines()
assert len(AUD) == 111
# registro tal como quedó tras la escena 06: inicial (FE-0136 a FE-0142) + FE-0143
REG = open(os.path.join(AQUI, "..", "capturas", "registro_inicial.csv"), encoding="utf-8").read().splitlines()
REG += [l for l in open(os.path.join(ND, "facturas", "registro.csv"), encoding="utf-8").read().splitlines() if l.startswith("FE-0143")]
assert len(REG) == 9
N_FE = len(open(os.path.join(ND, "facturas", "FE-0143.html"), encoding="utf-8").read().splitlines())

# prompt exacto del guion (bloque 7)
ASK1 = "Crea un agente llamado auditor. Antes de enviar una factura, revisa que el número sea el que sigue "
ASK2 = ("y esté dentro de mi resolución, que los datos del cliente coincidan con clientes.csv, que los precios y los impuestos "
        "estén bien según tarifas.md y que no le esté cobrando dos veces lo mismo a un cliente. Solo puede leer, no cambia nada. "
        "Si encuentra un problema, me lo dice claro y corto.")
GRIS = "#8a8a8a"
CI.update({"markdown": "eb1d"})


# ================================================================ editor (Markdown con resaltado de VS Code Light Modern, como en 05)
def md_inline(e):
    e = re.sub(r"`([^`]+)`", r'<span class="m-raw">`\1`</span>', e)
    e = re.sub(r"\*\*([^*]+)\*\*", r'<span class="m-b">**\1**</span>', e)
    return e


def md_lineas(lineas):
    out, front, code = [], 0, False
    for raw in lineas:
        e = H.escape(raw, quote=False)
        if raw == "---" and front < 2:
            front += 1
            out.append(e)
            continue
        if front == 1:
            m = re.match(r"([\w-]+):(.*)", e)
            out.append(f'<span class="m-k">{m.group(1)}</span>:<span class="m-v">{m.group(2)}</span>' if m else e)
            continue
        if raw.startswith("```"):
            code = not code
            out.append(e)
            continue
        if code:
            out.append(e)
            continue
        if raw.startswith("#"):
            out.append(f'<span class="m-h">{e}</span>')
            continue
        m = re.match(r"^(\s*)(- |\d+\. )(.*)$", e)
        if m:
            out.append(f'{m.group(1)}<span class="m-li">{m.group(2)}</span>{md_inline(m.group(3))}')
            continue
        out.append(md_inline(e))
    return out


def editor_md(eid, ruta, lineas, ancho_ch=134, icono=None, plano=False, marcas=None):
    hl = [H.escape(x, quote=False) for x in lineas] if plano else md_lineas(lineas)
    for n, viejo, nuevo in (marcas or []):
        assert viejo in hl[n - 1], (n, viejo, hl[n - 1])
        hl[n - 1] = hl[n - 1].replace(viejo, nuevo, 1)
    filas = "".join(f'<div class="ml{" cur" if i == 0 else ""}" id="{eid}-l{i + 1}"><span class="n">{i + 1}</span><span class="t">{h or " "}</span></div>'
                    for i, h in enumerate(hl))
    mini = ""
    for raw in lineas:
        if plano:
            raw = raw[:ancho_ch]
        k = max(1, -(-len(raw) // ancho_ch))
        for j in range(k):
            largo = min(len(raw) - j * ancho_ch, ancho_ch)
            ind = len(raw) - len(raw.lstrip()) if j == 0 else 0
            col = "m-mh" if raw.startswith("#") else ""
            mini += f'<i class="{col}" style="margin-left:{ind * .6:.1f}px;width:{max(0, largo) * .6:.1f}px"></i>'
    migas = f'<span class="bc-s">{ci("chev-r")}</span>'.join(f"<span>{p}</span>" for p in ruta[:-1])
    migas += (f'<span class="bc-s">{ci("chev-r")}</span>' if len(ruta) > 1 else "") + f'<span class="bc-f">{icono or ci("markdown", "ic-md")}{ruta[-1]}</span>'
    return (f'<div class="ed2" id="{eid}"><div class="bc">{migas}</div>'
            f'<div class="ed-view"><div class="mdc{" nw" if plano else ""}" id="{eid}-code" style="--wch:{ancho_ch}ch">{filas}</div>'
            f'<div class="mm">{mini}</div></div></div>')


# (sin resaltados: como en 05 y 08, el énfasis lo da el zoom de cámara)


# ================================================================ explorador (carpetas compactas como VS Code; tema Seti sin íconos de carpeta)
def fila(fid, cls, icono, nombre, oculto=False):
    return f'<div class="ex-r {cls}{" h" if oculto else ""}" id="{fid}">{icono}<span class="ex-n">{nombre}</span></div>'


def tw(cid, abierta):
    return f'<span class="tw2"><i class="ci" id="{cid}">&#x{CI["chev-d" if abierta else "chev-r"]};</i></span>'


MD_IC = ci("markdown", "ic-md")
HTML_IC = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CSV_IC = f'<i class="ci ic-csv">&#x{CI["file"]};</i>'
SL = '<span class="ex-sl">/</span>'
ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
         '<div class="ex-tree">'
         # antes del Write: .claude solo tiene skills/facturar → VS Code la compacta en una fila
         + fila("x-c0", "d0", tw("x-c0c", False), f".claude{SL}skills{SL}facturar")
         # después del Write: .claude ya tiene dos subcarpetas (agents y skills)
         + fila("x-cl", "d0", tw("x-clc", True), ".claude", True)
         + fila("x-ag", "d1", f'<span class="tw2"><i class="ci" id="x-agr">&#x{CI["chev-r"]};</i><i class="ci h" id="x-agd">&#x{CI["chev-d"]};</i></span>', "agents", True)
         + fila("x-au", "f2", MD_IC, "auditor.md", True)
         + fila("x-sf", "d1", tw("x-sfc", False), f"skills{SL}facturar", True)
         + fila("x-fa", "d0", tw("x-fac", True), "facturas")
         + fila("x-fe", "f1", HTML_IC, "FE-0143.html")
         + fila("x-rg", "f1 act", CSV_IC, "registro.csv")
         + fila("x-cs", "f0", CSV_IC, "clientes.csv")
         + fila("x-em", "f0", MD_IC, "empresa.md")
         + fila("x-ta", "f0", MD_IC, "tarifas.md")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

TABS = (f'<div class="v-tab on" id="tb-rg">{CSV_IC}<span>registro.csv</span><i class="ci tx">&#x{CI["close"]};</i></div>'
        f'<div class="v-tab on prev h" id="tb-au">{MD_IC}<span>auditor.md</span><i class="ci tx">&#x{CI["close"]};</i></div>'
        f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')
EDITOR = (f'<div class="ed-stack">{editor_md("ep", ["facturas", "registro.csv"], REG, icono=CSV_IC, plano=True, ancho_ch=144)}'
          f'<div class="h" id="ed-au-w">{editor_md("ea", [".claude", "agents", "auditor.md"], AUD)}</div></div>')


# ================================================================ Claude Code en la terminal (transcript de run3, acortado y adaptado a Mac)
def w(html, cls="", tid=""):
    """Línea que se ajusta al ancho de la terminal, con sangría colgante (como el CLI)."""
    return tl_(html, ("w " + cls).strip(), tid)


def herramienta(pid, nombre, arg, resultado):
    return (tl_("", "h", f"{pid}-sp")
            + tl_(f'<span class="dot" id="{pid}-d">●</span> <b>{nombre}</b>({arg})', "h", pid)
            + tl_(f'  <span style="color:{GRIS}">└</span>  {resultado}', "h", f"{pid}-r"))


def texto(tid, html):
    return tl_("", "h", f"{tid}-sp") + w(f"● {html}", "h", tid)


def permiso(pid, ruta, archivo, preview):
    """Permiso real de Claude Code al crear un archivo (Create file → Do you want to create X?)."""
    prev = "".join(w(f'<span style="color:{GRIS}">{i + 1:>3}</span> {H.escape(x)}', "pv") for i, x in enumerate(preview))
    return (f'<div class="h" id="{pid}">' + tl_(f'<span style="color:#5769f7">{RULE}</span>') + tl_(' <b style="color:#5769f7">Create file</b>')
            + tl_(f' {ruta}') + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + prev + tl_(f'  <span style="color:{GRIS}">  …</span>')
            + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + tl_(f' Do you want to create <b>{archivo}</b>?', "", f"{pid}-q")
            + tl_('<span style="color:#5769f7"> ❯ 1. Yes</span>', "", f"{pid}-yes")
            + tl_('   2. Yes, allow all edits during this session <span style="color:#666">(shift+tab)</span>')
            + tl_('   3. No, and tell Claude what to do differently <span style="color:#666">(esc)</span>') + "</div>")


RUTA = ".claude/agents/auditor.md"
CC = lambda t: f'<span class="cc-code">{t}</span>'  # noqa: E731
LS_RES = (f".claude  clientes.csv  empresa.md  facturas  tarifas.md\n"
          f'     <span style="color:{GRIS}">… +6 lines (ctrl+o to expand)</span>')
# resumen real de run3, acortado: sin la prueba contra FE-0143 ni el bloque "Para usarlo"; nada inventado
RESUMEN = (f'<div class="h" id="c-res">' + tl_("")
           + w(f'● Listo. Creé el agente en {CC(RUTA)}.', "", "c-res0") + tl_("")
           + w('  <b>Qué hace el auditor</b>', "", "c-res1") + tl_("")
           + w('  - Solo tiene las herramientas Read, Glob y Grep. No puede escribir, editar ni ejecutar comandos.', "b", "c-solo")
           + w('  - Número: verifica que sea el último del registro más uno, sin huecos ni repetidos, dentro del rango FE-0001 a FE-0500 '
               'y con la resolución vigente en la fecha de la factura.', "b", "c-num")
           + w('  - Cliente: compara razón social, NIT con dígito de verificación, contacto, correo, dirección, ciudad, plazo de pago '
               f'y si aplica retención, todo contra {CC("clientes.csv")}.', "b", "c-cli")
           + w('  - Precios e impuestos: cada ítem debe existir en la tabla, al precio de la tabla. Recalcula subtotal, IVA, retención y total, '
               'y exige que coincidan en el HTML y en el registro.', "b", "c-pre")
           + w('  - Duplicados: busca en todo el registro cobros al mismo NIT del mismo servicio mensual y mes, mismo proyecto, '
               'u hosting con periodo solapado, sin importar si la anterior ya está pagada.', "b", "c-dup")
           + w('  - Reporte: una línea de "lista para enviar" si todo está bien. Si no, una lista corta, un problema por línea, '
               'con qué está mal y qué debería ser. Nunca ofrece corregir.', "b", "c-rep")
           + "</div>")
SPIN = tl_("", "h", "c-spb") + tl_(spinner("c-sp", '<span id="c-st1">Thinking…</span><span id="c-st2" class="h">Crafting…</span>'
                                    f' <span style="color:{GRIS}">(esc to interrupt)</span>'), "h", "c-spl")
ENTRADA = (f'<div id="c-in">' + tl_(f'<span style="color:{GRIS}">{RULE}</span>')
           + w(f'❯ <span id="c-ph" style="color:{GRIS}">Try &quot;edit &lt;filepath&gt; to...&quot;</span>'
               f'<span class="tw" id="c-a1">{ASK1}</span><span class="tw" id="c-a2">{ASK2}</span><span class="caret" id="c-k"></span>', "", "c-inl")
           + tl_(f'<span style="color:{GRIS}">{RULE}</span>') + tl_(f'  <span style="color:#666">? for shortcuts</span>') + "</div>")
# banner de Claude Code igual que en 08: Clawd en SVG (crispEdges, celdas pegadas); el arte de bloques dejaba rayas blancas con zoom
BANNER = ('<div class="cc-ban">' + clawd("c-clawd", 6, eyes="#f8f8f8") + '<div>'
          + tl_('<b>Claude Code</b> <span style="color:#666">v2.1.308</span>')
          + tl_('<span style="color:#666">Opus 5.5 · Claude Pro</span>')
          + tl_('<span style="color:#666">~/Documents/ai-challenge</span>') + '</div></div>')
TRANSCRIPT = (f'<div class="cc-flow" id="c-flow">{BANNER}'
              + tl_("", "h", "c-ub") + w(f"❯ {ASK1}{ASK2}", "umsg h", "c-u")
              + texto("c-x1", "Voy a revisar primero cómo está organizado el proyecto (clientes, tarifas, empresa, facturas y la skill "
                              "de facturar) para que el agente sepa exactamente qué verificar.")
              + herramienta("c-b1", "Bash", "ls -A; ls -R .claude; ls facturas", LS_RES)
              + herramienta("c-r1", "Read", "clientes.csv", "Read 6 lines")
              + herramienta("c-r2", "Read", "empresa.md", "Read 18 lines")
              + herramienta("c-r3", "Read", "tarifas.md", "Read 23 lines")
              + herramienta("c-r4", "Read", "facturas/registro.csv", f"Read {len(REG)} lines")
              + herramienta("c-r5", "Read", "facturas/FE-0143.html", f"Read {N_FE} lines")
              + herramienta("c-g1", "Search", 'pattern: ".claude/**/*"', "Found 2 files")
              + herramienta("c-r6", "Read", ".claude/skills/facturar/SKILL.md", "Read 91 lines")
              + herramienta("c-wr", "Write", RUTA, f"Wrote {len(AUD)} lines to {RUTA}")
              + permiso("c-p1", RUTA, "auditor.md", AUD[:6])
              + RESUMEN + SPIN + tl_("") + ENTRADA + "</div>")

CSS = """
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.d0 { padding-left: 4px; } .ex-r.d1 { padding-left: 12px; }
.ex-r.f0 { padding-left: 22px; } .ex-r.f1 { padding-left: 30px; } .ex-r.f2 { padding-left: 38px; }
.ex-r .ci { font-size: 16px; }
.ex-r .tw2 { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ex-sl { color: #8a8a8a; margin: 0 1px; }
.ex-r.act { background: #e4e6f1; }
.ex-r.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
.ic-md { color: #519aba; font-size: 15px !important; }
.ic-csv { color: #8dc149; font-size: 15px !important; }
.v-tab { position: relative; }
.v-tab.prev span { font-style: italic; }
.v-tab.off { background: #f8f8f8; box-shadow: none; height: 35px; color: #6f6f6f; }
.v-tab.off .tx { visibility: hidden; }
.v-tabs-r { margin-left: auto; display: flex; align-items: center; gap: 14px; padding: 0 14px; color: #616161; }
.v-tabs-r .ci { font-size: 15px; }
.ed2 { position: absolute; inset: 0; background: #fff; }
.bc { height: 22px; display: flex; align-items: center; gap: 2px; padding-left: 18px; font-size: 12px; color: #616161; }
.bc .ci { font-size: 12px; } .bc-s { display: inline-flex; padding: 0 1px; color: #8a8a8a; }
.bc-f { display: inline-flex; align-items: center; gap: 5px; }
.ed-view { position: absolute; left: 0; right: 0; top: 22px; bottom: 0; overflow: hidden; }
.mdc { position: absolute; left: 0; top: 0; font-family: var(--mono); font-size: 12px; line-height: 18px; color: #3b3b3b; }
.ml { display: flex; }
.ml .n { width: 66px; flex: none; padding-right: 26px; text-align: right; color: #6e7681; }
.ml.cur .n { color: #171184; }
.ml .t { width: var(--wch); white-space: pre-wrap; overflow-wrap: anywhere; }
.mdc.nw .ml .t { white-space: pre; overflow: hidden; }
.m-h { color: #800000; font-weight: 700; } .m-b { color: #000080; font-weight: 700; } .m-raw { color: #800000; }
.m-li { color: #0451a5; } .m-k { color: #800000; } .m-v { color: #0000ff; }
.mk { border-radius: 3px; padding: 1px 2px; margin: 0 -2px; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.mm { position: absolute; right: 14px; top: 0; width: 92px; padding-top: 2px; }
.mm i { display: block; height: 2px; background: #c9c9c9; opacity: .8; }
.mm i.m-mh { background: #b46a6a; }
.term .w { white-space: pre-wrap; width: 126ch; padding-left: 2ch; text-indent: -2ch; overflow-wrap: anywhere; }
.term .w.b { padding-left: 4ch; text-indent: -4ch; }
#c-res .w { width: 104ch; }
#c-solo { border-radius: 3px; }
.term .w.pv { padding-left: 6ch; text-indent: -6ch; }
.term .umsg { background: #ececec; }
.cc-flow { position: relative; }
.cc-ban { display: flex; align-items: center; gap: 14px; padding: 4px 0 2px 2px; }
.cc-ban .clawd { flex: none; }
.dot { color: #8a8a8a; } .dot.ok { color: #2c7a39; }
.cc-code { color: #5769f7; }
#v7-str { display: flex; gap: 22px; }
"""

cuerpo = escena("s7", 0, DUR, pantalla("cam7",
    menubar("m7", "Code", VSCODE_MENUS, fecha="mié 28 oct", hora="10:17")
    + f'<div class="app">{vscode("v7", ARBOL, EDITOR, TABS, panel_html=TRANSCRIPT, panel_h=560)}</div>'
    + CURSOR("cur7")))
cuerpo = cuerpo.replace('<span class="st-r" id="v7-str"></span>',
                        '<span class="st-r" id="v7-str"><span>Ln 1, Col 1</span><span>Spaces: 2</span><span>UTF-8</span><span>LF</span>'
                        '<span id="v7-lang1">Plain Text</span><span id="v7-lang2" class="h">{ } Markdown</span></span>')
escribir("07_crear_agente", DUR, cuerpo, CSS)
