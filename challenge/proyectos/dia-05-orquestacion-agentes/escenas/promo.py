import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# Portada del Día 5 (solo imagen: PORTADA="promo 0.5" ./render.sh). Mismo diseño que las de los Días 1–4:
# título a la izquierda; a la derecha la landing real de Aldaba (assets/landing-aldaba.png, versión final: portada y
# habitaciones con tarifas), delante la tarjeta de los tres agentes en paralelo (tiempos reales de agentes_run2) y su equipo de Clawd.
from componentes import *  # noqa

# landing-aldaba.png mide 3072 x 6458. Recorte: x 300–3072 (incluye el botón flotante de WhatsApp), y 0–2560
# (encabezado, portada y "Habitaciones y tarifas" con los tres precios).
X0, CW, CH = 300, 2772, 2560
PW = 640
K = PW / CW
PH = round(CH * K)
IMG = f'<img src="assets/landing-aldaba.png" alt="" style="width:{3072 * K:.1f}px;margin-left:{-X0 * K:.1f}px" />'

CHECK = ('<svg width="22" height="22" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.6" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
AG = [("Web", "1m 36s", "#d9653b"), ("Instagram", "2m 35s", "#e2a535"), ("WhatsApp", "1m 20s", "#3f8f6b")]
filas = "".join(
    f'<div class="p5-row"><span class="p5-cl">{clawd(f"pa{k}", 5)}</span><div class="p5-ri"><div class="p5-rt"><b>{n}</b><span>{t}</span></div>'
    f'<div class="p5-bar"><i style="background:{c}"></i></div></div><span class="p5-ok">{CHECK}</span></div>'
    for k, (n, t, c) in enumerate(AG))
TARJETA = (f'<div class="p5-card"><i class="p5-pin"></i><div class="p5-k">3 AGENTES EN PARALELO</div>{filas}'
           f'<div class="p5-tot"><span>a la vez</span><b>2 min 44 s</b></div></div>')

cuerpo = escena("p", 0, 1, f'''
  <div class="promo">
    <div class="pr-l"><div class="kicker">AI CHALLENGE · 30 DÍAS</div><div class="big pr-d">Día 5</div>
      <div class="big pr-t">Orquestación de<br><span class="accent">agentes en paralelo</span></div>
      <div class="sub" style="text-align:left">Un equipo de agentes<br>con Claude Code</div></div>
    <div class="p5-r">
      <div class="p5-pw"><div class="p5-land">{IMG}<div class="p5-fade"></div></div></div>
      <div class="p5-cw">{TARJETA}<div class="p5-dir">{clawd("ckp", 12)}</div></div>
    </div>
  </div>''', grafica=True)

CSS = f"""
.pr-t {{ font-size: 86px; line-height: 1.04; }}
.promo {{ padding: 0 120px 0 150px; }}
.p5-r {{ position: relative; width: 860px; height: 900px; flex: none; margin-right: -75px; }}
.p5-pw {{ position: absolute; right: 0; top: {(900 - PH) // 2 - 70}px; transform: rotate(3deg); }}
.p5-land {{ position: relative; width: {PW}px; height: {PH}px; overflow: hidden; border-radius: 12px;
  box-shadow: 0 18px 50px rgba(60, 45, 30, .18); background: #fff; }}
.p5-land img {{ display: block; }}
.p5-fade {{ position: absolute; left: 0; right: 0; bottom: 0; height: 50px; background: linear-gradient(rgba(247,240,228,0), #f7f0e4); }}
.p5-cw {{ position: absolute; left: 10px; bottom: 50px; transform: rotate(-3deg); }}
.p5-card {{ position: relative; width: 430px; padding: 28px 26px 22px; background: #fff; border: 3px solid var(--line); border-radius: 24px;
  box-shadow: 0 7px 0 #ebe4d6, 0 18px 44px rgba(60, 45, 30, .16); }}
.p5-pin {{ position: absolute; left: 50%; top: -13px; width: 26px; height: 26px; margin-left: -13px; border-radius: 50%;
  background: var(--accent); box-shadow: inset 0 -4px 0 #a8451f; }}
.p5-k {{ font: 800 18px var(--font); letter-spacing: .16em; color: #a8451f; padding-bottom: 12px; margin-bottom: 12px; border-bottom: 3px dashed #e4ddcf; }}
.p5-row {{ position: relative; display: flex; align-items: center; gap: 16px; padding: 14px 16px; margin-bottom: 12px; border-radius: 16px;
  background: #faf8f4; border: 1px solid #ece6dc; }}
.p5-cl .clawd {{ display: block; }}
.p5-ri {{ flex: 1; }}
.p5-rt {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px; }}
.p5-rt b {{ font: 800 30px var(--font); letter-spacing: -.02em; }}
.p5-rt span {{ font: 600 19px "DejaVu Sans Mono", Menlo, monospace; color: #5a5f68; }}
.p5-bar {{ height: 14px; border-radius: 7px; background: #ece6da; overflow: hidden; }}
.p5-bar i {{ display: block; width: 100%; height: 100%; border-radius: 7px; }}
.p5-ok {{ position: absolute; right: -12px; top: -12px; width: 36px; height: 36px; border-radius: 50%; background: #3f8f6b; display: grid;
  place-items: center; box-shadow: 0 0 0 4px #fff; }}
.p5-ok svg {{ display: block; }}
.p5-tot {{ display: flex; align-items: baseline; justify-content: center; gap: 12px; margin-top: 4px; }}
.p5-tot span {{ font: 700 24px var(--font); color: #5a5f68; }}
.p5-tot b {{ font: 800 40px var(--font); letter-spacing: -.02em; color: #3f8f6b; }}
.p5-dir {{ position: absolute; left: 40px; top: -96px; transform: rotate(3deg); transform-origin: 50% 100%; }}
.p5-dir .clawd {{ display: block; }}
"""
escribir("promo", 1, cuerpo, css_extra=CSS)
