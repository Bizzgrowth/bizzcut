# 06 · Cierre: de vuelta al README real en GitHub. «Qué resuelve»: responder rápido, cotizar desde la obra y ver cada obra;
# luego el título «Bizzgrowth Constructora» y su lema.
from base import *  # noqa: F403
HL = (hl3("r1", 84, 2827, 980, 102, 4) + hl3("r2", 84, 2931, 980, 126, 4) + hl3("r4", 84, 3169, 980, 135, 4)
      + hl3("h1", L(65) - 6, L(1386) - 6, L(787) + 12, L(138) + 12))
PAG = capa("c1", "gh_larga", extra=HL)
pantalla_escena("06_cierre", PAG, dominio="github.com/Bizzgrowth/bizzgrowth-constructora", favicon=FAV_GH, tinte="#ffffff")
