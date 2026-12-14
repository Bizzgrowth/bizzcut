# 02 · Stock por talla y color: el iPhone de la clienta (WhatsApp con Nativa Moda) junto al panel real en
# Productos e inventario › Tallas y colores, filtrado por VLI-NEG (captura real, M = 3 antes del pedido).
from base import *  # noqa: F403
# fila VLI-NEG-M y su celda de existencias (puntos lógicos de la página; lista desplazada 256 px CSS)
HL = hl3("h1", 431, 474, 1044, 100, 6) + hl3("h2", 1268, 486, 128, 76, 8)
PAG = capa("c1", "antes/tallas_vli_bajo", extra=HL)
FONO = fono("w", CHAT_LAURA[:3])
pantalla_escena("02_stock", PAG, extra=FONO, css=CSS_FONO)
