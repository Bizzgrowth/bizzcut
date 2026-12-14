import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 05 · Crea tu primera skill (bloque 5 del guion, 04:15–06:30) · sistema de facturación de Nodo Digital
# VS Code a pantalla completa (carpeta AI-CHALLENGE con facturas/registro.csv abierto) + Claude Code en el panel de la terminal:
# prompt de la skill → "Voy a revisar…" → Read clientes/empresa/tarifas/registro → permiso → Write SKILL.md → permiso → Write plantilla.html
# → resumen real (acortado) → aparece .claude/skills/facturar en el explorador → SKILL.md (versión FINAL de nodo-digital/) en el editor
# → zoom sostenido a name/description → recorrido por ## Paso 1 … ## Paso 8 (zoom a Paso 4 · Calcular) → calma.
import html as H
import re

from componentes import *  # noqa: E402,F403

DUR = 90
AQUI = os.path.dirname(os.path.abspath(__file__))
ND = os.path.join(AQUI, "..", "nodo-digital")
SK_DIR = os.path.join(ND, ".claude", "skills", "facturar")
SKILL = open(os.path.join(SK_DIR, "SKILL.md"), encoding="utf-8").read().splitlines()
# Adaptación a Mac (MAPA.md): la línea del Paso 7 que nombraba el comando de PowerShell muestra el equivalente de Mac.
SKILL = [x.replace('con `Add-Content -Encoding utf8 -NoNewline` escribiendo la fila seguida de "`n", o con Edit',
                   'con `echo "<fila>" >> facturas/registro.csv` o con Edit') for x in SKILL]
assert len(SKILL) == 91
REGISTRO = open(os.path.join(AQUI, "..", "capturas", "registro_inicial.csv"), encoding="utf-8").read().splitlines()
PLANTILLA = open(os.path.join(SK_DIR, "plantilla.html"), encoding="utf-8").read().splitlines()

# prompt exacto del guion (bloque 5)
ASK1 = "Crea una skill llamada facturar. Cuando te pida facturarle a un cliente, toma sus datos de clientes.csv, "
ASK2 = ("los precios y las reglas de tarifas.md y los datos de mi empresa de empresa.md. Usa el número de factura que sigue, "
        "calcula el IVA, la retención y el total a pagar, y guarda la factura como una página profesional en la carpeta facturas. "
        "Al final, anótala en el registro.")
GRIS = "#8a8a8a"
CI.update({"markdown": "eb1d", "folder": "ea83"})


# ================================================================ editor (Markdown con resaltado de VS Code Light Modern)
def md_inline(e):
    e = re.sub(r"`([^`]+)`", r'<span class="m-raw">`\1`</span>', e)
    e = re.sub(r"\*\*([^*]+)\*\*", r'<span class="m-b">**\1**</span>', e)
    return e


def md_lineas(lineas):
    out, front = [], 0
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
        if raw.startswith("#"):
            out.append(f'<span class="m-h">{e}</span>')
            continue
        m = re.match(r"^(\s*)(- |\d+\. )(.*)$", e)
        if m:
            out.append(f'{m.group(1)}<span class="m-li">{m.group(2)}</span>{md_inline(m.group(3))}')
            continue
        out.append(md_inline(e))
    return out


def editor_md(eid, ruta, lineas, ancho_ch=144, icono=None, plano=False):
    """Editor de VS Code con un .md abierto: migas de pan, números de línea, ajuste de línea (por defecto en Markdown) y minimapa.
    plano=True: texto sin resaltado ni ajuste de línea (p. ej. un .csv). Líneas #<eid>-l<n> (n desde 1); contenido desplazable #<eid>-code."""
    hl = [H.escape(x, quote=False) for x in lineas] if plano else md_lineas(lineas)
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




# ================================================================ explorador con carpetas compactas (como VS Code, tema Seti: sin íconos de carpeta)
def fila(fid, nivel, icono, nombre, extra=""):
    return f'<div class="ex-r n{nivel}{extra}" id="{fid}">{icono}<span class="ex-n">{nombre}</span></div>'


MD_IC = ci("markdown", "ic-md")
HTML_IC = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CSV_IC = f'<i class="ci ic-csv">&#x{CI["file"]};</i>'
TW_D = f'<span class="tw2"><i class="ci">&#x{CI["chev-d"]};</i></span>'
CARPETA_SKILL = '.claude<span class="ex-sl">/</span>skills<span class="ex-sl">/</span>facturar'
ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
         '<div class="ex-tree">'
         + fila("x-dir", 0, f'<span class="tw2"><i class="ci" id="x-chr">&#x{CI["chev-r"]};</i><i class="ci h" id="x-chd">&#x{CI["chev-d"]};</i></span>', CARPETA_SKILL, " h")
         + '<div class="ex-kids h" id="x-kids">'
         + fila("x-pl", 1, HTML_IC, "plantilla.html") + fila("x-sk", 1, MD_IC, "SKILL.md")
         + '</div>'
         + fila("x-fa", 0, TW_D, "facturas")
         + fila("x-rg", 1, CSV_IC, "registro.csv", " act")
         + fila("x-cl", 0, CSV_IC, "clientes.csv", " f")
         + fila("x-em", 0, MD_IC, "empresa.md", " f")
         + fila("x-ta", 0, MD_IC, "tarifas.md", " f")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

TABS = (f'<div class="v-tab on" id="tb-rg">{CSV_IC}<span>registro.csv</span><i class="ci tx">&#x{CI["close"]};</i></div>'
        f'<div class="v-tab on prev h" id="tb-sk">{MD_IC}<span>SKILL.md</span><i class="ci tx">&#x{CI["close"]};</i></div>'
        f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')
EDITOR = (f'<div class="ed-stack">{editor_md("ep", ["facturas", "registro.csv"], REGISTRO, icono=CSV_IC, plano=True)}'
          f'<div class="h" id="ed-sk-w">{editor_md("es", [".claude", "skills", "facturar", "SKILL.md"], SKILL, ancho_ch=96)}</div></div>')


# ================================================================ Claude Code en la terminal (transcript de run1, adaptado a Mac)
def w(html, cls="", tid=""):
    """Línea que se ajusta al ancho de la terminal, con sangría colgante de 2 columnas (como el CLI)."""
    return tl_(html, ("w " + cls).strip(), tid)


def herramienta(pid, nombre, arg, resultado):
    return (tl_("", "h", f"{pid}-sp")
            + tl_(f'<span class="dot" id="{pid}-d">●</span> <b>{nombre}</b>({arg})', "h", pid)
            + tl_(f'  <span style="color:{GRIS}">└</span>  {resultado}', "h", f"{pid}-r"))


def texto(tid, html):
    """Texto de Claude entre herramientas (● blanco + párrafo)."""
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


RUTA_SK = ".claude/skills/facturar/SKILL.md"
RUTA_PL = ".claude/skills/facturar/plantilla.html"
CC = lambda t: f'<span class="cc-code">{t}</span>'
# resumen real de run1, acortado (se quitan detalles y la lista de decisiones; nada inventado)
RESUMEN = (f'<div class="h" id="c-res">' + tl_("")
           + w(f'● Listo. Creé la skill {CC("facturar")} en la carpeta {CC(".claude/skills/facturar/")} del proyecto, con dos archivos:', "", "c-res0") + tl_("")
           + w(f'  - <b>SKILL.md</b> con el flujo completo: leer {CC("empresa.md")}, {CC("clientes.csv")}, {CC("tarifas.md")} y el registro; '
               'calcular subtotal, IVA del 19 %, retención del 4 % solo si el cliente la aplica, total a pagar y vencimiento; '
               f'tomar el consecutivo que sigue (hoy sería FE-0143); guardar {CC("facturas/&lt;numero&gt;.html")}; y anotar la fila en {CC("facturas/registro.csv")}.', "", "c-res1")
           + w('  - <b>plantilla.html</b>, una factura autocontenida y lista para imprimir en A4, con encabezado de la empresa, datos del cliente, '
               'resolución DIAN, tabla de ítems, bloque de totales, instrucciones de pago y pie de página.', "", "c-res2") + tl_("")
           + w('  Para usarla basta con algo como "factúrale a Café Origen el mantenimiento de octubre".', "", "c-res3")
           + "</div>")
SPIN = tl_("", "h", "c-spb") + tl_(spinner("c-sp", '<span id="c-st1">Thinking…</span><span id="c-st2" class="h">Crafting…</span>'
                                    f' <span style="color:{GRIS}">(esc to interrupt)</span>'), "h", "c-spl")
ENTRADA = (f'<div id="c-in">' + tl_(f'<span style="color:{GRIS}">{RULE}</span>')
           + w(f'❯ <span id="c-ph" style="color:{GRIS}">Try &quot;edit &lt;filepath&gt; to...&quot;</span>'
               f'<span class="tw" id="c-a1">{ASK1}</span><span class="tw" id="c-a2">{ASK2}</span><span class="caret" id="c-k"></span>', "", "c-inl")
           + tl_(f'<span style="color:{GRIS}">{RULE}</span>') + tl_(f'  <span style="color:#666">? for shortcuts</span>') + "</div>")
TRANSCRIPT = (f'<div class="cc-flow" id="c-flow">{banner_claude(version="2.1.308")}'
              + tl_("", "h", "c-ub") + w(f"❯ {ASK1}{ASK2}", "umsg h", "c-u")
              + texto("c-x1", f'Voy a revisar los archivos del proyecto ({CC("clientes.csv")}, {CC("tarifas.md")}, {CC("empresa.md")}, '
                              f'carpeta facturas y registro) y luego crearé la skill {CC("facturar")}.')
              + herramienta("c-r1", "Read", "clientes.csv", "Read 6 lines")
              + herramienta("c-r2", "Read", "empresa.md", "Read 18 lines")
              + herramienta("c-r3", "Read", "tarifas.md", "Read 23 lines")
              + herramienta("c-r4", "Read", "facturas/registro.csv", "Read 8 lines")
              + texto("c-x2", "Ahora creo la skill con sus instrucciones y una plantilla HTML profesional.")
              + herramienta("c-t2", "Write", RUTA_SK, f"Wrote 91 lines to {RUTA_SK}")
              + permiso("c-p1", RUTA_SK, "SKILL.md", SKILL[:6])
              + herramienta("c-t3", "Write", RUTA_PL, f"Wrote 138 lines to {RUTA_PL}")
              + permiso("c-p2", RUTA_PL, "plantilla.html", PLANTILLA[:6])
              + RESUMEN + SPIN + tl_("") + ENTRADA + "</div>")

CSS = """
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.n0 { padding-left: 4px; } .ex-r.n0.f { padding-left: 22px; } .ex-r.n1 { padding-left: 30px; }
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
.mm { position: absolute; right: 14px; top: 0; width: 92px; padding-top: 2px; }
.mm i { display: block; height: 2px; background: #c9c9c9; opacity: .8; }
.mm i.m-mh { background: #b46a6a; }
.term .w { white-space: pre-wrap; width: 126ch; padding-left: 2ch; text-indent: -2ch; overflow-wrap: anywhere; }
.term .w.pv { padding-left: 6ch; text-indent: -6ch; }
.term .umsg { background: #ececec; }
.cc-flow { position: relative; }
.dot { color: #8a8a8a; } .dot.ok { color: #2c7a39; }
.cc-code { color: #5769f7; }
.term span[style*="d77757"] { text-shadow: .5px 0 0 #d77757, -.5px 0 0 #d77757; }   /* Clawd del banner sin rayas entre bloques */
#v5-str { display: flex; gap: 22px; }
"""

cuerpo = escena("s5", 0, DUR, pantalla("cam5",
    menubar("m5", "Code", VSCODE_MENUS, fecha="mié 28 oct", hora="10:12")
    + f'<div class="app">{vscode("v5", ARBOL, EDITOR, TABS, panel_html=TRANSCRIPT, panel_h=560)}</div>'
    + CURSOR("cur5")))
cuerpo = cuerpo.replace('<span class="st-r" id="v5-str"></span>',
                        '<span class="st-r" id="v5-str"><span>Ln 1, Col 1</span><span>Spaces: 2</span><span>UTF-8</span><span>LF</span>'
                        '<span id="v5-lang1">Plain Text</span><span id="v5-lang2" class="h">{ } Markdown</span></span>')
escribir("05_crear_skill", DUR, cuerpo, CSS)
