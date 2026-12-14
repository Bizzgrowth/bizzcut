# 01 · GitHub (voz 0–45): Safari a pantalla completa; se carga el repo directamente en el README (#readme), se marca
# «¿cómo va mi caso?», baja a «Instalación rápida» y «Adáptalo a tu estudio»; vuelve al bloque de instalación, selecciona
# la línea «git clone …» y Cmd+C (nunca se ve la raíz del repo con sus commits).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

E = 1.25
def L(v): return round(v * E, 1)

HL = (resalte("h1", L(65) - 8, L(1345) - 6, L(787) + 16, L(51) + 12)            # título
      + resalte("h2", L(65) - 8, L(1475) - 4, L(787) + 16, L(72) + 8)          # «…responde «¿cómo va mi caso?»…»
      + resalte("h3", L(65) - 8, L(4338) - 6, L(787) + 16, L(250))            # Instalación rápida
      + resalte("h4", L(65) - 8, L(4773) - 6, L(787) + 16, L(172)))           # Adáptalo a tu estudio
capas = (inicio_safari("ini") + cap3("c1", "github/gh_larga.png", oculto=True, extra=HL)
         + cap3("c2", "github/gh_copiar_hover.png", oculto=True) + cap3("c3", "github/gh_copiar_sel.png", oculto=True))
cuerpo = escena("s", 0, dur_de("01_github"), pantalla("cam", safari_t("sf", "", capas, favicon=GH_FAV, hora="9:02") + CURSOR("cur")))
escribir_t("01_github", cuerpo, CSS_INICIO + "#sf-ph{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;gap:6px;color:#8a8a8e;font-size:13px;pointer-events:none}")
