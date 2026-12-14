import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_01 · La pregunta · tramo 7.27–17.57 del montaje · 10.30 s · gráfica.
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048): ahí no va nada.
#  0      armada: nube de pensamiento (la propuesta que imaginabas) · chat genérico vacío · "tú" abajo
#  0.68   "¿Alguna vez": los ✓ de la nube se encienden (0.68 · 1.14 · 1.58)
#  1.84   "le han pedido algo": se escribe el pedido en el chat → 2.70 enviado
#  2.94   "inteligencia artificial": la IA piensa (tres puntos) hasta "les ha entregado"
#  6.29   "les ha entregado algo": llega la respuesta; lo que no coincide, en ámbar (6.83 · 7.05 · 7.29 · 7.50)
#  7.57   "completamente diferente": "≠" grande entre la nube y el chat
#  9.47   "tenían en mente": la nube late · quieta hasta 10.30
# Réplica (no captura): la ventana de chat es genérica, sin marca. Lo que responde sale de la corrida real run0
# ("Conserje IA", "[Tu empresa]", "hotel de 40–120 habitaciones", "$28.000.000"), la misma que muestra v2_02.
import math
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 10.30

S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=48):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S}>{paths}</g></svg>'


CHECK = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
I_PERSONA = '<circle cx="24" cy="16" r="8"/><path d="M8 42c1.5-9 7.6-14 16-14s14.5 5 16 14"/>'
I_HOTEL = ('<path d="M9 42V15l15-8 15 8v27"/><path d="M4 42h40"/><path d="M20 42v-9h8v9"/>'
           '<path d="M16 20h3M29 20h3M16 27h3M29 27h3"/>')
I_ENVIAR = '<path d="M24 38V12M13 22l11-11 11 11"/>'
I_CHAT = '<path d="M8 12a4 4 0 0 1 4-4h24a4 4 0 0 1 4 4v16a4 4 0 0 1-4 4H20l-9 7v-7h0a3 3 0 0 1-3-3z"/>'


def nube_path(cx, cy, rx, ry, n=12, fase=0.25, bulto=0.66):
    """Contorno de nube: n arcos que abomban hacia afuera sobre una elipse (y hacia abajo, sentido horario)."""
    pts = [(cx + rx * math.cos(fase + 2 * math.pi * k / n), cy + ry * math.sin(fase + 2 * math.pi * k / n)) for k in range(n)]
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for k in range(n):
        x1, y1 = pts[k]
        x2, y2 = pts[(k + 1) % n]
        r = math.hypot(x2 - x1, y2 - y1) * bulto
        d += f" A{r:.1f} {r:.1f} 0 0 1 {x2:.1f} {y2:.1f}"
    return d + " Z"


NUBE_W, NUBE_H = 900, 860
NUBE_D = nube_path(450, 420, 372, 356)

# ================================================================ izquierda · lo que imaginabas
FILAS = ["Web nueva", "Reservas directas", "Nuestras tarifas"]
filas = "".join(f'<div class="e01-fila"><span class="e01-ok" id="e01-ok{k}"><span class="e01-okin" id="e01-oki{k}">{CHECK}</span></span>'
                f'<b>{tx}</b></div>' for k, tx in enumerate(FILAS))
NUBE = f'''<div class="e01-nube" id="e01-nube">
  <svg class="e01-nsvg" width="{NUBE_W}" height="{NUBE_H}" viewBox="0 0 {NUBE_W} {NUBE_H}"><path d="{NUBE_D}"/></svg>
  <div class="e01-kick">LO QUE IMAGINABAS</div>
  <div class="e01-doc" id="e01-doc">
    <div class="e01-hero"><span class="e01-hic">{ico(I_HOTEL, 50)}</span><div><b>Propuesta</b><span>Hotel · 14 habitaciones</span></div></div>
    {filas}
  </div>
</div>
<i class="e01-burb" id="e01-bu0"></i><i class="e01-burb" id="e01-bu1"></i><i class="e01-burb" id="e01-bu2"></i>
<div class="e01-tu" id="e01-tu"><span>{ico(I_PERSONA, 84)}</span></div>'''

# ================================================================ derecha · chat genérico (sin marca)
PEDIDO = "Hazme una propuesta para un hotel."


def chip(cid, tx, mono=False):
    return f'<span class="e01-chip{" mono" if mono else ""}" id="{cid}">{tx}</span>'


CHAT = f'''<div class="e01-chat" id="e01-chat">
  <div class="e01-ch"><span class="e01-chic">{ico(I_CHAT, 34)}</span><b>Nuevo chat</b><span class="e01-dots3"><i></i><i></i><i></i></span></div>
  <div class="e01-cb">
    <div class="e01-hola" id="e01-hola"><span class="e01-holic">{ico(I_CHAT, 64)}</span><b>¿En qué te ayudo hoy?</b></div>
    <div class="e01-umw"><div class="e01-um" id="e01-um">{PEDIDO}</div></div>
    <div class="e01-pens" id="e01-pens"><i></i><i></i><i></i></div>
    <div class="e01-resp" id="e01-resp">
      <div class="e01-rl e01-rt" id="e01-r0">Propuesta: {chip("e01-c0", "Conserje IA")}</div>
      <div class="e01-rl" id="e01-r1">Preparada por {chip("e01-c1", "[Tu empresa]")}</div>
      <div class="e01-rl" id="e01-r2">Para un hotel de {chip("e01-c2", "40–120 habitaciones")}</div>
      <div class="e01-rl" id="e01-r3">Implementación {chip("e01-c3", "$28.000.000", True)}</div>
      <div class="e01-rf" id="e01-r4"><i style="width:92%"></i></div>
    </div>
  </div>
  <div class="e01-in" id="e01-in">
    <div class="e01-inf"><span class="e01-ph" id="e01-ph">Escribe un mensaje…</span><span class="tw" id="e01-tx">{PEDIDO}</span><i class="e01-car" id="e01-car"></i></div>
    <span class="e01-send" id="e01-send">{ico(I_ENVIAR, 34)}</span>
  </div>
</div>'''

DISTINTO = '<div class="e01-neq" id="e01-neq"><span>≠</span></div>'

CSS_PROPIO = r'''
.e01-nube { position: absolute; left: 30px; top: 28px; width: 900px; height: 860px; }
.e01-nsvg { position: absolute; left: 0; top: 0; overflow: visible; filter: drop-shadow(0 30px 40px rgba(52, 58, 150, .16)); }
.e01-nsvg path { fill: #fff; stroke: #e4def2; stroke-width: 3; }
.e01-kick { position: absolute; left: 0; right: 0; top: 146px; margin: 0 auto; width: max-content; padding: 12px 28px; border-radius: 999px;
  background: #eceeff; color: #4a52c9; font: 800 28px var(--font); letter-spacing: .14em; white-space: nowrap; }
.e01-doc { position: absolute; left: 190px; top: 236px; width: 520px; padding: 0 0 18px; border-radius: 30px; background: #fbfaf7;
  border: 2px solid #ebe5da; overflow: hidden; }
.e01-hero { display: flex; align-items: center; gap: 22px; height: 150px; padding: 0 32px; background: linear-gradient(120deg, #5a63e8, #7d86f0); color: #fff; }
.e01-hic { width: 84px; height: 84px; flex: none; border-radius: 24px; background: rgba(255, 255, 255, .2); display: grid; place-items: center; }
.e01-hic svg, .e01-tu svg, .e01-chic svg, .e01-send svg, .e01-ok svg { display: block; }
.e01-hero b { display: block; font: 800 52px/1 var(--font); letter-spacing: -.035em; }
.e01-hero span { display: block; margin-top: 10px; font: 700 28px var(--font); opacity: .92; white-space: nowrap; }
.e01-fila { display: flex; align-items: center; gap: 22px; height: 84px; padding: 0 34px; }
.e01-fila + .e01-fila { border-top: 2px solid #efeae0; }
.e01-fila b { font: 800 42px var(--font); letter-spacing: -.03em; white-space: nowrap; }
.e01-ok { position: relative; width: 54px; height: 54px; flex: none; border-radius: 50%; border: 3px dashed #c9cde8; }
.e01-okin { position: absolute; inset: -3px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; opacity: 0;
  box-shadow: 0 8px 16px -8px rgba(63, 143, 107, .7); }
.e01-burb { position: absolute; border-radius: 50%; background: #fff; border: 3px solid #e4def2; box-shadow: 0 12px 20px -12px rgba(52, 58, 150, .3); }
#e01-bu0 { left: 772px; top: 806px; width: 54px; height: 54px; }
#e01-bu1 { left: 842px; top: 872px; width: 36px; height: 36px; }
#e01-bu2 { left: 893px; top: 918px; width: 22px; height: 22px; }
.e01-tu { position: absolute; left: 930px; top: 880px; width: 150px; height: 150px; border-radius: 40px; background: #fff; border: 2px solid #ebe5da;
  display: grid; place-items: center; color: #5a63e8; box-shadow: 0 24px 40px -20px rgba(52, 58, 150, .35); }
/* ---------- chat (x 1060–1860, y 40–680) ---------- */
.e01-chat { position: absolute; left: 1060px; top: 40px; width: 800px; height: 640px; background: #fff; border: 2px solid #ebe5da; border-radius: 36px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 30px 56px -24px rgba(52, 58, 150, .28); overflow: hidden; }
.e01-ch { height: 92px; display: flex; align-items: center; gap: 18px; padding: 0 34px; border-bottom: 2px solid #efeae0; }
.e01-chic { width: 56px; height: 56px; border-radius: 18px; background: #f0ede6; color: #6b7078; display: grid; place-items: center; }
.e01-ch b { font: 800 36px var(--font); letter-spacing: -.02em; color: #1e2229; }
.e01-dots3 { margin-left: auto; display: flex; gap: 8px; } .e01-dots3 i { width: 10px; height: 10px; border-radius: 50%; background: #d8d3c8; }
.e01-cb { position: absolute; left: 0; right: 0; top: 94px; height: 444px; padding: 26px 34px 0; }
.e01-hola { position: absolute; left: 0; right: 0; top: 96px; display: flex; flex-direction: column; align-items: center; gap: 22px; color: #a39e93; }
.e01-holic { width: 112px; height: 112px; border-radius: 32px; background: #f3f0e9; display: grid; place-items: center; }
.e01-holic svg { display: block; }
.e01-hola b { font: 800 44px var(--font); letter-spacing: -.03em; color: #8c877d; }
.e01-umw { display: flex; justify-content: flex-end; height: 76px; }
.e01-um { display: inline-flex; align-items: center; height: 76px; padding: 0 30px; border-radius: 28px; border-bottom-right-radius: 8px;
  background: #5a63e8; color: #fff; font: 700 32px var(--font); letter-spacing: -.02em; white-space: nowrap; opacity: 0;
  box-shadow: 0 16px 30px -16px rgba(52, 58, 150, .55); }
.e01-pens { position: absolute; left: 34px; top: 132px; display: flex; gap: 12px; padding: 22px 26px; border-radius: 26px; background: #f3f0e9; opacity: 0; }
.e01-pens i { width: 16px; height: 16px; border-radius: 50%; background: #9a958a; }
.e01-resp { position: absolute; left: 34px; right: 34px; top: 126px; padding: 20px 0 0 26px; border-left: 6px solid transparent; }
.e01-rl { display: flex; align-items: center; gap: 14px; height: 62px; font: 700 31px var(--font); color: #565b63; white-space: nowrap; letter-spacing: -.015em; opacity: 0; }
.e01-rt { font: 800 36px var(--font); color: #1e2229; letter-spacing: -.025em; }
.e01-chip { display: inline-flex; align-items: center; height: 50px; padding: 0 18px; border-radius: 14px; background: #f3f0e9; color: #1e2229;
  font: 800 31px var(--font); letter-spacing: -.02em; border: 2px solid transparent; }
.e01-chip.mono { font: 700 30px var(--mono); letter-spacing: -.01em; }
.e01-rf { display: flex; flex-direction: column; gap: 14px; margin-top: 14px; opacity: 0; }
.e01-rf i { display: block; height: 18px; border-radius: 9px; background: #ece7dd; }
.e01-in { position: absolute; left: 30px; right: 30px; bottom: 26px; height: 82px; display: flex; align-items: center; gap: 16px; padding: 0 14px 0 28px;
  border-radius: 26px; background: #f7f5f0; border: 2px solid #e6e0d4; }
.e01-inf { position: relative; flex: 1; display: flex; align-items: center; height: 40px; font: 600 30px var(--font); color: #1e2229; white-space: pre; }
.e01-ph { position: absolute; left: 0; top: 0; line-height: 40px; color: #a39e93; }
.e01-car { display: inline-block; width: 3px; height: 34px; margin-left: 2px; background: #5a63e8; opacity: 0; }
.e01-send { width: 56px; height: 56px; flex: none; border-radius: 50%; background: #d8d3c8; color: #fff; display: grid; place-items: center; }
/* ---------- ≠ ---------- */
.e01-neq { position: absolute; left: 0; top: 0; width: 236px; height: 236px; margin: -118px 0 0 -118px; border-radius: 50%; background: #fff;
  border: 7px solid #d98a1c; display: grid; place-items: center; opacity: 0; z-index: 5;
  box-shadow: 0 0 0 14px #f6f3ec, 0 30px 50px -18px rgba(217, 138, 28, .55); }
.e01-neq span { font: 800 200px/1 var(--font); color: #d98a1c; margin-top: -14px; }
'''

CUERPO = escena("s", 0, DUR, NUBE + CHAT + DISTINTO, grafica=True)
escribir("v2_01_pregunta", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
