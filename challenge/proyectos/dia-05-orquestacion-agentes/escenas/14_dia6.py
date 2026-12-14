import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 14 · Mañana, Día 6: Conecta tu segundo cerebro, con Notion y Obsidian (lo que dice Dayanne en el corte, 7:54–8:09.5).
# Reemplaza la segunda mitad de 10_reto_dia6: Graphify se cortó del audio y no aparece.
from componentes import *  # noqa: E402,F403

DUR = 15.6
OBSIDIAN = ('<svg width="80" height="80" viewBox="0 0 48 48"><path d="M24 3l14 11-4 26-18 5-7-19z" fill="#7a5aa6"/>'
            '<path d="M24 3l-4 20 14 17 4-26z" fill="#9479c0"/><path d="M20 23l-11 3 7 19z" fill="#5f4588"/>'
            '<path d="M20 23l14 17-18 5z" fill="#6c4f99"/></svg>')
HERR = [("Notion", marca("notion", 80)), ("Obsidian", OBSIDIAN)]
herr = "".join(f'<div class="d6-h" id="d6-h{k}"><span class="d6-hi">{ic}</span><b>{n}</b></div>' for k, (n, ic) in enumerate(HERR))
LINEAS = ('<svg class="d6-lines" width="1920" height="1080" viewBox="0 0 1920 1080">'
          + "".join(f'<path id="d6-ln{k}" d="" fill="none" stroke="#d9653b" stroke-width="4" stroke-linecap="round" stroke-dasharray="2 11"/>' for k in range(2))
          + '</svg>')

CUERPO = f'''
  {LINEAS}
  <div class="layer" id="d6" style="gap:22px">
    <div class="kicker ghostk" id="d6-k">MAÑANA</div>
    <div class="big" id="d6-l1" style="font-size:150px;line-height:1">Día 6</div>
    <div class="sub d6-l2" id="d6-l2">Conecta tu <span class="accent">segundo cerebro</span></div>
    <div class="d6-herr" id="d6-herr"><div class="d6-hub" id="d6-hub">{clawd("c6", 10)}</div>{herr}</div>
  </div>
'''

CSS = '''
.d6-l2 { font-size: 64px; font-weight: 800; letter-spacing: -.02em; }
.d6-herr { position: relative; display: flex; gap: 220px; margin-top: 230px; }
.d6-hub { position: absolute; left: 50%; top: -190px; margin-left: -55px; }
.d6-hub .clawd { display: block; }
.d6-h { display: flex; align-items: center; gap: 22px; width: 400px; padding: 30px 36px; border-radius: 26px; background: #fff; border: 2px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .06); position: relative; z-index: 2; }
.d6-hi { display: grid; place-items: center; }
.d6-hi svg { display: block; }
.d6-h b { font-size: 54px; font-weight: 800; letter-spacing: -.025em; }
.d6-lines { position: absolute; left: 0; top: 0; z-index: 1; }
'''

escribir("14_dia6", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
