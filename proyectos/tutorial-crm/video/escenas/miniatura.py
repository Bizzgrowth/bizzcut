# Miniatura de YouTube (se renderiza a 1920x1080 y se reduce a 1280x720).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403
cuerpo = escena("s", 0, 1, f"""
<div class="mt">
  <div class="izq">
    <div class="kicker">OPEN SOURCE · PASO A PASO</div>
    <div class="t1">Tu propio <span class="ac">CRM con IA</span></div>
    <div class="t2">instalado con Claude Code</div>
    <div class="ch">{GH_FAV.replace('width="14" height="14"', 'width="34" height="34"')}<span>Bizzgrowth/bizzgrowth-crm</span></div>
  </div>
  <div class="der"><div class="mac"><img src="capturas/despues_03b_leads.png"/></div>
    <div class="mac m2"><img src="capturas/despues_05_ia.png"/></div>
    <div class="cl">{clawd("cw", 16)}</div></div>
</div>""", grafica=True)
CSS = """
.mt { position: absolute; inset: 0; display: flex; align-items: center; padding-left: 110px; }
.izq { width: 900px; display: flex; flex-direction: column; gap: 26px; z-index: 3; }
.izq .kicker { align-self: flex-start; }
.t1 { font-size: 132px; font-weight: 800; letter-spacing: -.045em; line-height: .98; }
.ac { color: #0f6e63; }
.t2 { font-size: 60px; font-weight: 800; color: var(--accent); letter-spacing: -.02em; }
.ch { display: inline-flex; align-self: flex-start; align-items: center; gap: 16px; padding: 14px 30px; border-radius: 999px; background: #fff;
      box-shadow: 0 0 0 2px var(--line); font: 600 36px var(--ui); margin-top: 10px; }
.der { position: absolute; right: -170px; top: 150px; width: 1080px; height: 800px; }
.mac { position: absolute; left: 0; top: 0; width: 1000px; border-radius: 18px; overflow: hidden; box-shadow: 0 40px 90px rgba(30,34,41,.25), 0 0 0 1px #ddd;
       transform: rotate(-4deg); }
.mac img { width: 100%; display: block; }
.mac.m2 { left: 120px; top: 330px; width: 860px; transform: rotate(3deg); }
.cl { position: absolute; left: -40px; top: 560px; transform: rotate(-8deg); filter: drop-shadow(0 16px 24px rgba(0,0,0,.2)); }
"""
open(os.path.join(AQUI, "miniatura.js"), "w").write('Motor.iniciar("escena", (M) => {});\n')
escribir("miniatura", 1, cuerpo, CSS_BASE + CSS)
