# 08 · Cierre con el nombre del producto. Pipeline real (Consulta → Valoración / Seña pendiente → Cita confirmada) mientras
# la voz dice «responde, agenda y cobra la seña» → en el mismo Safari se abre el README del repo (#readme) y queda la
# portada «Bizzgrowth Estética» con su lema marcados, como en la apertura, con un acercamiento lento hasta el final.
from comun import *  # noqa: F403
import json
E = 1.25
L = lambda v: round(v * E, 1)
pag = cap("c1", "panel/pipeline.png", extra=hl("p1", 118, 170, 304, 610) + hl("p2", 438, 170, 304, 610) + hl("p3", 758, 170, 304, 610))
HG = (hl("gT", L(65) - 10, L(1326) - 6, L(787) + 20, L(50) + 12)       # «Bizzgrowth Estética»
      + hl("gL", L(65) - 10, L(1404) - 6, L(787) + 20, L(58) + 12))    # el lema (igual que en la apertura)
gh = cap("g1", "github/gh_larga.png", oculto=True, extra=HG)
escribir("08_cierre", f"<script>window.GH_FAV = {json.dumps(GH_FAV)};</script>"
         + mac(pag + gh, dominio="localhost", fav=AURA_FAV, hora="8:47", fecha="lun 14 dic"),
         f"#g1-s {{ transform: translateY(-{L(1300)}px); }}")
