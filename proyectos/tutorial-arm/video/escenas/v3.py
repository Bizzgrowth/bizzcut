# Piezas de la versión 3 (estilo "grabación de pantalla"): todo es la pantalla real de un Mac, sin láminas ni tarjetas.
# Capturas de la app y de GitHub al 125 % de zoom (capturas/v3/*.png, 1920 px de ancho = 1536 puntos lógicos).
from comun import *  # noqa: F401,F403
from comun import TIEMPOS, CSS_BASE  # noqa: F401

FECHA = "sáb 12 dic"
V3 = "capturas/v3"
Y = 76            # alto de la barra de menú + la barra de Safari (puntos lógicos)
PAG_H = 788       # alto visible de la página en Safari


def fusion(nombre, tomas, cola=0.0):
    """Une varias tomas de voz seguidas en una sola escena (un plano continuo): palabras con su tiempo dentro de la escena."""
    pal, off, txt = [], 0.0, []
    for t in tomas:
        pal += [[a + off, b + off, w] for a, b, w in TIEMPOS[t]["pal"]]
        txt.append(TIEMPOS[t]["texto"])
        off += TIEMPOS[t]["dur"]
    TIEMPOS[nombre] = {"dur": round(off + cola, 4), "fin": off, "pal": pal, "texto": " ".join(txt)}
    return TIEMPOS[nombre]["dur"]


CSS_V3 = """
.wall { background: linear-gradient(150deg, #9fb6d9 0%, #c9b8dc 45%, #e9c9b5 100%) !important; }
.rot { position:absolute; left:32px; bottom:30px; z-index:90; padding: 9px 18px; border-radius: 12px;
       background: rgba(30,30,32,.72); color:#fff; font: 600 23px var(--ui); letter-spacing:.005em;
       box-shadow: 0 6px 22px rgba(0,0,0,.18); opacity:0; }
.rot b { font-weight: 700; color: rgba(255,255,255,.62); margin-right: 8px; }
.pg { position:absolute; left:0; top:0; width:1536px; }
.pg img, img.pg { width:1536px; display:block; }
.pp { position:absolute; left:0; top:0; width:1536px; height:788px; overflow:hidden; background:#f8f9fb; }
.pp > img { position:absolute; left:0; top:0; width:1536px; }
.pp-c { position:absolute; left:320px; top:80px; width:1216px; height:708px; overflow:hidden; }
.pp-c img { position:absolute; left:-320px; top:-80px; width:1536px; }
.hl3 { position:absolute; border-radius:12px; box-shadow: 0 0 0 3px rgba(10,122,255,.75), 0 0 0 9px rgba(10,122,255,.14); opacity:0; pointer-events:none; }
.blank { position:absolute; inset:0; background:#fff; }
"""


def rotulo(rid, paso, texto):
    """Rótulo discreto abajo a la izquierda (estilo nativo y neutro)."""
    b = f"<b>Paso {paso}</b>" if paso else ""
    return f'<div class="rot" id="{rid}">{b}{texto}</div>'


def img(iid, nombre, top=0, extra_style=""):
    return f'<img class="pg" id="{iid}" src="{V3}/{nombre}.png" style="top:{top}px;{extra_style}" alt=""/>'


def panel_pag(pid, base, alto=None):
    """Página del panel: barra lateral y cabecera fijas (captura normal) y el contenido con scroll (captura alta)."""
    c = f'<div class="pp-c"><img id="{pid}-c" src="{V3}/{alto}.png" alt=""/></div>' if alto else ""
    return f'<div class="pp" id="{pid}"><img src="{V3}/{base}.png" alt=""/>{c}</div>'


def hl3(hid, x, y, w, h, r=12):
    return f'<div class="hl3" id="{hid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px"></div>'


def mac_safari(dominio, pagina, hora, favicon=None, tinte="#f6f6f6", extra=""):
    return pantalla("cam", menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora=hora)
                    + f'<div class="app">{safari("sf", dominio, pagina, favicon=favicon, tinte=tinte)}</div>' + extra + CURSOR("cur"))


JS_V3 = """
/** Rótulo discreto: aparece y se va con un fundido corto. */
function rot(tl, sel, t0, t1) {
  tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.35, immediateRender: false }, t0);
  if (t1 != null) tl.to(sel, { opacity: 0, duration: 0.35 }, t1);
}
/** Un solo resaltado sutil a la vez. */
function marcar(tl, sel, t0, t1) {
  tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, t0);
  tl.to(sel, { opacity: 0, duration: 0.35 }, t1);
}
"""


def escribir_v3(nombre, take, cuerpo, css="", dur=None):
    escribir_escena(nombre, take, 0, cuerpo, css=CSS_V3 + css, dur=dur, extra_js=JS_V3 + JS_CC)


# Claude Code en la terminal integrada de VS Code: letra de 17 pt lógicos = 21 px reales en 1080p
CSS_CC = """
#v .term { font-size: 17px; line-height: 22px; justify-content: flex-end; padding: 6px 18px; min-height: 0; }
#v-panel { min-height: 0; overflow: hidden; } #v .v-main { min-height: 0; }
#v .tr { min-height: 22px; } #v .caret { width: 9px; height: 19px; }
#v .term .w { width: auto; white-space: pre-wrap; }
#t-in .tr:nth-child(2) { white-space: pre-wrap; padding-left: 2ch; text-indent: -2ch; }
.cl-logo { height: 22px; } .cl-svg { height: 66px; }
.dl-add { background: #e6ffec; } .dl-del { background: #ffebe9; }
.mdc { font-size: 16px !important; line-height: 25px !important; } .ml .n { width: 74px !important; }
.ex-r { height: 27px !important; font-size: 15.5px !important; } .v-side { width: 300px !important; }
"""

JS_CC = """
/** Maximiza el panel de la terminal con un clic en su botón (la vista natural pasa a terminal grande). */
function maximizar(M, tl, t) {
  const p = M.medir({ mx: "#v-panel .p-r .ci:nth-last-child(2)" }, { mostrar: ["#v-panel"] });
  M.curTo("cur", t - 0.75, { x: p.mx.x, y: p.mx.y }, 0.65);
  M.clic("cur", t);
  tl.set("#v .v-ed", { display: "none" }, t + 0.08);
  tl.set("#v-panel", { height: 0, flexGrow: 1, flexShrink: 1, flexBasis: "0%" }, t + 0.08);
  M.curTo("cur", t + 0.3, { x: p.mx.x - 380, y: p.mx.y + 120 }, 0.6);
}
"""
