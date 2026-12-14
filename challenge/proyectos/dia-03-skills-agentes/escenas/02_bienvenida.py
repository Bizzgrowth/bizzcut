# 02 · Bienvenida: "Día 3 · Skills y Agentes" y adelanto del sistema de facturación terminado en tres tiempos:
# el pedido (prompt real de run2) → la factura real (assets/fe-0143.png, recortada a la tarjeta) → visto bueno del auditor.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa

DUR = 11.0

# fe-0143.png mide 3072x2012; la tarjeta real va de x=716 a 2355 (1639 px) y empieza en y=65.
# Se muestra recortada hasta "Total a pagar $2.397.750" (alto 1370 px del original), escalada con CSS.
CW = 740                       # ancho de la tarjeta en pantalla
K = CW / 1639                  # escala respecto al PNG original
CH = round(1370 * K)           # alto visible
IMG = f'<img src="assets/fe-0143.png" alt="" style="width:{3072 * K:.1f}px;margin-left:{-716 * K:.1f}px;margin-top:{-65 * K:.1f}px" />'

SELLO = ('<svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#3f8f6b"/>'
         '<path d="M11.5 20.5l6 6 11-12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
FLECHA = ('<svg width="96" height="40" viewBox="0 0 96 40"><path id="b2-fl" d="M4 20H84M70 6l16 14-16 14" fill="none" stroke="#d9653b" '
          'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

cuerpo = escena("s2", 0, DUR, f'''
  <div class="b3-tit" id="b3-tit">
    <div class="kicker" id="b3-k">AI CHALLENGE · 30 DÍAS</div>
    <div class="big" id="b3-d">Día 3</div>
    <div class="sub b3-s" id="b3-s"><span class="accent">Skills</span> y Agentes</div>
  </div>
  <div class="b3-fila" id="b3-fila">
    <div class="b3-msg" id="b3-msg">
      <div class="b3-de">El pedido</div>
      <div class="b3-tx"><span class="b3-pr">❯</span><span>Factura a Clínica Sonríe la gestión de redes de octubre y 3 horas de soporte.</span></div>
    </div>
    <div class="b3-fl" id="b3-fl">{FLECHA}</div>
    <div class="b3-cotw" id="b3-cotw">
      <div class="b3-cot" id="b3-cot">{IMG}</div>
      <div class="b3-sello" id="b3-sello">{SELLO}<div><small>auditor</small><span>Lista para enviar</span></div></div>
    </div>
    <div class="b3-cl" id="b3-cl">{clawd("ck3", 11)}</div>
  </div>''', grafica=True)

CSS = f"""
.b3-tit {{ position: absolute; left: 0; right: 0; top: 64px; display: flex; flex-direction: column; align-items: center; gap: 14px; }}
.b3-tit .big {{ font-size: 150px; line-height: 1; }}
.b3-s {{ font-size: 64px; font-weight: 800; letter-spacing: -.02em; }}
.b3-fila {{ position: absolute; left: 0; right: 0; top: 256px; height: {CH + 40}px; display: flex; align-items: center; justify-content: center; gap: 40px; }}
.b3-msg {{ width: 500px; padding: 26px 30px 30px; border-radius: 22px; background: #fff; border: 2px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .07); }}
.b3-de {{ font-size: 22px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; color: #d9653b; margin-bottom: 16px; }}
.b3-tx {{ display: flex; gap: 16px; padding: 20px 22px; border-radius: 12px; background: #efede8;
  font-family: "DejaVu Sans Mono", Menlo, monospace; font-size: 29px; line-height: 1.4; color: var(--ink); }}
.b3-pr {{ color: #8a8f98; flex: none; }}
.b3-fl {{ flex: none; }}
.b3-cotw {{ position: relative; flex: none; }}
.b3-cot {{ position: relative; width: {CW}px; height: {CH}px; overflow: hidden; border-radius: {round(14 * K * 2)}px;
  box-shadow: 0 14px 40px rgba(60, 45, 30, .14); background: #fff; border: 1px solid #e3e1db; }}
.b3-cot img {{ display: block; }}
.b3-sello {{ position: absolute; left: -36px; bottom: -40px; display: flex; align-items: center; gap: 14px; padding: 12px 26px 12px 16px;
  border-radius: 18px; background: #fff; border: 4px solid #3f8f6b; color: #3f8f6b;
  box-shadow: 0 10px 28px rgba(63, 143, 107, .18); transform: rotate(-4deg); }}
.b3-sello div {{ display: flex; flex-direction: column; line-height: 1.05; }}
.b3-sello small {{ font-size: 20px; font-weight: 800; letter-spacing: .1em; text-transform: uppercase; opacity: .8; }}
.b3-sello span {{ font-size: 38px; font-weight: 800; letter-spacing: -.01em; }}
.b3-cl {{ flex: none; align-self: flex-end; margin-bottom: 30px; }}
"""
escribir("02_bienvenida", DUR, cuerpo, css_extra=CSS)
