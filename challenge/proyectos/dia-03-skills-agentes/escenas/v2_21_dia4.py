import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_21 · Mañana, Día 4 + resumen en tres escalones (17:07.7–17:31.7 del montaje, 24.0 s). Gráfica.
#  0     "mañana": MAÑANA (ya armado) con Clawd · 0.8 "día número 4": Día 4 · 2.0 Prompt · 3.4 and AI Engineering
#  5.75  instrucciones · 8.4 resultados precisos · 10.55 soluciones avanzadas
# 12.6   "recuerda": Tres niveles; los escalones suben por todo el cuadro
# 13.4   un buen prompt (Clawd en el escalón 1) · 14.55 una tarea
# 15.75  una skill (Clawd sube) · 17.8 un proceso
# 18.5   tu equipo de agentes (Clawd sube y caen dos más) · 20.8 escala (flecha que sube)
# 22.1   "nos vemos": Mañana · Día 4 y los tres Clawd saludan
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 24.0

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=76, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


def blanco(paths, px=76, sw=3.6):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{paths}</g></svg>')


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
.fm-mono { font-family: var(--mono); }
'''

# ------------------------------------------------------------------ íconos
P_PROMPT = '<rect x="5" y="9" width="38" height="30" rx="5"/><path d="M13 20l5 4-5 4M22 29h10"/>'
P_SKILL = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M21 24l-4 4 4 4M27 24l4 4-4 4"/>'
P_EQUIPO = ('<circle cx="24" cy="15" r="6"/><circle cx="10.5" cy="20" r="4.5"/><circle cx="37.5" cy="20" r="4.5"/>'
            '<path d="M14 40c1-7 5-11 10-11s9 4 10 11"/><path d="M3 38c.5-5 3.5-8 8-8 2 0 3.5.5 5 1.5M45 38c-.5-5-3.5-8-8-8-2 0-3.5.5-5 1.5"/>')
I_TARGET = ico('<circle cx="24" cy="24" r="17"/><circle cx="24" cy="24" r="9.5"/><circle cx="24" cy="24" r="2.5"/>')
I_ROCKET = ico('<path d="M24 5c7 5 10 13 8 23H16C14 18 17 10 24 5z"/><circle cx="24" cy="17" r="3.5"/><path d="M16 27l-6 6 7 1M32 27l6 6-7 1"/>'
               '<path d="M21 33v4M27 33v4M24 33v8"/>')
R_TAREA = ico('<circle cx="24" cy="24" r="17"/><path d="M16 24.5l5.5 5.5L32 19"/>', 34, 3.8)
R_PROC = ico('<path d="M37.5 19A14.5 14.5 0 0 0 11.5 15"/><path d="M10.5 7.5v8h8"/><path d="M10.5 29a14.5 14.5 0 0 0 26 4"/><path d="M37.5 40.5v-8h-8"/>', 34, 3.8)
R_ESC = ico('<path d="M6 36l12-12 8 7 15-16"/><path d="M31 15h10v10"/>', 34, 3.8)
I_CAL = ico('<rect x="7" y="10" width="34" height="31" rx="5"/><path d="M7 19h34M16 6v8M32 6v8"/><path d="M15 27h4M22 27h4M29 27h4M15 33h4M22 33h4"/>', 40, 3.6)
FLECHA = ('<svg width="64" height="40" viewBox="0 0 64 40"><path d="M6 20H54M41 8l13 12-13 12" fill="none" stroke="#5b3fd9" '
          'stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ------------------------------------------------------------------ fase A: mañana, Día 4
QUE = [(ico(P_PROMPT), "Instrucciones<br>precisas"), (I_TARGET, "Mejores<br>resultados"), (I_ROCKET, "Soluciones<br>avanzadas")]
AX, AW, AG, AY, AH = 96, 380, 64, 612, 318   # 96 → 1356 · 612 → 930 (libre la esquina de Dayanne)
que = "".join(f'<div class="fm-card q-c" id="q-c{k}" style="left:{AX + k * (AW + AG)}px"><span class="fm-ic">{ic}</span><b>{t}</b></div>'
              for k, (ic, t) in enumerate(QUE))
que += "".join(f'<div class="q-ar" id="q-ar{k}" style="left:{AX + AW + k * (AW + AG)}px">{FLECHA}</div>' for k in range(2))

FASE_A = f'''
  <div class="a-blk" id="a-blk">
    <div class="fm-k a-k" id="a-k">MAÑANA</div>
    <div class="a-d4" id="a-d4">Día 4</div>
    <div class="a-sub"><span id="a-s0">Prompt</span> <span id="a-s1"><em>and</em> AI Engineering</span></div>
  </div>
  <div class="a-cl" id="a-cl">{clawd("ak", 18)}</div>
  {que}
'''

# ------------------------------------------------------------------ fase B: tres escalones
BASE = 1000
# (x, top, ícono, título, resultado, ícono del resultado)
ESC = [(96, 690, P_PROMPT, "Un buen<br>prompt", "Una tarea", R_TAREA),
       (540, 488, P_SKILL, "Una<br>skill", "Un proceso", R_PROC),
       (984, 286, P_EQUIPO, "Tu equipo<br>de agentes", "Escala", R_ESC)]
EW = 420
esc = ""
for k, (x, top, ic, t, r, ri) in enumerate(ESC):
    esc += (f'<div class="fm-card e-c" id="e-c{k}" style="left:{x}px;top:{top}px;height:{BASE - top}px">'
            f'<span class="e-n">{k + 1}</span>'
            f'<div class="e-h"><span class="e-ic">{blanco(ic, 62, 3.4)}</span><b>{t}</b></div>'
            f'<span class="e-r" id="e-r{k}">{ri}<span>{r}</span></span></div>')

FASE_B = f'''
  <div class="fm-head" id="b-hd"><div class="fm-k" id="b-k">EN RESUMEN</div><div class="fm-t" id="b-t">Tres <em>niveles</em></div></div>
  <svg class="b-flecha" width="1920" height="1080" viewBox="0 0 1920 1080">
    <defs><mask id="b-mk" maskUnits="userSpaceOnUse" x="0" y="0" width="1920" height="1080"><path id="b-mp" d="M200 626 L870 286" fill="none" stroke="#fff"
      stroke-width="20" stroke-dasharray="760" stroke-dashoffset="760"/></mask></defs>
    <path id="b-fl" mask="url(#b-mk)" d="M200 626 L870 286" fill="none" stroke="#5b3fd9" stroke-width="7" stroke-linecap="round" stroke-dasharray="4 18"/>
    <path id="b-fh" opacity="0" d="M836 285.3 L870 286 L850.4 313.9" fill="none" stroke="#5b3fd9" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>
  {esc}
  <div class="b-cl" id="b-cl0">{clawd("bk0", 8)}</div>
  <div class="b-cl" id="b-cl1">{clawd("bk1", 8)}</div>
  <div class="b-cl" id="b-cl2">{clawd("bk2", 8)}</div>
  <div class="fm-card b-bye" id="b-bye"><span class="b-byi">{I_CAL}</span><span>Mañana · <em>Día 4</em></span></div>
'''

CUERPO = f'<div id="fa">{FASE_A}</div><div id="fb">{FASE_B}</div>'

CSS = f'''
#fa, #fb {{ position: absolute; inset: 0; }}
/* fase A */
.a-blk {{ position: absolute; left: 96px; top: 96px; }}
.a-k {{ font-size: 30px; padding: 13px 28px; }}
.a-d4 {{ margin-top: 10px; font: 800 236px var(--font); letter-spacing: -.055em; line-height: .95; color: var(--ink); }}
.a-sub {{ margin-top: 14px; font: 800 72px var(--font); letter-spacing: -.035em; color: #5b3fd9; white-space: nowrap; }}
.a-sub em {{ font-style: normal; color: var(--ink); font-weight: 700; }}
.a-cl {{ position: absolute; left: 1290px; top: 236px; }}
.a-cl .clawd {{ display: block; }}
.q-c {{ top: {AY}px; width: {AW}px; height: {AH}px; padding: 34px 32px 0; display: flex; flex-direction: column; gap: 26px; opacity: 0; }}
.q-c b {{ font: 800 42px var(--font); letter-spacing: -.03em; line-height: 1.1; }}
.q-ar {{ position: absolute; top: {AY + AH // 2 - 20}px; width: {AG}px; display: grid; place-items: center; opacity: 0; }}
.q-ar svg {{ display: block; }}

/* fase B */
#fb {{ opacity: 0; }}
.b-flecha {{ position: absolute; left: 0; top: 0; }}
.e-c {{ width: {EW}px; padding: 30px 30px 0; overflow: hidden; opacity: 0;
  background: linear-gradient(180deg, #fff 0, #fff 240px, #efebff 100%); }}
.e-n {{ position: absolute; right: 26px; bottom: 14px; font: 800 150px var(--font); letter-spacing: -.06em; line-height: 1; color: #ddd4fb; }}
.e-h {{ position: relative; display: flex; align-items: center; gap: 22px; }}
.e-ic {{ width: 100px; height: 100px; flex: none; border-radius: 28px; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 14px 28px -12px rgba(91, 63, 217, .6); }}
.e-ic svg {{ display: block; }}
.e-h b {{ font: 800 44px var(--font); letter-spacing: -.03em; line-height: 1.06; }}
.e-r {{ position: relative; margin-top: 22px; display: inline-flex; align-items: center; gap: 12px; padding: 10px 22px 10px 14px; border-radius: 16px;
  background: #e3f1ea; color: #2d6b50; font: 800 34px var(--font); letter-spacing: -.02em; white-space: nowrap; opacity: 0; }}
.e-r svg {{ display: block; }}
.b-cl {{ position: absolute; left: 0; top: 0; opacity: 0; }}
.b-cl .clawd {{ display: block; }}
.b-bye {{ left: 96px; top: 268px; height: 96px; padding: 0 34px 0 24px; display: flex; align-items: center; gap: 16px; opacity: 0; border-radius: 26px;
  font: 800 44px var(--font); letter-spacing: -.03em; white-space: nowrap; }}
.b-bye em {{ font-style: normal; color: #5b3fd9; }}
.b-byi {{ width: 64px; height: 64px; border-radius: 18px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }}
.b-byi svg {{ display: block; }}
'''

escribir("v2_21_dia4", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + FAM + CSS)
