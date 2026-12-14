# 01 · GitHub: Safari a pantalla completa ya en el README del repo (nunca la raíz con la fila del commit), scroll lento
# por lo que es y lo que resuelve; vuelve al título del README y baja a «Instalación rápida»: se selecciona la dirección del
# git clone y ⌘C (nunca la lista de archivos con la fila del commit).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

E = 1.25   # CSS px de la captura (zoom 125 %) → px lógicos
def L(v): return round(v * E, 1)

HL = (resalte("h1", L(65) + 30, L(1326) - 6, L(787) - 60, L(24) + 12)          # el lema: tiendas que venden por WhatsApp
      + resalte("h2", L(88) - 6, L(1722) - 4, L(764) + 8, L(66) + 8)          # el agente de IA que consulta el stock real
      + resalte("h3", L(65) - 6, L(5004) - 4, L(787) + 12, L(114) + 8))       # Instalación rápida: clonar, instalar y cargar la tienda
# la dirección del git clone de «Instalación rápida» (monoespaciada: 10 caracteres de «git clone » y 55 de la URL)
SEL = f'<div class="selx" id="sel" style="left:{L(162.5)}px;top:{L(5021)}px;height:{L(20)}px;width:0"></div>'
capas = cap3("c1", "github/gh_larga.png", extra=HL + SEL)
cuerpo = escena("s", 0, duracion3("t01_github"), pantalla("cam",
    safari3("sf", GH_URL, capas, favicon=GH_FAV) + CURSOR("cur"))
    + rotulo("rot", "Paso 1 · Copiar la dirección del repositorio"))
escribir3("t01_github", cuerpo, ".selx{position:absolute;background:#b3d7ff;mix-blend-mode:multiply;border-radius:2px;z-index:15}")
