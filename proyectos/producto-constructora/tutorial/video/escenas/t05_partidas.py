# 05 · El corazón: Partidas y precios de Constructora Horizonte (la lista de la que sale cada presupuesto) → Presupuesto
# por audio, con sus precios unitarios saliendo de esa lista → de vuelta a Partidas y precios, a «Importar precios».
from base import *  # noqa: F403

LISTA_HL = hl("h1", 402, 436, 676, 350)
PRESUP_HL = hl("h2", 1262, 862, 222, 480)
capas = (cap3("c0", "promo/obras.png")
         + cap3("c1", "h/servicios_alto.png", oculto=True, extra=LISTA_HL, fijo="h/servicios.png")
         + cap3("c2", "promo/presup_borrador_alto.png", oculto=True, extra=PRESUP_HL, fijo="promo/presup_borrador.png")
         + cap3("c3", "h/servicios.png", oculto=True))
cuerpo = escena("s", 0, duracion_t("t05_partidas"), pantalla("cam",
    safari_t("sf", "localhost", capas, favicon=FAV_H, hora="15:42") + CURSOR("cur")))
escribir_t("t05_partidas", cuerpo, "")
