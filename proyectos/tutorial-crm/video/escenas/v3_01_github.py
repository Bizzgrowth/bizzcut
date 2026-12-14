# v3 · 01 · GitHub (0–42,1 s): Safari a pantalla completa, se carga el repo, scroll lento por el README real y sus
# capturas mientras la voz explica qué es; vuelve arriba, clic en Code y se copia la dirección.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

E = 1.25   # CSS px de la captura (zoom 125 %) → px lógicos
def L(v): return round(v * E, 1)

HL = (resalte("h1", L(65) - 8, L(1412) - 6, L(787) + 16, L(48) + 12)          # el lema: WhatsApp, Instagram y Facebook
      + resalte("h2", L(65) - 8, L(1967) - 6, L(787) + 16, L(96) + 12)        # «Sirve para una inmobiliaria, una academia…»
      + resalte("h3", L(79) - 4, L(2770) - 4, L(378) + 8, L(236) + 8))        # la captura del asistente de IA
capas = (inicio_safari("ini") + cap3("c1", "v3/github/gh_larga.png", oculto=True, extra=HL)
         + cap3("c2", "v3/github/gh_code.png", oculto=True,
                extra=f'<div class="tip-gh" id="tip" style="left:{L(837) - 22}px;top:{L(386) - 44}px">Copied!</div>'))
cuerpo = escena("s", 0, duracion("v3_01_github"), pantalla("cam",
    safari3("sf", "", capas, favicon=GH_FAV) + CURSOR("cur"))
    + rotulo("rot", "Paso 1 · Copiar la dirección del repositorio"))
escribir3("v3_01_github", cuerpo, CSS_INICIO + "#sf-ph{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;gap:6px;color:#8a8a8e;font-size:13px;pointer-events:none}")
