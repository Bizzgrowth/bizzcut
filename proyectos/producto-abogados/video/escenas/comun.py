# Piezas comunes del video de producto de Bizzgrowth Abogados (16:9, Mac real a pantalla completa, Safari con el panel
# real de Vega & Andrade Abogados capturado al 125 % —Honorarios al 100 %, donde cabe entero—; el iPhone con WhatsApp
# va al lado del panel, tapando justo el menú lateral). Sin láminas, tarjetas ni paleta del challenge.
# Capturas: capturas/**/*.png a 3072 px de ancho = 1536 puntos lógicos (la página de Safari mide 1536 × 788).
# Tiempos: video/tiempos.json (palabras de la voz de cada bloque, relativas al inicio de la escena).
import html as H
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
os.chdir(RAIZ)
from componentes import *  # noqa: E402,F401,F403
from componentes import pagina, pantalla, menubar, safari, escena, CURSOR, SAFARI_MENUS  # noqa: E402

TIEMPOS = json.load(open(os.path.join(RAIZ, "tiempos.json"), encoding="utf-8"))
FECHA = "lun 14 dic"
Y = 76            # barra de menú + barra de Safari (puntos lógicos)
GH_FAV = ('<svg width="14" height="14" viewBox="0 0 16 16"><path fill="#1f2328" d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 '
          '0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 '
          '2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 '
          '2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 '
          '1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>')
VEGA_FAV = '<img src="assets/vega.svg" alt="" style="width:14px;height:14px;border-radius:3px"/>'
CW_FAV = ('<svg width="14" height="14" viewBox="0 0 16 16"><circle cx="8" cy="8" r="8" fill="#1f93ff"/>'
          '<path d="M5 5.2h6a1 1 0 011 1V10a1 1 0 01-1 1H7.2L5 12.6V6.2a1 1 0 011-1z" fill="#fff"/></svg>')

CSS = """
.wall { background: linear-gradient(150deg, #b7a39a 0%, #d6c6bb 45%, #ebdfd0 100%) !important; }
.cap { position:absolute; left:0; top:0; width:1536px; }
.cap img { display:block; width:1536px; }
.cap-s { position:relative; }
.est { position:absolute; left:0; top:0; width:1536px; }
.hl { position:absolute; border-radius:10px; box-shadow: 0 0 0 3px rgba(10,122,255,.78), 0 0 0 9px rgba(10,122,255,.13);
      opacity:0; pointer-events:none; z-index:20; }
.tapa { position:absolute; z-index:6; }
.rec { position:absolute; overflow:hidden; z-index:6; }
.rec img { position:absolute; width:1536px; }
"""


# ---------------------------------------------------------------- tiempos de la voz
def prelude(nombre, dur):
    T = TIEMPOS[nombre]
    return f"""
const DUR = {dur};
const PAL = {json.dumps(T["pal"], ensure_ascii=False)};
const TXT = {json.dumps(T["texto"], ensure_ascii=False)}, FIN = {T["fin"]};
const _n = (s) => s.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").replace(/[^a-z0-9]/g, "");
/** Inicio (s de la escena) de la k-ésima palabra que empieza como `q` (k desde 1). fin=true → final de la palabra. */
function w(q, k = 1, fin = false) {{
  const qq = _n(q); let c = 0;
  for (const p of PAL) {{ if (_n(p[2]).startsWith(qq)) {{ c++; if (c === k) return fin ? p[1] : p[0]; }} }}
  throw new Error("palabra no encontrada: " + q + " #" + k);
}}
/** Movimiento por tramos de una propiedad en UN solo tween (robusto a saltos hacia atrás del render). */
function pista(tl, sel, prop, ini, tramos) {{
  const kf = []; let t = 0, v = ini;
  for (const [t0, d, val, ease] of tramos) {{
    if (t0 > t) kf.push({{ [prop]: v, duration: t0 - t, ease: "none" }});
    kf.push({{ [prop]: val, duration: d, ease: ease || "sine.inOut" }}); t = Math.max(t, t0) + d; v = val;
  }}
  tl.set(sel, {{ [prop]: ini }}, 0);
  tl.to(sel, {{ keyframes: kf }}, 0);
}}
/** Un solo resaltado sutil a la vez. */
function marcar(tl, sel, t0, t1) {{
  tl.fromTo(sel, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, t0);
  tl.to(sel, {{ opacity: 0, duration: 0.35 }}, t1);
}}
/** Cambio de estado de la interfaz: sale y entra en el mismo instante (sin fundidos). */
function estado(tl, sale, entra, t) {{ tl.set(sale, {{ opacity: 0 }}, t); tl.set(entra, {{ opacity: 1 }}, t); }}
/** Igual, con un fundido muy corto. */
function funde(tl, sale, entra, t, d = 0.18) {{ tl.to(entra, {{ opacity: 1, duration: d }}, t); tl.set(sale, {{ opacity: 0 }}, t + d); }}
/** Punto de pantalla a partir de un punto de la página (suma la barra de Safari). */
const pt = (x, y) => ({{ x, y: y + {Y} }});
// Acercamiento con bordes exactos (puntos lógicos de pantalla): borde izquierdo L (p. ej. justo en el borde del menú
// lateral) y borde superior T (en una línea en blanco). Visible: 1536/s × 864/s.
function encuadreBorde(tl, t, s, L, T, d = 1.4) {{ tl.to("#cam", {{ scale: s, x: -L * 1.25 * s, y: -T * 1.25 * s, duration: d, ease: "power2.inOut" }}, t); }}
/** Burbujas del chat: aparecen una a una (display) con su sonido. */
function burbuja(M, sel, t, sonido = "envio") {{ M.on(sel, t, "block"); M.sonido(t, sonido, {{ db: -10 }}); }}
"""


def escribir(nombre, cuerpo, css=""):
    dur = TIEMPOS[nombre]["dur"]
    js = open(os.path.join(AQUI, nombre + ".js"), encoding="utf-8").read()
    open(nombre + ".html", "w", encoding="utf-8").write(pagina("escena", dur, escena("s", 0, dur, cuerpo), prelude(nombre, dur) + js, CSS + CSS_FONO + css))
    json.dump({"take": nombre, "dur": dur}, open(os.path.join(RAIZ, "meta", nombre + ".json"), "w"))
    print(f"{nombre}.html listo ({dur} s)")


# ---------------------------------------------------------------- capturas dentro de Safari
def cap(cid, ruta, oculto=False, extra="", z=1):
    """Captura real (1536 puntos de ancho) en el área de página de Safari; lo que se desplaza va en #<cid>-s."""
    st = f"z-index:{z};" + ("opacity:0;" if oculto else "")
    return f'<div class="cap" id="{cid}" style="{st}"><div class="cap-s" id="{cid}-s"><img src="capturas/{ruta}" alt=""/>{extra}</div></div>'


def scroll_cap(cid, fija, alta, lado=370, barra=75, oculto=False, extra=""):
    """Página del panel que se desplaza como en el navegador: el menú lateral (lado) y la barra de arriba (barra) quedan
    quietos (captura normal `fija`) y el contenido se mueve (captura alta `alta`, misma pantalla con la ventana más alta).
    Lo que se desplaza va en #<cid>-s (y lógico negativo = hacia abajo); `extra` (recuadros) va dentro, en coordenadas de
    la captura alta."""
    st = "opacity:0;" if oculto else ""
    return (f'<div class="cap" id="{cid}" style="{st}"><img src="capturas/{fija}" alt=""/>'
            f'<div style="position:absolute;left:{lado}px;top:{barra}px;width:{1536 - lado}px;height:{788 - barra}px;overflow:hidden">'
            f'<div id="{cid}-s" style="position:absolute;left:{-lado}px;top:{-barra}px;width:1536px">'
            f'<img src="capturas/{alta}" style="display:block;width:1536px" alt=""/>{extra}</div></div></div>')


def tapa(tid, x, y, w_, h_, color="#ffffff"):
    """Tapa del color del fondo sobre algo que todavía no ha pasado (se quita cuando pasa)."""
    return f'<div class="tapa" id="{tid}" style="left:{x}px;top:{y}px;width:{w_}px;height:{h_}px;background:{color}"></div>'


def hl(hid, x, y, w_, h_, r=10):
    return f'<div class="hl" id="{hid}" style="left:{x}px;top:{y}px;width:{w_}px;height:{h_}px;border-radius:{r}px"></div>'


def rec(rid, ruta, x, y, w_, h_, estilo=""):
    """Trozo de una captura en su sitio (para revelar una fila o un texto sobre otra captura del mismo encuadre)."""
    return (f'<div class="rec" id="{rid}" style="left:{x}px;top:{y}px;width:{w_}px;height:{h_}px;{estilo}">'
            f'<img src="capturas/{ruta}" style="left:{-x}px;top:{-y}px" alt=""/></div>')


def mac(pagina_html, dominio="localhost", fav=None, hora="23:12", extra="", app="Safari", fecha=None):
    """Mac a pantalla completa con Safari (cámara #cam, cursor #cur)."""
    return pantalla("cam", menubar("m", app, SAFARI_MENUS, fecha=fecha or FECHA, hora=hora)
                    + f'<div class="app" id="sf-app">{safari("sf", dominio, pagina_html, favicon=fav)}</div>'
                    + extra + CURSOR("cur"))


# ---------------------------------------------------------------- iPhone con WhatsApp (va fuera de la cámara del Mac)
SIGNAL = '<svg width="18" height="12" viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
WIFI_W = '<svg width="16" height="12" viewBox="0 0 16 12"><path d="M8 11.5l2.2-2.6a3.4 3.4 0 00-4.4 0zM3.4 6.4l1.2 1.4a5.3 5.3 0 016.8 0l1.2-1.4a7.2 7.2 0 00-9.2 0zM1 3.6l1.2 1.4a9 9 0 0111.6 0L15 3.6a10.9 10.9 0 00-14 0z"/></svg>'
BAT_W = '<svg width="26" height="12" viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3" fill="none" stroke="currentColor" opacity=".4"/><rect x="2" y="2" width="15" height="8" rx="1.6"/><path d="M24 4v4a2 2 0 000-4z" opacity=".4"/></svg>'
CHEV_IOS = '<svg width="12" height="20" viewBox="0 0 12 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M10 2L2 10l8 8"/></svg>'
TICKS = '<svg width="16" height="11" viewBox="0 0 16 11"><path d="M1 6l3 3 6-7M6 9l1 1 6-8" stroke="#53bdeb" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>'


def telefono(pid, pantallas, x, y, escala=1.0, hora="23:10"):
    return (f'<div class="phone" id="{pid}" style="left:{x}px;top:{y}px;transform:scale({escala})">'
            f'<div class="ph-btn b1"></div><div class="ph-btn b2"></div><div class="ph-btn b3"></div><div class="ph-btn b4"></div>'
            f'<div class="ph-scr-w"><div class="ph-island"></div>{pantallas}'
            f'<div class="ph-status"><span id="{pid}-hora">{hora}</span><span class="ph-si">{SIGNAL}{WIFI_W}{BAT_W}</span></div>'
            f'<div class="ph-home"></div></div></div>')


def wa_chat(sid, nombre, mensajes, avatar="assets/vega.svg", estado="en línea", oculto=False):
    """WhatsApp (iOS) visto desde el teléfono de la clienta. mensajes: [(id, 'out'|'in', html, hora)];
    'out' = lo que escribe el cliente (verde), 'in' = el estudio (Inés). html puede traer <img class="wa-foto">."""
    burb = ""
    for mid, lado, txt, hora in mensajes:
        tk = TICKS if lado == "out" else ""
        cls = " foto" if "wa-foto" in txt else ""
        burb += (f'<div class="wa-m {lado}{cls}" id="{mid}"><span class="wa-tx">{txt}</span>'
                 f'<span class="wa-hr">{hora}{tk}</span></div>')
    return (f'<div class="ph-scr wa-chat" id="{sid}" style="{"opacity:0" if oculto else ""}">'
            f'<div class="wc-top"><span class="wc-back">{CHEV_IOS}</span><img class="wc-av" src="{avatar}" alt=""/>'
            f'<span class="wc-n"><b>{nombre}</b><i id="{sid}-st">{estado}</i></span>'
            '<span class="wc-ic"><svg width="24" height="18" viewBox="0 0 24 18" fill="none" stroke="#007aff" stroke-width="1.8"><rect x="1" y="2" width="15" height="14" rx="3"/><path d="M16 7l7-4v12l-7-4z"/></svg>'
            '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="#007aff" stroke-width="1.8"><path d="M4 2h3l2 5-2 1.5a11 11 0 005 5L13.5 11l5 2v3a2 2 0 01-2 2A15 15 0 012 4a2 2 0 012-2z"/></svg></span></div>'
            f'<div class="wc-body" id="{sid}-body"><div class="wc-fecha">Hoy</div>{burb}'
            f'<div class="wa-m in wa-typing" id="{sid}-typ"><i></i><i></i><i></i></div></div>'
            '<div class="wc-bar"><span class="wc-plus">+</span><span class="wc-in" id="' + sid + '-in"></span>'
            '<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#007aff" stroke-width="1.8"><rect x="2" y="5" width="18" height="13" rx="3"/><circle cx="11" cy="11.5" r="3.5"/></svg>'
            '<svg width="18" height="22" viewBox="0 0 18 22" fill="none" stroke="#007aff" stroke-width="1.8"><rect x="5" y="1" width="8" height="13" rx="4"/><path d="M2 10a7 7 0 0014 0M9 17v4"/></svg></div></div>')


CSS_FONO = """
.phone { position: absolute; width: 414px; height: 868px; border-radius: 68px; background: #1d1d1f; padding: 12px;
         box-shadow: 0 0 0 2px #3a3a3c, 0 50px 110px rgba(0,0,0,.35), 0 16px 36px rgba(0,0,0,.22); transform-origin: 50% 50%; z-index: 40; }
.ph-btn { position: absolute; background: #2c2c2e; border-radius: 3px; width: 4px; }
.ph-btn.b1 { left: -4px; top: 170px; height: 34px; } .ph-btn.b2 { left: -4px; top: 225px; height: 62px; }
.ph-btn.b3 { left: -4px; top: 300px; height: 62px; } .ph-btn.b4 { right: -4px; top: 250px; height: 96px; }
.ph-scr-w { position: relative; width: 390px; height: 844px; border-radius: 56px; overflow: hidden; background: #fff; font-family: var(--ui); }
.ph-island { position: absolute; left: 50%; top: 11px; width: 124px; height: 36px; margin-left: -62px; border-radius: 20px; background: #000; z-index: 9; }
.ph-status { position: absolute; left: 0; right: 0; top: 0; height: 54px; display: flex; align-items: center; justify-content: space-between;
             padding: 4px 34px 0 46px; font: 600 17px var(--ui); color: #000; z-index: 8; }
.ph-si { display: flex; gap: 6px; align-items: center; } .ph-si svg { fill: currentColor; }
.ph-home { position: absolute; left: 50%; bottom: 8px; width: 140px; height: 5px; margin-left: -70px; border-radius: 3px; background: #111; z-index: 9; }
.ph-scr { position: absolute; inset: 0; }
.wa-chat { background: #efe7de; }
.wc-top { position: absolute; left: 0; right: 0; top: 0; height: 104px; padding-top: 54px; background: #f6f6f6; border-bottom: 1px solid #ddd;
          display: flex; align-items: center; gap: 10px; padding-left: 10px; padding-right: 16px; z-index: 5; }
.wc-back { color: #007aff; display: inline-flex; }
.wc-av { width: 38px; height: 38px; border-radius: 19px; }
.wc-n { display: flex; flex-direction: column; flex: 1; } .wc-n b { font: 600 16px var(--ui); color: #000; } .wc-n i { font-style: normal; font-size: 12.5px; color: #667781; }
.wc-ic { display: flex; gap: 22px; align-items: center; }
.wc-body { position: absolute; left: 0; right: 0; top: 104px; bottom: 84px; padding: 12px 12px; display: flex; flex-direction: column; gap: 6px;
           justify-content: flex-end; overflow: hidden; }
.wc-fecha { align-self: center; background: #fff; color: #54656f; font-size: 12.5px; padding: 4px 10px; border-radius: 8px; margin-bottom: 6px; box-shadow: 0 1px .5px rgba(0,0,0,.13); }
.wa-m { max-width: 80%; padding: 7px 10px 6px; border-radius: 10px; font-size: 15.5px; line-height: 1.32; color: #111b21; position: relative;
        box-shadow: 0 1px .5px rgba(0,0,0,.13); display: none; flex-shrink: 0; }
.wa-m.in { align-self: flex-start; background: #fff; border-top-left-radius: 3px; }
.wa-m.out { align-self: flex-end; background: #d9fdd3; border-top-right-radius: 3px; }
.wa-m.foto { padding: 4px 4px 6px; }
.wa-foto { display: block; width: 230px; border-radius: 7px; }
.wa-hr { float: right; margin: 6px 0 -4px 10px; font-size: 11px; color: #667781; display: inline-flex; gap: 3px; align-items: center; }
.wa-typing { padding: 12px 14px; } .wa-typing i { display: inline-block; width: 8px; height: 8px; border-radius: 4px; background: #9aa3a8; margin: 0 2px; }
.wc-bar { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; background: #f6f6f6; border-top: 1px solid #ddd; display: flex; align-items: flex-start;
          gap: 12px; padding: 10px 14px 0; }
.wc-plus { color: #007aff; font-size: 30px; line-height: 30px; }
.wc-in { flex: 1; height: 34px; border-radius: 17px; background: #fff; border: 1px solid #ddd; padding: 6px 12px; font-size: 15.5px; color: #111b21;
         overflow: hidden; white-space: nowrap; }
"""
