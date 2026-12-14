import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 01 · Hook (bloque 1 del guion, 00:00–00:50). Gráfica, un beat por frase:
#  A  "Aldaba dijo que sí… tres cosas antes de la temporada: la web, el Instagram de diciembre y WhatsApp"
#        → propuesta real (propuesta_aprobada.md, acortada) con sello "Aprobada"; "3 entregables" + calendario "15 dic";
#          las tres tarjetas (Página web · Instagram · WhatsApp) llegan una por una, "Por entregar".
#  B  "Si las haces una detrás de otra, se te va la semana."
#        → semana lun–vie: una sola barra que se llena tarea tras tarea (proporciones de los tiempos reales
#          de agentes_run2: 1m 36s · 2m 35s · 1m 20s) y ocupa la semana entera.
#  C  "¿y si… un equipo completo, trabajando los tres a la vez?"
#        → caen tres Clawd; tres barras avanzan juntas y terminan a mitad de semana.
#  D  "Hoy armas ese equipo… aprendes a dirigirlo." → Clawd director sobre su tablero Plan → Equipo → Revisión.
from componentes import *  # noqa: E402,F403

DUR = 41

# ------------------------------------------------------------------ íconos planos (trazo, como los codicons)
S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'


def ico_web(px=56):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><rect x="5" y="8" width="38" height="32" rx="5" {S}/>'
            f'<path d="M5 17h38" {S}/><circle cx="11" cy="12.6" r="1.6" fill="currentColor"/><circle cx="16.5" cy="12.6" r="1.6" fill="currentColor"/>'
            f'<path d="M12 25h16M12 31h10" {S}/></svg>')


def ico_ig(px=56):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><rect x="7" y="7" width="34" height="34" rx="10" {S}/>'
            f'<circle cx="24" cy="24" r="8" {S}/><circle cx="34" cy="14" r="2.1" fill="currentColor"/></svg>')


def ico_wa(px=56):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><path d="M24 6a18 18 0 0 0-15.6 27L6 42l9.3-2.4A18 18 0 1 0 24 6z" {S}/>'
            f'<path d="M17.5 15.5c-1.2 1.2-1.6 3.2-.4 5.6 1.8 3.6 5.2 7 8.8 8.8 2.4 1.2 4.4.8 5.6-.4l.8-.8-3.6-3-2 1.4c-1.8-.8-3.4-2.4-4.2-4.2l1.4-2-3-3.6z" '
            f'fill="currentColor"/></svg>')


def ico_plan(px=64):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><rect x="9" y="6" width="30" height="37" rx="4" {S}/>'
            f'<path d="M17 6v-1h14v1" {S}/><path d="M16 17h16M16 24h16M16 31h10" {S}/></svg>')


def ico_rev(px=64):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><circle cx="21" cy="21" r="13" {S}/><path d="M30.5 30.5L41 41" {S}/>'
            f'<path d="M15 21l4.5 4.5L28 17" {S}/></svg>')


CHECK = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')

# Web · Instagram · WhatsApp: los mismos colores que la 06 (terracota · mostaza · salvia)
ENT = [("web", "Página web", ico_web, "#d9653b", "#f8e3d8", "#ffffff"),
       ("ig", "Instagram de diciembre", ico_ig, "#e2a535", "#fbeed3", "#3a2a05"),
       ("wa", "WhatsApp de recepción", ico_wa, "#3f8f6b", "#e2efe7", "#ffffff")]
CORTO = {"web": "Web", "ig": "Instagram", "wa": "WhatsApp"}

# ------------------------------------------------------------------ A · la propuesta aprobada (texto real, acortado)
PROP = ('<div class="h-prop" id="h-prop">'
        '<div class="h-ph"><div class="h-pk">NODO DIGITAL</div><div class="h-pt">Propuesta comercial</div>'
        '<div class="h-ps">Aldaba Hotel Boutique</div></div>'
        '<div class="h-pm"><b>Para:</b> Valentina Ríos, gerente general</div>'
        '<div class="h-pb"><div class="h-psec">3. Alcance</div>'
        '<div class="h-pl"><i></i>Web nueva (landing page)</div>'
        '<div class="h-pl"><i></i>Gestión de Instagram desde el lanzamiento</div>'
        '<div class="h-pl"><i></i>Guía de respuestas de WhatsApp para recepción</div>'
        '<div class="h-psec gris">4. Cronograma</div><div class="h-pbar"></div><div class="h-pbar c"></div></div>'
        f'<div class="h-sello" id="h-sello"><span class="h-sok">{CHECK}</span>APROBADA</div></div>')

CAL = ('<div class="h-cal" id="h-cal"><div class="h-cm">DIC</div><div class="h-cd">15</div></div>')

cards = "".join(
    f'<div class="h-card" id="h-c{k}"><span class="h-ci" style="color:{c};background:{s}">{f(58)}</span>'
    f'<b class="h-cn">{n}</b><span class="h-st" id="h-st{k}">Por entregar</span></div>'
    for k, (key, n, f, c, s, t) in enumerate(ENT))
slots = "".join(f'<div class="h-slot" id="h-sl{k}"></div>' for k in range(3))

# ------------------------------------------------------------------ B/C · la semana (5 días, 280 px por día)
X0, DIA = 360, 280
REAL = {"web": 96, "ig": 155, "wa": 80}            # segundos reales (agentes_run2/TIEMPOS.md)
TOT = sum(REAL.values())                            # 331 s = 5 min 31 s → la semana entera
W = {k: 5 * DIA * v / TOT for k, v in REAL.items()}
DIAS = ["lun", "mar", "mié", "jue", "vie"]
grid = "".join(f'<i class="h-gl" style="left:{X0 + k * DIA}px"></i>' for k in range(6))
dias = "".join(f'<span class="h-dl" style="left:{X0 + k * DIA}px">{d}</span>' for k, d in enumerate(DIAS))


def barra(bid, key, left, top, h, ico_px=52):
    _, _, f, c, _, t = next(e for e in ENT if e[0] == key)
    return (f'<div class="h-bar" id="{bid}" style="left:{left:.1f}px;top:{top}px;width:{W[key] - 6:.1f}px;height:{h}px;background:{c};color:{t}">'
            f'{f(ico_px)}<b>{CORTO[key]}</b></div>')


# fila A (una detrás de otra): y 300–390
xa = X0
fila_a = ""
for key in ["web", "ig", "wa"]:
    fila_a += barra(f"h-a{key}", key, xa, 270, 130)
    xa += W[key]
# fila B (a la vez): tres carriles
LANES = [470, 600, 730]
fila_b = "".join(barra(f"h-b{key}", key, X0, y, 116, 48) for key, y in zip(["web", "ig", "wa"], LANES))
oks_b = "".join(f'<span class="h-ok" id="h-ok{key}" style="left:{X0 + W[key] - 36:.1f}px;top:{y - 20}px">{CHECK}</span>'
                for key, y in zip(["web", "ig", "wa"], LANES))
team = "".join(f'<div class="h-tm" id="h-tm{k}" style="left:214px;top:{y + 18}px">{clawd(f"tm{k}", 10)}</div>' for k, y in enumerate(LANES))

# ------------------------------------------------------------------ D · el tablero del director
TILES = [("Plan", ico_plan(104)), ("Equipo", '<span class="h-tslots"><i id="h-ts0"></i><i id="h-ts1"></i><i id="h-ts2"></i></span>'),
         ("Revisión", ico_rev(104))]
FL = ('<svg width="54" height="34" viewBox="0 0 70 36"><path d="M4 18H58M46 6l14 12-14 12" fill="none" stroke="#d9653b" '
      'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
tiles = ""
for k, (nom, ic) in enumerate(TILES):
    tiles += (f'<div class="h-tile" id="h-t{k}"><span class="h-tic">{ic}</span><b>{nom}</b>'
              f'<span class="h-tok" id="h-tok{k}">{CHECK}</span></div>')
    if k < 2:
        tiles += f'<div class="h-tfl" id="h-tfl{k}">{FL}</div>'
LINEAS = ('<svg class="h-lines" id="h-lines" width="1920" height="1080" viewBox="0 0 1920 1080">'
          + "".join(f'<path id="h-ln{k}" d="" fill="none" stroke="#d9653b" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 12"/>' for k in range(3))
          + '</svg>')

CUERPO = f'''
  <!-- A -->
  {PROP}
  <div class="h-der" id="h-der">
    <div class="h-head"><div class="h-tres" id="h-tres">3 entregables</div>{CAL}</div>
    <div class="h-cards">{slots}{cards}</div>
  </div>

  <!-- B / C -->
  <div class="h-tit" id="h-titB">Una detrás de otra</div>
  <div class="h-tit verde" id="h-titC">Un equipo</div>
  <div class="h-tlc" id="h-tlc">
  <div class="h-week" id="h-week"><div class="h-grid" id="h-grid">{grid}</div><div class="h-days" id="h-days">{dias}</div></div>
  <div class="h-rl" id="h-rlA">Una detrás<br>de otra</div>
  <div class="h-rl verde" id="h-rlB">A la vez</div>
  <div class="h-rowA" id="h-rowA">{fila_a}
  <i class="h-fin a" id="h-finA" style="left:{X0 + 5 * DIA}px"></i>
  <div class="h-cw" id="h-uno">{clawd("uno", 12)}</div></div>
  <div class="h-sem" id="h-sem"><i></i><span>1 semana</span></div>
  </div>
  <i class="h-fin b" id="h-finB" style="left:{X0 + W['ig']:.1f}px"></i>
  {fila_b}{oks_b}
  {team}

  <!-- D -->
  <div class="h-tit acc" id="h-titD">Dirigir</div>
  {LINEAS}
  <div class="h-dir" id="h-dir">{clawd("dir", 18)}</div>
  <div class="h-tiles" id="h-tiles">{tiles}</div>
'''

CSS = '''
/* A · propuesta */
.h-prop { position: absolute; left: 150px; top: 200px; width: 640px; background: #fff; border: 2px solid var(--line); border-radius: 18px; overflow: visible;
  box-shadow: 0 18px 50px rgba(60, 45, 30, .12); opacity: 0; transform: rotate(-2deg); }
.h-ph { padding: 30px 38px 28px; background: #164e5c; color: #fff; border-radius: 16px 16px 0 0; }
.h-pk { font: 800 17px var(--font); letter-spacing: .2em; opacity: .85; }
.h-pt { margin-top: 10px; font: 600 40px Georgia, "Serif", serif; line-height: 1.1; }
.h-ps { margin-top: 4px; font: 600 34px Georgia, "Serif", serif; color: #e8dcc2; }
.h-pm { padding: 16px 38px; background: #f1e9d8; font: 500 22px var(--font); color: #3b3f46; }
.h-pm b { font-weight: 800; color: var(--ink); }
.h-pb { padding: 22px 38px 34px; }
.h-psec { font: 600 30px Georgia, "Serif", serif; color: #164e5c; margin: 0 0 10px; }
.h-psec.gris { margin-top: 22px; color: #9aa6aa; }
.h-pl { display: flex; align-items: center; gap: 14px; height: 46px; font: 600 25px var(--font); color: #2a2d33; }
.h-pl i { width: 10px; height: 10px; border-radius: 50%; background: #164e5c; flex: none; }
.h-pbar { height: 14px; width: 86%; border-radius: 7px; background: #eee8dc; margin-top: 10px; }
.h-pbar.c { width: 58%; }
.h-sello { position: absolute; right: -64px; bottom: -34px; display: flex; align-items: center; gap: 14px; padding: 14px 26px 14px 16px;
  border: 5px solid #3f8f6b; border-radius: 16px; background: rgba(255, 255, 255, .94); color: #2f7a58; font: 800 46px var(--font);
  letter-spacing: .1em; transform: rotate(-9deg); opacity: 0; box-shadow: 0 10px 26px rgba(63, 143, 107, .18); }
.h-sok { width: 52px; height: 52px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; }
.h-sok svg { display: block; }
/* A · derecha */
.h-der { position: absolute; left: 860px; top: 150px; width: 960px; }
.h-head { display: flex; align-items: center; justify-content: space-between; height: 190px; }
.h-tres { font: 800 84px var(--font); letter-spacing: -.035em; opacity: 0; }
.h-cal { width: 168px; height: 176px; border-radius: 22px; background: #fff; border: 2px solid var(--line); overflow: hidden; opacity: 0;
  box-shadow: 0 10px 30px rgba(60, 45, 30, .08); text-align: center; transform: rotate(3deg); }
.h-cm { height: 50px; background: var(--accent); color: #fff; font: 800 28px/50px var(--font); letter-spacing: .14em; }
.h-cd { font: 800 96px/120px var(--font); letter-spacing: -.04em; color: var(--ink); }
.h-cards { position: relative; margin-top: 40px; height: 530px; }
.h-slot, .h-card { position: absolute; left: 0; width: 960px; height: 150px; border-radius: 24px; }
#h-sl0, #h-c0 { top: 0; } #h-sl1, #h-c1 { top: 180px; } #h-sl2, #h-c2 { top: 360px; }
.h-slot { border: 3px dashed #d6ccb9; opacity: 0; }
.h-card { display: flex; align-items: center; gap: 30px; padding: 0 30px; background: #fff; border: 2px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .07); opacity: 0; }
.h-ci { width: 96px; height: 96px; border-radius: 22px; display: grid; place-items: center; flex: none; }
.h-ci svg { display: block; }
.h-cn { font: 800 48px var(--font); letter-spacing: -.025em; white-space: nowrap; }
.h-st { margin-left: auto; flex: none; padding: 10px 22px; border-radius: 999px; background: #f1ece2; color: #7a7266; font: 800 24px var(--font); white-space: nowrap; }
/* B · semana */
.h-tit { position: absolute; left: 0; right: 0; top: 46px; text-align: center; font: 800 88px var(--font); letter-spacing: -.035em; opacity: 0; }
.h-tit.verde { color: var(--green); }
.h-tit.acc { color: var(--accent); top: 64px; font-size: 120px; }
.h-week { position: absolute; inset: 0; opacity: 0; }
.h-tlc { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; transform-origin: 0 0; z-index: 2; }
.h-rowA { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; z-index: 3; }
.h-grid, .h-days { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; }
.h-gl { position: absolute; top: 240px; height: 650px; width: 2px; margin-left: -1px; background: #e6dfd2; }
.h-dl { position: absolute; top: 900px; width: 280px; text-align: center; font: 800 42px var(--font); color: #8b8478; }
.h-rl { position: absolute; left: 60px; width: 290px; font: 800 44px/1.1 var(--font); color: #5a5f68; opacity: 0; }
#h-rlA { top: 286px; }
#h-rlB { top: 414px; color: var(--green); font-size: 48px; }
.h-bar { position: absolute; border-radius: 18px; display: flex; align-items: center; gap: 16px; padding: 0 24px; overflow: hidden; white-space: nowrap;
  clip-path: inset(0% 100% 0% 0% round 16px); }
.h-bar svg { flex: none; display: block; }
.h-bar b { font: 800 46px var(--font); letter-spacing: -.02em; }
#h-bweb b, #h-big b, #h-bwa b { font-size: 42px; }
.h-sem { position: absolute; left: 360px; top: 690px; width: 1400px; height: 80px; opacity: 0; }
.h-sem i { position: absolute; left: 0; right: 0; top: 0; height: 22px; border: 4px solid #c9a24c; border-top: 0; border-radius: 0 0 12px 12px; }
.h-sem span { position: absolute; left: 50%; top: 24px; transform: translateX(-50%); padding: 8px 26px; border-radius: 999px; background: #fbeed3;
  color: #7a5410; font: 800 38px var(--font); white-space: nowrap; }
.h-fin { position: absolute; top: 262px; height: 498px; width: 0; border-left: 5px dashed; opacity: 0; margin-left: -2px; }
.h-fin.a { border-color: #c9a24c; top: 250px; height: 170px; }
.h-fin.b { border-color: var(--green); top: 452px; height: 412px; }
.h-ok { position: absolute; width: 62px; height: 62px; border-radius: 50%; background: var(--green); display: grid; place-items: center; opacity: 0;
  box-shadow: 0 0 0 4px var(--ground); z-index: 3; }
.h-ok svg { display: block; }
.h-cw, .h-tm, .h-dir { position: absolute; z-index: 4; }
.h-cw .clawd, .h-tm .clawd, .h-dir .clawd { display: block; }
#h-uno { left: 316px; top: 174px; opacity: 0; }
.h-tm { opacity: 0; }
/* D · tablero */
.h-dir { left: 861px; top: 236px; opacity: 0; }
.h-lines { position: absolute; left: 0; top: 0; z-index: 1; }
.h-tiles { position: absolute; left: 0; right: 0; top: 530px; display: flex; justify-content: center; align-items: center; gap: 34px; z-index: 2; }
.h-tile { position: relative; width: 450px; height: 350px; border-radius: 32px; background: #fff; border: 3px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .07); display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 20px; opacity: 0; }
.h-tile b { font: 800 68px var(--font); letter-spacing: -.035em; }
.h-tic { color: var(--accent); height: 110px; display: grid; place-items: center; }
.h-tic svg { display: block; }
.h-tslots { display: flex; gap: 22px; align-items: flex-end; }
.h-tslots i { display: block; width: 110px; height: 80px; }
.h-tok { position: absolute; right: -20px; top: -20px; width: 72px; height: 72px; border-radius: 50%; background: var(--green); display: grid;
  place-items: center; opacity: 0; box-shadow: 0 0 0 5px var(--ground); }
.h-tok svg { display: block; }
.h-tfl { opacity: 0; }
.h-tfl svg { display: block; }
'''

escribir("01_hook", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
