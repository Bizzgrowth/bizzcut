# 01 · Gancho + GitHub (voz: el dolor de la clínica y qué es). Safari a pantalla completa con el repo real
# (github.com/Bizzgrowth/bizzgrowth-estetica#readme): abre en la portada del README y baja despacio hasta «Qué dolores resuelve»
# (se marcan las consultas de noche y las inasistencias) y vuelve al título y su lema cuando la voz dice qué es.
from comun import *  # noqa: F403
E = 1.25   # px CSS de la página de GitHub (zoom 125 %) → puntos lógicos
L = lambda v: round(v * E, 1)
HL = (hl("h1", L(66) - 6, L(2115) - 4, L(786) + 12, L(84) + 8)        # Consultas de noche y fin de semana que nadie responde
      + hl("h2", L(66) - 6, L(2261) - 4, L(786) + 12, L(84) + 8)      # Inasistencias
      + hl("h3", L(65) - 10, L(1404) - 6, L(787) + 20, L(58) + 12))   # el lema
pag = cap("c1", "github/gh_larga.png", extra=HL)
escribir("01_github", mac(pag, dominio="github.com/Bizzgrowth/bizzgrowth-estetica", fav=GH_FAV, hora="22:31", fecha="dom 13 dic"))
