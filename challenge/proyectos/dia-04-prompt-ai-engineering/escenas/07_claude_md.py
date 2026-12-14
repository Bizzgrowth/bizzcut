import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 07 · AI engineering: que lo recuerde siempre (bloque 7 del guion, 1.ª mitad, 08:20–09:50) · Nodo Digital
# VS Code a pantalla completa, MISMA sesión de Claude Code que en 05 (el transcript termina en el resumen de la propuesta):
# la terminal sube al pedido largo de 05 (lo que habría que repetir) → baja → se escribe el prompt del CLAUDE.md
# (texto exacto del guion) → spinner → Write(CLAUDE.md) con permiso → "Wrote 51 lines" → aparece CLAUDE.md en el explorador
# → resumen real de run3 (acortado) → clic en CLAUDE.md → se cierra el panel → zooms en el orden de la narración:
# vista general · ## Quiénes somos · ## Qué vendemos · ## Cómo escribimos (estructura 1–7) · ## Reglas (sostenido) → calma.
import html as H
import re

from componentes import *  # noqa: E402,F403

DUR = 92
FECHA, HORA = "vie 30 oct", "10:30"
AQUI = os.path.dirname(os.path.abspath(__file__))
ND = os.path.join(AQUI, "..", "nodo-digital")
CMD = open(os.path.join(ND, "CLAUDE.md"), encoding="utf-8").read().splitlines()
assert len(CMD) == 51
PROP = open(os.path.join(ND, "propuestas", "propuesta_casa_marea.html"), encoding="utf-8").read().splitlines()
assert len(PROP) == 255

# prompt exacto del guion (bloque 7), en dos párrafos (Shift+Enter entre ellos)
ASK1 = ("Crea el CLAUDE.md de este proyecto con lo que necesitas saber siempre para escribir propuestas de Nodo Digital: "
        "quiénes somos según empresa.md, qué vendemos según tarifas.md y cómo escribimos según propuesta_ejemplo.md.")
ASK2 = ("Agrega estas reglas: los precios salen solo de tarifas.md, en pesos colombianos y con el IVA aparte; "
        "nunca ofrezcas servicios que no vendemos; y si te falta información, pregunta antes de escribir.")

# lo que ya estaba en la sesión (escena 05): pedido completo, respuesta en una línea
PEDIDO = ["Eres el director comercial de Nodo Digital.",
          "Lee notas_reunion.md: son las notas de nuestra llamada con Casa Marea Hotel Boutique, un hotel en Cartagena "
          "que quiere recibir reservas directas y depender menos de Booking.",
          "Escribe la propuesta comercial para Valentina Ríos, su gerente general.",
          "Sigue la estructura y el tono de propuesta_ejemplo.md, usa los datos de empresa.md y guárdala como una página "
          "profesional con nuestra marca en la carpeta propuestas.",
          "Usa solo los servicios y los precios de tarifas.md, en pesos colombianos y con el IVA aparte, "
          "y no prometas nada que no esté en las notas.",
          "Si te falta información, pregúntame antes de escribir."]
RESP = ("1: la b, el motor de reservas lo contrata el hotel aparte. 2: inclúyelo como opcional. "
        "3: diseño sobrio con nuestro nombre en texto, azul petróleo y arena. Lo demás, como propones.")

G = '<span class="gr">'
CC = lambda t: f'<span class="icode">{t}</span>'  # noqa: E731
CI.update({"markdown": "eb1d"})


def w(html, ind=2, cls="", tid=""):
    """Línea con ajuste al ancho de la terminal y sangría colgante de `ind` columnas (como el CLI)."""
    i = f' id="{tid}"' if tid else ""
    return f'<div class="tr w {cls}"{i} style="padding-left:{ind}ch;text-indent:-{ind}ch">{html}</div>'


def dot(i, ok=False):
    return f'<span class="dot {"ok" if ok else "run"}" id="{i}">●</span>'


# ================================================================ explorador (árbol real; CLAUDE.md aparece tras el Write)
MD_IC = ci("markdown", "ic-md")
HTML_IC = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CHEV_D = f'<span class="tws">{ci("chev-d")}</span>'


def fila(fid, nivel, icono, nombre, extra="", oculto=False):
    oc = ' style="display:none"' if oculto else ""
    return f'<div class="ex-r n{nivel}{extra}" id="{fid}"{oc}>{icono}<span class="ex-n">{nombre}</span></div>'


ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
         '<div class="ex-tree">'
         + fila("x-pd", 0, CHEV_D, "propuestas")
         + fila("x-pc", 1, HTML_IC, "propuesta_casa_marea.html")
         + fila("x-cm", 0, MD_IC, "CLAUDE.md", " f", oculto=True)
         + fila("x-em", 0, MD_IC, "empresa.md", " f")
         + fila("x-no", 0, MD_IC, "notas_reunion.md", " f")
         + fila("x-pe", 0, MD_IC, "propuesta_ejemplo.md", " f")
         + fila("x-ta", 0, MD_IC, "tarifas.md", " f")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')


# ================================================================ editor: CLAUDE.md con el resaltado Markdown de VS Code Light Modern
def md_inline(e):
    e = re.sub(r"`([^`]+)`", r'<span class="m-raw">`\1`</span>', e)
    e = re.sub(r"\*\*([^*]+)\*\*", r'<span class="m-b">**\1**</span>', e)
    return e


def md_lineas(lineas):
    out = []
    for raw in lineas:
        e = H.escape(raw, quote=False)
        if raw.startswith("#"):
            out.append(f'<span class="m-h">{md_inline(e)}</span>')
            continue
        m = re.match(r"^(\s*)(- |\d+\. )(.*)$", e)
        if m:
            out.append(f'{m.group(1)}<span class="m-li">{m.group(2)}</span>{md_inline(m.group(3))}')
            continue
        out.append(md_inline(e))
    return out


CARETS = (1, 5, 11, 17, 30)   # encabezados: título · Reglas · Quiénes somos · Qué vendemos · Cómo escribimos


def editor_md(eid, ruta, lineas, ancho_ch=134):
    hl = md_lineas(lineas)
    # caret de VS Code (oculto) al inicio de los encabezados que se recorren; la línea 1 empieza con el caret y el resaltado
    car = lambda n: f'<span class="ecar{"" if n == 1 else " h"}" id="{eid}-c{n}"></span>' if n in CARETS else ""  # noqa: E731
    filas = "".join(f'<div class="ml{" cur cl" if i == 0 else ""}" id="{eid}-l{i + 1}"><span class="n">{i + 1}</span>'
                    f'<span class="t">{car(i + 1)}{h or " "}</span></div>' for i, h in enumerate(hl))
    mini = ""
    for raw in lineas:
        k = max(1, -(-len(raw) // ancho_ch))
        for j in range(k):
            largo = min(len(raw) - j * ancho_ch, ancho_ch)
            ind = len(raw) - len(raw.lstrip()) if j == 0 else 0
            col = "m-mh" if raw.startswith("#") else ""
            mini += f'<i class="{col}" style="margin-left:{ind * .6:.1f}px;width:{max(0, largo) * .6:.1f}px"></i>'
    migas = f'<span class="bc-f">{MD_IC}{ruta[-1]}</span>'
    return (f'<div class="ed2" id="{eid}"><div class="bc">{migas}</div>'
            f'<div class="ed-view"><div class="mdc" id="{eid}-code" style="--wch:{ancho_ch}ch"><div class="fbox" id="{eid}-box"></div>{filas}</div>'
            f'<div class="mm">{mini}</div></div></div>')


TABS = (f'<div class="v-tab on prev" id="tb-cm">{MD_IC}<span>CLAUDE.md</span><i class="ci tx">&#x{CI["close"]};</i></div>'
        f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')
WRAPCOL = 80   # como en 04: "editor.wordWrap": "wordWrapColumn", "editor.wordWrapColumn": 80 (número solo en el 1.er renglón)
EDITOR = editor_md("ec", ["CLAUDE.md"], CMD, ancho_ch=WRAPCOL)


# ================================================================ Claude Code (banner con Clawd en SVG, como en 05)
_Q = {" ": "0000", "█": "1111", "▐": "0101", "▌": "1010", "▛": "1110", "▜": "1101", "▝": "0100", "▘": "1000", "▀": "1100", "▄": "0011"}
_ARTE = [" ▐▛███▛█ ", "▝▜██████▀", " ▝▝   ▝▝ "]


def banner(version="2.1.314", ruta="~/Documents/ai-challenge"):
    rects = ""
    for f, linea in enumerate(_ARTE):
        for c, ch in enumerate(linea):
            q = _Q[ch]
            for k, (dx, dy) in enumerate(((0, 0), (1, 0), (0, 1), (1, 1))):
                if q[k] == "1":
                    rects += f'<rect x="{2 * c + dx}" y="{2 * f + dy}" width="1.06" height="1.06"/>'
    svg = f'<svg class="cl-svg" viewBox="0 0 18 6" preserveAspectRatio="none" shape-rendering="crispEdges" fill="#d77757">{rects}</svg>'
    gr = '<span style="color:#666">'
    return (tl_("") + tl_(f'<span class="cl-logo">{svg}</span>{" " * 11}<b>Claude Code</b> {gr}v{version}</span>')
            + tl_(f'{" " * 11}{gr}Opus 5.5 · Claude Pro</span>') + tl_(f'{" " * 11}{gr}{ruta}</span>'))


def herramienta_hecha(nombre, arg, resultado):
    return tl_("") + tl_(f'{dot("", True)} <b>{nombre}</b>({arg})') + tl_(f'  {G}└  {resultado}</span>')


def permiso_write(pid, ruta, nombre, preview):
    prev = "".join(w(f'  {G}{i + 1:>3}</span> {H.escape(x)}', 6) for i, x in enumerate(preview))   # se ajusta como en el CLI
    return (f'<div class="h" id="{pid}">' + tl_(f'<span style="color:#5769f7">{RULE}</span>') + tl_(' <b style="color:#5769f7">Create file</b>')
            + tl_(f' {ruta}') + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + prev + tl_(f'  {G}  …</span>')
            + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + tl_(f' Do you want to create <b>{nombre}</b>?', "", f"{pid}-q")
            + tl_('<span style="color:#5769f7"> ❯ 1. Yes</span>', "", f"{pid}-yes")
            + tl_('   2. Yes, allow all edits during this session <span style="color:#666">(shift+tab)</span>')
            + tl_('   3. No, and tell Claude what to do differently <span style="color:#666">(esc)</span>') + '</div>')


# ---------------------------------------------------------------- historial de la sesión (escena 05, ya en pantalla al empezar)
HIST_PEDIDO = (f'<div id="u1">{tl_("")}'
               + "".join(w(("❯ " if k == 0 else "  ") + H.escape(t), 2, "um") for k, t in enumerate(PEDIDO)) + '</div>')
HIST_LECTURAS = (herramienta_hecha("Read", "notas_reunion.md", "Read 32 lines") + herramienta_hecha("Read", "tarifas.md", "Read 23 lines")
                 + herramienta_hecha("Read", "empresa.md", "Read 18 lines") + herramienta_hecha("Read", "propuesta_ejemplo.md", "Read 38 lines"))
HIST_PREGUNTAS = (tl_("")
                  + w('● Leí los cuatro archivos. Antes de escribir necesito que me resuelvas algunas cosas. '
                      'Algunas cambian el alcance y el precio.', 2)
                  + tl_("") + tl_('  <b>Lo que me bloquea</b>') + tl_("")
                  + w(f'  1. <b>La web y las reservas directas.</b> Valentina pide una web nueva con botón de reservas directas. '
                      f'En {CC("tarifas.md")} el único servicio de construcción es <b>Diseño de landing page (LP), $2.500.000</b>. '
                      'No hay sitio completo ni motor de reservas. ¿Cómo lo planteo?', 5)
                  + w('     - a) Landing page (LP) donde el botón "Reservar" lleve a WhatsApp o a un formulario de solicitud.', 10)
                  + w('     - b) Landing page (LP) que enlace a un motor de reservas que el hotel contrate aparte.', 10)
                  + w('     - c) Otra opción, o un servicio con precio que no está en tarifas. En ese caso necesito el precio.', 10)
                  + tl_("")
                  + w('  2. <b>Hosting y dominio.</b> En las notas quedó pendiente quién se los maneja hoy. ¿Incluyo '
                      '<b>Hosting y dominio (HD), $650.000 al año</b> como línea en la inversión, como opcional, '
                      'o lo dejo fuera hasta confirmarlo?', 5)
                  + tl_("")
                  + w('  3. <b>Marca.</b> En la carpeta no hay logo, colores ni tipografía de Nodo Digital. ¿Me pasas el logo y los colores, '
                      'o armo un diseño sobrio con el nombre en texto y una paleta neutra?', 5)
                  + tl_("") + w('  Con las respuestas a 1, 2 y 3 ya puedo escribir.', 2))
RUTA05 = "propuestas/propuesta_casa_marea.html"


def tabla05():
    filas = [("Pago único: diseño de landing page", "$2.500.000", "$475.000", "$2.975.000"),
             ("Mensual: mantenimiento de la web + Instagram", "$3.000.000", "$570.000", "$3.570.000 al mes"),
             ("Opcional: hosting y dominio", "$650.000 al año", "$123.500", "$773.500 al año")]
    cuerpo = "".join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in filas)
    return ('<div class="tr"><table class="cct"><thead><tr><th>Concepto</th><th>Antes de IVA</th><th>IVA 19 %</th><th>Total</th></tr></thead>'
            f'<tbody>{cuerpo}</tbody></table></div>')


HIST_FINAL = (tl_("") + w("❯ " + H.escape(RESP), 2, "um")
              + tl_("") + tl_(f'{dot("", True)} <b>Write</b>({RUTA05})') + tl_(f'  {G}└  Wrote {len(PROP)} lines to {RUTA05}</span>')
              + tl_("")
              + w(f'● Escribí la propuesta para Valentina y la guardé en <b>{CC(RUTA05)}</b>. Es un HTML de una sola página con un diseño sobrio '
                  'en azul petróleo y arena, y "Nodo Digital" en texto como marca. '
                  f'Sigue las 7 secciones de {CC("propuesta_ejemplo.md")}, con el mismo tono cercano y sin tecnicismos.', 2)
              + tl_("") + w(f'  <b>Inversión</b> (los precios son los de {CC("tarifas.md")}, en pesos y con el IVA aparte):', 2)
              + tl_("") + tabla05() + tl_("")
              + w('  - <b>Reservas:</b> el botón "Reservar" se conecta al motor de reservas que contrate el hotel. '
                  'En "No incluye" quedó claro que ese motor lo paga el hotel aparte.', 4)
              + w('  - <b>Hosting y dominio:</b> aparece como opcional.', 4)
              + w('  - <b>Sin promesas extra:</b> no hay cifras de ahorro en comisiones ni resultados garantizados.', 4, "", "h-fin"))

# ---------------------------------------------------------------- lo nuevo de esta escena (run3)
U3 = (f'<div class="h" id="u3">{tl_("")}' + w("❯ " + H.escape(ASK1), 2, "um", "u3-1") + w("  " + H.escape(ASK2), 2, "um", "u3-2") + '</div>')
ESCRIBE = ('<div class="h" id="g-wr">' + tl_("") + tl_(f'{dot("wr-d")} <b>Write</b>(CLAUDE.md)', "", "wr-1")
           + permiso_write("perm", "CLAUDE.md", "CLAUDE.md", CMD[:6])
           + tl_(f'  {G}└  Wrote {len(CMD)} lines to CLAUDE.md</span>', "h", "wr-2") + '</div>')
# resumen real de run3, acortado: sin "Lo que agregué por mi cuenta" y sin detalles entre paréntesis; nada inventado
RESUMEN = ('<div class="h" id="res">' + tl_("")
           + w(f'● Creé {CC("CLAUDE.md")} en la raíz del proyecto. Se carga solo en cada sesión y tiene estas partes:', 2, "", "r-0")
           + tl_("")
           + w(f'  - <b>Reglas:</b> las tres que pediste (precios solo de {CC("tarifas.md")} en pesos y con IVA aparte, nunca ofrecer '
               'servicios que no vendemos, preguntar antes de escribir si falta información). Agregué una cuarta: no prometer nada '
               'que no esté en las notas de la reunión.', 4, "", "r-1")
           + w(f'  - <b>Quiénes somos:</b> razón social, NIT, dirección, contacto y datos de pago, tomados de {CC("empresa.md")}.', 4, "", "r-2")
           + w(f'  - <b>Qué vendemos:</b> los 5 servicios de {CC("tarifas.md")} con su código y cómo se cobra cada uno.', 4, "", "r-3")
           + w('  - <b>Cómo escribimos:</b> el tono, el encabezado, las 7 secciones en orden y las condiciones por defecto.', 4, "", "r-4")
           + w(f'  - <b>Formato de entrega:</b> página HTML en {CC("propuestas/")}, diseño sobrio, "Nodo Digital" en texto y colores '
               'azul petróleo y arena.', 4, "", "r-5")
           + tl_("")
           + w(f'  <b>Precios:</b> no los copié en {CC("CLAUDE.md")}. El archivo pide consultarlos siempre en {CC("tarifas.md")}, '
               'así que si cambias una tarifa no quedan dos versiones distintas.', 2, "", "r-6")
           + '</div>')

SPIN = (f'<div class="h" id="t-spin">{tl_("")}'
        + tl_(spinner("sp", '<span id="sp-a">Thinking…</span><span id="sp-b" class="h">Crafting…</span>'
                            '<span id="sp-c" class="h">Synthesizing…</span> <span class=gr>(esc to interrupt)</span>')) + '</div>')

ENTRADA = ('<div id="inw">' + tl_("") + '<div class="cc-in" id="t-in">'
           + tl_(f'<span style="color:#8a8a8a">{RULE}</span>')
           + tl_('❯ <span class="caret"></span>', "", "in-vacio")
           + w(f'❯ <span class="tw" id="tw-1">{H.escape(ASK1)}</span><span class="caret h" id="ck-1"></span>', 2, "h", "in-1")
           + w(f'  <span class="tw" id="tw-2">{H.escape(ASK2)}</span><span class="caret h" id="ck-2"></span>', 2, "h", "in-2")
           + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_('  <span style="color:#666">? for shortcuts</span>')
           + '</div></div>')

TRANS = ('<div id="flow"><div class="fbox" id="fbox"></div>' + banner() + HIST_PEDIDO + HIST_LECTURAS + HIST_PREGUNTAS + HIST_FINAL
         + U3 + ESCRIBE + RESUMEN + SPIN + ENTRADA + '</div>')

VS = vscode("v", ARBOL, EDITOR, TABS, panel_html=TRANS, maxed=True).replace("<em>zsh</em>", "<em>claude</em>")
VS = VS.replace('<span class="st-r" id="v-str"></span>',
                '<span class="st-r" id="v-str"><span class="h" id="st-ed">' + "".join(f'<span class="{"" if n == 1 else "h"}" id="st-l{n}">Ln {n}, Col 1</span>' for n in CARETS)
                + '&nbsp;&nbsp;&nbsp;Spaces: 2&nbsp;&nbsp;&nbsp;UTF-8'
                '&nbsp;&nbsp;&nbsp;LF&nbsp;&nbsp;&nbsp;{ } Markdown</span></span>')
assert 'id="st-ed"' in VS

cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)
    + f'<div class="app" id="a-vs">{VS}</div>'
    + CURSOR("cur")))

CSS = """
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.n0 { padding-left: 4px; } .ex-r.n0.f { padding-left: 22px; } .ex-r.n1 { padding-left: 30px; }
.ex-r .ci { font-size: 16px; }
.ex-r .tws { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ex-r.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
.ic-md { color: #519aba; font-size: 15px !important; }
.gr { color: #8a8a8a; }
.dot.ok { color: #2c7a39; } .dot.run { color: #8a8a8a; }
.icode { color: #5769f7; }
.term .w { white-space: pre-wrap; width: 100ch; overflow-wrap: anywhere; }
.term .um { background: #ececec; }
#flow { position: relative; }
.cl-logo { position: relative; display: inline-block; width: 0; height: 15px; vertical-align: top; }
.cl-svg { position: absolute; left: 0; top: 0; width: 9ch; height: 45px; }
.cct { margin-left: 2ch; border-collapse: collapse; border: 1px solid #3b3b3b; font: inherit; line-height: 15px; }
.cct th, .cct td { padding: 0 1ch; text-align: left; font-weight: 400; white-space: pre; border-right: 1px solid #3b3b3b; }
.cct th { font-weight: 700; padding-top: 6px; padding-bottom: 6px; border-bottom: 1px solid #3b3b3b; }
.cct tbody tr:first-child td { padding-top: 6px; } .cct tbody tr:last-child td { padding-bottom: 6px; }
/* editor */
.v-tab { position: relative; }
.v-tab.prev span { font-style: italic; }
.v-tabs-r { margin-left: auto; display: flex; align-items: center; gap: 14px; padding: 0 14px; color: #616161; }
.v-tabs-r .ci { font-size: 15px; }
.ed2 { position: absolute; inset: 0; background: #fff; }
.bc { height: 22px; display: flex; align-items: center; gap: 2px; padding-left: 18px; font-size: 12px; color: #616161; }
.bc-f { display: inline-flex; align-items: center; gap: 5px; }
.bc .ic-md { font-size: 13px !important; }
.ed-view { position: absolute; left: 0; right: 0; top: 22px; bottom: 0; overflow: hidden; }
.mdc { position: absolute; left: 0; top: 0; font-family: var(--mono); font-size: 12px; line-height: 18px; color: #3b3b3b; }
.ml { display: flex; }
.ml .n { width: 66px; flex: none; padding-right: 26px; text-align: right; color: #6e7681; }
.ml.cur .n { color: #171184; }
.ml.cl .t { box-shadow: inset 0 0 0 2px #eeeeee; }
.ecar { display: inline-block; position: relative; width: 0; height: 18px; vertical-align: top; }
.ecar::after { content: ""; position: absolute; left: -1px; top: 1px; width: 2px; height: 16px; background: #000; }
.ecar.h { display: none; }
.ml .t { width: var(--wch); white-space: pre-wrap; overflow-wrap: anywhere; }
.m-h { color: #800000; font-weight: 700; } .m-b { color: #000080; font-weight: 700; } .m-raw { color: #800000; }
.m-h .m-raw { color: #800000; }
.m-li { color: #0451a5; }
.mm { position: absolute; right: 14px; top: 0; width: 92px; padding-top: 2px; }
.mm i { display: block; height: 2px; background: #c9c9c9; opacity: .8; }
.mm i.m-mh { background: #b46a6a; }
.st-r { display: flex; gap: 18px; }
/* foco: recuadro suave (borde 2 px terracota + fondo al 8 %); lo demás baja al 55 % */
.fbox { position: absolute; left: 0; top: 0; width: 0; height: 0; opacity: 0; border: 2px solid #d9653b;
        background: rgba(217,101,59,.08); border-radius: 6px; pointer-events: none; z-index: 2; }
#fbox { border-radius: 4px; margin-left: 0; }
#flow .tr { position: relative; z-index: 3; }
"""

escribir("07_claude_md", DUR, cuerpo, css_extra=CSS)
