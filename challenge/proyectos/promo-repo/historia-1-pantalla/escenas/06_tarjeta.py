# 06 · Tarjeta final (67,2–72,6 s), escena SEPARADA para cambiarla fácil: «¿Lo quieres para tus videos?» → «Escríbenos por DM».
# Sin subtítulos: la tarjeta ya es el texto.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

AVION = ('<svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="#1a1206" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">'
         '<path d="M21.5 2.5L10.5 13.5"/><path d="M21.5 2.5l-7 19-4-8-8-4z"/></svg>')
cuerpo = ('<div class="t6-card glass" id="t6-card">'
          f'<div class="t6-ico" id="t6-ico">{AVION}</div>'
          '<div class="t6-q" id="t6-q">¿Lo quieres para tus videos?</div>'
          '<div class="t6-dm"><span class="t6-w" id="t6-w0">Escríbenos</span> <span class="t6-w" id="t6-w1">por</span> <span class="t6-w ac" id="t6-w2">DM</span></div>'
          '<div class="t6-tag" id="t6-tag">Tú solo hablas. Lo demás se arma solo.</div></div>')
CSS6 = """
.t6-card { position: absolute; left: 92px; width: 788px; top: 460px; height: 700px; border-radius: 44px; display: flex; flex-direction: column; align-items: center;
  justify-content: center; text-align: center; box-sizing: border-box; padding: 0 56px; opacity: 0; }
.t6-ico { width: 132px; height: 132px; border-radius: 50%; display: grid; place-items: center; margin-bottom: 40px;
  background: linear-gradient(135deg, #ffd29a, #ff8a5c); box-shadow: 0 0 50px rgba(255,150,90,.55); opacity: 0; }
.t6-q { font: 600 46px/1.2 var(--font); color: #d9def0; opacity: 0; }
.t6-dm { margin-top: 26px; font: 800 104px/1.02 var(--font); letter-spacing: -.03em; color: #fff; }
.t6-w { display: inline-block; opacity: 0; }
.t6-w.ac { background: linear-gradient(135deg, #ffd29a, #ff8a5c); -webkit-background-clip: text; background-clip: text; color: transparent; filter: drop-shadow(0 0 24px rgba(255,150,90,.45)); }
.t6-tag { margin-top: 40px; font: 600 30px var(--font); color: #8f97b3; opacity: 0; }
"""
escribir_v("06_tarjeta", cuerpo, CSS6, subs=False)
