# 03 · El pedido se cierra en el chat. Sigue la conversación (datos de envío → resumen con total → «Sí, confirmo» →
# pedido N.º 1027, el real que crearon las herramientas del agente). En el panel se recarga Tallas y colores y la M pasa
# de 3 a 2 (capturas reales antes/después); sale el teléfono y en Pedidos aparece el N.º 1027 arriba.
from base import *  # noqa: F403
PAG = (capa("c1", "antes/tallas_vli_bajo")
       + capa("c2", "despues/tallas_vli_bajo", oculto=True, extra=hl3("h2", 1268, 486, 128, 76, 8))
       + capa("c3", "despues/pedidos", oculto=True, extra=hl3("h3", 401, 612, 1104, 90, 6)))
FONO = fono("w", CHAT_LAURA)
CSS = CSS_FONO + "#w #m1, #w #m2, #w #m3 { display:block; }\n"
pantalla_escena("03_pedido", PAG, extra=FONO, css=CSS)
