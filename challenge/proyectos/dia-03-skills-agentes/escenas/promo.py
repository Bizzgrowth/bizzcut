# Portada del Día 3 (solo imagen: PORTADA="promo 0.5" ./render.sh). Mismo diseño que las del Día 1 y 2:
# título a la izquierda; a la derecha la factura real FE-0143 (assets/fe-0143.png) con el visto bueno del auditor y Clawd.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa

# fe-0143.png mide 3072x2012; la hoja real va de x=717 a 2355 (1638 px) y empieza en y=65.
# Recorte hasta justo debajo de "Total a pagar $ 2.397.750" (y≈1450).
CW = 700
K = CW / 1638
CH = round(1385 * K)
IMG = f'<img src="assets/fe-0143.png" alt="" style="width:{3072 * K:.1f}px;margin-left:{-717 * K:.1f}px;margin-top:{-65 * K:.1f}px" />'
SELLO = ('<svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#3f8f6b"/>'
         '<path d="M11.5 20.5l6 6 11-12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

cuerpo = escena("p", 0, 1, f'''
  <div class="promo">
    <div class="pr-l"><div class="kicker">AI CHALLENGE · 30 DÍAS</div><div class="big pr-d">Día 3</div>
      <div class="big pr-t"><span class="accent">Skills</span> y<br>Agentes</div>
      <div class="sub" style="text-align:left">Tu sistema de facturación<br>con Claude Code</div></div>
    <div class="p3-r">
      <div class="p3-cotw"><div class="p3-cot">{IMG}<div class="p3-fade"></div></div>
        <div class="p3-sello">{SELLO}<span class="p3-st"><small>AUDITOR</small>Lista para enviar</span></div></div>
      <div class="p3-cl">{clawd("ckp", 17)}</div>
    </div>
  </div>''', grafica=True)

CSS = f"""
.pr-t {{ font-size: 100px; line-height: 1.02; }}
.p3-r {{ position: relative; width: 860px; height: 800px; flex: none; margin-right: -40px; }}
.p3-cotw {{ position: absolute; right: 30px; top: {(800 - CH) // 2 + 20}px; transform: rotate(3deg); }}
.p3-cot {{ position: relative; width: {CW}px; height: {CH}px; overflow: hidden; border-radius: 10px;
  box-shadow: 0 18px 50px rgba(60, 45, 30, .16); background: #fff; }}
.p3-cot img {{ display: block; }}
.p3-fade {{ position: absolute; left: 0; right: 0; bottom: 0; height: 30px; background: linear-gradient(rgba(255,255,255,0), #fff); }}
.p3-sello {{ position: absolute; right: -60px; top: -96px; display: flex; align-items: center; gap: 14px; padding: 14px 26px 14px 16px;
  border-radius: 18px; background: #fff; border: 4px solid #3f8f6b; color: #3f8f6b; font-size: 38px; font-weight: 800; letter-spacing: -.01em;
  white-space: nowrap; box-shadow: 0 10px 28px rgba(63, 143, 107, .18); transform: rotate(4deg); }}
.p3-cl {{ position: absolute; left: -120px; bottom: -6px; }}
.p3-st {{ display: flex; flex-direction: column; line-height: 1.05; }}
.p3-st small {{ font-size: 17px; font-weight: 800; letter-spacing: .16em; color: #3f8f6b; opacity: .8; margin-bottom: 2px; }}
"""
escribir("promo", 1, cuerpo, css_extra=CSS)
