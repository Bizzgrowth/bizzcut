# 02 · Bienvenida: Día N dentro de los 30 días. Los días anteriores ya están hechos (verde) y Clawd salta DIRECTO
# al día de hoy en un solo arco (sirve igual para el día 2 que para el 25). Opcional: una fila de íconos del tema del día.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa

DUR = 8
DIA = int(os.environ.get("DIA", "05"))   # DIA=24 ./fotos.sh 02_bienvenida ... para probar un salto largo
dias = "".join(f'<div class="day{" hecho" if k < DIA else ""}" id="d{k}">{k}</div>' for k in range(1, 31))
ICONOS = []   # p. ej. ["gmail", "gcal", "gdrive"] (marca()) o app_icon(...); vacío = sin fila de íconos
apps = "".join(f'<div class="b2-app">{marca(m, 64)}</div>' for m in ICONOS)
cuerpo = escena("s2", 0, DUR, f'''
  <div class="layer" id="s2-a" style="gap:30px">
    <div class="kicker" id="s2-k">AI CHALLENGE · 30 DÍAS</div>
    <div class="big" id="s2-t">Día {DIA} · <span class="accent">Orquestación de agentes en paralelo</span></div>
    <div class="days-wrap" id="s2-wrap"><div class="days" id="s2-days" data-dia="{DIA}">{dias}</div>
      <div class="clawd-day b2-cw" id="s2-cw">{clawd("ck2", 9)}</div><div class="b2-ring" id="s2-ring"></div></div>
    <div class="b2-apps">{apps}</div>
  </div>''', grafica=True)
CSS = """
.b2-cw { left: 0; top: 0; }   /* la posición la calcula el .js a partir de la casilla de destino */
.b2-ring { position: absolute; left: 0; top: 0; width: 72px; height: 72px; border-radius: 18px; border: 3px solid #d9653b; opacity: 0; pointer-events: none; }
.day.hecho { background: #3f8f6b; border-color: #3f8f6b; color: #fff; }
.b2-apps { display: flex; gap: 34px; margin-top: 34px; }
.b2-app { width: 104px; height: 104px; border-radius: 26px; background: #fff; border: 2px solid var(--line); display: grid; place-items: center;
  box-shadow: 0 8px 24px rgba(60, 45, 30, .06); }
"""
escribir("02_bienvenida", DUR, cuerpo, css_extra=CSS)
