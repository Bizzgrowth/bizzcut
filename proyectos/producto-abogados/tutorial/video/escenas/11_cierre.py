# 11 · Cierre sobre el producto adaptado (capturas reales de Restrepo Contadores): inicio → honorarios y pagos → procesos
# → la entrada con la marca.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403
from marcas import *  # noqa: F403

capas = (cap3("c0", "restrepo/inicio.png")
         + cap3("c1", "restrepo/pagos.png", oculto=True)
         + cap3("c2", "restrepo/procesos.png", oculto=True)
         + cap3("c3", "restrepo/entrar.png", oculto=True))
cuerpo = escena("s", 0, dur_de("11_cierre"), pantalla("cam",
    safari_t("sf", "localhost:3000/panel", capas, favicon=FAV_RC, hora="9:18") + CURSOR("cur")))
escribir_t("11_cierre", cuerpo)
