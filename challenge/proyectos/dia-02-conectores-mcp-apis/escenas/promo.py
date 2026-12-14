# Portada del Día 2 (solo imagen: PORTADA="promo 0.5" ./render.sh). Mismo diseño que la del Día 1.
import sys; sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
from componentes import *  # noqa

# íconos alrededor de Clawd (ángulo en grados, radio en px), con su línea de conexión
APPS = [("gcal", -90), ("gdrive", -30), ("slack", 30), ("notion", 150), ("gmail", 210)]
R = 300
import math
lineas = "".join(f'<line x1="0" y1="0" x2="{R * math.cos(math.radians(a)):.0f}" y2="{R * math.sin(math.radians(a)):.0f}"/>' for _, a in APPS)
iconos = "".join(f'<div class="pm-app" style="left:{R * math.cos(math.radians(a)):.0f}px;top:{R * math.sin(math.radians(a)):.0f}px">{marca(m, 70)}</div>' for m, a in APPS)
cuerpo = escena("p", 0, 1, f'''
  <div class="promo">
    <div class="pr-l"><div class="kicker">AI CHALLENGE · 30 DÍAS</div><div class="big pr-d">Día 2</div>
      <div class="big pr-t">Conectores,<br><span class="accent">MCP</span> y APIs</div>
      <div class="sub" style="text-align:left">Gmail · Calendar · Notion</div></div>
    <div class="pm-r"><svg class="pm-l" viewBox="-400 -400 800 800" width="800" height="800">{lineas}</svg>{iconos}
      <div class="pm-c">{clawd("ckp", 22)}</div></div>
  </div>''', grafica=True)
CSS = """
.pr-t { font-size: 92px; line-height: 1.02; }
.pm-r { position: relative; width: 800px; height: 800px; flex: none; margin-right: -60px; }
.pm-l { position: absolute; inset: 0; } .pm-l line { stroke: #d9653b; stroke-width: 4; stroke-linecap: round; }
.pm-app { position: absolute; margin: 360px 0 0 360px; transform: translate(-50%, -50%) translate(40px, 40px);
  width: 128px; height: 128px; border-radius: 32px; background: #fff; border: 2px solid var(--line); display: grid; place-items: center;
  box-shadow: 0 10px 30px rgba(60, 45, 30, .08); }
.pm-c { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); }
"""
escribir("promo", 1, cuerpo, css_extra=CSS)
