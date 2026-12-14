import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_15 · No solo texto: procesos (14:12.1–14:25.6 del montaje, 13.56 s). Gráfica.
#  0     burbuja de chat escribiendo ("Generar texto")
#  4.6   "generar texto": la burbuja se llena de texto
#  5.6   "sino…": la burbuja estalla en un proceso de 5 pasos encadenados a todo el ancho
#  7.6   "optimizables" → pastilla Optimizar · 8.8 "automatizados" → Automatizar
#  9.7   "los procesos": el proceso se cierra en un ciclo y empieza a correr solo
# 11.7   "repetibles… nos repetimos mucho": contador de vueltas que acelera
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 13.56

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
I_PED = ico('<rect x="6" y="11" width="36" height="26" rx="5"/><path d="M8 14l16 12 16-12"/>')
I_DAT = ico('<ellipse cx="24" cy="11" rx="14" ry="5"/><path d="M10 11v26c0 2.8 6.3 5 14 5s14-2.2 14-5V11"/>'
            '<path d="M10 24c0 2.8 6.3 5 14 5s14-2.2 14-5"/>')
I_CAL = ico('<rect x="10" y="5" width="28" height="38" rx="6"/><rect x="16" y="11" width="16" height="8" rx="2"/>'
            '<path d="M17.5 27h0M24 27h0M30.5 27h0M17.5 35h0M24 35h0M30.5 35h0" stroke-width="4.4"/>')
I_DOC = ico('<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>')
I_REG = ico('<path d="M21 12h19M21 24h19M21 36h19"/><path d="M7 12l3 3 5-6M7 24l3 3 5-6M7 36l3 3 5-6"/>')
I_OPT = ico('<path d="M7 33a17 17 0 1 1 34 0"/><path d="M24 33l9-11"/><circle cx="24" cy="33" r="2.6"/>', 48)
I_AUT = ico('<path d="M27 5L11 27h12l-3 16 17-23H25z"/>', 48)
LOOP = ('<svg width="30" height="30" viewBox="0 0 48 48"><g fill="none" stroke="currentColor" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M37.5 19A14.5 14.5 0 0 0 11.5 15"/><path d="M10.5 7.5v8h8"/><path d="M10.5 29a14.5 14.5 0 0 0 26 4"/><path d="M37.5 40.5v-8h-8"/></g></svg>')
FL = ('<svg width="40" height="26" viewBox="0 0 40 26"><path d="M3 13H33M24 4l10 9-10 9" fill="none" stroke="#c4b8f3" '
      'stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
AA = '<span class="p-aa">Aa</span>'

PASOS = [("Pedido", I_PED), ("Datos", I_DAT), ("Cálculo", I_CAL), ("Documento", I_DOC), ("Registro", I_REG)]
SX, SW, SG, SY, SH = 96, 314, 39, 258, 370
pasos = ""
for k, (n, ic) in enumerate(PASOS):
    x = SX + k * (SW + SG)
    pasos += (f'<div class="fm-card p-s" id="p-s{k}" style="left:{x}px"><span class="fm-ic" id="p-i{k}">{ic}</span>'
              f'<small>PASO {k + 1}</small><b>{n}</b></div>')
    if k < 4:
        pasos += f'<div class="p-fl" id="p-fl{k}" style="left:{x + SW + 3}px">{FL}</div>'
lineas = "".join(f'<i class="p-ln" id="p-ln{k}" style="width:{w}px"></i>' for k, w in enumerate([760, 640, 700, 420]))
N = 40
cuenta = "".join(f'<b class="p-nn" id="p-n{k}">×{k}</b>' for k in range(1, N + 1))

CUERPO = f'''
  <div class="fm-head"><div class="fm-k">IA EN TU NEGOCIO</div>
    <div class="p-tw"><div class="fm-t p-t" id="p-t0">Generar <em>texto</em></div><div class="fm-t p-t" id="p-t1">Procesos del <em>negocio</em></div></div></div>
  <div class="p-bw" id="p-bw">
    <div class="fm-card p-bub" id="p-bub">{AA}
      <div class="p-dots" id="p-dots"><i id="p-d0"></i><i id="p-d1"></i><i id="p-d2"></i></div>
      <div class="p-lns">{lineas}</div>
    </div>
    <span class="p-tag" id="p-tag">Solo texto</span>
  </div>
  <svg class="p-vuelta" width="1920" height="1080" viewBox="0 0 1920 1080">
    <path id="p-path" d="" fill="none" stroke="#5b3fd9" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 12"/>
    <path id="p-punta" d="" fill="none" stroke="#5b3fd9" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>
  {pasos}
  <div class="p-cnt" id="p-cnt"><span class="p-cl" id="p-cl">{LOOP}</span><span class="p-nw">{cuenta}</span></div>
  <div class="p-pills"><div class="fm-card p-pill" id="p-op"><span class="p-pi">{I_OPT}</span>Optimizar</div>
    <div class="fm-card p-pill" id="p-au"><span class="p-pi">{I_AUT}</span>Automatizar</div></div>
'''

CSS = '''
.p-tw { position: relative; height: 94px; }
.p-t { position: absolute; left: 0; top: 0; }
#p-t1 { opacity: 0; }
/* burbuja de chat */
.p-bw { position: absolute; left: 360px; top: 282px; width: 1040px; transform-origin: 50% 50%; }
.p-bub { position: relative; width: 1040px; height: 440px; padding: 76px 84px; border-radius: 52px 52px 52px 14px; }
.p-aa { position: absolute; left: -44px; top: -40px; width: 104px; height: 104px; border-radius: 30px; background: #5b3fd9; color: #fff;
  display: grid; place-items: center; font: 800 44px var(--font); box-shadow: 0 0 0 6px var(--ground), 0 12px 24px -8px rgba(91, 63, 217, .55); }
.p-dots { position: absolute; left: 84px; top: 200px; display: flex; gap: 26px; }
.p-dots i { width: 38px; height: 38px; border-radius: 50%; background: #cfc7ee; }
.p-lns { display: flex; flex-direction: column; gap: 40px; margin-top: 6px; }
.p-ln { display: block; height: 36px; border-radius: 18px; background: #e7e2f7; transform-origin: 0 50%; transform: scaleX(0); }
.p-tag { position: absolute; left: 0; top: 476px; padding: 14px 34px; border-radius: 999px; background: #ece8ff;
  font: 800 46px var(--font); color: #5b3fd9; opacity: 0; white-space: nowrap; }
/* proceso */
.p-s { top: %SYpx; width: %SWpx; height: %SHpx; padding: 36px 30px 0; display: flex; flex-direction: column; align-items: flex-start; opacity: 0; }
.p-s .fm-ic { width: 120px; height: 120px; border-radius: 34px; }
.p-s .fm-ic svg { width: 76px; height: 76px; }
.p-s small { margin-top: 40px; font: 800 23px var(--font); letter-spacing: .14em; color: #8f86b3; }
.p-s b { margin-top: 6px; font: 800 43px var(--font); letter-spacing: -.025em; color: var(--ink); }
.p-fl { position: absolute; top: %FLYpx; opacity: 0; }
.p-fl svg { display: block; width: 33px; height: 22px; }
.p-vuelta { position: absolute; left: 0; top: 0; pointer-events: none; }
.p-cnt { position: absolute; left: 0; top: 0; display: flex; align-items: center; gap: 12px; padding: 12px 32px 12px 14px; border-radius: 999px;
  background: #5b3fd9; color: #fff; opacity: 0; box-shadow: 0 0 0 7px var(--ground), 0 14px 26px -10px rgba(91, 63, 217, .6); }
.p-cl { width: 64px; height: 64px; border-radius: 50%; background: rgba(255, 255, 255, .16); display: grid; place-items: center; }
.p-cl svg { display: block; width: 40px; height: 40px; }
.p-nw { position: relative; width: 132px; height: 64px; }
.p-nn { position: absolute; left: 0; top: 0; font: 800 54px/64px var(--mono); opacity: 0; }
/* pastillas */
.p-pills { position: absolute; left: 96px; top: 758px; display: flex; gap: 34px; }
.p-pill { position: relative; height: 150px; padding: 0 52px 0 22px; display: flex; align-items: center; gap: 28px; border-radius: 999px;
  font: 800 70px var(--font); letter-spacing: -.03em; color: var(--ink); opacity: 0; white-space: nowrap; }
.p-pi { width: 108px; height: 108px; border-radius: 50%; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.p-pi svg { display: block; width: 62px; height: 62px; }
'''.replace("%SYpx", f"{SY}px").replace("%SWpx", f"{SW}px").replace("%SHpx", f"{SH}px").replace("%FLYpx", f"{SY + SH // 2 - 11}px")

escribir("v2_15_procesos", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + FAM + CSS)
