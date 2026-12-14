# 01 · GitHub: Safari a pantalla completa en el README real (abre en el título y el lema, sin la raíz del repo). Scroll lento a «Qué resuelve»
# (fila del prospecto que escribe y nadie responde) mientras la voz plantea el problema; luego el título y el lema del README y las capturas.
from base import *  # noqa: F403
HL = (hl3("h1", L(65) + 2, L(2260) + 1, L(787) - 4, L(83) - 2, 4)         # fila 1: el prospecto escribe y nadie responde
      + hl3("h2", L(65) - 6, L(1362) - 6, L(787) + 12, L(232) + 12))     # título, subtítulo y lema del README
PAG = capa("c1", "gh_larga", extra=HL)
pantalla_escena("01_github", PAG, dominio="github.com/Bizzgrowth/bizzgrowth-constructora", favicon=FAV_GH, tinte="#ffffff")
