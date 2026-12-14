import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_13 · Usos de las skills (13:26.8–13:40.1 del montaje, 13.24 s). Gráfica.
#  0     "el verdadero valor": la skill facturar (la que se acaba de crear) al centro
#  2.8   "puedes crear skill para…": se corre al primer lugar de una cuadrícula 3×2 y aparecen los huecos
#  4.0   ventas · 4.9 marketing · 5.6 atención al cliente · 7.4 reportes · 8.9 análisis de información
# 11.45  "cualquier proceso repetitivo": banda con el ícono de repetir, abajo a la izquierda
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 13.24

# ------------------------------------------------------------------ estilo de la familia v2 (13 · 15 · 17 · 19)
S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=54):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S}>{paths}</g></svg>'


CHECK = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
FAM = '''
.fm-head { position: absolute; left: 96px; top: 44px; }
.fm-k { display: inline-flex; align-items: center; gap: 10px; padding: 12px 26px; border-radius: 999px; background: #ece8ff; color: #5b3fd9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.fm-t { margin-top: 16px; font: 800 100px var(--font); letter-spacing: -.035em; line-height: 1.02; color: var(--ink); white-space: nowrap; }
.fm-t em { font-style: normal; color: #5b3fd9; }
.fm-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 30px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 24px 46px -20px rgba(62, 44, 140, .22); }
.fm-ic { width: 92px; height: 92px; flex: none; border-radius: 26px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.fm-ic svg { display: block; }
.fm-slot { position: absolute; border: 3px dashed #dcd4c5; border-radius: 30px; }
.fm-ok { position: absolute; width: 66px; height: 66px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 0 0 5px #fff, 0 8px 18px -6px rgba(63, 143, 107, .55); }
.fm-ok svg { display: block; }
.fm-mono { font-family: var(--mono); }
'''

# ------------------------------------------------------------------ íconos
I_FACT = ico('<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>')
I_VENT = ico('<path d="M7 40h34"/><path d="M10 32l9-9 7 6 13-14"/><path d="M31 15h8v8"/>')
I_MARK = ico('<path d="M8 19h7l15-8v27l-15-8H8z"/><path d="M15 30l3 9h5l-3-9"/><path d="M36 19c2.6 2.6 2.6 8.4 0 11"/>')
I_ATEN = ico('<path d="M10 28v-4a14 14 0 0 1 28 0v4"/><rect x="7" y="26" width="7" height="11" rx="3"/>'
             '<rect x="34" y="26" width="7" height="11" rx="3"/><path d="M37.5 37c0 4-4 6.5-9 6.5h-3"/>')
I_REP = ico('<rect x="8" y="8" width="32" height="32" rx="7"/><path d="M17 32v-7M24 32V16M31 32V21"/>')
I_ANA = ico('<circle cx="21" cy="21" r="13"/><path d="M31 31l10 10"/><path d="M14.5 25l4.5-5.5 4 3.5 5-7"/>')
I_LOOP = ('<svg width="76" height="76" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">'
          '<path d="M37.5 19A14.5 14.5 0 0 0 11.5 15"/><path d="M10.5 7.5v8h8"/><path d="M10.5 29a14.5 14.5 0 0 0 26 4"/><path d="M37.5 40.5v-8h-8"/></g></svg>')

# (id, ícono, título, nombre de la skill)
USOS = [("fac", I_FACT, "Facturación", "facturar"),
        ("ven", I_VENT, "Ventas", "cotizar"),
        ("mar", I_MARK, "Marketing", "campañas"),
        ("ate", I_ATEN, "Atención al cliente", "responder"),
        ("rep", I_REP, "Reportes", "reporte-mes"),
        ("ana", I_ANA, "Análisis de información", "analizar")]
# cuadrícula 3×2 encima de la esquina de Dayanne (todo termina en y ≤ 690); la banda va debajo, a la izquierda
X0, W, G, Y0, H, GY = 96, 552, 36, 248, 206, 30


def pos(k):
    return X0 + (k % 3) * (W + G), Y0 + (k // 3) * (H + GY)


def tarjeta(k, uid, icono, titulo, nombre):
    ok = f'<span class="fm-ok u-okb" id="u-ok">{CHECK}</span>' if k == 0 else ""
    x, y = pos(k)
    return (f'<div class="fm-card u-c{" u-c0" if k == 0 else ""}" id="u-c{k}" style="left:{x}px;top:{y}px">{ok}'
            f'<span class="fm-ic u-ic">{icono}</span><div class="u-tx"><b class="u-tt">{titulo}</b>'
            f'<span class="u-sk"><i>skill</i><span class="fm-mono">{nombre}</span></span></div></div>')


slots = "".join(f'<div class="fm-slot u-sl" id="u-sl{k}" style="left:{pos(k)[0]}px;top:{pos(k)[1]}px"></div>' for k in range(1, 6))
cards = "".join(tarjeta(k, *u) for k, u in enumerate(USOS))

CUERPO = f'''
  <div class="fm-head"><div class="fm-k" id="u-k">SKILLS</div><div class="fm-t" id="u-t">El verdadero <em>valor</em></div></div>
  {slots}
  {cards}
  <div class="fm-card u-ban" id="u-ban"><span class="u-loop" id="u-loop">{I_LOOP}</span>
    <div class="u-bt">Cualquier proceso <em>repetitivo</em></div></div>
'''

CSS = '''
.u-sl { width: Wpx; height: Hpx; opacity: 0; }
.u-c { width: Wpx; height: Hpx; padding: 0 30px 0 32px; display: flex; align-items: center; gap: 28px; opacity: 0; }
.u-ic { width: 116px; height: 116px; border-radius: 32px; }
.u-ic svg { width: 74px; height: 74px; }
.u-c0 { opacity: 1; border-color: #cfe5da; }
.u-c0 .fm-ic { background: #e3f1ea; color: #3f8f6b; }
.u-okb { right: -16px; top: -16px; }
.u-tx { display: flex; flex-direction: column; align-items: flex-start; gap: 14px; }
.u-tt { font: 800 42px var(--font); letter-spacing: -.03em; line-height: 1.04; color: var(--ink); }
.u-sk { display: inline-flex; align-items: center; gap: 10px; padding: 7px 16px 7px 8px;
  border-radius: 12px; background: #f4f1ff; color: #5b3fd9; font-size: 25px; white-space: nowrap; }
.u-sk i { font: 800 16px var(--font); font-style: normal; letter-spacing: .1em; text-transform: uppercase; padding: 5px 9px; border-radius: 7px;
  background: #5b3fd9; color: #fff; }
.u-sk .fm-mono { font-weight: 700; }
.u-c0 .u-sk { background: #eef6f1; color: #2d6b50; }
.u-c0 .u-sk i { background: #3f8f6b; }
.u-ban { left: 96px; top: 744px; height: 168px; padding: 0 56px 0 26px; display: flex; align-items: center; gap: 34px; border-radius: 999px; opacity: 0; }
.u-loop { width: 124px; height: 124px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 14px 28px -10px rgba(91, 63, 217, .6); }
.u-loop svg { display: block; width: 84px; height: 84px; }
.u-bt { font: 800 74px var(--font); letter-spacing: -.035em; white-space: nowrap; color: var(--ink); }
.u-bt em { font-style: normal; color: #5b3fd9; }
'''.replace("Wpx", f"{W}px").replace("Hpx", f"{H}px")

escribir("v2_13_usos", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + FAM + CSS)
