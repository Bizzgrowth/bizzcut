# Piezas comunes del video de uso de BidStimate (estilo "grabación de pantalla": Mac real, Safari a pantalla completa,
# el panel real capturado al 125 %; sin láminas, tarjetas ni textos gráficos).
# Capturas: capturas/*.png a 1920 px de ancho = 1536 puntos lógicos (la página de Safari mide 1536×788).
# Coordenadas de capturas/medidas.json: puntos lógicos dentro de la página (x, y, ancho, alto).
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
MED = json.load(open(os.path.join(RAIZ, "capturas", "medidas.json"), encoding="utf-8"))
FECHA = "dom 13 dic"
HORA = "10:24"
Y = 76            # barra de menú + barra de Safari (puntos lógicos)
PAG_H = 788       # alto visible de la página
SIDEBAR_W = 90    # barra lateral oscura del panel (112 px de la captura)
FAB = (1387, 638, 130, 130)   # Bizz, botón flotante (fijo abajo a la derecha)
FAV = '<img src="assets/favicon.svg" alt="" style="width:14px;height:14px;border-radius:3px"/>'


def centro(k, dx=0.5, dy=0.5):
    """Centro (o punto relativo) de una medida, en coordenadas de pantalla (suma la barra de Safari)."""
    x, y, w, h = MED[k]
    return {"x": round(x + w * dx), "y": round(y + h * dy + Y)}


CSS = """
.wall { background: linear-gradient(150deg, #9fb6d9 0%, #c9b8dc 45%, #e9c9b5 100%) !important; }
.pg { position:absolute; left:0; top:0; width:1536px; display:block; }
.vp { position:absolute; left:0; top:0; width:1536px; height:788px; overflow:hidden; background:#f6f4ef; }
.vp > img:not(.fab) { position:absolute; left:0; top:0; width:1536px; }
.sb { position:absolute; left:0; top:0; width:90px; height:788px; overflow:hidden; z-index:5; }
.sb img { position:absolute; left:0; top:0; width:1536px; }
.fab { position:absolute; left:1387px; top:638px; width:130px; height:130px; z-index:6; }
.hl3 { position:absolute; border-radius:12px; box-shadow: 0 0 0 3px rgba(10,122,255,.75), 0 0 0 9px rgba(10,122,255,.14);
       opacity:0; pointer-events:none; z-index:8; }
.rot { position:absolute; left:32px; bottom:30px; z-index:90; padding: 9px 18px; border-radius: 12px;
       background: rgba(30,30,32,.72); color:#fff; font: 600 23px var(--ui); opacity:0; }
.tx { position:absolute; z-index:7; white-space:pre; overflow:hidden; }
.tx .c { display:none; }
"""


def img(iid, nombre, top=0, estilo=""):
    return f'<img class="pg" id="{iid}" src="capturas/{nombre}.png" style="top:{top}px;{estilo}" alt=""/>'


def alta(vid, nombre, lateral, z=1):
    """Página con scroll: la captura alta se mueve debajo de la barra lateral fija (tomada de una captura normal) y de Bizz."""
    return (f'<div class="vp" id="{vid}" style="z-index:{z}"><img id="{vid}-c" src="capturas/{nombre}.png" alt=""/>'
            f'<div class="sb"><img src="capturas/{lateral}.png" alt=""/></div>'
            f'<img class="fab" src="capturas/mascota.png" alt=""/></div>')


def alta_multi(vid, nombres, lateral, z=1, oculto=False, dentro=""):
    """Como alta(), con varios estados de la misma página alta (mismo scroll): #vid-0, #vid-1… (solo el primero visible)."""
    imgs = "".join(f'<img id="{vid}-{i}" src="capturas/{n}.png" style="position:absolute;left:0;top:0;width:1536px;opacity:{1 if i == 0 else 0}" alt=""/>'
                   for i, n in enumerate(nombres))
    return (f'<div class="vp" id="{vid}" style="z-index:{z};opacity:{0 if oculto else 1}"><div id="{vid}-c" style="position:absolute;left:0;top:0;width:1536px">{imgs}{dentro}</div>'
            f'<div class="sb"><img src="capturas/{lateral}.png" alt=""/></div>'
            f'<img class="fab" src="capturas/mascota.png" alt=""/></div>')


def recorte(rid, nombre, x, y, w, h, estilo=""):
    """Trozo de una captura en su sitio (x, y, w, h en puntos de la página): para revelar texto escrito o respuestas."""
    return (f'<div id="{rid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;z-index:6;{estilo}">'
            f'<img src="capturas/{nombre}.png" style="position:absolute;left:{-x}px;top:{-y}px;width:1536px" alt=""/></div>')


def tapa(tid, x, y, w, h, color, estilo=""):
    return f'<div id="{tid}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{color};z-index:7;{estilo}"></div>'


def hl3(hid, x, y, w, h, r=12):
    return f'<div class="hl3" id="{hid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px"></div>'


def hl_med(hid, k, pad=6, r=12, dy=0):
    x, y, w, h = MED[k]
    return hl3(hid, x - pad, y - pad + dy, w + 2 * pad, h + 2 * pad, r)


def texto(tid, x, y, txt, estilo):
    """Texto que se escribe letra a letra sobre un campo real (M.type sobre #tid)."""
    letras = "".join(f'<span class="c">{c}</span>' for c in txt)
    return f'<div class="tx" id="{tid}" style="left:{x}px;top:{y}px;{estilo}">{letras}</div>'


def mac(pagina_html, extra="", dl=False):
    """Mac a pantalla completa con Safari; la barra muestra solo el título de la página (sin dirección ni IP)."""
    return pantalla("cam", menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora=HORA)
                    + f'<div class="app">{safari("sf", "BidStimate", pagina_html, dl=dl, favicon=FAV, tinte="#f4f2ed")}</div>'
                    + extra + CURSOR("cur"))


def prelude(take, dur):
    pal = json.dumps(TIEMPOS[take]["pal"], ensure_ascii=False)
    txt = json.dumps(TIEMPOS[take].get("texto", ""), ensure_ascii=False)
    med = json.dumps({k: centro(k) for k in MED if MED[k]})
    return f"""
const DUR = {dur};
const PAL = {pal};
const TXT = {txt}, FIN = {TIEMPOS[take]["fin"]};
const C = {med};
const _n = (s) => s.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").replace(/[^a-z0-9]/g, "");
/** Inicio (s de la escena) de la k-ésima palabra que empieza como `q` (k desde 1). fin=true → final de la palabra. */
function w(q, k = 1, fin = false) {{
  const qq = _n(q); let c = 0;
  for (const p of PAL) {{ if (_n(p[2]).startsWith(qq)) {{ c++; if (c === k) return fin ? p[1] : p[0]; }} }}
  // respaldo (whisper la escribió distinto): posición proporcional de la palabra en el texto del bloque
  const ws = TXT.split(" "); let pos = 0; c = 0;
  for (const x of ws) {{ if (_n(x).startsWith(qq)) {{ c++; if (c === k) {{ console.warn("w(): estimada", q, k); return FIN * (pos + (fin ? x.length : 0)) / TXT.length; }} }} pos += x.length + 1; }}
  throw new Error("palabra no encontrada: " + q + " #" + k);
}}
/** Movimiento por tramos de una propiedad, en UN solo tween (robusto a saltos hacia atrás del render). */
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
/** Cambio de estado de la interfaz: lo que sale desaparece y lo que entra aparece en el mismo instante (sin fundidos). */
function estado(tl, sale, entra, t) {{ tl.set(sale, {{ opacity: 0 }}, t); tl.set(entra, {{ opacity: 1 }}, t); }}
/** Igual, con un fundido muy corto (para cambios dentro de la misma vista, como el zoom del visor). */
function funde(tl, sale, entra, t, d = 0.18) {{ tl.to(entra, {{ opacity: 1, duration: d }}, t); tl.set(sale, {{ opacity: 0 }}, t + d); }}
/** Punto de pantalla (suma la barra de Safari) */
const pt = (x, y) => ({{ x, y: y + {Y} }});
"""


def escribir(nombre, cuerpo, css="", dur=None):
    dur = dur or TIEMPOS[nombre]["dur"]
    js = open(os.path.join(AQUI, nombre + ".js"), encoding="utf-8").read()
    open(nombre + ".html", "w", encoding="utf-8").write(pagina("escena", dur, cuerpo, prelude(nombre, dur) + js, CSS + css))
    json.dump({"take": nombre, "dur": dur}, open(os.path.join(RAIZ, "meta", nombre + ".json"), "w"))
    print(f"{nombre}.html listo ({dur} s)")


def pantalla_escena(nombre, pagina_html, extra="", dl=False, css=""):
    dur = TIEMPOS[nombre]["dur"]
    escribir(nombre, escena("s", 0, dur, mac(pagina_html, extra, dl)), css=css, dur=dur)
