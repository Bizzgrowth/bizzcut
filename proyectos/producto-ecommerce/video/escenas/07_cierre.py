# 07 · Cierre: de vuelta al README real en GitHub, con el título «Bizzgrowth Ecommerce» y su lema.
from base import *  # noqa: F403
HL = hl3("h1", L(65) - 6, L(1386) - 6, L(787) + 12, L(94) + 12)      # título y lema del README
PAG = capa("c1", "gh_larga", extra=HL)
pantalla_escena("07_cierre", PAG, dominio="github.com/Bizzgrowth/bizzgrowth-ecommerce", favicon=FAV_GH, tinte="#ffffff")
