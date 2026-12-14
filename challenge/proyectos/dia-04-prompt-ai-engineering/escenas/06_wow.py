import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 06 · Momento wow: la propuesta (bloque 6 del guion, 06:30–08:20). Beats ↔ narración:
#  0  (sigue de la 05) VS Code: propuestas/propuesta_casa_marea.html recién creado → clic derecho → Reveal in Finder →
#        Finder en propuestas/ → doble clic → Safari con la página ya pintada (barra de carga encima).
#  1  "Esta es la propuesta. Con la marca de Nodo y lista para mandar."   → encabezado (Para: Valentina Ríos · fecha)
#  2  "Un diagnóstico del hotel con sus propias palabras…"                → 2. Diagnóstico + la cita de Valentina
#  3  "El alcance: qué incluye y qué no."                                 → 3. Alcance → Botón "Reservar" … No incluye
#  4  "Un cronograma por semanas… antes del 15 de diciembre."             → 4. Cronograma (semanas 1–3 + recuadro)
#  5  "La inversión con nuestras tarifas reales…"                         → 5. Inversión: Total → Total mensual
#  6  "Y cierra con los siguientes pasos… decide con su socio."           → 7. Siguientes pasos
#  7  "Ahora ponla al lado de la primera… Los precios… Servicios… Y un hotel genérico…"
#        → comparación editorial "Pedido rápido" / "Pedido completo": 4 filas de recortes grandes de las dos capturas
#        reales (precio · servicio · cliente · dato), ámbar "tuvo que suponer" a la izquierda y verde con la fuente a la derecha.
# El arranque reutiliza el VS Code de escenas/05_pedido_completo.py (mismo transcript, mismo explorador) en su estado final.
# Capturas reales: assets/propuesta-casa-marea.png (1536 x 3658 lógicos) y assets/propuesta-rapida.png (1536 x 4138 lógicos,
# columna 318–1218). Todas las coordenadas de abajo están medidas sobre las imágenes (px lógicos).
from componentes import *  # noqa: E402,F403

DUR = 78
FECHA, HORA = "vie 30 oct", "10:23"
AQUI = os.path.dirname(os.path.abspath(__file__))
IMG_C = "assets/propuesta-casa-marea.png"
IMG_R = "assets/propuesta-rapida.png"
URL = "file:///Users/dayanne/Documents/ai-challenge/propuestas/propuesta_casa_marea.html"

# ================================================================ 0 · VS Code tal como termina la 05
_P05 = os.path.join(AQUI, "05_pedido_completo.py")
_SRC = open(_P05, encoding="utf-8").read()
_FIN = 'escribir("05_pedido_completo", DUR, cuerpo, css_extra=CSS)'
assert _FIN in _SRC, "05_pedido_completo.py cambió su última línea: revisar 06_wow"
_NS = {"__file__": _P05, "__name__": "escena05"}
exec(compile(_SRC.replace(_FIN, ""), _P05, "exec"), _NS)
VS05, CSS05 = _NS["VS"], _NS["CSS"]
for _id in ("x-pd", "x-pc", "flow", "u1", "ans", "u2", "g-wr", "wr-2", "res", "rd1", "rd4-2", "wr-d", "in-vacio"):
    assert f'id="{_id}"' in VS05, f"05 ya no tiene #{_id}: revisar 06_wow"

CTX = macmenu("ctx", 0, ["Open to the Side|⌃↩", "Open With...|", "Reveal in Finder|⌥⌘R", "Open in Integrated Terminal|", "-",
                         "Select for Compare|", "-", "Open Timeline|", "-", "Cut|⌘X", "Copy|⌘C", "-",
                         "Copy Path|⌥⌘C", "Copy Relative Path|⌥⇧⌘C", "-", "Rename...|↩", "Delete|⌘⌫"])

# ================================================================ Finder en propuestas/ (botones como en la 08)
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
FINDER = finder("fd", "propuestas", "", finder_iconos("fd-v", [("fd-pc", HTML_DOC, "propuesta_casa_marea.html")])).replace(
    '<span class="fd-r">', f'<span class="fd-r">{FD_VISTA}{FD_AGRUPAR}{SHARE}{FD_TAG}{FD_MAS}', 1)


# ================================================================ 1 · Safari: paradas del recorrido
def caja(cid, l, t, w, h, cls="hot"):
    return f'<div class="{cls}" id="{cid}" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px"></div>'


# Cada parada es el ENCUADRE exacto (página): arriba = encabezado de la sección con ~22 lógicos (≈45 px reales) de aire,
# abajo = un hueco entre líneas (filas de texto medidas en la imagen), así ninguna línea queda cortada. Ancho: columna 358–1178.
# zoom = 864 / alto; scroll = el que deja el encuadre dentro del área visible de Safari.
PARADAS = [  # id, arriba, abajo, scroll
    ("st-head", 20, 500, 0),          # encabezado + franja Para/De/Fecha + 1. Resumen (aire de 20 sobre la hoja)
    ("st-diag", 637, 1069, 459),      # 2. Diagnóstico (661) … la cita (897–942)
    ("st-alcA", 963, 1411, 793),      # 3. Alcance (987) · Incluye … Opcional · "No incluye"
    ("st-alcB", 1070, 1502, 892),     # Web nueva (1084) · Botón "Reservar" … No incluye: el motor de reservas … Fotografía (1492)
    ("st-crono", 1572, 1991, 1388),   # 4. Cronograma (1604) · semanas 1–3 · recuadro "antes del 15 de diciembre" (1954)
    ("st-invA", 1975, 2433, 1810),    # 5. Inversión (1999) · pago único · Total $2.975.000 · Mensualidad + su encabezado entero
    ("st-invB", 2332, 2768, 2154),    # Mensualidad (2354) · Total mensual $3.570.000 · Opcional
    ("st-pasos", 3188, 3620, 2870),   # 7. Siguientes pasos (3212) · cierre · pie de Nodo
]
FOCOS = [  # recuadro suave (2 px terracota + fondo 8 %) sobre lo que importa en cada parada
    ("fx-quote", 408, 891, 720, 57),       # "Es la plata que más me duele."
    ("fx-boton", 410, 1134, 716, 28),      # Botón "Reservar" enlazado al motor de reservas que el hotel contrate
    ("fx-motor", 410, 1414, 716, 50),      # El motor de reservas: lo contrata el hotel por su cuenta…
    ("fx-box", 408, 1843, 720, 117),       # Si aprueban en noviembre… antes del 15 de diciembre
    ("fx-tot", 408, 2251, 720, 53),        # Total $2.975.000
    ("fx-men", 408, 2583, 720, 53),        # Total mensual $3.570.000
    ("fx-paso", 408, 3258, 720, 28),       # 1. Revisión de la propuesta con su socio y aprobación por correo.
]
PAG = (f'<div id="cm" class="cm"><img src="{IMG_C}" alt=""/>'
       + "".join(caja(i, 358, a, 820, b - a) for i, a, b, _ in PARADAS)
       + "".join(caja(i, l, t, w, h, "foco") for i, l, t, w, h in FOCOS) + '</div>')
SAFARI = safari("sf", URL, PAG, tinte="#f6f1e7")

# ================================================================ 2 · comparación editorial (recortes grandes de las capturas)
KR, KC = 1.95, 2.15     # px reales por px lógico: letra de la rápida (≈17,5) y de Casa Marea (≈16) → ≈ 34 px en el plano general


def trozo(img, k, x0, x1, y0, y1, marcas=(), mcls="am", esc=None):
    """Recorte de la imagen (página x0–x1, y0–y1) a escala k, con marcas [(mid, xa, xb)] en coordenadas de página."""
    k = esc or k
    w, h = (x1 - x0) * k, (y1 - y0) * k
    ms = "".join(f'<i class="mkx {mcls}" id="{mid}" style="left:{(xa - x0) * k - 3:.1f}px;width:{(xb - xa) * k + 6:.1f}px"></i>'
                 for mid, xa, xb in marcas)
    return (f'<span class="rcx" style="width:{w:.1f}px;height:{h:.1f}px;background-image:url({img});'
            f'background-size:{1536 * k:.1f}px auto;background-position:{-x0 * k:.1f}px {-y0 * k:.1f}px">{ms}</span>')


def linea(*trozos, sangria=0, entre=False):
    st = f' style="padding-left:{sangria:.1f}px"' if sangria else ""
    return f'<div class="lnx{" sep" if entre else ""}"{st}>{"".join(trozos)}</div>'


def celdas(concepto, valor):
    """Fila de tabla re-partida: el concepto (una o varias líneas) a la izquierda y el valor a la derecha, centrado."""
    return f'<div class="cdx"><div class="cdx-c">{"".join(concepto)}</div>{valor}</div>'


def tile(tid, lineas, bg="#fff", lab="", lcls="am"):
    pill = f'<span class="pill {lcls}" id="{tid}-lab">{lab}</span>' if lab else ""
    return f'<div class="tile" id="{tid}" style="background:{bg}">{pill}{"".join(lineas)}</div>'


R = lambda *a, **kw: trozo(IMG_R, KR, *a, **kw)
C = lambda *a, **kw: trozo(IMG_C, KC, *a, mcls="ok", **kw)
SUP = "tuvo que suponer"
IND = (436 - 418) * KC          # sangría de la segunda línea de una viñeta de Casa Marea
# propuesta-rapida.png (recaptura 3072 x 8682): líneas medidas → resumen 322–348 · fila "Incremento…" 625–652 ·
# nota de la inversión 3129–3155 · fila "Implementación única" 3219–3247 (todo lo de debajo de la sección 4 bajó 203 px)
YN, YI = (3129, 3155), (3219, 3247)

# precio · tabla de inversión de cada una (celda concepto + celda valor)
F_PRECIO = (tile("rA", [celdas([linea(R(334, 584, *YI))], R(982, 1079, *YI, marcas=[("mA", 982, 1079)]))], lab=SUP),
            tile("gA", [celdas([linea(C(427, 584, 2184, 2210))], C(1035, 1110, 2184, 2210, marcas=[("nA", 1035, 1110)]))],
                 lab="de tarifas.md", lcls="ok"))
# servicio · resumen ejecutivo vs. alcance (las líneas se re-parten, como un párrafo más angosto)
F_SERV = (tile("rB", [linea(R(319, 647, 322, 348, marcas=[("mB", 531, 646)])), linea(R(652, 899, 322, 348)),
                      linea(R(906, 1085, 322, 348))], lab=SUP),
          tile("gB", [linea(C(418, 640, 1079, 1105, marcas=[("nB1", 436, 638)])),
                      linea(C(418, 703, 1135, 1161, marcas=[("nB2", 437, 570)])),
                      linea(C(707, 1004, 1135, 1161), sangria=IND)], lab="de notas_reunion.md", lcls="ok"))
# cliente · nota de la inversión vs. encabezado (título + Para)
F_CLI = (tile("rC", [linea(R(321, 556, *YN)), linea(R(560, 801, *YN, marcas=[("mC", 560, 797)])), linea(R(805, 1138, *YN))], lab=SUP),
         '<div class="pila">'
         + tile("gC", [linea(C(405, 802, 170, 219, marcas=[("nC1", 413, 794)], esc=1.6))], bg="#0f4c5c", lab="de notas_reunion.md", lcls="ok")
         + tile("gC2", [linea(C(405, 668, 290, 323, marcas=[("nC2", 414, 658)]))], bg="#e8dcc6") + '</div>')
# dato · la meta inventada vs. el dato de la reunión
F_DATO = (tile("rD", [celdas([linea(R(334, 577, 625, 652)), linea(R(583, 723, 625, 652))],
                             R(964, 1036, 625, 652, marcas=[("mD", 964, 1036)]))], lab=SUP),
          tile("gD", [linea(C(418, 659, 770, 796, marcas=[("nD1", 509, 658)])),
                      linea(C(663, 929, 770, 796, marcas=[("nD2", 663, 928)]), sangria=IND),
                      linea(C(933, 1094, 770, 796, marcas=[("nD3", 933, 1093)]), sangria=IND)],
               lab="de notas_reunion.md", lcls="ok"))

FILAS = [("f1", "Precio", F_PRECIO), ("f2", "Servicio", F_SERV), ("f3", "Cliente", F_CLI), ("f4", "Dato", F_DATO)]
COMPARA = ('<div class="cmp" id="cmp"><div class="cam" id="cam2"><div class="cmp-in">'
           '<div class="cmp-h" id="cmp-h"><div class="col-h" id="hL"><b>Pedido rápido</b><span>propuesta_hotel.md</span></div><div class="gut"></div>'
           '<div class="col-h ok" id="hR"><b>Pedido completo</b><span>propuestas/propuesta_casa_marea.html</span></div></div>'
           + "".join(f'<div class="fila" id="{fid}"><div class="cel izq" id="{fid}-l">{a}</div>'
                     f'<div class="gut"><span class="cat" id="{fid}-c">{cat}</span></div><div class="cel der" id="{fid}-r">{b}</div></div>'
                     for fid, cat, (a, b) in FILAS)
           + '</div></div></div>')

cuerpo = escena("s", 0, DUR, pantalla("cam",
    f'<div id="mb-c">{menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-vs">{VS05}</div>'
    + CTX
    + f'<div id="mb-f">{menubar("mf", "Finder", FINDER_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-fd">{FINDER}</div>'
    + f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-sf">{SAFARI}</div>'
    + CURSOR("cur")) + COMPARA)

_FINAL05 = ["#u1", "#rd1", "#rd2", "#rd3", "#rd4", "#rd1-2", "#rd2-2", "#rd3-2", "#rd4-2", "#ans", "#u2", "#g-wr", "#wr-2", "#res"]
CSS = CSS05 + """
/* estado final de la 05: transcript completo, terminal anclada abajo, propuesta en el explorador */
""" + ", ".join(_FINAL05) + """ { display: block !important; }
#x-pd, #x-pc { display: flex !important; }
#rd1-d, #rd2-d, #rd3-d, #rd4-d, #wr-d { color: #2c7a39; }
#v-term { justify-content: flex-end; }
#v-term > * { flex-shrink: 0; }
#ctx { opacity: 0; background: #f6f6f6; }
.fdb { display: inline-flex; align-items: center; gap: 5px; }
#fd .fd-r { gap: 20px; }
#fd .fd-item { width: 132px; }
#fd .fd-item span { word-break: break-all; }
#cur { opacity: 0; }
/* Safari */
.cm { position: absolute; left: 0; top: 0; width: 1536px; background: #f6f1e7; }
.cm img { width: 1536px; display: block; }
.hot { position: absolute; }
.foco { position: absolute; border: 2px solid #d9653b; background: rgba(217,101,59,.08); border-radius: 5px; opacity: 0; }
#a-sf .sf-addr { width: 640px; margin-left: -320px; font-size: 12px; }
/* comparación editorial */
.cmp { position: absolute; inset: 0; background: var(--ground); opacity: 0; z-index: 40; overflow: hidden; }
.cmp-in { position: absolute; inset: 0; padding: 34px 40px 40px; display: flex; flex-direction: column; justify-content: space-between; }
.cmp-h, .fila { display: grid; grid-template-columns: minmax(0, 1fr) 130px minmax(0, 1fr); align-items: center; }
.col-h { display: flex; flex-direction: column; gap: 4px; padding-bottom: 12px; border-bottom: 3px solid #e2a535; }
.col-h.ok { border-bottom-color: #3f8f6b; }
#hL { align-items: flex-end; text-align: right; }   /* los dos títulos pegados al centro: entran en el zoom de cada fila */
.fila { opacity: .55; }
.col-h b { font-size: 40px; font-weight: 800; letter-spacing: -.02em; color: var(--ink); line-height: 1.1; }
.col-h span { font-family: var(--mono); font-size: 20px; color: #6b7078; }
.cel { display: flex; }
.cel.izq { justify-content: flex-end; } .cel.der { justify-content: flex-start; }
.gut { display: flex; justify-content: center; }
.cat { font-size: 21px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #8b8478; }
.tile { position: relative; display: inline-flex; flex-direction: column; gap: 4px; padding: 16px 22px; border-radius: 14px;
  box-shadow: 0 0 0 1px rgba(60,45,30,.12), 0 6px 18px rgba(60,45,30,.06); }
.pila { display: flex; flex-direction: column; align-items: flex-start; gap: 10px; }
.lnx { display: flex; align-items: center; }
.cdx { display: flex; align-items: center; gap: 44px; }
.cdx-c { display: flex; flex-direction: column; gap: 4px; }
.rcx { position: relative; display: inline-block; background-repeat: no-repeat; flex: none; }
.mkx { position: absolute; top: 2px; bottom: 1px; border-radius: 4px; transform-origin: 0 50%; transform: scaleX(0); }
.mkx.am { background: rgba(226,165,53,.30); border-bottom: 3px solid #e2a535; mix-blend-mode: multiply; }
.mkx.ok { background: rgba(63,143,107,.18); border-bottom: 3px solid #3f8f6b; mix-blend-mode: multiply; }
#gC .mkx.ok { mix-blend-mode: normal; background: none; border: 2.5px solid #8fd3b0; border-radius: 7px; }
.pill { position: absolute; top: -17px; right: 18px; z-index: 3; padding: 3px 14px 5px; border-radius: 999px; font-size: 20px;
  line-height: 24px; font-weight: 800; white-space: nowrap; opacity: 0; }
.pill.am { background: #fdf1d8; border: 1.5px solid #e2a535; color: #8f5c00; }
.pill.ok { background: #e6f2eb; border: 1.5px solid #3f8f6b; color: #2a6b4e; }
"""
escribir("06_wow", DUR, cuerpo, css_extra=CSS)
