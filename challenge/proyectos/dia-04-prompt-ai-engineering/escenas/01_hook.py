import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# Escena 01 · Hook (bloque 1 del guion). Beats ↔ narración:
#  A  "Le pedí a la IA una propuesta… Una frase: 'hazme una propuesta para un hotel'."
#        → VS Code + Claude Code en una carpeta vacía; se escribe "Hazme una propuesta para un hotel."
#  B  "Y me la hizo. Bonita, ordenada… e imposible de enviar."
#        → spinner → Bash(ls…) total 0 → Write(propuesta_hotel.md) → clic → pestaña Preview (captura real) → recorrido
#  C  "Precios que tuvo que suponer. Servicios que la agencia ni siquiera vende. Y del hotel, nada…"
#        → marcas ámbar "tuvo que suponer": $28.000.000 → "Conserje IA" → "hotel de 40–120 habitaciones"
#  D  "Después le pedí lo mismo, pero completo. Misma IA, mismo pedido."
#        → otra sesión, con la carpeta de Nodo: se pega el pedido completo → lee, pregunta, responde (pasa rápido) →
#          Write(propuestas/propuesta_casa_marea.html) → aparece en el explorador → Reveal in Finder → doble clic
#  E  "Y me entregó esto: el nombre del hotel, su problema real, nuestras tarifas y el IVA…"
#        → Safari con propuesta-casa-marea.png: encabezado → Diagnóstico (70 % Booking) → Inversión ($2.975.000)
#  F  (remate a cámara) → "Pedido rápido" / "Pedido completo": tres pares de recortes grandes de las dos capturas.
# Material real: run0_rapido, run1, run2 (transcripts acortados y adaptados a Mac, sin datos de la cuenta),
# assets/propuesta-rapida.png (vista previa real de propuesta_rapida_pantalla.md) y assets/propuesta-casa-marea.png.
import html as H
import re

from componentes import *  # noqa: E402,F403

DUR = 47
FECHA = "vie 30 oct"
AQUI = os.path.dirname(os.path.abspath(__file__))
N_LINEAS = len(open(os.path.join(AQUI, "..", "capturas", "propuesta_rapida_pantalla.md"), encoding="utf-8").read().splitlines())   # 134
NOTAS = open(os.path.join(AQUI, "..", "nodo-digital", "notas_reunion.md"), encoding="utf-8").read().splitlines()
G = '<span class="gr">'
CI.update({"markdown": "eb1d", "preview": "eb2f"})

ASK = "Hazme una propuesta para un hotel."
# pedido completo: texto exacto del guion (bloque 5); aquí solo pasa, no se lee
ASK_FULL = ("Eres el director comercial de Nodo Digital. Lee notas_reunion.md: son las notas de nuestra llamada con Casa Marea Hotel "
            "Boutique, un hotel en Cartagena que quiere recibir reservas directas y depender menos de Booking. Escribe la propuesta "
            "comercial para Valentina Ríos, su gerente general. Sigue la estructura y el tono de propuesta_ejemplo.md, usa los datos de "
            "empresa.md y guárdala como una página profesional con nuestra marca en la carpeta propuestas. Usa solo los servicios y los "
            "precios de tarifas.md, en pesos colombianos y con el IVA aparte, y no prometas nada que no esté en las notas. Si te falta "
            "información, pregúntame antes de escribir.")
# respuesta real de run2 (bloque 5)
RESP = ("1: la b, el motor de reservas lo contrata el hotel aparte. 2: inclúyelo como opcional. 3: diseño sobrio con nuestro "
        "nombre en texto, azul petróleo y arena. Lo demás, como propones.")


# ================================================================ pestaña Preview: captura real (3072 px = 1536 lógicos x2)
# Coordenadas medidas sobre la imagen (px lógicos de la imagen; columna centrada x 318–1218).
def caja(mid, x0, y0, x1, y1, lab_style):
    return (f'<div class="sbox" id="{mid}" style="left:{x0}px;top:{y0}px;width:{x1 - x0}px;height:{y1 - y0}px"><i class="sbox-bg" id="{mid}-bg"></i></div>'
            f'<div class="slab" id="{mid}-lab" style="{lab_style}">tuvo que suponer</div>')


ALTO = 8682 // 2                 # alto lógico de propuesta-rapida.png (recaptura: 3072x8682)
PREVIEW = ('<div class="pv" id="pv"><div class="pr" id="pr"><img src="assets/propuesta-rapida.png" alt=""/>'
           # zonas de encuadre (toda la columna a lo ancho)
           '<div class="hot" id="q-top" style="left:318px;top:40px;width:900px;height:400px"></div>'
           '<div class="hot" id="q-inv" style="left:318px;top:3049px;width:900px;height:214px"></div>'
           # marcas: $28.000.000 (etiqueta a la izquierda, dentro de la celda vacía), "Conserje IA", "hotel de 40–120 habitaciones"
           + caja("sA", 974, 3216, 1086, 3249, "right:{r}px;top:3219px".format(r=1536 - 958))
           + caja("sB", 523, 320, 650, 349, "left:600px;bottom:{b}px".format(b=ALTO - 314))
           + caja("sC", 553, 3128, 802, 3155, "left:612px;bottom:{b}px".format(b=ALTO - 3122))
           + '</div></div>')


# ================================================================ explorador (tema Seti)
MD_IC = ci("markdown", "ic-md")
HTML_IC = f'<i class="ci ic-html">&#x{CI["file-code"]};</i>'
CHEV_D = f'<span class="tws">{ci("chev-d")}</span>'


def fila(fid, nombre, icono=MD_IC, nivel="f", oculto=False):
    oc = ' style="display:none"' if oculto else ""
    return f'<div class="ex-r {nivel}" id="{fid}"{oc}>{icono}<span class="ex-n">{nombre}</span></div>'


def arbol(filas):
    return (f'<div class="ex-h"><span>EXPLORER</span>{ci("ellipsis")}</div>'
            f'<div class="ex-sec on">{ci("chev-d")}<b>AI-CHALLENGE</b><span class="ex-act">{ci("new-file")}{ci("new-folder")}{ci("refresh")}{ci("collapse")}</span></div>'
            f'<div class="ex-tree">{filas}</div>'
            f'<div class="ex-bottom"><div class="ex-sec">{ci("chev-r")}<b>OUTLINE</b></div><div class="ex-sec">{ci("chev-r")}<b>TIMELINE</b></div></div>')


ARBOL1 = arbol(fila("x-ph", "propuesta_hotel.md", oculto=True))
ARBOL2 = arbol(fila("x2-pd", "propuestas", CHEV_D, "n0", oculto=True)
               + fila("x2-cm", "propuesta_casa_marea.html", HTML_IC, "n1", oculto=True)
               + fila("x2-em", "empresa.md") + fila("x2-no", "notas_reunion.md", nivel="f act")
               + fila("x2-pe", "propuesta_ejemplo.md") + fila("x2-ta", "tarifas.md"))
TABS1 = (f'<div class="v-tab on prev" id="tb-pv"><i class="ci ic-pv">&#x{CI["preview"]};</i><span>Preview propuesta_hotel.md</span>'
         f'<i class="ci tx">&#x{CI["close"]};</i></div><span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')
TABS2 = (f'<div class="v-tab on" id="tb-no">{MD_IC}<span>notas_reunion.md</span><i class="ci tx">&#x{CI["close"]};</i></div>'
         f'<span class="v-tabs-r">{ci("split")}{ci("ellipsis")}</span>')


# ---------------------------------------------------------------- editor: notas_reunion.md (resaltado Markdown de VS Code claro)
def md_inline(e):
    return re.sub(r"\*\*([^*]+)\*\*", r'<span class="m-b">**\1**</span>', e)


def md_linea(raw):
    e = H.escape(raw, quote=False)
    if raw.startswith("#"):
        return f'<span class="m-h">{e}</span>'
    m = re.match(r"^(\s*)(- )(.*)$", e)
    if m:
        return f'{m.group(1)}<span class="m-li">{m.group(2)}</span>{md_inline(m.group(3))}'
    return md_inline(e)


FILAS_NO = "".join(f'<div class="ml"><span class="n">{i + 1}</span><span class="t">{md_linea(x) or " "}</span></div>' for i, x in enumerate(NOTAS))
MINI = "".join(f'<i style="width:{min(len(x), 150) * .6:.1f}px"></i>' for x in NOTAS)
EDITOR2 = (f'<div class="ed2"><div class="bc"><span class="bc-f">{MD_IC}notas_reunion.md</span></div>'
           f'<div class="ed-view"><div class="mdc">{FILAS_NO}</div><div class="mm">{MINI}</div></div></div>')


# ================================================================ Claude Code (banner real v2.1.314, como en las corridas)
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


def dot(i):
    return f'<span class="dot run" id="{i}">●</span>'


def w(html, cls="", tid=""):
    return tl_(html, ("w " + cls).strip(), tid)


CC = lambda t: f'<span class="icode">{t}</span>'
BASH = "ls -la; find . -maxdepth 3 -type f | head -50"


def caja_prompt(iid, inner):
    return (f'<div class="cc-in" id="{iid}">' + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + w(inner, "", f"{iid}-l")
            + tl_(f'<span style="color:#8a8a8a">{RULE}</span>') + tl_('  <span style="color:#666">? for shortcuts</span>') + '</div>')


# sesión 1: carpeta vacía (run0_rapido, adaptado a Mac). Respuesta real acortada: sin la lista de contenido ni las
# menciones a la empresa de la cuenta con la que se corrió.
TRANS1 = (banner() + tl_("")
          + '<div class="h" id="t-u">' + w(f'<span class="umsg" id="t-umsg">❯ {ASK}</span>') + '</div>'
          + '<div class="h" id="g-bs">' + tl_("") + tl_(f'{dot("d-bs")} <b>Bash</b>({BASH})', "", "t-bs1")
          + '<div class="h" id="t-bs2">' + tl_(f'  {G}└</span>  total 0')
          + tl_('     drwxr-xr-x  2 dayanne  staff  64 Oct 30 09:05 .') + tl_(f'     {G}… +1 line (ctrl+o to expand)</span>') + '</div></div>'
          + '<div class="h" id="g-wr">' + tl_("") + tl_(f'{dot("d-wr")} <b>Write</b>(propuesta_hotel.md)', "", "t-wr1")
          + tl_(f'  {G}└  Wrote {N_LINEAS} lines to propuesta_hotel.md</span>', "h", "t-wr2") + '</div>'
          + '<div class="h" id="g-ans">' + tl_("")
          + w(f'● Como no indicaste el tipo de propuesta, supuse que es <b>comercial</b>. La dejé en {CC("propuesta_hotel.md")}.', "", "a-0")
          + tl_("")
          + w('  Los precios y las metas son <b>valores de referencia que estimé yo</b>; revísalos con las tarifas reales antes de enviar la propuesta.', "", "a-1")
          + '</div>'
          + f'<div class="h" id="t-spin">{tl_("")}{tl_(spinner("sp", "Thinking… <span class=gr>(esc to interrupt)</span>"))}</div>'
          + '<div id="t-inw">' + tl_("") + caja_prompt("t-in", f'❯ <span class="tw" id="t-ask">{ASK}</span><span class="caret"></span>') + '</div>')
TERM1 = f'<div class="scr" id="t-scr" style="display:flex">{TRANS1}</div>'

# sesión 2: la carpeta de Nodo Digital. run1 (lee y pregunta, acortado) → run2 (responde → Write → resumen, acortado).
RUTA = "propuestas/propuesta_casa_marea.html"
TRANS2 = (banner() + tl_("")
          + '<div class="h" id="k1">' + w(f'❯ {ASK_FULL}', "um") + tl_("")
          + tl_(f'<span class="dot ok">●</span> <b>Bash</b>(ls -la &amp;&amp; for f in *.md; do cat "$f"; done)')
          + tl_(f'  {G}└</span>  total 24') + tl_(f'     {G}… +118 lines (ctrl+o to expand)</span>') + '</div>'
          + '<div class="h" id="k2">' + tl_("")
          + w('● Leí los cuatro archivos. Antes de escribir necesito que me resuelvas algunas cosas. Algunas cambian el alcance y el precio.')
          + tl_("") + tl_('  <b>Lo que me bloquea</b>') + tl_("")
          + w(f'  1. <b>La web y las reservas directas.</b> En {CC("tarifas.md")} el único servicio de construcción es <b>Diseño de landing page (LP), $2.500.000</b>. No hay motor de reservas. ¿Cómo lo planteo?')
          + w('  2. <b>Hosting y dominio.</b> ¿Incluyo <b>Hosting y dominio (HD), $650.000 al año</b>, como opcional, o lo dejo fuera?')
          + w('  3. <b>Marca.</b> En la carpeta no hay logo, colores ni tipografía de Nodo Digital.')
          + tl_("") + w('  Con las respuestas a 1, 2 y 3 ya puedo escribir.') + '</div>'
          + '<div class="h" id="k3">' + tl_("") + w(f'❯ {RESP}', "um") + '</div>'
          + '<div class="h" id="k4">' + tl_("") + tl_(f'{dot("d2-wr")} <b>Write</b>({RUTA})')
          + tl_(f'  {G}└  Wrote 255 lines to {RUTA}</span>', "h", "k4r") + '</div>'
          + '<div class="h" id="k5">' + tl_("")
          + w(f'● Escribí la propuesta para Valentina y la guardé en <b>{CC(RUTA)}</b>. Es un HTML de una sola página con un diseño sobrio en azul petróleo y arena.')
          + '</div>'
          + f'<div class="h" id="t2-spin">{tl_("")}{tl_(spinner("sp2", "Thinking… <span class=gr>(esc to interrupt)</span>"))}</div>'
          + '<div id="t2-inw">' + tl_("") + caja_prompt("t2-in", f'❯ <span id="t2-ask" style="display:none">{ASK_FULL}</span><span class="caret"></span>') + '</div>')
TERM2 = f'<div class="scr" id="t2-scr" style="display:flex">{TRANS2}</div>'

VS1 = vscode("v", ARBOL1, PREVIEW, TABS1, panel_html=TERM1, maxed=True).replace("<em>zsh</em>", "<em>claude</em>")
VS2 = vscode("v2", ARBOL2, EDITOR2, TABS2, panel_html=TERM2, panel_h=480).replace("<em>zsh</em>", "<em>claude</em>")

# menú contextual real de un ARCHIVO en el Explorer de VS Code ("Reveal in Finder" = #ctx-i2)
CTX = macmenu("ctx", 0, ["Open to the Side|⌃↩", "Open With...|", "Reveal in Finder|⌥⌘R", "Open in Integrated Terminal|", "-",
                         "Select for Compare|", "-", "Open Timeline|", "-", "Cut|⌘X", "Copy|⌘C", "-",
                         "Copy Path|⌥⌘C", "Copy Relative Path|⌥⇧⌘C", "-", "Rename...|↩", "Delete|⌘⌫"])
FINDER = finder("fd", "propuestas", "", finder_iconos("fd-v", [("fd-cm", HTML_DOC, "propuesta_casa_<br>marea.html")]))

# ================================================================ Safari con la captura real (3072 px = 1536 lógicos x2)
# zonas medidas sobre la imagen (px lógicos)
PAG = ('<div id="cm" class="cm"><img src="assets/propuesta-casa-marea.png" alt=""/>'
       '<div class="hot" id="h-head" style="left:358px;top:40px;width:820px;height:294px"></div>'
       '<div class="hot" id="h-diag" style="left:414px;top:650px;width:708px;height:295px"></div>'
       '<div class="hot" id="h-70" style="left:414px;top:768px;width:708px;height:28px"></div>'
       '<div class="hot" id="h-inv" style="left:414px;top:1990px;width:708px;height:322px"></div></div>')
URL = "file:///Users/dayanne/Documents/ai-challenge/propuestas/propuesta_casa_marea.html"


# ================================================================ remate: "Pedido rápido" / "Pedido completo" (recortes grandes)
def rec(img, x0, y0, x1, y1, s, extra=""):
    """Recorte de una captura real (coordenadas lógicas de la imagen, escala s en px de 1080p)."""
    w_, h_ = round((x1 - x0) * s), round((y1 - y0) * s)
    return (f'<div class="rc" style="width:{w_}px;height:{h_}px"><img src="assets/{img}" alt="" '
            f'style="width:{1536 * s:.1f}px;left:{-x0 * s:.1f}px;top:{-y0 * s:.1f}px"/>{extra}</div>')


def amb(x0, y0, x1, y1, s, ox, oy):
    """Recuadro ámbar dentro de un recorte (coordenadas de la imagen; ox, oy = origen del recorte)."""
    return (f'<i class="rc-mk" style="left:{(x0 - ox) * s - 4:.0f}px;top:{(y0 - oy) * s - 3:.0f}px;'
            f'width:{(x1 - x0) * s + 8:.0f}px;height:{(y1 - y0) * s + 6:.0f}px"></i>')


R, C = "propuesta-rapida.png", "propuesta-casa-marea.png"
SUP = '<span class="fz-tag amb">tuvo que suponer</span>'
NOT = lambda t: f'<span class="fz-tag ver">{t}</span>'
# fila 1 · quién: título genérico vs. Casa Marea + destinataria
L1 = rec(R, 312, 54, 1224, 138, 0.93) + rec(R, 316, 168, 742, 190, 1.95)
R1 = rec(C, 400, 122, 830, 222, 1.5) + rec(C, 404, 289, 666, 322, 2.0)
# fila 2 · el hotel: "hotel de 40–120 habitaciones" vs. "Cerca del 70 % de las reservas llegan por Booking"
L2 = rec(R, 491, 3127, 796, 3156, 2.4, amb(557, 3132, 795, 3151, 2.4, 491, 3127))
R2 = rec(C, 430, 768, 794, 797, 2.25)
# fila 3 · el precio: Implementación única $28.000.000 vs. Diseño de landing page $2.500.000 · IVA · Total
L3 = (f'<div class="fz-tr">{rec(R, 328, 3213, 590, 3252, 2.1)}'
      f'{rec(R, 976, 3213, 1084, 3252, 2.1, amb(982, 3223, 1078, 3241, 2.1, 976, 3213))}</div>')
R3 = "".join(f'<div class="fz-tr{t}">{rec(C, 420, y0, 594, y1, 2.0)}{rec(C, 1026, y0, 1116, y1, 2.0)}</div>'
             for y0, y1, t in ((2178, 2214, ""), (2219, 2255, ""), (2259, 2297, " tot")))
FILAS = [(L1, R1, NOT("de las notas")), (L2, R2, NOT("de las notas")), (L3, R3, NOT("de tarifas.md"))]
celdas = "".join(f'<div class="fz-c" id="fzl{i}"><div class="fz-b">{l}</div>{SUP}</div><div class="fz-c" id="fzr{i}"><div class="fz-b">{r}</div>{t}</div>'
                 for i, (l, r, t) in enumerate(FILAS))
FINAL = (f'<div class="fz" id="fz"><div class="fz-g">'
         f'<div class="fz-hd" id="fzh0"><i class="amb"></i>Pedido rápido</div><div class="fz-hd" id="fzh1"><i class="ver"></i>Pedido completo</div>'
         f'{celdas}</div></div>')

cuerpo = escena("s", 0, DUR, pantalla("cam",
    f'<div id="mb-c1">{menubar("mc1", "Code", VSCODE_MENUS, fecha=FECHA, hora="9:05")}</div>'
    + f'<div class="app" id="a-vs1">{VS1}</div>'
    + f'<div id="mb-c2">{menubar("mc2", "Code", VSCODE_MENUS, fecha=FECHA, hora="10:20")}</div>'
    + f'<div class="app" id="a-vs2">{VS2}</div>'
    + CTX
    + f'<div id="mb-f">{menubar("mf", "Finder", FINDER_MENUS, fecha=FECHA, hora="10:22")}</div>'
    + f'<div class="app" id="a-fd">{FINDER}</div>'
    + f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora="10:23")}</div>'
    + f'<div class="app" id="a-sf">{safari("sf", URL, PAG, tinte="#f6f1e7")}</div>'
    + CURSOR("cur")) + FINAL)

CSS = """
/* explorador */
.ex-tree { padding-top: 0; }
.ex-r { height: 22px; display: flex; align-items: center; gap: 6px; font-size: 13px; color: #3b3b3b; white-space: nowrap; }
.ex-r.f { padding-left: 22px; } .ex-r.n0 { padding-left: 4px; } .ex-r.n1 { padding-left: 30px; }
.ex-r .ci { font-size: 16px; }
.ex-r .tws { width: 16px; height: 16px; display: inline-flex; color: #3b3b3b; margin-right: -4px; }
.ex-r.sel { background: #e4e6f1; box-shadow: inset 0 0 0 1px #005fb8; }
.ex-r.act { background: #e4e6f1; }
.ic-md { color: #519aba; font-size: 15px !important; }
.ic-pv { color: #519aba; }
.v-tab { position: relative; }
.v-tab.prev span { font-style: italic; }
.v-tabs-r { margin-left: auto; display: flex; align-items: center; gap: 14px; padding: 0 14px; color: #616161; }
.v-tabs-r .ci { font-size: 15px; }
/* editor (notas_reunion.md) */
.ed2 { position: absolute; inset: 0; background: #fff; }
.bc { height: 22px; display: flex; align-items: center; gap: 4px; padding-left: 18px; font-size: 12px; color: #616161; }
.bc-f { display: inline-flex; align-items: center; gap: 5px; }
.ed-view { position: absolute; left: 0; right: 0; top: 22px; bottom: 0; overflow: hidden; }
.mdc { position: absolute; left: 0; top: 0; font-family: var(--mono); font-size: 12px; line-height: 18px; color: #3b3b3b; }
.ml { display: flex; white-space: pre; }
.ml .n { width: 66px; flex: none; padding-right: 26px; text-align: right; color: #6e7681; }
.m-h { color: #800000; font-weight: 700; } .m-b { color: #000080; font-weight: 700; } .m-li { color: #0451a5; }
.mm { position: absolute; right: 14px; top: 0; width: 92px; padding-top: 2px; background: #fff; }
.mm i { display: block; height: 2px; background: #c9c9c9; opacity: .8; }
/* terminal / Claude Code */
.gr { color: #8a8a8a; }
.dot.ok { color: #2c7a39; } .dot.run { color: #8a8a8a; }
.icode { color: #5769f7; }
.cl-logo { position: relative; display: inline-block; width: 0; height: 15px; vertical-align: top; }
.cl-svg { position: absolute; left: 0; top: 0; width: 9ch; height: 45px; }
.term .w { white-space: pre-wrap; width: 150ch; padding-left: 2ch; text-indent: -2ch; overflow-wrap: anywhere; }
.term .w.um { background: #ececec; }
#v2-term .w { width: 80ch; }
#v-term .w { width: 84ch; }
/* pestaña Preview con la captura real */
.pv { position: absolute; inset: 0; background: #fff; overflow: hidden; }
.pr { position: absolute; left: 50%; top: 0; width: 1536px; margin-left: -768px; }
.pr img { width: 1536px; display: block; }
.hot { position: absolute; }
.sbox { position: absolute; }
.sbox-bg { position: absolute; inset: 0; border-radius: 5px; border: 2px solid #e2a535; background: rgba(226,165,53,.16);
  transform-origin: 0 50%; transform: scaleX(0); }
.slab { position: absolute; opacity: 0; white-space: nowrap; padding: 2px 10px 3px; border-radius: 999px; background: #fdf1d8;
  border: 1.5px solid #e2a535; font-family: var(--font); font-size: 15px; line-height: 19px; font-weight: 800; color: #8a5800;
  box-shadow: 0 3px 10px rgba(150,105,20,.16); }
/* Finder / Safari */
.cm { position: absolute; left: 0; top: 0; width: 1536px; background: #f6f1e7; }
.cm img { width: 1536px; display: block; }
#a-sf .sf-addr { font-size: 12px; }
#ctx { background: #f6f6f6; }
#fd-cm span { line-height: 1.3; }
/* remate */
.fz { position: absolute; inset: 0; background: var(--ground); opacity: 0; z-index: 40; display: flex; align-items: center; justify-content: center; }
.fz-g { display: grid; grid-template-columns: 900px 900px; column-gap: 40px; row-gap: 22px; }
.fz-hd { display: flex; align-items: center; gap: 14px; font-size: 40px; font-weight: 800; letter-spacing: -.02em; color: var(--ink); padding-left: 4px; }
.fz-hd i { width: 16px; height: 16px; border-radius: 50%; }
.fz-hd i.amb { background: var(--sun); } .fz-hd i.ver { background: var(--green); }
.fz-c { position: relative; background: #fff; border-radius: 16px; padding: 20px 24px 18px; display: flex; flex-direction: column; align-items: flex-start; gap: 10px;
  box-shadow: 0 14px 40px rgba(60,45,30,.08), 0 0 0 1px rgba(60,45,30,.07); }
.rc { position: relative; overflow: hidden; border-radius: 6px; flex: none; }
.rc img { position: absolute; max-width: none; }
.rc-mk { position: absolute; border: 3px solid var(--sun); background: rgba(226,165,53,.14); border-radius: 7px; }
.fz-tr { display: flex; justify-content: space-between; width: 100%; border-radius: 6px; }
.fz-tr.tot { background: #e7dac4; }
.fz-b { flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: flex-start; gap: 12px; width: 100%; }
.fz-tag { display: inline-block; padding: 5px 16px 7px; border-radius: 999px; font-size: 24px; line-height: 28px; font-weight: 800; }
.fz-tag.amb { background: #fdf1d8; border: 2px solid var(--sun); color: #8a5800; }
.fz-tag.ver { background: #e5f1ea; border: 2px solid #8cc2a6; color: #2c6b4f; }
"""
escribir("01_hook", DUR, cuerpo, css_extra=CSS)
