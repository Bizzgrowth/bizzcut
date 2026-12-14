import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_20 · El reto del Día 3 (16:37.2–17:07.7 del montaje, 30.47 s). Gráfica.
#  0     "llegó la parte de dejarte el reto": DÍA 3 · Tu reto, grande y centrado, con Clawd
#  2.4   "piensa": el título sube a la cabecera
#  3.3   "una tarea que repitas": banda con el ícono de repetir · 5.7 día a día · 6.7 negocio · 7.8 trabajo
#  8.6   la banda baja a la izquierda y aparecen cinco huecos
#  9.1   propuestas comerciales · 10.4 reportes · 11.3 análisis de información · 12.5 cotizaciones · 13.8 respuestas a clientes
# 15.35  "tu misión": se queda la propuesta · 16.0 flecha · 17.55 Skill · 18.1 flecha · 18.45 Agente (Clawd) · 19.5 revisa ✓
# 21.0   #Día3 (abajo a la izquierda, se queda hasta el final)
# 23.6   "no solo se trata de preguntarle…": Del chat al sistema · 24.6 preguntas que se apilan · 26.9 se apagan
# 27.2   flecha · 28.3 "construir": sistema Tú · Skill · Agente · 29.56 "trabajando contigo": el flujo corre y ✓
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 30.47

# ------------------------------------------------------------------ estilo de la familia v2 (13 · 15 · 17 · 19), escala grande
S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=76, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


def blanco(paths, px=76, sw=3.6):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{paths}</g></svg>')


def check(px=30):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>')


FAM = '''
.fm-head { position: absolute; left: 96px; top: 56px; }
.fm-k { display: inline-flex; align-items: center; gap: 10px; padding: 11px 24px; border-radius: 999px; background: #ece8ff; color: #5b3fd9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.fm-t { margin-top: 16px; font: 800 100px var(--font); letter-spacing: -.04em; line-height: 1.02; color: var(--ink); white-space: nowrap; }
.fm-t em { font-style: normal; color: #5b3fd9; }
.fm-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 34px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 28px 54px -22px rgba(62, 44, 140, .24); }
.fm-ic { width: 116px; height: 116px; flex: none; border-radius: 32px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.fm-ic svg { display: block; }
.fm-slot { position: absolute; border: 3px dashed #dcd4c5; border-radius: 34px; }
.fm-ok { position: absolute; width: 64px; height: 64px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 0 0 6px #fff, 0 10px 20px -6px rgba(63, 143, 107, .55); }
.fm-ok svg { display: block; }
.fm-mono { font-family: var(--mono); }
'''

# ------------------------------------------------------------------ íconos
LOOP = '<path d="M37.5 19A14.5 14.5 0 0 0 11.5 15"/><path d="M10.5 7.5v8h8"/><path d="M10.5 29a14.5 14.5 0 0 0 26 4"/><path d="M37.5 40.5v-8h-8"/>'
I_LOOP = blanco(LOOP, 100)
I_LOOP_S = ico(LOOP, 30, 4.2)
I_CAL = ico('<rect x="7" y="10" width="34" height="31" rx="5"/><path d="M7 19h34M16 6v8M32 6v8"/><path d="M15 27h4M22 27h4M29 27h4M15 33h4M22 33h4"/>', 40, 3.6)
I_NEG = ico('<path d="M8 20l3-12h26l3 12"/><path d="M8 20c0 3 2.5 5 5.3 5s5.4-2 5.4-5c0 3 2.4 5 5.3 5s5.3-2 5.3-5c0 3 2.5 5 5.4 5S40 23 40 20"/>'
            '<path d="M11 25v16h26V25"/><path d="M20 41v-9h8v9"/>', 40, 3.6)
I_TRA = ico('<rect x="6" y="15" width="36" height="25" rx="4"/><path d="M17 15v-4a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v4"/><path d="M6 26h36"/>', 40, 3.6)

I_PROP = ico('<path d="M30 42H12V6h16l8 8v10"/><path d="M28 6v8h8"/><path d="M18 20h10M18 26h7"/><path d="M41 29l-9 9-4.5 1 1-4.5 9-9z"/>')
I_REP = ico('<rect x="8" y="8" width="32" height="32" rx="7"/><path d="M17 32v-7M24 32V16M31 32V21"/>')
I_ANA = ico('<circle cx="21" cy="21" r="13"/><path d="M31 31l10 10"/><path d="M14.5 25l4.5-5.5 4 3.5 5-7"/>')
I_COT = ico('<rect x="11" y="5" width="26" height="38" rx="4"/><rect x="16" y="10" width="16" height="8" rx="1.5"/>'
            '<path d="M17.5 25h.01M24 25h.01M30.5 25h.01M17.5 31h.01M24 31h.01M30.5 31h.01M17.5 37h.01M24 37h.01M30.5 37h.01" stroke-width="4.4"/>')
I_RES = ico('<path d="M8 9h32v23H22l-8 7v-7H8z"/><path d="M27 16l-6 5 6 5"/><path d="M21 21h6a5 5 0 0 1 5 5"/>')

DOC_CODE = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M21 24l-4 4 4 4M27 24l4 4-4 4"/>'
I_SKILL = blanco(DOC_CODE, 76)
I_LUPA_B = blanco('<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/><path d="M14.5 20.5l4 4 7-8"/>', 44, 4.2)
I_CHAT = ico('<path d="M8 9h32v23H22l-8 7v-7H8z"/><path d="M20.5 16.5a3.6 3.6 0 1 1 5 3.3c-1 .5-1.5 1.2-1.5 2.2"/><path d="M24 26.5h.01" stroke-width="4.4"/>', 76)
I_PERS = ico('<circle cx="24" cy="16" r="7.5"/><path d="M9.5 41c1.5-8.5 7-12.5 14.5-12.5S37 32.5 38.5 41"/>', 78, 3.4)
I_SKILL_N = blanco(DOC_CODE, 78, 3.4)
I_SHARE = blanco('<circle cx="35" cy="11" r="5"/><circle cx="13" cy="24" r="5"/><circle cx="35" cy="37" r="5"/><path d="M17.5 21.5l13-7.5M17.5 26.5l13 7.5"/>', 90, 3.4)
FLECHA = ('<svg width="100" height="48" viewBox="0 0 100 48"><path d="M8 24H86M70 9l16 15-16 15" fill="none" stroke="#5b3fd9" '
          'stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ------------------------------------------------------------------ fase A: lo que repites
CHIPS = [(I_CAL, "Día a día"), (I_NEG, "Negocio"), (I_TRA, "Trabajo")]
chips = "".join(f'<span class="a-ch" id="a-ch{k}">{ic}<b>{t}</b></span>' for k, (ic, t) in enumerate(CHIPS))
BANDA = (f'<div class="fm-card a-ban" id="a-ban"><span class="a-loop" id="a-loop">{I_LOOP}</span>'
         f'<div class="a-bc"><div class="a-bt">Lo que <em>repites</em></div><div class="a-chs">{chips}</div></div></div>')

# (ícono, título, cada cuánto)
TAREAS = [(I_PROP, "Propuestas<br>comerciales", "cada semana"),
          (I_REP, "Reportes", "cada mes"),
          (I_ANA, "Análisis de<br>información", "cada semana"),
          (I_COT, "Cotizaciones", "a diario"),
          (I_RES, "Respuestas a<br>clientes", "a diario")]
X0, W, G = 96, 318, 20
CY, CH = 268, 410          # fila de tarjetas: 268 → 678 (libre la esquina de Dayanne, y ≥ 698)


def cx(k):
    return X0 + k * (W + G)


slots = "".join(f'<div class="fm-slot a-sl" id="a-sl{k}" style="left:{cx(k)}px"></div>' for k in range(5))
cards = "".join(
    f'<div class="fm-card a-c" id="a-c{k}" style="left:{cx(k)}px"><span class="fm-ic">{ic}</span><b class="a-tt">{t}</b>'
    f'<span class="a-fr">{I_LOOP_S}<span>{fr}</span></span></div>'
    for k, (ic, t, fr) in enumerate(TAREAS))

# ------------------------------------------------------------------ fase B: skill + agente que revisa
XS, WS = 534, 500          # skill   534 → 1034
XA = XS + WS + 120         # agente 1154 → 1654
PASOS = ["Datos del cliente", "Plantilla y precios", "Propuesta lista"]
pasos = "".join(f'<div class="b-p" id="b-p{k}"><span class="b-pn">{k + 1}</span><span>{p}</span></div>' for k, p in enumerate(PASOS))
SKILL = (f'<div class="fm-card b-card b-sk" id="b-sk" style="left:{XS}px"><div class="b-h"><span class="b-ic">{I_SKILL}</span>'
         f'<div><b>Skill</b><span class="fm-mono b-file">SKILL.md</span></div></div><div class="b-ps">{pasos}</div></div>')
AGENTE = (f'<div class="fm-slot b-sl" id="b-sl0" style="left:{XS}px"></div><div class="fm-slot b-sl" id="b-sl1" style="left:{XA}px"></div><div class="fm-card b-card b-ag" id="b-ag" style="left:{XA}px"><div class="b-h"><span class="b-cl" id="b-clw">{clawd("bk", 9)}'
          f'<span class="b-lupa" id="b-lupa">{I_LUPA_B}</span></span><div><b>Agente</b><span class="b-rev">revisa</span></div></div>'
          f'<div class="b-doc" id="b-doc"><div class="b-dh fm-mono">propuesta</div>'
          '<i style="width:88%"></i><i style="width:70%"></i><i style="width:80%"></i><i style="width:46%"></i>'
          f'<span class="fm-ok b-ok" id="b-ok">{check(34)}</span></div></div>')
FLECHAS_B = (f'<div class="b-ar" id="b-ar0" style="left:{XS - 110}px">{FLECHA}</div>'
             f'<div class="b-ar" id="b-ar1" style="left:{XA - 110}px">{FLECHA}</div>')
HASH = f'<div class="fm-card h-card" id="h-card"><span class="h-sh" id="h-sh">{I_SHARE}</span><b class="h-tag" id="h-tag">#Día3</b></div>'

# ------------------------------------------------------------------ fase C: del chat al sistema
BURB = "".join(f'<div class="c-q" id="c-q{k}"><i style="width:{w}px"></i><span>?</span></div>' for k, w in enumerate([300, 220, 340]))
PREG = (f'<div class="fm-card c-card c-izq" id="c-izq"><div class="c-h"><span class="fm-ic">{I_CHAT}</span><b>Preguntar</b></div>'
        f'<div class="c-qs">{BURB}</div></div>')
NODOS = (f'<div class="c-n" id="c-n0"><span class="c-nd c-tu">{I_PERS}</span><b>Tú</b></div>'
         f'<div class="c-n" id="c-n1"><span class="c-nd c-sk">{I_SKILL_N}</span><b>Skill</b></div>'
         f'<div class="c-n" id="c-n2"><span class="c-nd c-ag" id="c-agw">{clawd("ck", 8)}</span><b>Agente</b></div>')
SISTEMA = (f'<div class="fm-card c-card c-der" id="c-der"><div class="c-h"><span class="fm-ic c-ics">{blanco(LOOP, 74, 3.6)}</span>'
           f'<b>Sistema</b><span class="c-tag" id="c-tag">trabaja contigo</span></div>'
           f'<div class="c-flow"><svg class="c-track" width="600" height="20" viewBox="0 0 600 20"><path id="c-line" d="M10 10H590" fill="none" '
           f'stroke="#cfc4f5" stroke-width="6" stroke-linecap="round" stroke-dasharray="3 16"/></svg><span class="c-dot" id="c-dot"></span>{NODOS}'
           f'<span class="fm-ok c-ok" id="c-ok">{check(34)}</span></div></div>')

CUERPO = f'''
  <div class="fm-head" id="hd"><div class="fm-k" id="hd-k">RETO · DÍA 3</div>
    <div class="fm-t hd-t"><span class="hd-s" id="hd-t0">Tu <em>reto</em></span><span class="hd-s" id="hd-t1">Tu <em>misión</em></span>
      <span class="hd-s" id="hd-t2">Del chat al <em>sistema</em></span></div></div>
  <div class="a-cl0" id="a-cl0">{clawd("ak", 14)}</div>
  {slots}
  {cards}
  {BANDA}
  {FLECHAS_B}
  {SKILL}
  {AGENTE}
  {HASH}
  {PREG}
  <div class="fm-slot c-sl" id="c-sl"></div>
  <div class="c-ar" id="c-ar">{FLECHA}</div>
  {SISTEMA}
'''

CSS = f'''
.hd-t {{ display: grid; }}
.hd-s {{ grid-area: 1 / 1; justify-self: start; }}
#hd-t1, #hd-t2 {{ opacity: 0; }}
.a-cl0 {{ position: absolute; left: 883px; top: 640px; }}
.a-cl0 .clawd {{ display: block; }}

/* banda "lo que repites" (posición final: abajo a la izquierda) */
.a-ban {{ left: 96px; top: 718px; height: 236px; padding: 0 56px 0 40px; display: flex; align-items: center; gap: 36px; opacity: 0; }}
.a-loop {{ width: 156px; height: 156px; flex: none; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 16px 32px -12px rgba(91, 63, 217, .6); }}
.a-loop svg {{ display: block; }}
.a-bc {{ display: flex; flex-direction: column; gap: 20px; }}
.a-bt {{ font: 800 84px var(--font); letter-spacing: -.04em; line-height: 1; white-space: nowrap; }}
.a-bt em {{ font-style: normal; color: #5b3fd9; }}
.a-chs {{ display: flex; gap: 14px; }}
.a-ch {{ display: inline-flex; align-items: center; gap: 12px; padding: 10px 22px 10px 14px; border-radius: 16px; background: #f4f1ff; color: #5b3fd9; opacity: 0; }}
.a-ch svg {{ display: block; }}
.a-ch b {{ font: 800 32px var(--font); color: var(--ink); letter-spacing: -.015em; white-space: nowrap; }}

/* tarjetas de tareas */
.a-sl {{ top: {CY}px; width: {W}px; height: {CH}px; opacity: 0; }}
.a-c {{ top: {CY}px; width: {W}px; height: {CH}px; padding: 32px 28px 0; display: flex; flex-direction: column; align-items: flex-start; gap: 26px; opacity: 0; }}
.a-tt {{ font: 800 38px var(--font); letter-spacing: -.03em; line-height: 1.1; color: var(--ink); }}
.a-fr {{ position: absolute; left: 28px; bottom: 28px; display: inline-flex; align-items: center; gap: 9px; padding: 9px 16px 9px 11px;
  border-radius: 14px; background: #f4f1ff; color: #5b3fd9; font: 700 26px var(--font); white-space: nowrap; }}
.a-fr svg {{ display: block; }}

/* fase B */
.b-ar {{ position: absolute; top: {CY + CH // 2 - 24}px; opacity: 0; }}
.b-ar svg {{ display: block; }}
.b-card {{ top: {CY}px; width: {WS}px; height: {CH}px; padding: 32px 32px 0; opacity: 0; }}
.b-h {{ display: flex; align-items: center; gap: 24px; }}
.b-h b {{ display: block; font: 800 58px var(--font); letter-spacing: -.035em; line-height: 1; }}
.b-ic {{ width: 116px; height: 116px; flex: none; border-radius: 32px; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 14px 28px -12px rgba(91, 63, 217, .6); }}
.b-ic svg {{ display: block; }}
.b-file {{ display: inline-block; margin-top: 10px; font-size: 26px; font-weight: 700; color: #5b3fd9; }}
.b-sk {{ border-color: #d9d0fb; }}
.b-sl {{ top: {CY}px; width: {WS}px; height: {CH}px; opacity: 0; }}
.b-ag .b-h {{ gap: 40px; }}
.b-ps {{ margin-top: 30px; display: flex; flex-direction: column; gap: 14px; }}
.b-p {{ display: flex; align-items: center; gap: 16px; height: 62px; padding: 0 18px; border-radius: 16px; background: #f7f5ff;
  font: 700 32px var(--font); letter-spacing: -.015em; color: var(--ink); white-space: nowrap; opacity: 0; }}
.b-pn {{ width: 40px; height: 40px; border-radius: 50%; background: #5b3fd9; color: #fff; display: grid; place-items: center; font: 800 22px var(--font); flex: none; }}
.b-cl {{ position: relative; width: 116px; height: 116px; flex: none; display: grid; place-items: end center; }}
.b-cl .clawd {{ display: block; margin-bottom: 10px; }}
.b-lupa {{ position: absolute; right: -18px; bottom: -8px; width: 62px; height: 62px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 0 0 5px #fff; opacity: 0; }}
.b-lupa svg {{ display: block; }}
.b-rev {{ display: inline-block; margin-top: 10px; padding: 6px 16px; border-radius: 999px; background: #e3f1ea; color: #2d6b50;
  font: 800 26px var(--font); white-space: nowrap; }}
.b-doc {{ position: relative; margin-top: 30px; height: 200px; padding: 22px 26px; border: 2px solid #ebe5da; border-radius: 20px; background: #fbfaf7;
  display: flex; flex-direction: column; gap: 16px; opacity: 0; }}
.b-dh {{ font-size: 24px; font-weight: 700; color: #6b7078; }}
.b-doc i {{ display: block; height: 14px; border-radius: 7px; background: #e9e4da; }}
.b-ok {{ right: -18px; top: -18px; opacity: 0; }}

/* #Día3 */
.h-card {{ left: 96px; top: 716px; height: 244px; padding: 0 64px 0 44px; display: flex; align-items: center; gap: 40px; opacity: 0; border-color: #d9d0fb; }}
.h-sh {{ width: 156px; height: 156px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center; box-shadow: 0 16px 32px -12px rgba(91, 63, 217, .6); }}
.h-sh svg {{ display: block; }}
.h-tag {{ font: 800 190px var(--font); letter-spacing: -.05em; line-height: 1; color: #5b3fd9; }}

/* fase C */
.c-card {{ top: {CY}px; height: {CH}px; padding: 32px 34px 0; opacity: 0; }}
.c-izq {{ left: 96px; width: 580px; }}
.c-der {{ left: 800px; width: 854px; border-color: #d9d0fb; }}
.c-sl {{ left: 800px; top: {CY}px; width: 854px; height: {CH}px; opacity: 0; }}
.c-h {{ display: flex; align-items: center; gap: 24px; }}
.c-h b {{ font: 800 60px var(--font); letter-spacing: -.035em; }}
.c-ics {{ background: #5b3fd9; box-shadow: 0 14px 28px -12px rgba(91, 63, 217, .6); }}
.c-tag {{ margin-left: auto; padding: 11px 22px; border-radius: 999px; background: #ece8ff; color: #5b3fd9; font: 800 32px var(--font); white-space: nowrap; opacity: 0; }}
.c-qs {{ margin-top: 28px; display: flex; flex-direction: column; gap: 12px; align-items: flex-end; }}
.c-q {{ display: flex; align-items: center; gap: 18px; height: 56px; padding: 0 16px 0 28px; border-radius: 24px 24px 6px 24px; background: #f1ede5; opacity: 0; }}
.c-q i {{ display: block; height: 16px; border-radius: 8px; background: #d9d2c4; }}
.c-q span {{ width: 40px; height: 40px; border-radius: 50%; background: #b9b2a5; color: #fff; display: grid; place-items: center; font: 800 26px var(--font); }}
.c-ar {{ position: absolute; left: 688px; top: {CY + CH // 2 - 24}px; opacity: 0; }}
.c-ar svg {{ display: block; }}
.c-flow {{ position: relative; margin: 34px 0 0 20px; height: 210px; }}
.c-track {{ position: absolute; left: 80px; top: 66px; }}
.c-dot {{ position: absolute; left: 76px; top: 62px; width: 28px; height: 28px; border-radius: 50%; background: #5b3fd9; box-shadow: 0 0 0 7px rgba(91, 63, 217, .18); opacity: 0; }}
.c-n {{ position: absolute; top: 0; width: 160px; display: flex; flex-direction: column; align-items: center; gap: 12px; opacity: 0; }}
#c-n0 {{ left: 0; }} #c-n1 {{ left: 290px; }} #c-n2 {{ left: 580px; }}
.c-n b {{ font: 800 36px var(--font); letter-spacing: -.02em; }}
.c-nd {{ width: 152px; height: 152px; border-radius: 40px; display: grid; place-items: center; }}
.c-nd svg {{ display: block; }}
.c-tu {{ background: #f1ede5; color: var(--ink); }}
.c-sk {{ background: #5b3fd9; box-shadow: 0 14px 28px -12px rgba(91, 63, 217, .6); }}
.c-ag {{ background: #fbefe9; place-items: end center; padding-bottom: 30px; }}
.c-ag .clawd {{ display: block; }}
.c-ok {{ left: 716px; top: -14px; opacity: 0; }}
'''

escribir("v2_20_reto", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + FAM + CSS)
