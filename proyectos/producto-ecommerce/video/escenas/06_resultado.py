# 06 · Todo en un panel: Inicio real (Pedidos de hoy con el N.º 1027), Productos e inventario › Estado con las tallas
# bajo el mínimo (la lista se desplaza: captura alta con la barra lateral y la superior fijas) e Inteligencia
# artificial › Comportamiento con Sofi, la asistente que trae la tienda.
from base import *  # noqa: F403
FIJO = (recorte("fx1", "despues/tallas_vli", 0, 0, 369, 788) + recorte("fx2", "despues/tallas_vli", 369, 0, 1167, 75))
PAG = (capa("c0", "despues/envios_despachado", extra=hl3("h0", 1096, 678, 196, 92, 8))
       + capa("c1", "despues/inicio", oculto=True, extra=hl3("h1", 964, 308, 542, 478, 8))
       + capa("c2", "antes/estado_alto", oculto=True, extra=hl3("h2", 420, 713, 1068, 210, 8))
       + f'<div id="fijo" style="opacity:0">{FIJO}</div>'
       + capa("c3", "antes/ia", oculto=True, z=9, extra=hl3("h3", 742, 556, 740, 92, 8)))
FONO = fono("w", CHAT_MAFE, hora="23:08")
CSS = CSS_FONO + "#w #d0, #w #d1 { display:block; }\n"
pantalla_escena("06_resultado", PAG, extra=FONO, css=CSS)
