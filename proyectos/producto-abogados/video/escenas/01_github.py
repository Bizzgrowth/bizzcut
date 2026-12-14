# 01 · Gancho + GitHub (voz: el dolor del estudio y qué es). Safari a pantalla completa con el README del repo real
# (github.com/Bizzgrowth/bizzgrowth-abogados#readme): abre en la portada del README con el título y el lema marcados,
# baja despacio hasta «Qué resuelve» (se marcan las tres filas que nombra la voz) y vuelve al título cuando dice qué es.
from comun import *  # noqa: F403
E = 1.25   # px CSS de la página de GitHub (zoom 125 %) → puntos lógicos
L = lambda v: round(v * E, 1)
HL = (hl("hT", L(65) - 10, L(1345) - 6, L(787) + 20, L(50.6) + 12)      # «Bizzgrowth Abogados»
      + hl("hL", L(65) - 10, L(1411.6) - 6, L(787) + 20, L(48) + 12)    # el lema
      + hl("r1", L(65.5) - 6, L(3475.9) - 3, L(786) + 12, L(61) + 6)    # Consultas sin filtrar y fuera de horario
      + hl("r2", L(65.5) - 6, L(3536.9) - 3, L(786) + 12, L(61) + 6)    # Consultas que no se pagan
      + hl("r3", L(65.5) - 6, L(3597.9) - 3, L(786) + 12, L(61) + 6))   # «¿Cómo va mi caso?»
pag = cap("c1", "github/gh_larga.png", extra=HL)
escribir("01_github", mac(pag, dominio="github.com/Bizzgrowth/bizzgrowth-abogados", fav=GH_FAV, hora="22:58"))
