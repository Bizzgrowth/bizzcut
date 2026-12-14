# 01 · GitHub: Safari a pantalla completa en el repo real; scroll lento hasta el README, la tabla de dolores (la pregunta
# por una talla de noche, sin respuesta) y las capturas del producto mientras la voz plantea el problema y qué es.
from base import *  # noqa: F403
HL = (hl3("h1", L(65) + 2, L(2204) + 2, L(787) - 4, L(92) - 2, 4)        # fila 1: preventa sin respuesta, de noche
      + hl3("h2", L(65) - 6, L(1386) - 6, L(787) + 12, L(94) + 12))      # título y lema del README
PAG = capa("c1", "gh_larga", extra=HL)
pantalla_escena("01_github", PAG, dominio="github.com/Bizzgrowth/bizzgrowth-ecommerce", favicon=FAV_GH, tinte="#ffffff")
