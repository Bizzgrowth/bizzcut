# 08 · Cierre con el nombre del producto. Desde el detalle de la cita, en el mismo Safari se abre el README del repo
# (#readme) y queda la portada «Bizzgrowth Abogados» con su lema marcados, como en la apertura, con un acercamiento lento.
from comun import *  # noqa: F403
import json
E = 1.25
L = lambda v: round(v * E, 1)
pag = cap("c1", "panel/cita_carolina.png")
HG = (hl("gT", L(65) - 10, L(1345) - 6, L(787) + 20, L(50.6) + 12)
      + hl("gL", L(65) - 10, L(1411.6) - 6, L(787) + 20, L(48) + 12))
gh = cap("g1", "github/gh_larga.png", oculto=True, extra=HG)
escribir("08_cierre", f"<script>window.GH_FAV = {json.dumps(GH_FAV)};</script>"
         + mac(pag + gh, dominio="localhost", fav=VEGA_FAV, hora="8:41", fecha="mar 15 dic"),
         f"#g1-s {{ transform: translateY(-{L(1300)}px); }}")
