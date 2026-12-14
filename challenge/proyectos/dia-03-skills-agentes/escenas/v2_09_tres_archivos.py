import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_09 · Sus tres archivos de documentación (9:39.7–11:00.4 del montaje, 80.7 s). Gráfica sobre su toma de pantalla.
# Esquina de Dayanne ABAJO IZQUIERDA (x ≤ 420, y ≥ 670 libre). Zona principal x 470–1830, y 250–1010; carril izq. x 96–426, y 250–640.
#  0     research hecho ✓ → decisiones que se marcan mientras Claude lee el prompt
#  3.2   "mi siguiente prompt": prompts encadenados (research ✓ → decisiones · leyendo → documentación)
#  6.7   "crear los archivos" · 8.5 "de documentación": docs/ con tres archivos
# 10.8   "los tres": BITÁCORA (12.8) · TABLERO (13.7) · REGLAS (14.6)
# 15.0   BITÁCORA.md: qué se hizo (17.2) · actualizado (20.6) · cambio 23.2 · decisión 24.2 · error 25.5 · corrección 26.1
# 27.0   TABLERO.md: fases 29.8 · tareas 30.6 · dependencias 32.0 · estado 33.3 · criterios de aceptación 34.4
# 35.7   REGLAS.md: permanentes 38.1–39.6 · instrucción puntual que rebota 41.1–44.3 · otra 46.6–48.4
# 52.5   "estos prompts estructurados… una base para arrancar": prompts + archivos sobre una base
# 58.1   bitácora y tablero sincronizados: completar (62.1) / modificar (62.6) → ambos se actualizan (64.2)
# 65.8   antes de retomar: consulta los archivos (67.6) y los últimos cambios (68.8)
# 70.7   no marcar terminado sin evidencia (72.4 rebota · 74.5 evidencia · 75.2 hecha) · 77.0 sello "regla de oro"
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 80.7

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=54, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


CHECK = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
CROSS = ('<svg width="24" height="24" viewBox="0 0 30 30"><path d="M9 9l12 12M21 9L9 21" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round"/></svg>')

P_BOOK = '<path d="M8 10c6-2 11-1 16 3v27c-5-4-10-5-16-3z"/><path d="M40 10c-6-2-11-1-16 3v27c5-4 10-5 16-3z"/>'
P_BOARD = '<rect x="6" y="8" width="36" height="32" rx="4"/><path d="M18 8v32M30 8v32"/><path d="M10 15h4M22 15h4M22 21h4M34 15h4"/>'
P_PIN = '<path d="M18 6h12l-2 12 6 6H14l6-6z"/><path d="M24 24v18"/>'
P_GLOBE = '<circle cx="24" cy="24" r="17"/><path d="M7 24h34M24 7c5 5 7 11 7 17s-2 12-7 17c-5-5-7-11-7-17s2-12 7-17z"/>'
P_SIGN = '<path d="M24 42V8"/><path d="M24 12h14l4 5-4 5H24"/><path d="M24 26H10l-4 5 4 5h14"/>'
P_PROMPT = '<rect x="6" y="9" width="36" height="30" rx="5"/><path d="M14 20l5 4-5 4M23 29h10"/>'
P_FOLDER = '<path d="M5 13a3 3 0 0 1 3-3h10l4 5h18a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3z"/>'
P_FILE = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/>'
P_SYNC = '<path d="M38 18a15 15 0 0 0-27-4"/><path d="M11 6v8h8"/><path d="M10 30a15 15 0 0 0 27 4"/><path d="M37 42v-8h-8"/>'
P_LUPA = '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/>'
P_FLASK = '<path d="M19 6h10M21 6v12L10 38a3 3 0 0 0 3 4h22a3 3 0 0 0 3-4L27 18V6"/><path d="M15 31h18"/>'
P_IMG = '<rect x="6" y="9" width="36" height="30" rx="4"/><circle cx="17" cy="19" r="4"/><path d="M6 34l11-10 9 8 6-5 10 9"/>'
P_USER = '<circle cx="24" cy="16" r="8"/><path d="M8 42c2-9 8-13 16-13s14 4 16 13"/>'
P_ROCKET = '<path d="M24 5c8 5 11 14 9 24l-4 5H19l-4-5c-2-10 1-19 9-24z"/><circle cx="24" cy="19" r="4"/><path d="M15 29l-6 5 2 7 7-4M33 29l6 5-2 7-7-4M21 38l3 6 3-6"/>'
P_STAR = '<path d="M24 5l5.6 12 13 1.5-9.7 8.8 2.7 12.9L24 33.6l-11.6 6.6 2.7-12.9-9.7-8.8 13-1.5z"/>'

FILES = [("BITÁCORA.md", P_BOOK, "#5b3fd9", "#ece8ff", "Qué se hizo"),
         ("TABLERO.md", P_BOARD, "#3f8f6b", "#e4f2ea", "Fases y tareas"),
         ("REGLAS.md", P_PIN, "#d77757", "#fbe9e1", "Reglas fijas")]


def tile(path, color, bg, px=92, ipx=56, cls=""):
    return f'<span class="tile {cls}" style="width:{px}px;height:{px}px;background:{bg};color:{color}">{ico(path, ipx)}</span>'


def ok(cls="", px=56):
    return f'<span class="okb {cls}" style="width:{px}px;height:{px}px">{CHECK}</span>'


CHIPS = {"hecha": ("ck-ok", "Hecha"), "curso": ("ck-run", "En curso"), "pend": ("ck-pend", "Pendiente")}


def estado(e, cid=""):
    c, t = CHIPS[e]
    return f'<span class="chip {c}" id="{cid}">{t}</span>'


# ------------------------------------------------------------------ cabecera (títulos que se relevan)
TITULOS = ["De research a <em>decisiones</em>", "Prompts <em>encadenados</em>", "Tres <em>archivos</em>", "Tu <em>base</em>",
           "Siempre <em>sincronizados</em>", "Antes de <em>retomar</em>", "Nada terminado <em>sin evidencia</em>"]
HEAD = ('<div class="fm-head"><div class="kw"><div class="fm-k kk" id="k0">PROMPTS</div><div class="fm-k kk" id="k1">DOCUMENTACIÓN</div>'
        '<div class="fm-k kk" id="k2">REGLA DE ORO</div></div>'
        '<div class="ttw">' + "".join(f'<div class="fm-t tt" id="tt{k}">{t}</div>' for k, t in enumerate(TITULOS)) + '</div></div>')

# ------------------------------------------------------------------ 1 · research hecho → decisiones
DECS = ["Alcance del MVP", "Módulos", "Numeración", "Impuestos DIAN", "Pantallas"]
S1 = (f'<div class="lay" id="s1">'
      f'<div class="fm-card s1-res" id="s1-res">{tile(P_GLOBE, "#3f8f6b", "#e4f2ea")}<b>Research</b>{ok("s1-ok", 64)}'
      '<div class="s1-src">' + "".join(f'<span><i>✓</i>{s}</span>' for s in ["Facturadores", "DIAN", "Buenas prácticas"]) + '</div></div>'
      f'<div class="fm-card s1-dec" id="s1-dec"><div class="dh">{tile(P_SIGN, "#5b3fd9", "#ece8ff")}<b>Decisiones</b></div>'
      + "".join(f'<div class="s1-row" id="s1-r{k}"><span class="cbx" id="s1-c{k}">{CHECK}</span>{d}</div>' for k, d in enumerate(DECS)) +
      '</div>'
      f'<div class="s1-cw" id="s1-cw">{clawd("c1", 22)}<span class="think" id="s1-th"><b class="star">✻</b> Leyendo…</span></div>'
      '</div>')

# ------------------------------------------------------------------ 2 · prompts encadenados + docs/
PROMPTS = [("1", "Research", "ok"), ("2", "Decisiones", "lee"), ("3", "Documentación", "env")]
ARROW = ('<svg width="80" height="40" viewBox="0 0 80 40"><path d="M6 20h62M56 9l13 11-13 11" fill="none" stroke="#5b3fd9" '
         'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
cards = ""
for k, (n, nom, st) in enumerate(PROMPTS):
    if st == "ok":
        pie = f'<span class="chip ck-ok big">✓ Listo</span>'
    elif st == "lee":
        pie = f'<div class="p-lee">{clawd("c2", 8)}<span class="think sm" id="p-th"><b class="star">✻</b> Leyendo…</span></div>'
    else:
        pie = f'<span class="chip ck-run big" id="p-env">Enviado</span>'
    cards += (f'<div class="fm-card pc" id="p{k}" style="left:{470 + k * 480}px"><div class="ph"><span class="pn">{n}</span>'
              f'{tile(P_PROMPT, "#5b3fd9", "#ece8ff", 80, 48)}</div><small>Prompt {n}</small><b>{nom}</b><div class="pf">{pie}</div></div>')
arrows = "".join(f'<div class="pa" id="pa{k}" style="left:{870 + k * 480}px">{ARROW}</div>' for k in range(2))
stubs = "".join(f'<div class="fm-card stub" id="st{k}" style="left:{470 + k * 470}px">{tile(P_FILE, "#8a8396", "#f1eee8", 80, 48, "stt")}'
                f'<div class="sb"><i style="width:72%"></i><i style="width:48%"></i></div><span class="smd">.md</span></div>' for k in range(3))
S2 = (f'<div class="lay" id="s2">{cards}{arrows}'
      f'<div class="p-docs" id="p-docs">{ico(P_FOLDER, 50)}<span>docs/</span></div>'
      f'<svg class="p-link" id="p-link" width="40" height="70" viewBox="0 0 40 70"><path d="M20 4v56" stroke="#c9bdf5" stroke-width="5" '
      f'stroke-linecap="round" stroke-dasharray="2 12"/></svg>{stubs}</div>')

# ------------------------------------------------------------------ 3 · tres archivos (presentación)
prev = [
    "".join(f'<div class="pv-b"><i style="background:{c}"></i><span style="width:{w}%"></span></div>'
            for c, w in [("#5b3fd9", 80), ("#e2a535", 64), ("#d6336c", 72), ("#3f8f6b", 58), ("#5b3fd9", 70)]),
    '<div class="pv-t">' + "".join(f'<div class="pv-col"><i></i>' + "".join(f'<span style="border-top-color:{c}"></span>' for c in cs) + '</div>'
                                   for cs in [("#3f8f6b", "#3f8f6b", "#3f8f6b"), ("#3f8f6b", "#5b3fd9", "#cfc8bb"), ("#cfc8bb", "#cfc8bb", "#cfc8bb")]) + '</div>',
    "".join(f'<div class="pv-r">{ico(P_PIN, 38)}<span style="width:{w}%"></span></div>' for w in [78, 62, 70, 56]),
]
trio = "".join(f'<div class="fm-card dk" id="d{k}" style="left:{470 + k * 470}px">{tile(p, c, bg, 104, 64)}'
               f'<b class="dn">{n}</b><span class="dw" style="color:{c}">{w}</span><div class="dp">{prev[k]}</div></div>'
               for k, (n, p, c, bg, w) in enumerate(FILES))
slots3 = "".join(f'<div class="slot3" id="sl{k}" style="left:{470 + k * 470}px"><span>{k + 1}</span></div>' for k in range(3))
S3 = f'<div class="lay" id="s3">{slots3}{trio}</div>'

# carril de archivos (izquierda, encima de la esquina de Dayanne)
RAIL = '<div class="lay" id="rail">' + "".join(
    f'<div class="fm-card rt" id="r{k}" style="top:{258 + k * 130}px">{tile(p, c, bg, 76, 46)}<b>{n}</b></div>'
    for k, (n, p, c, bg, w) in enumerate(FILES)) + '</div>'


def dochead(k, extra=""):
    n, p, c, bg, w = FILES[k]
    return f'<div class="bh">{tile(p, c, bg, 96, 58)}<b>{n}</b><div class="bx">{extra}</div></div>'


# ------------------------------------------------------------------ 4 · BITÁCORA.md
LOG = [("Cambio", "tg-m", "Módulo de facturas creado"), ("Decisión", "tg-y", "Numeración FOL-2026 consecutiva"),
       ("Error", "tg-r", "La retención no se restaba"), ("Corrección", "tg-g", "Total con retención corregido")]
BD0 = (f'<div class="fm-card bd" id="bd0">' + dochead(0, '<span class="chip ck-lila big" id="b-que">Qué se hizo</span>'
                                                      '<span class="chip ck-ok big" id="b-act"><i class="dot"></i>Contexto al día</span>')
       + '<div class="lg">' + "".join(f'<div class="lr" id="lr{k}"><span class="ld"></span><span class="fm-mono lt">30 oct</span>'
                                      f'<span class="tag {c}">{t}</span><span class="lx">{x}</span></div>' for k, (t, c, x) in enumerate(LOG))
       + "".join(f'<div class="lph" id="lph{k}" style="top:{k * 132 + 18}px"></div>' for k in range(4))
       + '</div></div>')

# ------------------------------------------------------------------ 5 · TABLERO.md
FASES = [("Fase 1", "Datos", [("Clientes", "hecha"), ("Tarifas", "hecha")]),
         ("Fase 2", "Facturas", [("Numeración", "curso"), ("Impuestos", "pend")]),
         ("Fase 3", "Pantallas", [("Dashboard", "pend"), ("Nueva factura", "pend")])]
cols = ""
for i, (f, sub, tareas) in enumerate(FASES):
    ts = "".join(f'<div class="tk" id="tk{i}{j}"><b>{t}</b>{estado(e, f"te{i}{j}")}</div>' for j, (t, e) in enumerate(tareas))
    cols += f'<div class="tc" id="tc{i}"><div class="tch" id="tch{i}"><b>{f}</b><span>{sub}</span></div>{ts}</div>'
dep = "".join(f'<div class="tdep" id="tdep{k}" style="left:{380 + k * 450}px">{ARROW}</div>' for k in range(2))
CRIT = ["IVA 19 %", "Retención 4 %", "Total cuadra"]
BD1 = (f'<div class="fm-card bd" id="bd1">' + dochead(1) + f'<div class="tb">{cols}{dep}</div>'
       f'<div class="crit" id="crit"><b>Criterios de aceptación<small>Impuestos</small></b>'
       + "".join(f'<span id="cr{k}">{ok("", 42)}{c}</span>' for k, c in enumerate(CRIT)) + '</div></div>')

# ------------------------------------------------------------------ 6 · REGLAS.md
REGLAS = ["Moneda: pesos colombianos", "IVA y retención según tarifas", "No inventar requisitos", "Documentar cada cambio"]
NOTAS = ["Hoy, sin logo", "Botón en verde"]
BD2 = (f'<div class="fm-card bd" id="bd2">' + dochead(2, '<span class="chip ck-lila big" id="g-perm">Permanentes</span>')
       + '<div class="rg" id="rg">' + "".join(f'<div class="rr" id="rr{k}">{tile(P_PIN, "#d77757", "#fbe9e1", 64, 36)}<span>{r}</span></div>'
                                             for k, r in enumerate(REGLAS)) + '</div>'
       + f'<div class="tray" id="tray"><b>Solo esta vez</b></div>'
       + "".join(f'<div class="nota" id="nt{k}">{tile(P_USER, "#9a6a00", "#fbf0d6", 60, 36)}<span>{n}</span><span class="nx" id="nx{k}">{CROSS}</span></div>'
                 for k, n in enumerate(NOTAS))
       + '<div class="neq" id="neq">Puntual <i>≠</i> permanente</div></div>')

# ------------------------------------------------------------------ 6b · tu base
BASE = ('<div class="lay" id="sb">'
        + "".join(f'<div class="fm-card bp" id="bp{k}" style="left:{470 + k * 470}px">{tile(P_PROMPT, "#5b3fd9", "#ece8ff", 76, 46)}'
                  f'<b>Prompt {k + 1}</b><small>{n}</small></div>' for k, n in enumerate(["Análisis", "Research", "Documentación"]))
        + "".join(f'<div class="fm-card bf" id="bf{k}" style="left:{470 + k * 470}px">{tile(p, c, bg, 96, 58)}<b>{n}</b></div>'
                  for k, (n, p, c, bg, w) in enumerate(FILES))
        + f'<div class="bbase" id="bbase"><span class="bro" id="bro">{ico(P_ROCKET, 66)}</span>Base para arrancar cada proyecto</div></div>')

# ------------------------------------------------------------------ 7 · sincronizados
SYT = [("Clientes", "hecha"), ("Tarifas", "hecha"), ("Numeración", "curso"), ("Impuestos", "pend")]
sy_t = "".join(f'<div class="sr" id="sr{k}"><span class="cbx {"on" if e == "hecha" else ""}" id="sc{k}">{CHECK}</span><b>{t}</b>'
               f'<span class="chw">{estado(e, f"se{k}")}' + (estado("hecha", f"se{k}b") if k == 2 else "") + (estado("curso", f"se{k}b") if k == 3 else "")
               + '</span></div>' for k, (t, e) in enumerate(SYT))
SYB_NEW = [("Hecha", "tg-g", "Numeración lista"), ("En curso", "tg-m", "Impuestos en curso")]
SYB_OLD = [("Hecha", "tg-g", "Tarifas cargadas"), ("Hecha", "tg-g", "Clientes importados")]
sy_b = ("".join(f'<div class="sl new" id="sn{k}"><span class="tag {c}">{t}</span><span>{x}</span></div>' for k, (t, c, x) in reversed(list(enumerate(SYB_NEW))))
        + "".join(f'<div class="sl old"><span class="tag {c}">{t}</span><span>{x}</span></div>' for t, c, x in SYB_OLD))
H_SY0 = dochead(1, f'<span class="aldia" id="ad0">{CHECK}</span>')
H_SY1 = dochead(0, f'<span class="aldia" id="ad1">{CHECK}</span>')
S7 = (f'<div class="lay" id="s7">'
      f'<div class="fm-card sy" id="sy0" style="left:470px">{H_SY0}<div class="sbody">{sy_t}</div></div>'
      f'<div class="fm-card sy" id="sy1" style="left:1230px">{H_SY1}<div class="sbody sbl" id="sbl">{sy_b}</div></div>'
      f'<div class="sync" id="sync">{ico(P_SYNC, 74, 3.6)}</div><span class="pulse" id="pul"></span></div>')

# ------------------------------------------------------------------ 8a · antes de retomar
RTL = [("En curso", "tg-m", "Impuestos en curso"), ("Hecha", "tg-g", "Numeración lista"), ("Hecha", "tg-g", "Tarifas cargadas"),
       ("Hecha", "tg-g", "Clientes importados")]
H_RT = dochead(0, '<span class="chip ck-lila big" id="ult">Últimos cambios</span>')
S8 = (f'<div class="lay" id="s8">'
      f'<div class="s8-cw" id="s8-cw"><div id="s8-cj">{clawd("c8", 20)}</div><span class="think" id="s8-th"><b class="star">✻</b> <span id="s8-tx">Leyendo…</span></span></div>'
      f'<div class="fm-card rtb" id="rtb">{H_RT}'
      + '<div class="rtl">' + "".join(f'<div class="rl" id="rl{k}"><span class="tag {c}">{t}</span><span>{x}</span></div>' for k, (t, c, x) in enumerate(RTL))
      + f'<span class="rlupa" id="rlupa">{ico(P_LUPA, 64, 3.8)}</span></div></div></div>')

# ------------------------------------------------------------------ 8b · sin evidencia no hay "hecha"
EVI = [("Pruebas", P_FLASK), ("Captura", P_IMG), ("Factura", P_FILE)]
S9 = (f'<div class="lay" id="s9">'
      f'<div class="fm-card evt" id="evt"><span class="ebx" id="ebx"><span class="eok" id="eok">{CHECK}</span><span class="eno" id="eno">{CROSS}</span></span>'
      f'<div class="etx"><b>Generar factura</b><div class="ech">{estado("curso", "e-c")}<span class="chip ck-err big" id="e-sin">Sin evidencia</span>'
      f'<span class="chip ck-ok big" id="e-ok">✓ Hecha</span></div></div></div>'
      + "".join(f'<div class="fm-card evc" id="ev{k}" style="left:{870 + k * 332}px">{tile(p, "#3f8f6b", "#e4f2ea", 92, 56)}<b>{n}</b>{ok("evk", 52)}</div>'
                for k, (n, p) in enumerate(EVI))
      + f'<div class="sello" id="sello">{ico(P_STAR, 58, 3.4)}<span>REGLA DE ORO</span></div></div>')

CUERPO = HEAD + S1 + S2 + S3 + RAIL + BD0 + BD1 + BD2 + BASE + S7 + S8 + S9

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
.ck-ok { background: #e4f2ea; color: #2d6b50; } .ck-run { background: #ece8ff; color: #5b3fd9; } .ck-pend { background: #f1eee8; color: #7a7466; }
.ck-err { background: #fbe7ee; color: #b0284f; } .ck-lila { background: #ece8ff; color: #5b3fd9; }
.dot { width: 14px; height: 14px; border-radius: 50%; background: #3f8f6b; box-shadow: 0 0 0 5px rgba(63, 143, 107, .2); }
.tag { flex: none; padding: 8px 18px; border-radius: 14px; font: 800 28px var(--font); white-space: nowrap; }
.tg-m { background: #ece8ff; color: #5b3fd9; } .tg-y { background: #fbf0d6; color: #9a6a00; } .tg-r { background: #fbe7ee; color: #b0284f; } .tg-g { background: #e4f2ea; color: #2d6b50; }
.think { display: inline-flex; align-items: center; gap: 12px; padding: 12px 24px; border-radius: 999px; background: #fff; border: 2px solid #ebe5da;
  font: 700 34px var(--font); color: #d77757; white-space: nowrap; box-shadow: 0 14px 28px -16px rgba(62, 44, 140, .25); }
.think.sm { font-size: 28px; padding: 8px 18px; }
.star { display: inline-block; font-weight: 800; }
.cbx { width: 58px; height: 58px; flex: none; border-radius: 16px; border: 3px solid #d9d2c4; display: grid; place-items: center; background: #fff; }
.cbx svg { display: block; opacity: 0; }
.cbx.on { background: #3f8f6b; border-color: #3f8f6b; } .cbx.on svg { opacity: 1; }

/* 1 */
.s1-res { left: 96px; top: 258px; width: 330px; height: 382px; padding: 30px 26px; display: flex; flex-direction: column; align-items: flex-start; }
.s1-res > b { margin-top: 20px; font: 800 46px var(--font); letter-spacing: -.03em; }
.s1-ok { position: absolute; right: 28px; top: 28px; }
.s1-src { margin-top: 18px; display: flex; flex-direction: column; gap: 12px; font: 700 28px var(--font); color: #4b4560; white-space: nowrap; }
.s1-src i { font-style: normal; color: #3f8f6b; font-weight: 800; margin-right: 8px; }
.s1-dec { left: 500px; top: 258px; width: 820px; height: 742px; padding: 40px 48px; }
.dh { display: flex; align-items: center; gap: 24px; margin-bottom: 22px; }
.dh b { font: 800 58px var(--font); letter-spacing: -.035em; }
.s1-row { display: flex; align-items: center; gap: 26px; height: 108px; border-top: 2px solid #f0ebe1; font: 700 44px var(--font); letter-spacing: -.02em; }
.s1-cw { position: absolute; left: 1380px; top: 470px; width: 380px; display: flex; flex-direction: column; align-items: center; gap: 34px; }
.s1-cw .clawd { display: block; }

/* 2 */
.pc { top: 262px; width: 400px; height: 390px; padding: 34px; display: flex; flex-direction: column; align-items: flex-start; opacity: 0; }
.ph { display: flex; align-items: center; gap: 18px; }
.pn { width: 70px; height: 70px; border-radius: 50%; background: #5b3fd9; color: #fff; display: grid; place-items: center; font: 800 38px var(--font);
  box-shadow: 0 10px 20px -8px rgba(91, 63, 217, .6); }
.pc small { margin-top: 26px; font: 700 28px var(--font); color: #8a8396; }
.pc > b { margin-top: 4px; font: 800 44px var(--font); letter-spacing: -.035em; }
.pf { margin-top: auto; }
.p-lee { display: flex; align-items: center; gap: 16px; } .p-lee .clawd { display: block; }
.pa { position: absolute; top: 437px; width: 80px; display: grid; place-items: center; opacity: 0; }
.pa svg { display: block; width: 64px; }
.p-docs { position: absolute; left: 470px; top: 712px; display: flex; align-items: center; gap: 16px; color: #5b3fd9; font: 700 40px var(--mono); opacity: 0; }
.p-docs svg { display: block; }
.p-link { position: absolute; left: 1610px; top: 654px; opacity: 0; }
.stub { top: 786px; width: 420px; height: 200px; padding: 0 30px; display: flex; align-items: center; gap: 24px; opacity: 0; }
.sb { flex: 1; } .sb i { display: block; height: 16px; border-radius: 8px; background: #ebe6dc; margin: 14px 0; }
.smd { position: absolute; right: 24px; top: 18px; font: 700 28px var(--mono); color: #b8b0a2; }

/* 3 */
.slot3 { position: absolute; top: 250px; width: 420px; height: 750px; border: 3px dashed #dcd4c5; border-radius: 30px; display: grid; place-items: center; opacity: 0; }
.slot3 span { font: 800 200px var(--font); color: #e6dfd1; }
.dk { top: 250px; width: 420px; height: 750px; padding: 40px 36px; display: flex; flex-direction: column; align-items: flex-start; opacity: 0; }
.dn { margin-top: 30px; font: 700 42px var(--mono); letter-spacing: -.02em; }
.dw { margin-top: 10px; font: 800 38px var(--font); letter-spacing: -.02em; }
.dp { margin-top: 34px; flex: 1; display: flex; flex-direction: column; justify-content: center; width: 100%; padding: 26px 24px; border-radius: 22px; background: #faf8f4; border: 2px solid #efe9de; }
.pv-b { display: flex; align-items: center; gap: 16px; margin: 20px 0; } .pv-b i { width: 24px; height: 24px; border-radius: 50%; flex: none; }
.pv-b span, .pv-r span { height: 20px; border-radius: 10px; background: #e6e0d5; }
.pv-t { display: flex; gap: 12px; } .pv-col { flex: 1; display: flex; flex-direction: column; gap: 10px; }
.pv-col i { height: 14px; border-radius: 7px; background: #d9d2c4; width: 70%; }
.pv-col span { height: 88px; border-radius: 10px; background: #fff; border: 2px solid #e8e2d6; border-top-width: 6px; }
.pv-r { display: flex; align-items: center; gap: 14px; margin: 26px 0; color: #d77757; } .pv-r svg { display: block; flex: none; }

/* carril */
.rt { left: 96px; width: 330px; height: 112px; padding: 0 18px; display: flex; align-items: center; gap: 16px; opacity: 0; }
.rt b { font: 700 31px var(--mono); letter-spacing: -.03em; white-space: nowrap; }

/* documentos grandes */
.bd { left: 470px; top: 250px; width: 1360px; height: 760px; padding: 40px 48px; opacity: 0; }
.bh { display: flex; align-items: center; gap: 26px; height: 100px; }
.bh > b { font: 700 52px var(--mono); letter-spacing: -.03em; white-space: nowrap; }
.bx { margin-left: auto; display: flex; gap: 14px; align-items: center; }
.bx .chip { opacity: 0; }
.lg { position: relative; margin-top: 34px; padding-left: 10px; }
.lg::before { content: ""; position: absolute; left: 21px; top: 30px; bottom: 30px; width: 4px; border-radius: 2px; background: #ece8ff; }
.lr { position: relative; display: flex; align-items: center; gap: 28px; height: 132px; border-bottom: 2px solid #f3efe7; opacity: 0; }
.lr:nth-child(4) { border-bottom: 0; }
.lph { position: absolute; left: 70px; right: 0; height: 96px; border: 3px dashed #e6e0d5; border-radius: 22px; opacity: 0; }
.ld { width: 26px; height: 26px; flex: none; border-radius: 50%; background: #fff; border: 6px solid #5b3fd9; z-index: 1; }
.lt { font-size: 28px; color: #8a8396; width: 120px; flex: none; }
.lr .tag { width: 230px; text-align: center; font-size: 30px; }
.lx { font: 700 42px var(--font); letter-spacing: -.02em; white-space: nowrap; }
/* tablero */
.tb { position: relative; margin-top: 30px; display: flex; gap: 70px; }
.tc { width: 380px; display: flex; flex-direction: column; gap: 18px; }
.tch { opacity: 0; padding: 6px 4px 8px; } .tch b { display: block; font: 800 42px var(--font); letter-spacing: -.03em; }
.tch span { font: 700 30px var(--font); color: #3f8f6b; }
.tk { height: 120px; padding: 18px 24px; border-radius: 22px; background: #faf8f4; border: 2px solid #ece6db; display: flex; flex-direction: column;
  justify-content: space-between; align-items: flex-start; opacity: 0; }
.tk b { font: 800 38px var(--font); letter-spacing: -.025em; }
.tk .chip { opacity: 0; }
.tdep { position: absolute; top: 224px; width: 70px; display: grid; place-items: center; opacity: 0; }
.tdep svg { display: block; width: 58px; }
.crit { position: absolute; left: 48px; right: 48px; bottom: 40px; height: 124px; padding: 0 34px; border-radius: 24px; background: #f4f1ff;
  border: 2px solid #ddd5fb; display: flex; align-items: center; gap: 34px; opacity: 0; }
.crit b { font: 800 31px var(--font); color: #3a2a99; letter-spacing: -.02em; line-height: 1.1; white-space: nowrap; }
.crit b small { display: block; font: 700 26px var(--font); color: #7b6fc0; }
.crit > span { display: flex; align-items: center; gap: 12px; font: 800 33px var(--font); white-space: nowrap; opacity: 0; }
/* reglas */
.rg { position: absolute; left: 48px; top: 176px; width: 760px; padding: 18px 26px; border-radius: 26px; border: 3px solid #f0e3dc; background: #fffaf7; }
.rr { display: flex; align-items: center; gap: 22px; height: 116px; font: 700 38px var(--font); letter-spacing: -.02em; opacity: 0; white-space: nowrap; }
.rr + .rr { border-top: 2px solid #f4ebe5; }
.tray { position: absolute; right: 48px; bottom: 40px; width: 460px; height: 330px; border: 3px dashed #e2d9c8; border-radius: 26px; opacity: 0; }
.tray b { position: absolute; left: 0; right: 0; top: 14px; text-align: center; font: 800 32px var(--font); color: #9a8f7c; }
.nota { position: absolute; left: 850px; top: 196px; width: 440px; height: 112px; padding: 0 20px; border-radius: 22px; background: #fffaf0; border: 2px solid #f0e1bd;
  display: flex; align-items: center; gap: 16px; font: 700 32px var(--font); box-shadow: 0 18px 30px -16px rgba(120, 90, 20, .35); opacity: 0; white-space: nowrap; }
.nx { position: absolute; right: -16px; top: -16px; width: 48px; height: 48px; border-radius: 50%; background: #d6336c; display: grid; place-items: center; opacity: 0;
  box-shadow: 0 0 0 4px #fff; }
.nx svg { display: block; }
.neq { position: absolute; left: 850px; top: 324px; width: 462px; text-align: center; font: 800 40px var(--font); color: #b0284f; opacity: 0; white-space: nowrap; }
.neq i { font-style: normal; margin: 0 6px; }
/* base */
.bp { top: 262px; width: 420px; height: 150px; padding: 0 28px; display: flex; align-items: center; gap: 20px; opacity: 0; }
.bp b { font: 800 40px var(--font); letter-spacing: -.03em; white-space: nowrap; }
.bp small { position: absolute; left: 124px; top: 96px; font: 700 28px var(--font); color: #8a8396; }
.bp b { margin-top: -30px; }
.bf { top: 446px; width: 420px; height: 270px; padding: 34px; display: flex; flex-direction: column; justify-content: space-between; opacity: 0; }
.bf b { font: 700 40px var(--mono); letter-spacing: -.03em; }
.bbase { position: absolute; left: 470px; top: 752px; width: 1360px; height: 150px; border-radius: 30px; background: #5b3fd9; color: #fff; display: flex;
  align-items: center; justify-content: center; gap: 28px; font: 800 52px var(--font); letter-spacing: -.03em; opacity: 0;
  box-shadow: 0 24px 40px -18px rgba(91, 63, 217, .6); }
.bro { display: grid; place-items: center; } .bro svg { display: block; }
/* sincronizados */
.sy { top: 250px; width: 600px; height: 760px; padding: 36px 36px; opacity: 0; }
.sy .bh > b { font-size: 40px; }
.sy .tile { width: 84px !important; height: 84px !important; }
.aldia { width: 60px; height: 60px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; opacity: 0; }
.aldia svg { display: block; }
.sbody { margin-top: 30px; display: flex; flex-direction: column; gap: 16px; }
.sr { display: flex; align-items: center; gap: 20px; height: 118px; padding: 0 22px; border-radius: 22px; background: #faf8f4; border: 2px solid #ece6db; }
.sr b { flex: 1; font: 800 38px var(--font); letter-spacing: -.025em; }
.chw { position: relative; display: grid; justify-items: end; } .chw .chip { grid-area: 1 / 1; }
#se2b, #se3b { opacity: 0; }
.sbl { gap: 0; } .sbl .sl { margin-bottom: 16px; }
.sl { display: flex; flex-direction: column; align-items: flex-start; justify-content: center; gap: 10px; height: 120px; overflow: hidden; padding: 0 22px; border-radius: 22px;
  background: #faf8f4; border: 2px solid #ece6db; font: 800 36px var(--font); letter-spacing: -.02em; white-space: nowrap; }
.sl.old { opacity: .5; }
.sbl .sl.new { height: 0; margin-bottom: 0; opacity: 0; border-width: 0; }
.sync { position: absolute; left: 1086px; top: 566px; width: 128px; height: 128px; border-radius: 50%; background: #5b3fd9; color: #fff; display: grid;
  place-items: center; opacity: 0; box-shadow: 0 0 0 10px var(--ground), 0 18px 30px -10px rgba(91, 63, 217, .6); }
.sync svg { display: block; }
.pulse { position: absolute; left: 0; top: 0; width: 30px; height: 30px; border-radius: 50%; background: #5b3fd9; opacity: 0;
  box-shadow: 0 0 0 8px rgba(91, 63, 217, .25); }
/* antes de retomar */
.s8-cw { position: absolute; left: 470px; top: 430px; width: 360px; display: flex; flex-direction: column; align-items: center; gap: 32px; opacity: 0; }
.s8-cw .clawd { display: block; }
.rtb { left: 870px; top: 250px; width: 960px; height: 760px; padding: 40px 44px; opacity: 0; }
.rtb .bh > b { font-size: 46px; }
.rtl { position: relative; margin-top: 30px; display: flex; flex-direction: column; gap: 16px; }
.rl { display: flex; align-items: center; gap: 24px; height: 124px; padding: 0 26px; border-radius: 22px; background: #faf8f4; border: 2px solid #ece6db;
  font: 800 40px var(--font); letter-spacing: -.02em; white-space: nowrap; }
.rl .tag { width: 190px; text-align: center; }
.rlupa { position: absolute; right: 26px; top: 26px; width: 92px; height: 92px; border-radius: 50%; background: #5b3fd9; color: #fff; display: grid;
  place-items: center; opacity: 0; box-shadow: 0 12px 22px -8px rgba(91, 63, 217, .6); }
.rlupa svg { display: block; }
/* sin evidencia */
.evt { left: 870px; top: 280px; width: 960px; height: 300px; padding: 0 48px; display: flex; align-items: center; gap: 44px; opacity: 0; }
.ebx { position: relative; width: 140px; height: 140px; flex: none; border-radius: 34px; border: 5px solid #d9d2c4; background: #fff; display: grid; place-items: center; }
.eok, .eno { position: absolute; inset: -5px; border-radius: 34px; display: grid; place-items: center; opacity: 0; }
.eok { background: #3f8f6b; } .eno { background: #d6336c; }
.eok svg, .eno svg { display: block; width: 80px; height: 80px; }
.etx b { display: block; font: 800 64px var(--font); letter-spacing: -.035em; white-space: nowrap; }
.ech { position: relative; margin-top: 18px; height: 52px; } .ech .chip { position: absolute; left: 0; top: 0; }
#e-sin, #e-ok { opacity: 0; }
.evc { top: 640px; width: 296px; height: 250px; padding: 30px; display: flex; flex-direction: column; justify-content: space-between; opacity: 0; }
.evc b { font: 800 42px var(--font); letter-spacing: -.03em; }
.evk { position: absolute; right: 26px; top: 26px; }
.sello { position: absolute; left: 1318px; top: 486px; display: flex; align-items: center; gap: 16px; padding: 18px 30px; border-radius: 22px;
  border: 6px solid #c48a12; color: #b07a10; background: #fff8e4; font: 800 46px var(--font); letter-spacing: .05em; white-space: nowrap;
  transform: rotate(-8deg); opacity: 0; box-shadow: 0 20px 36px -16px rgba(150, 100, 10, .45); }
.sello svg { display: block; fill: #f1c453; }
'''

escribir("v2_09_tres_archivos", DUR, escena("s", 0, DUR, CUERPO + nota_desc("pdesc"), grafica=True), css_extra=CSS3 + FAM + CSS)
