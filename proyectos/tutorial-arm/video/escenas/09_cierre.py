# 09 · Cierre: la página real del repo en Safari (sin sesión). Clic en la barra de direcciones: queda la URL completa
# seleccionada y visible, github.com/Bizzgrowth/bizzgrowth-arm. La voz termina en "…en la descripción" y quedan ~1,5 s.
from v3 import *  # noqa: F403
T = "09_cierre"
DUR = round(voz(T, 0) + 1.5, 2)
PAG = f'<div class="pg" id="gh">{img("ghf", "gh_full")}</div>' + hl3("h-t", 70, 216, 330, 44, 8)
cuerpo = escena("s", 0, DUR, mac_safari("github.com", PAG, "8:10 p. m."))
escribir_v3("09_cierre", T, cuerpo, dur=DUR)
