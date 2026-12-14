import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 09 · Tip final: que la IA te ayude a pedir (bloque 8 del guion, 10:30–11:15) · meta-prompting con run5 (real)
# VS Code a pantalla completa, sesión NUEVA de Claude Code (banner limpio): se escribe el pedido corto de run5 y, en otra
# línea, "Antes de hacerlo, mejora este prompt y dime qué te falta saber para hacerlo bien." (marca dorada) → Enter →
# spinner → Bash(ls -R) · Read(notas_reunion.md) · Read(propuestas/propuesta_casa_marea.html) → respuesta real de run5
# (acortada): Prompt mejorado (zoom a Objetivo y Reglas) → Lo que me falta saber: Me bloquea 1 y 2 (zoom a "¿Quién firma?")
# → tabla de supuestos (un vistazo) → cierre → calma.
import html as H
import re

from componentes import *  # noqa: E402,F403

DUR = 44
FECHA, HORA = "vie 30 oct", "10:45"
AQUI = os.path.dirname(os.path.abspath(__file__))
NOTAS = open(os.path.join(AQUI, "..", "nodo-digital", "notas_reunion.md"), encoding="utf-8").read().splitlines()
assert len(NOTAS) == 32
WRAPCOL = 80   # "editor.wordWrap": "wordWrapColumn" a 80, como en 04 y 07
PANEL_H = 236  # panel restaurado mientras se escribe (la caja del prompt y el banner caben justos)

# pedido de run5 (texto exacto, en dos líneas: Shift+Enter antes de la frase de mejora)
PEDIDO = "Escribe un correo de seguimiento para Valentina por si no nos responde la propuesta esta semana."
MEJORA = "Antes de hacerlo, mejora este prompt y dime qué te falta saber para hacerlo bien."

G = '<span class="gr">'
CC = lambda t: f'<span class="icode">{t}</span>'
CI.update({"markdown": "eb1d"})


def w(html, ind=2, cls="", tid=""):
    """Línea con ajuste al ancho de la terminal y sangría colgante de `ind` columnas (como el CLI)."""
    i = f' id="{tid}"' if tid else ""
    return f'<div class="tr w {cls}"{i} style="padding-left:{ind}ch;text-indent:-{ind}ch">{html}</div>'


def dot(i):
    return f'<span class="dot run" id="{i}">●</span>'


# ---------------------------------------------------------------- explorador (la carpeta tal como quedó tras el bloque 7)
MD_IC = ci("markdown", "ic-md")
HTML_IC = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CHEV_D = f'<span class="tws">{ci("chev-d")}</span>'


def fila(fid, nivel, icono, nombre, extra=""):
    return f'<div class="ex-r n{nivel}{extra}" id="{fid}">{icono}<span class="ex-n">{nombre}</span></div>'


ARBOL = (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
         f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
         '<div class="ex-tree">'
         + fila("x-pd", 0, CHEV_D, "propuestas")
         + fila("x-pa", 1, HTML_IC, "propuesta_academia_puente_norte.html")
         + fila("x-pc", 1, HTML_IC, "propuesta_casa_marea.html")
         + fila("x-cl", 0, MD_IC, "CLAUDE.md", " f")
         + fila("x-em", 0, MD_IC, "empresa.md", " f")
         + fila("x-no", 0, MD_IC, "notas_reunion.md", " f act")
         + fila("x-pe", 0, MD_IC, "propuesta_ejemplo.md", " f")
         + fila("x-ta", 0, MD_IC, "tarifas.md", " f")
         + '</div>'
         f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')

# ---------------------------------------------------------------- editor: notas_reunion.md abierto (mismo resaltado Markdown que 04/07/08)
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


# ---------------------------------------------------------------- banner de Claude Code (Clawd en SVG, como en 05)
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


# ---------------------------------------------------------------- herramientas (las tres lecturas reales de run5, acortadas)
def herramienta(gid, nombre, arg, resultado_html):
    """Línea en blanco + ● Nombre(arg) (punto gris → verde) + └ resultado (aparece al terminar)."""
    return (f'<div class="h" id="{gid}">' + tl_("") + tl_(f'{dot(gid + "-d")} <b>{nombre}</b>({arg})', "", f"{gid}-1")
            + f'<div class="h" id="{gid}-2">{resultado_html}</div></div>')


LS = (tl_(f'  {G}└  .:</span>') + tl_(f'     {G}CLAUDE.md</span>') + tl_(f'     {G}empresa.md</span>')
      + tl_(f'     {G}… +8 lines (ctrl+o to expand)</span>'))
HERR = (herramienta("h1", "Bash", "ls -R", LS)
        + herramienta("h2", "Read", "notas_reunion.md", tl_(f'  {G}└  Read 32 lines</span>'))
        + herramienta("h3", "Read", "propuestas/propuesta_casa_marea.html", tl_(f'  {G}└  Read 255 lines</span>')))
HS = ["h1", "h2", "h3"]

# ---------------------------------------------------------------- caja del prompt: vacía · pedido + frase de mejora
ENTRADA = ('<div id="inw">' + tl_("") + '<div class="cc-in" id="t-in">'
           + tl_(f'<span style="color:#8a8a8a">{RULE}</span>')
           + tl_('❯ <span class="caret"></span>', "", "in-vacio")
           + w(f'❯ <span class="tw" id="tw-ped">{H.escape(PEDIDO)}</span><span class="caret h" id="ck-ped"></span>', 2, "h", "in-ped")
           + w(f'  <span class="pz pz-oro" id="pz-oro"><span class="tw" id="tw-mej">{H.escape(MEJORA)}</span></span>'
               '<span class="caret h" id="ck-mej"></span>', 2, "h", "in-mej")
           + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_('  <span style="color:#666">? for shortcuts</span>')
           + '</div></div>')

# mensaje enviado (fondo gris, como en 05), con la frase de mejora aún en dorado suave
UMSG = (f'<div class="h" id="u1">{tl_("")}'
        + w("❯ " + H.escape(PEDIDO), 2, "um pw")
        + w(f'  <span class="pz pz-oro b fija">{H.escape(MEJORA)}</span>', 2, "um pw") + '</div>')


# ---------------------------------------------------------------- respuesta real de run5 (acortada: se quitan viñetas y filas, nada se inventa)
def bq(html, tid="", ind=0):
    """Línea dentro de la cita (▎ del CLI): la barra la pone el contenedor .bq."""
    return w(html, ind, "", tid)


CITA = ('<div class="bq" id="bq">'
        + bq('Escribe un correo de seguimiento para <b>Valentina Ríos, gerente general de Casa Marea Hotel Boutique</b>, '
             'para enviarlo <b>el [día de envío]</b> si no ha respondido a la propuesta que le enviamos el '
             f'<b>[fecha y canal de envío]</b> ({CC("propuestas/propuesta_casa_marea.html")}).', "bq-0")
        + tl_("")
        + bq('<b>Objetivo:</b> que nos diga en qué va la revisión con su socio y proponerle una llamada corta con los dos '
             'para resolver dudas. No es para presionar ni para renegociar.', "bq-obj")
        + tl_("")
        + bq('<b>Contexto que puedes usar (sale de las notas y de la propuesta):</b>', "bq-ctx")
        + bq('- Ellos quieren la web lista antes del 15 de diciembre, cuando empieza la temporada alta. '
             'El cronograma es de 3 semanas desde que aprueban.', "bq-c1", 2)
        + bq('- Nos falta saber quién les maneja hoy el dominio y el hosting.', "bq-c2", 2)
        + tl_("")
        + bq('<b>Reglas:</b>', "bq-reg")
        + bq('- Firma: [nombre, cargo, teléfono]. Voz de Nodo Digital, tono cercano y sin tecnicismos. Trátala de [tú / usted].', "bq-r1", 2)
        + bq('- Máximo unas 120 palabras, un asunto corto y una sola petición concreta.', "bq-r2", 2)
        + bq('- No uses precios, descuentos, cifras de ahorro, urgencia inventada ni promesas que no estén en las notas.', "bq-r3", 2)
        + bq('- Entrega el asunto y el cuerpo en texto plano, listos para copiar. Dame también una versión corta para WhatsApp.', "bq-r4", 2)
        + '</div>')


def tabla():
    filas = [("Trato", "De <b>usted</b>, como en la propuesta"),
             ("Socio", 'Lo menciono sin nombre ("usted y su socio")'),
             ("Petición", "Una llamada de 20 minutos con los dos, y les doy dos horarios para elegir"),
             ("Validez", "Recuerdo que la propuesta vale hasta el 14 de noviembre"),
             ("Pendiente", "Les pregunto de paso quién maneja el dominio y el hosting"),
             ("Formato", "Correo y versión corta para WhatsApp")]
    cuerpo = "".join(f'<tr id="tb-{i}"><td>{a}</td><td>{b}</td></tr>' for i, (a, b) in enumerate(filas))
    return ('<div class="tr" id="tb"><table class="cct"><thead><tr><th>Supuesto</th><th>Valor por defecto</th></tr></thead>'
            f'<tbody>{cuerpo}</tbody></table></div>')


RESP = ('<div class="h" id="ans">' + tl_("")
        + w('● Revisé las notas de la reunión y la propuesta de Casa Marea antes de reescribir tu prompt.', 2, "", "a-0")
        + tl_("") + tl_('  <b>Prompt mejorado</b>', "", "a-pm") + tl_("")
        + CITA
        + tl_("") + tl_('  <b>Lo que me falta saber</b>', "", "a-lf") + tl_("")
        + tl_('  <b>Me bloquea (sin esto no puedo escribirlo bien):</b>', "", "a-mb")
        + w('  1. <b>¿Cuándo y cómo se envió la propuesta?</b> Tiene fecha de hoy, viernes 30 de octubre. '
            'Tengo que saber la fecha real de envío y el canal (correo, WhatsApp o enlace).', 5, "", "a-b1")
        + w('  2. <b>¿Quién firma?</b> En las notas el comercial es Andrés Peña, pero no tengo su cargo, su correo ni su celular. '
            f'Los datos de {CC("empresa.md")} son de facturación.', 5, "", "a-b2")
        + tl_("")
        + tl_('  <b>Lo puedo suponer (te propongo un valor por defecto):</b>', "", "a-sp")
        + tl_("") + tabla() + tl_("")
        + w('  Si me confirmas los dos puntos que me bloquean (o me dices "usa los valores por defecto" para lo demás), '
            'escribo el correo.', 2, "", "a-fin")
        + '</div>')

SPIN = (f'<div class="h" id="t-spin">{tl_("")}'
        + tl_(spinner("sp", '<span id="sp-a">Thinking…</span><span id="sp-b" class="h">Pondering…</span>'
                            ' <span class=gr>(esc to interrupt)</span>')) + '</div>')

TRANS = '<div id="flow"><div id="foco"></div>' + tl_(f'{PROMPT} claude') + banner() + UMSG + HERR + RESP + SPIN + ENTRADA + '</div>'

VS = vscode("v", ARBOL, EDITOR, TABS, panel_html=TRANS, panel_h=PANEL_H).replace("<em>zsh</em>", "<em>claude</em>")
# botón Maximize Panel Size (chev-u) → Restore (chev-d) al maximizar, como en 08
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

CSS = """
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.n0 { padding-left: 4px; } .ex-r.n0.f { padding-left: 22px; } .ex-r.n1 { padding-left: 30px; }
.ex-r .ci { font-size: 16px; flex: none; }
.ex-r .ex-n { overflow: hidden; text-overflow: ellipsis; min-width: 0; padding-right: 8px; }
.ex-r .tws { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ic-md { color: #519aba; font-size: 15px !important; }
.gr { color: #8a8a8a; }
.dot.ok { color: #2c7a39; } .dot.run { color: #8a8a8a; }
.icode { color: #5769f7; }
.term .w { white-space: pre-wrap; width: 100ch; overflow-wrap: anywhere; }
.term .w.pw { width: 98ch; }
.term .um { background: #ececec; }
#flow { position: relative; }
#foco { position: absolute; left: 0; top: 0; width: 0; height: 0; opacity: 0; border: 2px solid #d9653b; border-radius: 6px;
        background: rgba(217,101,59,.08); box-sizing: border-box; pointer-events: none; }
.cl-logo { position: relative; display: inline-block; width: 0; height: 15px; vertical-align: top; }
.cl-svg { position: absolute; left: 0; top: 0; width: 9ch; height: 45px; }
/* marca dorada (la de 05): barra inferior + resaltado suave que se dibujan de izquierda a derecha (--p de 0 a 100) */
.pz { --p: 0; background-repeat: no-repeat; background-position: 0 100%, 0 0;
      background-size: calc(var(--p) * 1%) 3px, calc(var(--p) * 1%) 100%; padding-bottom: 3px; }
.pz-oro { background-image: linear-gradient(#e2a535,#e2a535), linear-gradient(rgba(226,165,53,.34),rgba(226,165,53,.34)); }
.pz.fija { --p: 100; }
.pz.b { font-weight: 700; }
/* cita (▎ del CLI): barra gris continua a la izquierda, texto a 2 columnas de la barra */
.bq { margin-left: 2ch; padding-left: calc(2ch - 2px); border-left: 2px solid #b9b9b9; }
.bq .w { width: 96ch; }
.cct { margin-left: 2ch; border-collapse: collapse; border: 1px solid #3b3b3b; font: inherit; line-height: 15px; }
.cct th, .cct td { padding: 0 1ch; text-align: left; font-weight: 400; white-space: pre; border-right: 1px solid #3b3b3b; }
.cct td b { font-weight: 700; }
.ex-r.act { background: #e4e6f1; }
.pmx { display: inline-flex; } .pmx.h { display: none; }
/* editor (igual que en 07/08) */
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
.cct th { font-weight: 700; padding-top: 6px; padding-bottom: 6px; border-bottom: 1px solid #3b3b3b; }
.cct tbody tr:first-child td { padding-top: 6px; } .cct tbody tr:last-child td { padding-bottom: 6px; }
"""

escribir("09_tip_mejorar", DUR, cuerpo, css_extra=CSS)
