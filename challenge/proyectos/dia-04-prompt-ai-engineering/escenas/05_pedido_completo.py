import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 05 · El pedido completo (bloque 5 del guion, 04:20–06:30) · propuesta comercial de Nodo Digital para Casa Marea
# VS Code a pantalla completa (carpeta AI-CHALLENGE, Claude Code en el panel de la terminal):
# se escribe el pedido completo (texto exacto del guion, una pieza por línea) → cada pieza se subraya con su color y su etiqueta
# (Rol · Contexto · Tarea · Formato · Límites) y "Si te falta información, pregúntame antes de escribir" en dorado →
# Enter → spinner → Read de los cuatro archivos → las preguntas reales de run1 (acortadas; zoom sostenido a la 1 y la 2) →
# la respuesta real del prompt de run2 → Write(propuestas/propuesta_casa_marea.html) con permiso → aparece en el explorador →
# resumen real de run2 (acortado) con la tabla de inversión (zoom) → calma.
import html as H
import re

from componentes import *  # noqa: E402,F403

DUR = 88
FECHA, HORA = "vie 30 oct", "10:20"
AQUI = os.path.dirname(os.path.abspath(__file__))
ND = os.path.join(AQUI, "..", "nodo-digital")
PROP = open(os.path.join(ND, "propuestas", "propuesta_casa_marea.html"), encoding="utf-8").read().splitlines()
assert len(PROP) == 255
NOTAS = open(os.path.join(ND, "notas_reunion.md"), encoding="utf-8").read().splitlines()
assert len(NOTAS) == 32
WRAPCOL = 80   # "editor.wordWrap": "wordWrapColumn" a 80, como en 04, 07 y 09
PANEL_H = 316  # panel restaurado mientras se escribe: banner + la caja con el pedido completo caben justos

# ---------------------------------------------------------------- pedido completo (texto exacto del guion, bloque 5), por piezas
PIEZAS = [
    ("rol", "Rol", "Eres el director comercial de Nodo Digital."),
    ("ctx", "Contexto", "Lee notas_reunion.md: son las notas de nuestra llamada con Casa Marea Hotel Boutique, un hotel en Cartagena "
                        "que quiere recibir reservas directas y depender menos de Booking."),
    ("tar", "Tarea", "Escribe la propuesta comercial para Valentina Ríos, su gerente general."),
    ("fmt", "Formato", "Sigue la estructura y el tono de propuesta_ejemplo.md, usa los datos de empresa.md y guárdala como una página "
                       "profesional con nuestra marca en la carpeta propuestas."),
    ("lim", "Límites", "Usa solo los servicios y los precios de tarifas.md, en pesos colombianos y con el IVA aparte, "
                       "y no prometas nada que no esté en las notas."),
    ("oro", "", "Si te falta información, pregúntame antes de escribir."),
]
# respuesta real (prompt de run2)
RESP = ("1: la b, el motor de reservas lo contrata el hotel aparte. 2: inclúyelo como opcional. "
        "3: diseño sobrio con nuestro nombre en texto, azul petróleo y arena. Lo demás, como propones.")

G = '<span class="gr">'
CC = lambda t: f'<span class="icode">{t}</span>'
CI.update({"markdown": "eb1d"})


def w(html, ind=2, cls="", tid=""):
    """Línea con ajuste al ancho de la terminal y sangría colgante de `ind` columnas (como el CLI)."""
    i = f' id="{tid}"' if tid else ""
    return f'<div class="tr w {cls}"{i} style="padding-left:{ind}ch;text-indent:-{ind}ch">{html}</div>'


def dot(i):
    return f'<span class="dot run" id="{i}">●</span>'


# ---------------------------------------------------------------- explorador (árbol real de la carpeta)
MD_IC = ci("markdown", "ic-md")
HTML_IC = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CHEV_D = f'<span class="tws">{ci("chev-d")}</span>'


def fila(fid, nivel, icono, nombre, extra="", oculto=False):
    oc = ' style="display:none"' if oculto else ""
    return f'<div class="ex-r n{nivel}{extra}" id="{fid}"{oc}>{icono}<span class="ex-n">{nombre}</span></div>'


ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
         '<div class="ex-tree">'
         + fila("x-pd", 0, CHEV_D, "propuestas", oculto=True)
         + fila("x-pc", 1, HTML_IC, "propuesta_casa_marea.html", oculto=True)
         + fila("x-em", 0, MD_IC, "empresa.md", " f")
         + fila("x-no", 0, MD_IC, "notas_reunion.md", " f act")
         + fila("x-pe", 0, MD_IC, "propuesta_ejemplo.md", " f")
         + fila("x-ta", 0, MD_IC, "tarifas.md", " f")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

# ---------------------------------------------------------------- editor: notas_reunion.md abierto (mismo resaltado Markdown que 04/07/09)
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


def editor_md(eid, nombre, lineas, ancho_ch=WRAPCOL):
    filas = "".join(f'<div class="ml{" cur" if i == 0 else ""}" id="{eid}-l{i + 1}"><span class="n">{i + 1}</span><span class="t">{h or " "}</span></div>'
                    for i, h in enumerate(md_lineas(lineas)))
    mini = ""
    for raw in lineas:
        k = max(1, -(-len(raw) // ancho_ch))
        for j in range(k):
            largo = min(len(raw) - j * ancho_ch, ancho_ch)
            ind = len(raw) - len(raw.lstrip()) if j == 0 else 0
            col = "m-mh" if raw.startswith("#") else ""
            mini += f'<i class="{col}" style="margin-left:{ind * .6:.1f}px;width:{max(0, largo) * .6:.1f}px"></i>'
    return (f'<div class="ed2" id="{eid}"><div class="bc"><span class="bc-f">{MD_IC}{nombre}</span></div>'
            f'<div class="ed-view"><div class="mdc" id="{eid}-code" style="--wch:{ancho_ch}ch">{filas}</div>'
            f'<div class="mm">{mini}</div></div></div>')


TABS = (f'<div class="v-tab on" id="tb-no">{MD_IC}<span>notas_reunion.md</span><i class="ci tx">&#x{CI["close"]};</i></div>'
        f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')
EDITOR = editor_md("en", "notas_reunion.md", NOTAS)

# ---------------------------------------------------------------- banner de Claude Code (Clawd en SVG, como en el Día 3)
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


# ---------------------------------------------------------------- herramientas y permiso
def herramienta(gid, nombre, arg, resultado):
    """Línea en blanco + ● Nombre(arg) (punto gris → verde) + └ resultado (aparece al terminar)."""
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'{dot(gid + "-d")} <b>{nombre}</b>({arg})', "", f"{gid}-1")
            + tl_(f'  {G}└  {resultado}</span>', "h", f"{gid}-2") + '</div>')


def permiso_write(pid, ruta, nombre, preview):
    prev = "".join(tl_(f'  {G}{i + 1:>3}</span> {H.escape(x)}') for i, x in enumerate(preview))
    return (f'<div class="h" id="{pid}">' + tl_(f'<span style="color:#5769f7">{RULE}</span>') + tl_(' <b style="color:#5769f7">Create file</b>')
            + tl_(f' {ruta}') + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + prev + tl_(f'  {G}  …</span>')
            + tl_(f'<span style="color:#afafaf"> {"╌" * 160}</span>') + tl_(f' Do you want to create <b>{nombre}</b>?', "", f"{pid}-q")
            + tl_('<span style="color:#5769f7"> ❯ 1. Yes</span>', "", f"{pid}-yes")
            + tl_('   2. Yes, allow all edits during this session <span style="color:#666">(shift+tab)</span>')
            + tl_('   3. No, and tell Claude what to do differently <span style="color:#666">(esc)</span>') + '</div>')


# ---------------------------------------------------------------- mensaje del usuario ya enviado (una pieza por línea, como se escribió)
def umsg_pedido():
    out = ""
    for k, (_, _, txt) in enumerate(PIEZAS):
        out += w(("❯ " if k == 0 else "  ") + H.escape(txt), 2, "um pw")
    return out


# ---------------------------------------------------------------- caja del prompt: vacía · el pedido por piezas · la respuesta
def linea_pieza(k, clave, etiqueta, txt):
    lb = f'<span class="lbw"><span class="lb lb-{clave}" id="lb-{clave}">{etiqueta}</span></span>' if etiqueta else ""
    pre = "❯ " if k == 0 else "  "
    return (f'<div class="tr w pw pl h" id="pl-{clave}" style="padding-left:2ch;text-indent:-2ch">{pre}'
            f'<span class="pz pz-{clave}" id="pz-{clave}"><span class="tw" id="tw-{clave}">{H.escape(txt)}</span></span>'
            f'<span class="caret h" id="ck-{clave}"></span>{lb}</div>')


ENTRADA = ('<div id="inw">' + tl_("") + '<div class="cc-in" id="t-in">'
           + tl_(f'<span style="color:#8a8a8a">{RULE}</span>')
           + tl_('❯ <span class="caret"></span>', "", "in-vacio")
           + "".join(linea_pieza(k, c, e, t) for k, (c, e, t) in enumerate(PIEZAS))
           + w(f'❯ <span class="tw" id="tw-resp">{H.escape(RESP)}</span><span class="caret"></span>', 2, "h", "in-resp")
           + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_('  <span style="color:#666">? for shortcuts</span>')
           + '</div></div>')

# ---------------------------------------------------------------- respuesta real de run1 (acortada: intro + lo que me bloquea + cierre)
PREGUNTAS = ('<div class="h" id="ans">' + tl_("")
             + w('● Leí los cuatro archivos. Antes de escribir necesito que me resuelvas algunas cosas. '
                 'Algunas cambian el alcance y el precio.', 2, "", "q-0")
             + tl_("") + tl_('  <b>Lo que me bloquea</b>', "", "q-h") + tl_("")
             + w(f'  1. <b>La web y las reservas directas.</b> Valentina pide una web nueva con botón de reservas directas. '
                 f'En {CC("tarifas.md")} el único servicio de construcción es <b>Diseño de landing page (LP), $2.500.000</b>. '
                 'No hay sitio completo ni motor de reservas. ¿Cómo lo planteo?', 5, "", "q-1")
             + w('     - a) Landing page (LP) donde el botón "Reservar" lleve a WhatsApp o a un formulario de solicitud.', 10, "", "q-1a")
             + w('     - b) Landing page (LP) que enlace a un motor de reservas que el hotel contrate aparte.', 10, "", "q-1b")
             + w('     - c) Otra opción, o un servicio con precio que no está en tarifas. En ese caso necesito el precio.', 10, "", "q-1c")
             + tl_("")
             + w('  2. <b>Hosting y dominio.</b> En las notas quedó pendiente quién se los maneja hoy. ¿Incluyo '
                 '<b>Hosting y dominio (HD), $650.000 al año</b> como línea en la inversión, como opcional, '
                 'o lo dejo fuera hasta confirmarlo?', 5, "", "q-2")
             + tl_("")
             + w('  3. <b>Marca.</b> En la carpeta no hay logo, colores ni tipografía de Nodo Digital. ¿Me pasas el logo y los colores, '
                 'o armo un diseño sobrio con el nombre en texto y una paleta neutra?', 5, "", "q-3")
             + tl_("")
             + w('  Con las respuestas a 1, 2 y 3 ya puedo escribir.', 2, "", "q-4")
             + '</div>')

# ---------------------------------------------------------------- Write + resumen real de run2 (acortado)
RUTA = "propuestas/propuesta_casa_marea.html"
ESCRIBE = ('<div class="h" id="g-wr">' + tl_("") + tl_(f'{dot("wr-d")} <b>Write</b>({RUTA})', "", "wr-1")
           + permiso_write("perm", RUTA, "propuesta_casa_marea.html", PROP[:6])
           + tl_(f'  {G}└  Wrote {len(PROP)} lines to {RUTA}</span>', "h", "wr-2") + '</div>')


def tabla():
    filas = [("Pago único: diseño de landing page", "$2.500.000", "$475.000", "$2.975.000"),
             ("Mensual: mantenimiento de la web + Instagram", "$3.000.000", "$570.000", "$3.570.000 al mes"),
             ("Opcional: hosting y dominio", "$650.000 al año", "$123.500", "$773.500 al año")]
    cuerpo = "".join(f'<tr id="tb-{i}"><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for i, (a, b, c, d) in enumerate(filas))
    return ('<div class="tr" id="tb"><table class="cct"><thead><tr><th>Concepto</th><th>Antes de IVA</th><th>IVA 19 %</th><th>Total</th></tr></thead>'
            f'<tbody>{cuerpo}</tbody></table></div>')


RESUMEN = ('<div class="h" id="res">' + tl_("")
           + w(f'● Escribí la propuesta para Valentina y la guardé en <b>{CC(RUTA)}</b>. Es un HTML de una sola página con un diseño sobrio '
               'en azul petróleo y arena, y "Nodo Digital" en texto como marca. '
               f'Sigue las 7 secciones de {CC("propuesta_ejemplo.md")}, con el mismo tono cercano y sin tecnicismos.', 2, "", "r-0")
           + tl_("")
           + w(f'  <b>Inversión</b> (los precios son los de {CC("tarifas.md")}, en pesos y con el IVA aparte):', 2, "", "r-1")
           + tl_("") + tabla() + tl_("")
           + w('  - <b>Reservas:</b> el botón "Reservar" se conecta al motor de reservas que contrate el hotel. '
               'En "No incluye" quedó claro que ese motor lo paga el hotel aparte.', 4, "", "r-2")
           + w('  - <b>Hosting y dominio:</b> aparece como opcional.', 4, "", "r-3")
           + w('  - <b>Sin promesas extra:</b> no hay cifras de ahorro en comisiones ni resultados garantizados.', 4, "", "r-4")
           + '</div>')

SPIN = (f'<div class="h" id="t-spin">{tl_("")}'
        + tl_(spinner("sp", '<span id="sp-a">Thinking…</span><span id="sp-b" class="h">Cogitating…</span>'
                            '<span id="sp-c" class="h">Crafting…</span> <span class=gr>(esc to interrupt)</span>')) + '</div>')

TRANS = ('<div id="flow">' + banner()
         + f'<div class="h" id="u1">{tl_("")}{umsg_pedido()}</div>'
         + herramienta("rd1", "Read", "notas_reunion.md", "Read 32 lines")
         + herramienta("rd2", "Read", "tarifas.md", "Read 23 lines")
         + herramienta("rd3", "Read", "empresa.md", "Read 18 lines")
         + herramienta("rd4", "Read", "propuesta_ejemplo.md", "Read 38 lines")
         + PREGUNTAS
         + f'<div class="h" id="u2">{tl_("")}{w("❯ " + H.escape(RESP), 2, "um")}</div>'
         + ESCRIBE + RESUMEN + SPIN + ENTRADA + '<div id="foco"></div></div>')

VS = vscode("v", ARBOL, EDITOR, TABS, panel_html=TRANS, panel_h=PANEL_H).replace("<em>zsh</em>", "<em>claude</em>")
# botón Maximize Panel Size (chev-u) → Restore (chev-d) al maximizar, como en 08 y 09
_MAX = ci("chev-u") + ci("close") + '</span></div><div class="term"'
assert _MAX in VS
VS = VS.replace(_MAX, f'<span id="p-max" class="pmx">{ci("chev-u")}</span><span id="p-min" class="pmx h">{ci("chev-d")}</span>'
                + ci("close") + '</span></div><div class="term"', 1)
VS = VS.replace('<span class="st-r" id="v-str"></span>',
                '<span class="st-r" id="v-str"><span id="st-ed">Ln 1, Col 1&nbsp;&nbsp;&nbsp;Spaces: 2&nbsp;&nbsp;&nbsp;UTF-8'
                '&nbsp;&nbsp;&nbsp;LF&nbsp;&nbsp;&nbsp;{ } Markdown</span></span>')
assert 'id="st-ed"' in VS

cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)
    + f'<div class="app" id="a-vs">{VS}</div>'
    + CURSOR("cur")))

COL = {"rol": "#d9653b", "ctx": "#3f8f6b", "tar": "#7a5aa6", "fmt": "#2b7a8c", "lim": "#5a6270", "oro": "#e2a535"}


def rgba(hexc, a):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return f"rgba({r},{g},{b},{a})"


CSS_PZ = "".join(
    f".pz-{k} {{ background-image: linear-gradient({c},{c}), linear-gradient({rgba(c, .34 if k == 'oro' else .13)},{rgba(c, .34 if k == 'oro' else .13)}); }}\n"
    f".lb-{k} {{ background: {c}; }}\n" for k, c in COL.items())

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
.term .w.pw { width: 92ch; }
.term .um { background: #ececec; }
#flow { position: relative; z-index: 0; }
.cc-in { margin-top: 0; }   /* todo el transcript sobre la rejilla de 15 px: encuadres sin líneas cortadas */
#tb { height: 90px; }
#foco { position: absolute; border: 2px solid #d9653b; background: rgba(217,101,59,.08); border-radius: 6px; opacity: 0; z-index: -1; }
.cl-logo { position: relative; display: inline-block; width: 0; height: 15px; vertical-align: top; }
.cl-svg { position: absolute; left: 0; top: 0; width: 9ch; height: 45px; }
/* subrayado por pieza: barra inferior + resaltado suave que se "dibujan" de izquierda a derecha (--p de 0 a 100) */
.pz { --p: 0; background-repeat: no-repeat; background-position: 0 100%, 0 0;
      background-size: calc(var(--p) * 1%) 2px, calc(var(--p) * 1%) 100%; padding-bottom: 3px; }
.pz-oro { background-size: calc(var(--p) * 1%) 3px, calc(var(--p) * 1%) 100%; }
.pz.b { font-weight: 700; }
.pl { position: relative; }
.lbw { position: absolute; left: calc(100% + 2ch); top: 50%; transform: translateY(-50%); text-indent: 0; height: 0;
       display: flex; align-items: center; }
.lb { display: inline-block; font: 700 10px/15px var(--font); color: #fff; padding: 0 8px; border-radius: 8px;
      letter-spacing: .02em; opacity: 0; white-space: nowrap; }
.cct { margin-left: 2ch; border-collapse: collapse; border: 1px solid #3b3b3b; font: inherit; line-height: 15px; }
.cct th, .cct td { padding: 0 1ch; text-align: left; font-weight: 400; white-space: pre; border-right: 1px solid #3b3b3b; }
.cct th { font-weight: 700; padding-top: 6px; padding-bottom: 6px; border-bottom: 1px solid #3b3b3b; }
.cct tbody tr:first-child td { padding-top: 6px; } .cct tbody tr:last-child td { padding-bottom: 6px; }
.ex-r.act { background: #e4e6f1; }
.pmx { display: inline-flex; } .pmx.h { display: none; }
/* editor (igual que en 07/08/09) */
.v-tab { position: relative; }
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
.ml .t { width: var(--wch); white-space: pre-wrap; overflow-wrap: anywhere; }
.m-h { color: #800000; font-weight: 700; } .m-b { color: #000080; font-weight: 700; } .m-raw { color: #800000; }
.m-li { color: #0451a5; }
.mm { position: absolute; right: 14px; top: 0; width: 92px; padding-top: 2px; }
.mm i { display: block; height: 2px; background: #c9c9c9; opacity: .8; }
.mm i.m-mh { background: #b46a6a; }
.st-r { display: flex; gap: 18px; }
""" + CSS_PZ

escribir("05_pedido_completo", DUR, cuerpo, css_extra=CSS)
