# v3 · 13 · Cierre: la página real del repo en Safari con la dirección completa en la barra. Sin lámina final.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

capas = cap3("c1", "v3/github/gh_top.png")
cuerpo = escena("s", 0, duracion("v3_13_repo"), pantalla("cam",
    safari3("sf", GH_URL, capas, favicon=GH_FAV, hora="0:34") + CURSOR("cur") + resalte("hu", 0, 0, 10, 10)))
escribir3("v3_13_repo", cuerpo)
