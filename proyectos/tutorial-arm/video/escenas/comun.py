# Piezas comunes del tutorial de Bizzgrowth ARM (kit 16:9 del AI Challenge).
import html as H
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
os.chdir(RAIZ)
from componentes import *  # noqa: E402,F401,F403
from componentes import pagina  # noqa: E402

TIEMPOS = json.load(open(os.path.join(RAIZ, "tiempos.json"), encoding="utf-8"))
FECHA = "sáb 12 dic"
COLA = 0.45   # silencio tras la última palabra de la toma

CSS_BASE = """
.wall { background: #f6f3ec !important; }
.shotw { position: absolute; left: 0; top: 0; width: 1536px; }
.shotw img { width: 1536px; display: block; }
.shotw.n img { width: 1526px; }
.hl { position: absolute; border-radius: 10px; box-shadow: 0 0 0 3px rgba(217,101,59,.9), 0 0 0 9px rgba(217,101,59,.18); opacity: 0; }
.tit { position: absolute; inset: 0; background: #f6f3ec; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 26px; z-index: 50; }
.tit .num { width: 92px; height: 92px; border-radius: 50%; background: #1c3259; color: #fff; display: grid; place-items: center; font: 800 46px var(--font); }
.tit .txt { font: 800 104px var(--font); letter-spacing: -.035em; color: #1e2229; }
.tit .sub { font: 600 34px var(--font); color: #6b7078; }
"""


def voz(take, off):
    """Duración de la escena para una toma que arranca en `off` segundos (voz continua: la duración exacta del bloque)."""
    if off == 0 and "dur" in TIEMPOS[take]:
        return TIEMPOS[take]["dur"]
    return round(off + TIEMPOS[take]["fin"] + COLA, 2)


def prelude(take, off, dur=0):
    pal = json.dumps(TIEMPOS[take]["pal"], ensure_ascii=False)
    txt = json.dumps(TIEMPOS[take].get("texto", ""), ensure_ascii=False)
    return f"""
const OFF = {off}, DUR = {dur};
const PAL = {pal};
const TXT = {txt}, FIN = {TIEMPOS[take]["fin"]};
const _n = (s) => s.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").replace(/[^a-z0-9]/g, "");
/** Inicio (s de la escena) de la k-ésima palabra que empieza como `q` (k desde 1). fin=true → final de la palabra. */
function w(q, k = 1, fin = false) {{
  const qq = _n(q); let c = 0;
  for (const p of PAL) {{ if (_n(p[2]).startsWith(qq)) {{ c++; if (c === k) return OFF + (fin ? p[1] : p[0]); }} }}
  // respaldo (otra voz, whisper la escribió distinto): posición proporcional de la palabra en el texto del bloque
  const ws = TXT.split(" "); let pos = 0; c = 0;
  for (const x of ws) {{ if (_n(x).startsWith(qq)) {{ c++; if (c === k) {{ console.warn("w(): estimada", q, k); return OFF + FIN * (pos + (fin ? x.length : 0)) / TXT.length; }} }} pos += x.length + 1; }}
  throw new Error("palabra no encontrada: " + q + " #" + k);
}}
/** Movimiento por tramos de una propiedad, en UN solo tween (robusto a saltos hacia atrás del render).
 *  pista(tl, "#gh", "y", 0, [[t0, dur, valor, ease], ...]) */
function pista(tl, sel, prop, ini, tramos) {{
  const kf = []; let t = 0, v = ini;
  for (const [t0, d, val, ease] of tramos) {{
    if (t0 > t) kf.push({{ [prop]: v, duration: t0 - t, ease: "none" }});
    kf.push({{ [prop]: val, duration: d, ease: ease || "power2.inOut" }}); t = Math.max(t, t0) + d; v = val;
  }}
  tl.set(sel, {{ [prop]: ini }}, 0);
  tl.to(sel, {{ keyframes: kf }}, 0);
}}
"""


def titulo(tid, num, texto, sub=""):
    n = f'<div class="num">{num}</div>' if num else ""
    s = f'<div class="sub">{sub}</div>' if sub else ""
    return f'<div class="tit" id="{tid}">{n}<div class="txt">{texto}</div>{s}</div>'


def shot(sid, img, top=0, extra="", n=False):
    """Captura real dentro de la página de Safari (1536 px lógicos de ancho; n=True: capturas de página completa de 1526)."""
    return f'<div class="shotw{" n" if n else ""}" id="{sid}" style="top:{top}px">{extra}<img src="capturas/{img}" alt=""/></div>'


def hl(hid, x, y, w, h, r=10):
    return f'<div class="hl" id="{hid}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r}px"></div>'


def escribir_escena(nombre, take, off, cuerpo, css="", dur=None, extra_js=""):
    dur = dur or voz(take, off)
    js = open(os.path.join(AQUI, nombre + ".js"), encoding="utf-8").read()
    open(nombre + ".html", "w", encoding="utf-8").write(
        pagina("escena", dur, cuerpo, prelude(take, off, dur) + extra_js + js, CSS_BASE + css))
    json.dump({"take": take, "off": off, "dur": dur}, open(os.path.join(RAIZ, "meta", nombre + ".json"), "w"))
    print(f"{nombre}.html listo ({dur} s)")

FAV_ARM = '<img src="assets/favicon.svg" alt=""/>'
