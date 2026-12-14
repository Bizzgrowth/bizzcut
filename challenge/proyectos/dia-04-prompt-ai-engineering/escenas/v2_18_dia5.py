import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_18 · Mañana, Día 5 · tramo 504.20–522.43 del montaje · 18.23 s · gráfica.
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048): ahí no va nada.
#  1  0–2.4    "mañana vamos a subir a otro nivel": escalera Día 1 → Día 5, Clawd en "Día 4 · Hoy" (armada en el fotograma 0);
#              "subir" (1.13) salta al Día 5, que se enciende en "nivel" (1.57)
#  2  2.43–5.6 "mañana vamos a aprender": la cámara sube (paneo) al título · Día 5 · "orquestación" (3.47) · "agentes" (4.29,
#              llegan cuatro Clawd) · "paralelo" (5.01, saltan a la vez)
#  3  5.6–11.9 "varios agentes" (6.04): cuatro tarjetas · "trabajen" (7.70): trabajan a la vez · "simultáneamente" (8.47): "a la vez"
#              · "cada uno con una responsabilidad diferente" (9.40–11.16): Propuestas · Correos · Reportes · Redes
#  4  11.9–18.23 "imagínate" (11.92): el equipo baja y aterriza el orquestador · "equipo" (12.60): líneas · "agentes" (13.12): reparte
#              · "para tu" (15.18): Tu negocio · "implementándolos" (16.81): BizzGrowth · Tus clientes · quieta desde 17.2
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 18.23

S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=48, sw=3.4):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.4", str(sw))}>{paths}</g></svg>'


def check(px=26, sw=4.4):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="{sw}" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>')


I_DOC = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>'
I_MAIL = '<rect x="5" y="10" width="38" height="28" rx="5"/><path d="M7 13l17 13 17-13"/>'
I_CHART = '<path d="M6 41h36"/><path d="M13 34V25M24 34V12M35 34V19"/>'
I_REDES = '<circle cx="35" cy="11" r="5"/><circle cx="13" cy="24" r="5"/><circle cx="35" cy="37" r="5"/><path d="M17.5 21.5l13-7.5M17.5 26.5l13 7.5"/>'
I_TIENDA = ('<path d="M7 19l4-11h26l4 11"/><path d="M7 19a5.7 5.7 0 0 0 11.3 0 5.7 5.7 0 0 0 11.4 0 5.7 5.7 0 0 0 11.3 0"/>'
            '<path d="M10 25v17h28V25"/><path d="M20 42V32h8v10"/>')

# los cuatro agentes: (etiqueta, ícono, color, fondo)
AG = [("Propuestas", I_DOC, "#5a63e8", "#eceeff"), ("Correos", I_MAIL, "#3f8f6b", "#e3f1ea"),
      ("Reportes", I_CHART, "#2b7a8c", "#e2f3f6"), ("Redes", I_REDES, "#7a5aa6", "#efe8f7")]

# ================================================================ 1 · la escalera (armada en el fotograma 0)
TOPS = [820, 670, 520, 370, 220]
SX, SW, SG = 96, 236, 20
escalones = ""
for k, top in enumerate(TOPS):
    n = k + 1
    if n < 4:
        chip, cls = f'<span class="e18-sok">{check(20, 4.8)}</span>', "pasado"
    elif n == 4:
        chip, cls = f'<span class="e18-sok">{check(20, 4.8)}</span><span class="e18-shoy">HOY</span>', "hoy"
    else:
        chip, cls = '<span class="e18-sman" id="e18-sman">MAÑANA</span>', "man"
    escalones += (f'<div class="e18-st {cls}" id="e18-st{n}" style="left:{SX + k * (SW + SG)}px;top:{top}px;height:{1080 - top}px">'
                  f'<b>Día {n}</b><div class="e18-schips">{chip}</div></div>')
x4 = SX + 3 * (SW + SG) + SW // 2
ESCALERA = f'''<div class="e18-l" id="e18-S">
  <div class="e18-k" id="e18-k0">AI CHALLENGE · 30 DÍAS</div>
  {escalones}
  <div class="e18-scw" id="e18-scw" style="left:{x4 - 66}px;top:{TOPS[3] - 96}px"><div id="e18-scwi">{clawd("e18sc", 12)}</div></div>
</div>'''

# ================================================================ 2 · el título (arriba de la escalera: la cámara sube)
TITULO = f'''<div class="e18-l" id="e18-T">
  <div class="e18-tk" id="e18-tk">MAÑANA</div>
  <div class="e18-tl e18-td" id="e18-td">Día 5</div>
  <div class="e18-tl" id="e18-ta">Orquestación de</div>
  <div class="e18-tl" id="e18-tb"><span id="e18-tb1">agentes en</span> <em id="e18-tb2">paralelo<i id="e18-tsub"></i></em></div>
  <div class="e18-tcs">{"".join(f'<i class="e18-ts" id="e18-ts{k}"></i>' for k in range(4))}</div>
</div>'''

# ================================================================ 3–4 · encabezado (kicker + títulos que se relevan)
HEAD = ('<div class="e18-head" id="e18-hd"><span class="e18-k" id="e18-k1">DÍA 5 · ORQUESTACIÓN</span><div class="e18-hw">'
        '<div class="e18-h" id="e18-h0">Varios <em>agentes</em> <span id="e18-h0b">a la <em>vez</em></span></div>'
        '<div class="e18-h" id="e18-h1">Tu <em>equipo</em></div>'
        '</div></div>')

# ================================================================ 3 · los cuatro agentes (posiciones finales; en la fase 3 el equipo va 190 px más arriba)
AX, AW, AGAP, ATOP, AH = 96, 300, 28, 590, 400
tarjetas, clawds = "", ""
for k, (tx, p, c, bg) in enumerate(AG):
    x = AX + k * (AW + AGAP)
    tiles = "".join(f'<div class="e18-tslot"><span class="e18-tile" id="e18-tl{k}{j}" style="background:{bg};color:{c}">{ico(p, 44, 3.8)}</span></div>'
                    for j in range(3))
    tarjetas += (f'<div class="e18-card e18-ag" id="e18-ag{k}" style="left:{x}px;top:{ATOP}px;width:{AW}px;height:{AH}px">'
                 f'<div class="e18-lslot"></div>'
                 f'<div class="e18-lab" id="e18-lab{k}" style="background:{bg};color:{c}">{ico(p, 36, 3.8)}<span>{tx}</span></div>'
                 f'<div class="e18-tiles">{tiles}</div>'
                 f'<div class="e18-bar"><i id="e18-bf{k}" style="background:{c}"></i></div>'
                 f'<span class="e18-ok" id="e18-ok{k}">{check(24, 4.8)}</span></div>')
    clawds += (f'<div class="e18-acw" id="e18-acw{k}" style="left:{x + (AW - 110) // 2}px;top:{ATOP + 112}px">'
               f'<div id="e18-acwi{k}">{clawd(f"e18a{k}", 10)}</div></div>')

# ================================================================ 4 · orquestador, líneas y "tu negocio"
LOGO = '<span class="e18-logo">B</span>'
ORQ = f'''<div class="e18-card e18-or" id="e18-or">
  <div class="e18-orcw" id="e18-orcw"><div id="e18-orcwi">{clawd("e18o", 11)}</div></div>
  <div class="e18-ortx"><b>Orquestador</b><span>reparte y coordina</span></div>
</div>
<div class="e18-card e18-ng" id="e18-ng1"><span class="e18-ngi">{ico(I_TIENDA, 50, 3.6)}</span><b>Tu negocio</b></div>
<div class="e18-card e18-ng" id="e18-ng2">{LOGO}<div class="e18-ngt"><span>BIZZGROWTH</span><b>Tus clientes</b></div></div>'''

N_LIN = 6   # 0–3: a los agentes · 4: a "Tu negocio" · 5: a "Tus clientes"
LINEAS = ('<svg class="e18-svg" width="1920" height="1080" viewBox="0 0 1920 1080">'
          + "".join(f'<path class="e18-ln" id="e18-ln{k}" d="M0 0" pathLength="1"/>' for k in range(N_LIN))
          + "".join(f'<path class="e18-pu" id="e18-pu{k}" d="M0 0" pathLength="1"/>' for k in range(N_LIN))
          + '</svg>')

CUERPO = f'''
  {ESCALERA}
  {TITULO}
  {HEAD}
  {LINEAS}
  {ORQ}
  <div class="e18-team" id="e18-team">{tarjetas}{clawds}</div>
'''

CSS_PROPIO = '''
.e18-l { position: absolute; inset: 0; }
.e18-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 34px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 28px 54px -24px rgba(52, 58, 150, .26); }
.e18-card svg, .e18-sok svg, .e18-ok svg { display: block; }
.e18-scw .clawd, .e18-acw .clawd, .e18-orcw .clawd { display: block; }
.e18-k { position: absolute; left: 96px; top: 50px; display: inline-flex; align-items: center; padding: 12px 26px; border-radius: 999px;
  background: #eceeff; color: #4a52c9; font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }

/* ---------- 1 · escalera ---------- */
.e18-st { position: absolute; width: 236px; border-radius: 30px 30px 0 0; background: #fff; border: 2px solid #ebe5da; border-bottom: 0;
  box-shadow: 0 28px 54px -24px rgba(52, 58, 150, .22); padding: 26px 0 0; display: flex; flex-direction: column; align-items: center; gap: 14px; }
.e18-st b { font: 800 54px/1 var(--font); letter-spacing: -.04em; color: var(--ink); white-space: nowrap; }
.e18-st.pasado b { color: #9a9385; }
.e18-st.pasado { background: #fbfaf7; }
.e18-st.hoy { border-color: #c3c7fb; }
.e18-st.man { background: #f1f2ff; border: 3px dashed #9fa6f4; border-bottom: 0; }
.e18-st.man b { color: #5a63e8; }
.e18-schips { display: flex; align-items: center; gap: 10px; height: 40px; }
.e18-sok { width: 38px; height: 38px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; }
.e18-st.pasado .e18-sok { background: #9cc5b2; }
.e18-shoy, .e18-sman { display: inline-flex; align-items: center; height: 38px; padding: 0 16px; border-radius: 12px; font: 800 22px var(--font);
  letter-spacing: .12em; }
.e18-shoy { background: #1e2229; color: #fff; }
.e18-sman { background: #5a63e8; color: #fff; }
.e18-scw { position: absolute; }

/* ---------- 2 · título ---------- */
.e18-tk { position: absolute; left: 0; right: 0; margin: 0 auto; top: 128px; width: max-content; padding: 12px 28px; border-radius: 999px;
  background: #eceeff; color: #4a52c9; font: 800 30px var(--font); letter-spacing: .16em; }
.e18-tl { position: absolute; left: 0; right: 0; text-align: center; font: 800 110px/1 var(--font); letter-spacing: -.045em; color: var(--ink);
  white-space: nowrap; }
.e18-td { top: 206px; color: #5a63e8; }
#e18-ta { top: 330px; }
#e18-tb { top: 454px; }
.e18-tl span, .e18-tl em { display: inline-block; }
.e18-tl em { position: relative; font-style: normal; color: #5a63e8; }
.e18-tl em i { position: absolute; left: 4px; right: 4px; bottom: -22px; height: 14px; border-radius: 7px; background: #e2a535;
  transform: scaleX(0); transform-origin: 0 50%; }
.e18-tcs { position: absolute; left: 0; right: 0; top: 690px; display: flex; justify-content: center; gap: 90px; }
.e18-ts { display: block; width: 110px; height: 80px; }

/* ---------- encabezado de las fases 3–4 ---------- */
.e18-head { position: absolute; left: 96px; top: 50px; }
.e18-head .e18-k { position: static; opacity: 0; }
.e18-hw { position: relative; margin-top: 14px; height: 110px; }
.e18-h { position: absolute; left: 0; top: 0; font: 800 104px/1 var(--font); letter-spacing: -.04em; color: var(--ink); white-space: nowrap; opacity: 0; }
.e18-h em { font-style: normal; color: #5a63e8; }
.e18-h span { display: inline-block; }

/* ---------- 3 · agentes ---------- */
.e18-team { position: absolute; inset: 0; }
.e18-ag { opacity: 0; }
.e18-lslot { position: absolute; left: 22px; right: 22px; top: 24px; height: 66px; border-radius: 20px; border: 3px dashed #ddd6c8; }
.e18-lab { position: absolute; left: 22px; right: 22px; top: 24px; height: 66px; border-radius: 20px; display: flex; align-items: center;
  justify-content: center; gap: 12px; font: 800 33px var(--font); letter-spacing: -.02em; white-space: nowrap; opacity: 0; }
.e18-tiles { position: absolute; left: 0; right: 0; top: 222px; display: flex; justify-content: center; gap: 14px; }
.e18-tslot { width: 76px; height: 76px; border-radius: 22px; border: 3px dashed #e4ded2; position: relative; }
.e18-tile { position: absolute; left: -3px; top: -3px; width: 76px; height: 76px; border-radius: 22px; display: grid; place-items: center; opacity: 0; }
.e18-bar { position: absolute; left: 30px; right: 30px; top: 336px; height: 18px; border-radius: 9px; background: #f0ece4; overflow: hidden; }
.e18-bar i { position: absolute; inset: 0; border-radius: 9px; transform: scaleX(0); transform-origin: 0 50%; }
.e18-ok { position: absolute; right: 12px; top: 322px; width: 46px; height: 46px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 0 0 5px #fff; opacity: 0; }
.e18-acw { position: absolute; opacity: 0; }

/* ---------- 4 · orquestador y negocio ---------- */
.e18-or { left: 443px; top: 262px; width: 590px; height: 190px; display: flex; align-items: center; gap: 30px; padding: 0 34px;
  border: 3px solid #5a63e8; opacity: 0; }
.e18-orcw { width: 121px; flex: none; }
.e18-ortx b { display: block; font: 800 58px/1 var(--font); letter-spacing: -.04em; color: var(--ink); white-space: nowrap; }
.e18-ortx span { display: block; margin-top: 10px; font: 700 30px var(--font); color: #6b7078; letter-spacing: -.01em; white-space: nowrap; }
.e18-ng { left: 1430px; width: 394px; height: 190px; display: flex; align-items: center; gap: 20px; padding: 0 28px; opacity: 0; }
#e18-ng1 { top: 262px; }
#e18-ng2 { top: 482px; }
.e18-ng b { font: 800 44px/1 var(--font); letter-spacing: -.035em; color: var(--ink); white-space: nowrap; }
.e18-ngi { width: 84px; height: 84px; flex: none; border-radius: 26px; background: #eceeff; color: #5a63e8; display: grid; place-items: center; }
.e18-logo { width: 84px; height: 84px; flex: none; border-radius: 22px; display: grid; place-items: center; background: linear-gradient(135deg, #8f9dff, #5bd0ff);
  color: #06070b; font: 800 56px/1 var(--font); letter-spacing: -.04em; box-shadow: 0 14px 28px -14px rgba(91, 120, 255, .65); }
.e18-ngt span { display: block; font: 800 20px var(--font); letter-spacing: .14em; color: #4a52c9; margin-bottom: 8px; }
.e18-svg { position: absolute; left: 0; top: 0; overflow: visible; }
.e18-ln { fill: none; stroke: #c3c7fb; stroke-width: 5; stroke-linecap: round; stroke-dasharray: 1 1; stroke-dashoffset: 1; opacity: 0; }
.e18-pu { fill: none; stroke: #5a63e8; stroke-width: 11; stroke-linecap: round; stroke-dasharray: .07 1.2; stroke-dashoffset: .07; opacity: 0; }
'''

escribir("v2_18_dia5", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS4 + CSS_PROPIO)
