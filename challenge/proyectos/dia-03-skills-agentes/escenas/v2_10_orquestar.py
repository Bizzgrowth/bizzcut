import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_10 · Fase 3 y 4: orquestar (11:01.0–11:41.5 del montaje, 40.5 s). Gráfica sobre su toma de pantalla.
# Esquina de Dayanne ABAJO IZQUIERDA (x ≤ 420, y ≥ 670 libre). Zona principal x 470–1830, y 250–1010.
#  0     prompts 1–2 hechos · 3.4 llegan los de la fase 3 y 4 (6.25 · 6.79) · 8.4 contexto ✓ · 9.2 research ✓ · 10.3 se envían a Claude
# 13.6   módulos y carpetas: el árbol se arma · 17.25 análisis · 17.97 documentación · 18.99 plan
# 21.4   orquestar: Claude al centro · 24.3 subagentes · 26.1 en paralelo (barras que avanzan a la vez)
# 31.1   end-to-end: datos → lógica → pantallas → pruebas, de extremo a extremo
# 35.3   vuelve el equipo trabajando · 38.2 "esperar que Claude termine": 100 % · 39.35 Folio (lo que sigue en el montaje)
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 40.5

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=54, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


CHECK = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')

P_PROMPT = '<rect x="6" y="9" width="36" height="30" rx="5"/><path d="M14 20l5 4-5 4M23 29h10"/>'
P_FOLDER = '<path d="M5 13a3 3 0 0 1 3-3h10l4 5h18a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z"/>'
P_FILE = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/>'
P_LUPA = '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/>'
P_DOC = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>'
P_LIST = '<path d="M18 13h22M18 24h22M18 35h22"/><circle cx="9" cy="13" r="2.5"/><circle cx="9" cy="24" r="2.5"/><circle cx="9" cy="35" r="2.5"/>'
P_DB = '<ellipse cx="24" cy="11" rx="14" ry="5"/><path d="M10 11v26c0 3 6 5 14 5s14-2 14-5V11"/><path d="M10 24c0 3 6 5 14 5s14-2 14-5"/>'
P_CODE = '<path d="M17 14L7 24l10 10M31 14l10 10-10 10M27 9l-6 30"/>'
P_SCREEN = '<rect x="5" y="8" width="38" height="25" rx="3"/><path d="M17 41h14M24 33v8"/>'
P_FLASK = '<path d="M19 6h10M21 6v12L10 38a3 3 0 0 0 3 4h22a3 3 0 0 0 3-4L27 18V6"/><path d="M15 31h18"/>'
P_RECEIPT = '<path d="M11 5h26v38l-5-3-4 3-4-3-4 3-4-3-5 3z"/><path d="M17 15h14M17 22h14M17 29h8"/>'
P_PLANE = '<path d="M42 6L20 28"/><path d="M42 6L28 42l-8-14-14-8z"/>'


def tile(path, color, bg, px=92, ipx=56):
    return f'<span class="tile" style="width:{px}px;height:{px}px;background:{bg};color:{color}">{ico(path, ipx)}</span>'


def ok(cls="", px=56):
    return f'<span class="okb {cls}" style="width:{px}px;height:{px}px">{CHECK}</span>'


TITULOS = ["Fase 3 y <em>fase 4</em>", "Módulos y <em>carpetas</em>", "<em>Orquestar</em>", "Subagentes <em>en paralelo</em>",
           "De <em>extremo a extremo</em>", "Esperar a que <em>termine</em>"]
HEAD = ('<div class="fm-head"><div class="kw"><div class="fm-k kk" id="k0">PROMPTS</div><div class="fm-k kk" id="k1">ORQUESTAR</div></div>'
        '<div class="ttw">' + "".join(f'<div class="fm-t tt" id="tt{k}">{t}</div>' for k, t in enumerate(TITULOS)) + '</div></div>')

# ------------------------------------------------------------------ A · los prompts de la fase 3 y 4 → Claude
PR = [("Prompt 1", "Análisis", "Contexto"), ("Prompt 2", "Research", "Decisiones"), ("Prompt 3", "Fase 3", "Estructura y plan"), ("Prompt 4", "Fase 4", "Desarrollo")]
pcs = ""
for k, (pn, nom, sub) in enumerate(PR):
    lado = ok(f"pok", 60) if k < 2 else f'<span class="chip ck-run big pfase" id="pf{k}">Enviado</span>'
    pcs += (f'<div class="fm-card pr" id="pr{k}" style="top:{250 + k * 190}px">{tile(P_PROMPT, "#5b3fd9", "#ece8ff", 92, 56)}'
            f'<div class="prt"><small>{pn}</small><b>{nom}</b><span>{sub}</span></div>{lado}</div>')
SA = (f'<div class="lay" id="sa">{pcs}'
      f'<div class="a-cw" id="a-cw"><div id="a-cj">{clawd("ca", 26)}</div><span class="think" id="a-th"><b class="star">✻</b> Leyendo…</span></div>'
      + "".join(f'<span class="plane" id="pl{k}">{ico(P_PLANE, 54, 3.6)}</span>' for k in range(2)) + '</div>')

# ------------------------------------------------------------------ B · módulos y carpetas
TREE = [(0, "d", "folio/"), (1, "d", "pantallas/"), (1, "d", "modulos/"), (2, "d", "facturas/"), (2, "d", "clientes/"), (2, "d", "tarifas/"),
        (1, "d", "datos/"), (1, "d", "pruebas/"), (1, "d", "docs/"), (2, "f", "BITÁCORA.md"), (2, "f", "TABLERO.md"), (2, "f", "REGLAS.md")]
rows = "".join(f'<div class="tr {"dir" if t == "d" else "fil"}" id="tr{k}" style="padding-left:{d * 50}px">'
               f'{ico(P_FOLDER if t == "d" else P_FILE, 40, 3.4)}<span>{n}</span></div>' for k, (d, t, n) in enumerate(TREE))
SIDE = [("Análisis", "Requisitos y flujo", P_LUPA), ("Documentación", "Bitácora y tablero", P_DOC), ("Plan", "Fases y tareas", P_LIST)]
side = "".join(f'<div class="fm-card sd" id="sd{k}" style="top:{250 + k * 262}px">{tile(p, "#5b3fd9", "#ece8ff", 96, 58)}'
               f'<div><b>{n}</b><span>{s}</span></div>{ok("sdk", 52)}</div>' for k, (n, s, p) in enumerate(SIDE))
SB = f'<div class="lay" id="sb"><div class="fm-card tree" id="tree">{rows}</div>{side}</div>'

# ------------------------------------------------------------------ C · orquestar: Claude reparte a subagentes en paralelo
AG = [("Pantallas", P_SCREEN), ("Datos", P_DB), ("Facturación", P_RECEIPT), ("Pruebas", P_FLASK), ("Documentación", P_DOC)]
HX, HY = 640, 620
RY0, RH, RG = 250, 132, 20
lines = ""
for k in range(5):
    y = RY0 + k * (RH + RG) + RH / 2
    lines += f'<path id="ln{k}" d="M{HX + 150} {HY} C {HX + 230} {HY}, {900 - 90} {y}, 900 {y}" pathLength="1"/>'
ags = "".join(f'<div class="fm-card ag" id="ag{k}" style="top:{RY0 + k * (RH + RG)}px"><div class="agc" id="agc{k}">{clawd(f"m{k}", 7)}</div>'
              f'{tile(p, "#5b3fd9", "#ece8ff", 72, 42)}<div class="agm"><b>{n}</b><div class="bar"><i id="bar{k}"></i></div></div>'
              f'<span class="pct"></span>{ok("agok", 54)}</div>' for k, (n, p) in enumerate(AG))
SC = (f'<div class="lay" id="sc"><svg class="lns" width="1920" height="1080" viewBox="0 0 1920 1080">{lines}</svg>'
      f'<div class="hub" id="hub"><div id="hub-j">{clawd("ch", 20)}</div></div>'
      f'<div class="hubl" id="hubl"><b>Claude</b><span class="think sm" id="h-th"><b class="star">✻</b> <span id="h-tx">Orquestando…</span></span></div>'
      f'{ags}</div>')

# ------------------------------------------------------------------ D · end-to-end
NODOS = [("Datos", P_DB), ("Lógica", P_CODE), ("Pantallas", P_SCREEN), ("Pruebas", P_FLASK)]
NX = [670, 990, 1310, 1630]
nodos = "".join(f'<div class="nd" id="nd{k}" style="left:{x - 90}px"><span class="ndt" id="ndt{k}">{ico(p, 84, 3.4)}</span><b>{n}</b></div>'
                for k, ((n, p), x) in enumerate(zip(NODOS, NX)))
SD = (f'<div class="lay" id="sdd"><div class="e2e-l"><i id="e2e-f"></i></div><span class="cap" id="cap0" style="left:470px"></span>'
      f'<span class="cap" id="cap1" style="left:1830px"></span><span class="e2e-dot" id="e2e-dot"></span>{nodos}'
      '<div class="e2e-k" id="e2e-k0" style="left:470px">extremo</div><div class="e2e-k" id="e2e-k1" style="left:1830px">extremo</div></div>')

# ------------------------------------------------------------------ E · Folio terminado (lo que se ve después en el montaje)
FOLIO = chrome("fch", "localhost:3020", folio("fo", "dash", folio_dashboard("fo")))
SE = f'<div class="lay" id="se"><div class="fol" id="fol"><div class="fol-in">{FOLIO}</div></div></div>'

CUERPO = HEAD + SA + SB + SC + SD + SE

FAM = '''
.fm-head { position: absolute; left: 96px; top: 44px; z-index: 5; }
.fm-k { display: inline-flex; align-items: center; gap: 10px; padding: 12px 26px; border-radius: 999px; background: #ece8ff; color: #5b3fd9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.fm-t { font: 800 100px var(--font); letter-spacing: -.035em; line-height: 1.02; color: var(--ink); white-space: nowrap; }
.fm-t em { font-style: normal; color: #5b3fd9; }
.fm-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 30px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 24px 46px -20px rgba(62, 44, 140, .22); }
.fm-mono { font-family: var(--mono); }
'''

CSS = '''
.kw { position: relative; height: 54px; } .kk { position: absolute; left: 0; top: 0; opacity: 0; } #k0 { opacity: 1; }
.ttw { position: relative; height: 104px; margin-top: 16px; } .tt { position: absolute; left: 0; top: 0; opacity: 0; } #tt0 { opacity: 1; }
.lay { position: absolute; inset: 0; }
.tile { flex: none; border-radius: 26px; display: grid; place-items: center; }
.tile svg { display: block; }
.okb { flex: none; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; box-shadow: 0 8px 16px -6px rgba(63, 143, 107, .55); }
.okb svg { display: block; width: 52%; height: 52%; }
.chip { display: inline-flex; align-items: center; gap: 8px; padding: 6px 16px; border-radius: 999px; font: 800 26px var(--font); white-space: nowrap; }
.chip.big { font-size: 30px; padding: 9px 22px; }
.ck-run { background: #ece8ff; color: #5b3fd9; }
.think { display: inline-flex; align-items: center; gap: 12px; padding: 12px 24px; border-radius: 999px; background: #fff; border: 2px solid #ebe5da;
  font: 700 34px var(--font); color: #d77757; white-space: nowrap; box-shadow: 0 14px 28px -16px rgba(62, 44, 140, .25); }
.think.sm { font-size: 30px; padding: 9px 20px; }
.star { display: inline-block; font-weight: 800; }

/* A */
.pr { left: 470px; width: 660px; height: 170px; padding: 0 34px; display: flex; align-items: center; gap: 26px; }
#pr2, #pr3 { opacity: 0; }
.prt { flex: 1; display: flex; flex-direction: column; }
.prt small { font: 700 26px var(--font); color: #8a8396; }
.prt b { font: 800 46px var(--font); letter-spacing: -.035em; line-height: 1.05; }
.prt span { font: 700 30px var(--font); color: #5b3fd9; }
.pfase { opacity: 0; }
.a-cw { position: absolute; left: 1250px; top: 430px; width: 520px; display: flex; flex-direction: column; align-items: center; gap: 40px; }
.a-cw .clawd { display: block; }
#a-th { opacity: 0; }
.plane { position: absolute; left: 0; top: 0; width: 84px; height: 84px; border-radius: 50%; background: #5b3fd9; color: #fff; display: grid; place-items: center;
  opacity: 0; box-shadow: 0 12px 22px -8px rgba(91, 63, 217, .6); }
.plane svg { display: block; }

/* B */
.tree { left: 470px; top: 250px; width: 700px; height: 760px; padding: 30px 40px; opacity: 0; }
.tr { display: flex; align-items: center; gap: 16px; height: 58px; font: 700 36px var(--mono); letter-spacing: -.02em; white-space: nowrap; opacity: 0; border-radius: 14px; }
.tr svg { display: block; flex: none; }
.tr.dir { color: #1e2229; } .tr.dir svg { color: #5b3fd9; }
.tr.fil { color: #4b4560; } .tr.fil svg { color: #8a8396; }
.sd { left: 1230px; width: 600px; height: 236px; padding: 0 34px; display: flex; align-items: center; gap: 26px; opacity: 0; }
.sd b { display: block; font: 800 48px var(--font); letter-spacing: -.035em; }
.sd span { display: block; margin-top: 4px; font: 700 30px var(--font); color: #8a8396; }
.sdk { position: absolute; right: 26px; top: 26px; opacity: 0; }

/* C */
.lns { position: absolute; left: 0; top: 0; }
.lns path { fill: none; stroke: #c9bdf5; stroke-width: 5; stroke-linecap: round; stroke-dasharray: 1; stroke-dashoffset: 1; }
.hub { position: absolute; left: 490px; top: 470px; width: 300px; height: 300px; border-radius: 50%; background: #ece8ff; border: 4px solid #d6cdfa;
  display: grid; place-items: center; opacity: 0; box-shadow: 0 0 0 14px rgba(236, 232, 255, .55); }
.hub .clawd { display: block; }
.hubl { position: absolute; left: 440px; top: 790px; width: 400px; display: flex; flex-direction: column; align-items: center; gap: 14px; opacity: 0; }
.hubl > b { font: 800 46px var(--font); letter-spacing: -.03em; }
.ag { left: 900px; width: 930px; height: 132px; padding: 0 28px 0 22px; display: flex; align-items: center; gap: 20px; opacity: 0; }
.agc { width: 77px; flex: none; } .agc .clawd { display: block; }
.agm { flex: 1; } .agm b { display: block; font: 800 40px var(--font); letter-spacing: -.03em; }
.bar { margin-top: 10px; height: 18px; border-radius: 9px; background: #efebe3; overflow: hidden; }
.bar i { display: block; height: 100%; width: 0%; border-radius: 9px; background: linear-gradient(90deg, #7b61ff, #5b3fd9); }
.pct { width: 70px; flex: none; }
.agok { position: absolute; right: 30px; top: 39px; opacity: 0; }

/* D */
.e2e-l { position: absolute; left: 470px; top: 596px; width: 1360px; height: 10px; border-radius: 5px; background: #e6e0d5; opacity: 0; }
.e2e-l i { display: block; height: 100%; width: 100%; border-radius: 5px; background: #5b3fd9; transform-origin: 0 50%; transform: scaleX(0); }
.cap { position: absolute; top: 577px; width: 48px; height: 48px; margin-left: -24px; border-radius: 50%; background: #fff; border: 8px solid #5b3fd9; opacity: 0; }
.e2e-dot { position: absolute; left: 470px; top: 583px; width: 36px; height: 36px; margin-left: -18px; border-radius: 50%; background: #d77757; opacity: 0;
  box-shadow: 0 0 0 10px rgba(215, 119, 87, .25); }
.nd { position: absolute; top: 480px; width: 180px; display: flex; flex-direction: column; align-items: center; gap: 22px; opacity: 0; }
.ndt { width: 170px; height: 170px; border-radius: 40px; background: #fff; border: 3px solid #ebe5da; color: #8a8396; display: grid; place-items: center;
  box-shadow: 0 24px 46px -20px rgba(62, 44, 140, .25); margin-top: 36px; }
.ndt svg { display: block; }
.nd b { font: 800 44px var(--font); letter-spacing: -.03em; white-space: nowrap; }
.e2e-k { position: absolute; top: 646px; width: 200px; margin-left: -100px; text-align: center; font: 800 28px var(--font); color: #5b3fd9; opacity: 0;
  letter-spacing: .04em; }
#e2e-k1 { margin-left: -180px; text-align: right; }
#e2e-k0 { margin-left: -30px; text-align: left; }

/* E */
.fol { position: absolute; left: 478px; top: 252px; width: 1344px; height: 756px; border-radius: 22px; overflow: hidden; opacity: 0;
  border: 2px solid #e2dccf; box-shadow: 0 30px 60px -24px rgba(62, 44, 140, .35); }
.fol-in { position: absolute; left: 0; top: 0; width: 1536px; height: 864px; transform: scale(.875); transform-origin: 0 0; }
'''

escribir("v2_10_orquestar", DUR, escena("s", 0, DUR, CUERPO + nota_desc("pdesc"), grafica=True), css_extra=CSS3 + FAM + CSS)
