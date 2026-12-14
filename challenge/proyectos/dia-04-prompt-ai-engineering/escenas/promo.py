# Portada del Día 4 (solo imagen: PORTADA="promo 0.5" ./render.sh). Mismo diseño que las de los Días 1–3:
# título a la izquierda; a la derecha la propuesta real de Casa Marea (assets/propuesta-casa-marea.png), delante la
# tarjeta de las 5 piezas y Clawd encima. v4: la propuesta comercial real de BizzGrowth (clara), dos hojas.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa

# bg_propuesta-casa-marea.png: la propuesta comercial real (v4_run2), clara: hoja blanca x 656–2416 a 2x.
# Hoja de delante: encabezado + Resumen + Diagnóstico (y 40–2900). Hoja de atrás: ⑥ Inversión (y 7380–9100).
SRC = "assets/bg_propuesta-casa-marea.png"
HX0, HX1 = 656, 2416
def hoja(y0, y1, w):
    k = w / (HX1 - HX0); h = round((y1 - y0) * k)
    return (f'<div class="p4-hoja" style="width:{w}px;height:{h}px"><img src="{SRC}" alt="" '
            f'style="width:{3072 * k:.1f}px;margin-left:{-HX0 * k:.1f}px;margin-top:{-y0 * k:.1f}px" /></div>')
DELANTE = hoja(40, 2700, 560)
ATRAS = hoja(7380, 9100, 520)

# ---- tarjeta de las 5 piezas (íconos y colores copiados de 03_cinco_piezas.py)
S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'
ICONOS = {
    "rol": f'<svg width="38" height="38" viewBox="0 0 46 46"><circle cx="23" cy="15" r="8" {S}/><path d="M8 40c1.5-9 7.5-13 15-13s13.5 4 15 13" {S}/></svg>',
    "contexto": f'<svg width="38" height="38" viewBox="0 0 46 46"><path d="M5 13a3 3 0 0 1 3-3h10l4 5h16a3 3 0 0 1 3 3v17a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3Z" {S}/></svg>',
    "tarea": f'<svg width="38" height="38" viewBox="0 0 46 46"><circle cx="23" cy="23" r="17" {S}/><circle cx="23" cy="23" r="9.5" {S}/>'
             f'<circle cx="23" cy="23" r="3" fill="currentColor"/></svg>',
    "formato": f'<svg width="38" height="38" viewBox="0 0 46 46"><rect x="6" y="8" width="34" height="30" rx="3.5" {S}/><path d="M6 17h34M18 17v21" {S}/></svg>',
    "limites": f'<svg width="38" height="38" viewBox="0 0 46 46"><rect x="9" y="20" width="28" height="20" rx="4" {S}/><path d="M15 20v-5a8 8 0 0 1 16 0v5" {S}/>'
               f'<circle cx="23" cy="30" r="2.6" fill="currentColor"/></svg>',
}
PIEZAS = [("rol", "Rol", "#d9653b"), ("contexto", "Contexto", "#3f8f6b"), ("tarea", "Tarea", "#7a5aa6"),
          ("formato", "Formato", "#2b7a8c"), ("limites", "Límites", "#5a6270")]
ESTRELLA = ('<svg width="36" height="36" viewBox="0 0 46 46"><path d="M23 5l5.4 11.4 12.4 1.6-9.1 8.6 2.3 12.3L23 33l-11 5.9 2.3-12.3-9.1-8.6 12.4-1.6Z" '
            'fill="#d8cfbf" stroke="#8a7f6e" stroke-width="2.4" stroke-linejoin="round"/></svg>')
filas = "".join(f'<div class="p4-row"><span class="p4-n" style="background:{c};border-color:{c}">{k + 1}</span>'
                f'<b class="p4-name">{nom}</b><span class="p4-ic" style="color:{c}">{ICONOS[key]}</span></div>'
                for k, (key, nom, c) in enumerate(PIEZAS))
TARJETA = (f'<div class="p4-card"><i class="p4-pin"></i><div class="p4-k">PROMPT</div>{filas}'
           f'<div class="p4-row ej"><span class="p4-n ej">+</span><b class="p4-name ej">Ejemplo</b><span class="p4-ic">{ESTRELLA}</span></div></div>')

cuerpo = escena("p", 0, 1, f'''
  <div class="promo">
    <div class="pr-l"><div class="kicker">AI CHALLENGE · 30 DÍAS</div><div class="big pr-d">Día 4</div>
      <div class="big pr-t"><span class="accent">Prompt</span> and<br>AI engineering</div>
      <div class="sub" style="text-align:left">Una propuesta comercial real<br>con Claude Code</div></div>
    <div class="p4-r">
      <div class="p4-at">{ATRAS}</div>
      <div class="p4-pw">{DELANTE}</div>
      <div class="p4-cw">{TARJETA}<div class="p4-cl">{clawd("ckp", 12)}</div></div>
    </div>
  </div>''', grafica=True)

CSS = f"""
.pr-t {{ font-size: 96px; line-height: 1.02; }}
.p4-r {{ position: relative; width: 860px; height: 860px; flex: none; margin-right: -60px; }}
.p4-pw {{ position: absolute; right: 30px; top: 20px; transform: rotate(3deg); }}
.p4-at {{ position: absolute; right: -40px; top: 330px; transform: rotate(-5deg); }}
.p4-hoja {{ overflow: hidden; border-radius: 10px; background: #fff; box-shadow: 0 24px 60px rgba(60, 45, 30, .18), 0 0 0 1px rgba(60,45,30,.06); }}
.p4-hoja img {{ display: block; }}
.p4-cw {{ position: absolute; left: 30px; bottom: 34px; transform: rotate(-3deg); }}
.p4-card {{ position: relative; width: 372px; padding: 26px 24px 20px; background: #fff; border: 3px solid var(--line); border-radius: 24px;
  box-shadow: 0 7px 0 #ebe4d6, 0 18px 44px rgba(60, 45, 30, .14); }}
.p4-pin {{ position: absolute; left: 50%; top: -13px; width: 26px; height: 26px; margin-left: -13px; border-radius: 50%;
  background: var(--accent); box-shadow: inset 0 -4px 0 #a8451f; }}
.p4-k {{ font: 800 18px var(--font); letter-spacing: .16em; color: #a8451f; padding-bottom: 10px; margin-bottom: 8px; border-bottom: 3px dashed #e4ddcf; }}
.p4-row {{ display: flex; align-items: center; gap: 18px; height: 60px; padding: 0 12px; border-radius: 14px; }}
.p4-n {{ width: 40px; height: 40px; flex: none; border-radius: 50%; border: 3px solid; color: #fff; display: grid; place-items: center; font: 800 20px var(--font); }}
.p4-name {{ font: 800 36px var(--font); letter-spacing: -.03em; color: var(--ink); }}
.p4-ic {{ margin-left: auto; display: grid; place-items: center; }}
.p4-ic svg {{ display: block; }}
.p4-row.ej {{ margin-top: 10px; height: 66px; border: 3px dashed #d3c8b5; background: #f4efe6; }}
.p4-n.ej {{ border-color: #8a7f6e; background: #8a7f6e; font-size: 26px; }}
.p4-name.ej {{ color: #8a7f6e; }}
.p4-cl {{ position: absolute; left: 44px; top: -96px; transform: rotate(3deg); transform-origin: 50% 100%; }}
.p4-cl .clawd {{ display: block; }}
"""
escribir("promo", 1, cuerpo, css_extra=CSS)
