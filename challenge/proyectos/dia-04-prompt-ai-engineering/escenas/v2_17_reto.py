import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_17 · El reto del Día 4 · tramo 486.20–504.20 del montaje · 18.00 s · gráfica.
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048): ahí no va nada.
#  0      "Ahora sí… ponerlo en práctica": RETO · DÍA 4 grande y centrado, con Clawd (armado en el fotograma 0)
#  2.85   "reto del día 4": la cabecera sube a su sitio y aparecen cuatro huecos
#  3.65   1 · "elegir una tarea" → Elige una tarea · 5.38 "frecuentemente" → ↻ frecuente · 6.16 "inteligencia artificial" → tu IA
#  7.34   2 · "Construye un prompt" → Prompt · 8.86 "cinco piezas" → con 5 piezas + Rol · Contexto · Tarea · Formato · Límites
# 10.12   "el día de hoy" → #Día4 en la columna derecha, Clawd aterriza encima
# 11.06   3 · "crea tu propio archivo" → Crea tu · 12.18 CLAUDE.md · 13.86 instrucciones · 14.62 contexto del negocio
# 16.35   4 · "compares" → Compara · 16.95 Antes · 17.57 Después ✓ · remate: #Día4 late y Clawd salta · quieta hasta 18.0
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 18.00

S = 'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"'
s = 'fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=60):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S}>{paths}</g></svg>'


def mini(paths, px=28):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 24 24"><g {s}>{paths}</g></svg>'


def blanco(paths, px=60, sw=3.6):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{paths}</g></svg>')


def check(px=26, sw=4.4):
    return (f'<svg width="{px}" height="{px}" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="{sw}" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>')


# ------------------------------------------------------------------ íconos
I_TAREA = ico('<path d="M8 10h32a3 3 0 0 1 3 3v18a3 3 0 0 1-3 3H22l-9 7v-7H8a3 3 0 0 1-3-3V13a3 3 0 0 1 3-3z"/>'
              '<path d="M14 19h20M14 25h12"/>')
# las 5 piezas: hoja con cinco barras de sus colores
COL5 = [PIEZA[k][1] for k in ("rol", "contexto", "tarea", "formato", "limites")]
I_PIEZAS = ('<svg width="62" height="62" viewBox="0 0 48 48"><rect x="6" y="4" width="36" height="40" rx="5" fill="#fff" stroke="#5a63e8" stroke-width="3"/>'
            + "".join(f'<rect x="12" y="{10.2 + k * 6.2:.1f}" width="{w}" height="3.4" rx="1.7" fill="{c}"/>'
                      for k, (c, w) in enumerate(zip(COL5, [22, 18, 24, 16, 20])))
            + '</svg>')
I_FILE = ico('<path d="M13 5h16l8 8v30H13z"/><path d="M29 5v8h8"/><path d="M19 22h12M19 28h12M19 34h8"/>')
I_COMP = ico('<rect x="5" y="9" width="16" height="30" rx="3.5"/><rect x="27" y="9" width="16" height="30" rx="3.5"/>'
             '<path d="M9.5 17h7M9.5 23h5M31.5 17h7M31.5 23h7M31.5 29h4"/>')
M_LOOP = mini('<path d="M19 9.5A7.5 7.5 0 0 0 5.7 7.6"/><path d="M5 3.5v4.4h4.4"/><path d="M5 14.5a7.5 7.5 0 0 0 13.3 1.9"/><path d="M19 20.5v-4.4h-4.4"/>')
M_LISTA = mini('<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4.5 6h.01M4.5 12h.01M4.5 18h.01" stroke-width="3.4"/>')
M_EMPRESA = mini('<path d="M4 21V5l8-2v18M12 9l8 2v10M3 21h18M7 8h2M7 12h2M7 16h2M15 14h2M15 17h2"/>')
M_DUDA = mini('<circle cx="12" cy="12" r="9"/><path d="M9.6 9.4a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .8-1 1.5v.6"/><path d="M12 17h.01" stroke-width="3.2"/>')
FLECHA = ('<svg width="54" height="30" viewBox="0 0 54 30"><path d="M4 15H46M35 5l11 10-11 10" fill="none" stroke="#5a63e8" '
          'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
I_SHARE = blanco('<circle cx="35" cy="11" r="5"/><circle cx="13" cy="24" r="5"/><circle cx="35" cy="37" r="5"/>'
                 '<path d="M17.5 21.5l13-7.5M17.5 26.5l13 7.5"/>', 64, 3.6)


def chip(cid, ic, tx, cls=""):
    return f'<span class="e17-ch {cls}" id="{cid}">{ic}<span>{tx}</span></span>'


# ------------------------------------------------------------------ los cuatro pasos
PILLS = "".join(f'<span class="e17-pz" id="e17-pz{k}" style="background:{PIEZA[c][1]}">{PIEZA[c][0]}</span>'
                for k, c in enumerate(("rol", "contexto", "tarea", "formato", "limites")))

PASOS = [
    (I_TAREA, '<span id="e17-t0a">Elige una <em>tarea</em></span>',
     chip("e17-c00", M_LOOP, "frecuente") + chip("e17-c01", clawd("e17-mc", 3), "tu IA", "ia")),
    (I_PIEZAS, '<span id="e17-t1a">Tu prompt</span> <span class="e17-tl" id="e17-t1b">con <em>5 piezas</em></span>', PILLS),
    (I_FILE, '<span id="e17-t2a">Crea tu</span> <span class="e17-md" id="e17-t2b">CLAUDE.md</span>',
     chip("e17-c20", M_LISTA, "instrucciones") + chip("e17-c21", M_EMPRESA, "contexto del negocio")),
    (I_COMP, '<span id="e17-t3a">Compara</span>',
     chip("e17-c30", M_DUDA, "Antes", "antes") + f'<span class="e17-fl" id="e17-fl3">{FLECHA}</span>'
     + f'<span class="e17-ch desp" id="e17-c31"><span class="e17-okc">{check(22, 4.8)}</span><span>Después</span></span>'),
]
X0, Y0, W, H, G = 96, 268, 1284, 162, 22


def ry(k):
    return Y0 + k * (H + G)


slots = "".join(f'<div class="e17-slot" id="e17-sl{k}" style="top:{ry(k)}px"></div>' for k in range(4))
filas = "".join(
    f'<div class="e17-card e17-row" id="e17-r{k}" style="top:{ry(k)}px">'
    f'<span class="e17-n" id="e17-n{k}">{k + 1}</span><span class="e17-ic" id="e17-ic{k}">{ic}</span>'
    f'<div class="e17-tx"><div class="e17-tt">{tt}</div><div class="e17-chs">{chs}</div></div></div>'
    for k, (ic, tt, chs) in enumerate(PASOS))

# ------------------------------------------------------------------ #Día4 (columna derecha, encima de la esquina libre)
HASH = (f'<div class="e17-slot e17-hsl" id="e17-hsl"></div>'
        f'<div class="e17-card e17-hc" id="e17-hc"><span class="e17-sh" id="e17-sh">{I_SHARE}</span><b class="e17-tag" id="e17-tag">#Día4</b></div>'
        f'<div class="e17-cw" id="e17-cw">{clawd("e17-cl", 11)}</div>')

CUERPO = f'''
  <div class="e17-head" id="e17-hd"><div class="e17-k" id="e17-k">AI CHALLENGE · 30 DÍAS</div>
    <div class="e17-t" id="e17-t">Reto · <em>Día 4</em></div></div>
  <div class="e17-hcw" id="e17-hcw">{clawd("e17-hcl", 18)}</div>
  {slots}
  {filas}
  {HASH}
'''

CSS_PROPIO = '''
/* encabezado (mismo lenguaje que v2_04 · v2_06) */
.e17-head { position: absolute; left: 96px; top: 50px; z-index: 10; }
.e17-k { display: inline-flex; align-items: center; padding: 12px 26px; border-radius: 999px; background: #eceeff; color: #4a52c9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.e17-t { margin-top: 14px; font: 800 104px/1.02 var(--font); letter-spacing: -.04em; color: var(--ink); white-space: nowrap; }
.e17-t em, .e17-tt em { font-style: normal; color: #5a63e8; }
.e17-hcw { position: absolute; left: 0; right: 0; top: 650px; display: flex; justify-content: center; }
.e17-hcw .clawd, .e17-cw .clawd { display: block; }

/* tarjetas y huecos */
.e17-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 34px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 28px 54px -24px rgba(52, 58, 150, .26); }
.e17-slot { position: absolute; left: 96px; width: 1284px; height: 162px; border: 3px dashed #dcd4c5; border-radius: 34px; opacity: 0; }

/* filas de pasos */
.e17-row { left: 96px; width: 1284px; height: 162px; padding: 0 40px 0 34px; display: flex; align-items: center; gap: 28px; opacity: 0; }
.e17-n { width: 76px; height: 76px; flex: none; border-radius: 50%; background: #5a63e8; color: #fff; display: grid; place-items: center;
  font: 800 40px var(--font); box-shadow: 0 12px 24px -10px rgba(90, 99, 232, .6); }
.e17-ic { width: 108px; height: 108px; flex: none; border-radius: 30px; background: #eceeff; color: #5a63e8; display: grid; place-items: center; }
.e17-ic svg { display: block; }
.e17-tx { display: flex; flex-direction: column; gap: 14px; min-width: 0; }
.e17-tt { font: 800 54px/1 var(--font); letter-spacing: -.035em; color: var(--ink); white-space: nowrap; }
.e17-tt > span { display: inline-block; }
.e17-md { font: 700 50px/1 var(--mono); letter-spacing: -.02em; color: #5a63e8; }
.e17-chs { display: flex; align-items: center; gap: 12px; height: 50px; }
.e17-ch { display: inline-flex; align-items: center; gap: 10px; height: 50px; padding: 0 22px 0 14px; border-radius: 16px; background: #f4f4ff; color: #4a52c9;
  font: 700 29px var(--font); letter-spacing: -.01em; white-space: nowrap; opacity: 0; }
.e17-ch svg { display: block; }
.e17-ch.ia { padding-left: 16px; }
.e17-ch.antes { background: #f1ede4; color: #6b6b6b; }
.e17-ch.desp { background: #e3f1ea; color: #2d6b50; padding-left: 10px; }
.e17-okc { width: 34px; height: 34px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; }
.e17-okc svg { display: block; }
.e17-fl { display: block; opacity: 0; }
.e17-fl svg { display: block; }
.e17-pz { display: inline-flex; align-items: center; height: 50px; padding: 0 22px; border-radius: 999px; color: #fff;
  font: 800 29px var(--font); letter-spacing: -.01em; white-space: nowrap; opacity: 0; box-shadow: 0 8px 16px -10px rgba(30, 34, 41, .55); }

/* #Día4 */
.e17-hsl { left: 1440px; top: 420px; width: 384px; height: 240px; }
.e17-hc { left: 1440px; top: 420px; width: 384px; height: 240px; padding: 0 24px; display: flex; flex-direction: column; align-items: center;
  justify-content: center; gap: 14px; border-color: #d6d9fb; opacity: 0; }
.e17-sh { width: 96px; height: 96px; border-radius: 50%; background: #5a63e8; display: grid; place-items: center;
  box-shadow: 0 14px 28px -12px rgba(90, 99, 232, .7); }
.e17-sh svg { display: block; }
.e17-tag { font: 800 92px/1 var(--font); letter-spacing: -.05em; color: #5a63e8; white-space: nowrap; }
.e17-cw { position: absolute; left: 1571px; top: 332px; opacity: 0; }
'''

escribir("v2_17_reto", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS4 + CSS_PROPIO)
