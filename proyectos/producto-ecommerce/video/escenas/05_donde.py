# 05 · «¿Dónde está mi pedido?». Otra clienta escribe por el N.º 1023; la respuesta trae el estado, la transportadora y
# la guía reales (herramienta estado_pedido: despachado, Servientrega 2178466021). En el panel, Envíos filtrado por
# «Despachado» (captura real) con esa misma guía.
from base import *  # noqa: F403
PAG = (capa("c1", "despues/envios") + capa("c2", "despues/envios_despachado", oculto=True,
                                             extra=hl3("h1", 1096, 678, 196, 92, 8)))
FONO = fono("w", CHAT_MAFE, hora="23:08")
pantalla_escena("05_donde", PAG, extra=FONO, css=CSS_FONO)
