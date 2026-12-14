# Escena 01 · Título del día (gráfica, con Clawd). Bloque del guion: 2 · Bienvenida
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F403

DUR = 5
escribir("01_titulo", DUR, escena("s", 0, DUR, f'''
  <div class="layer" id="s-a" style="gap:30px">
    <div class="kicker">AI CHALLENGE · DÍA 05</div>
    <div class="big">Orquestación de agentes en paralelo</div>
    <div id="cw">{clawd("ck", 12)}</div>
  </div>''', grafica=True))
