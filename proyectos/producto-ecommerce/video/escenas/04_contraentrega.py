# 04 · Contraentrega confirmada. Pedidos › Envíos real: el N.º 1027 de Laura «Confirmado» con «Registrar despacho»
# (confirmación real hecha con la herramienta confirmar_contraentrega). Baja la lista (compuesto real de la captura alta
# con la barra lateral y la superior fijas) hasta el N.º 1025 «Por confirmar»; clic en «Registrar despacho» y el diálogo
# real lo bloquea: «Esta contraentrega aún no está confirmada…» con el botón desactivado.
from base import *  # noqa: F403
FIJO = (recorte("fx1", "despues/envios", 0, 0, 369, 788) + recorte("fx2", "despues/envios", 369, 0, 1167, 75))
PAG = (capa("c0", "despues/pedidos", extra=hl3("h0", 401, 612, 1104, 90, 6))
       + capa("c1", "despues/envios_alto", oculto=True,
              extra=hl3("h1", 1036, 676, 460, 70, 8) + hl3("h2", 401, 845, 1104, 136, 6))
       + f'<div id="fijo" style="opacity:0">{FIJO}</div>'
       + capa("c2", "despues/despacho_1025_s250", oculto=True, z=9,
              extra=hl3("h3", 497, 220, 544, 147, 6) + hl3("h4", 832, 647, 209, 54, 8)))
pantalla_escena("04_contraentrega", PAG)
