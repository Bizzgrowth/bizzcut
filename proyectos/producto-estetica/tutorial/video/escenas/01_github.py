# T01 · GitHub: Safari a pantalla completa ya en el README del repo (nunca en la raíz). Lema resaltado, baja a «Qué dolores
# resuelve» (consultas a cualquier hora), sigue hasta «Instalación rápida» y se selecciona la dirección del git clone (⌘C).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

E = 1.25
def L(v): return round(v * E, 1)

SEL = f'<div class="selx" id="sel" style="left:{L(162)}px;top:{L(4541)}px;height:{L(19)}px;width:0"></div>'
HL = (resalte("h1", L(65) - 8, L(1404) - 6, L(787) + 16, L(58) + 12)          # el lema: agenda y cobra la seña por WhatsApp
      + resalte("h2", L(66) - 6, L(2115) - 4, L(786) + 12, L(84) + 8)         # consultas de noche y fin de semana
      + resalte("h3", L(65) - 6, L(4526) - 4, L(787) + 12, L(130) + 8)        # el bloque de instalación
      + SEL)
capas = cap3("c1", "github/gh_larga.png", extra=HL)
cuerpo = escena("s", 0, duracion("01_github"), pantalla("cam",
    safari3("sf", "github.com/Bizzgrowth/bizzgrowth-estetica", capas, favicon=GH_FAV, hora="9:12") + CURSOR("cur"))
    + rotulo("rot", "Paso 1 · Copiar la dirección del proyecto"))
escribir3("01_github", cuerpo, ".selx{position:absolute;background:#b3d7ff;mix-blend-mode:multiply;border-radius:2px;z-index:15}")
