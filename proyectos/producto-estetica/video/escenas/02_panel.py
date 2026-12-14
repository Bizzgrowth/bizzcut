# 02 · El panel (voz: tareas, citas de hoy, lo más urgente; el vocabulario de la clínica). Safari con el panel real de
# Aura Clínica Estética con el diseño nuevo (azul, vidrio, barra lateral de íconos): Inicio → baja a «Tareas y llamadas»
# y «Citas de hoy» → sube a «Lo más urgente» → el cursor pasa por los íconos con su nombre real (Clientas, Tratamientos)
# → Tratamientos con sus precios → «Paquetes de sesiones».
from comun import *  # noqa: F403
HL = (hl("h1", 1141, 1106, 359, 292) + hl("h2", 741, 1106, 388, 292) + hl("h3", 1099, 435, 401, 524))
pag = (scroll_cap("c1", "panel/inicio.png", "panel/inicio_alto.png", lado=106, barra=0, extra=HL)
       + cap("cT1", "panel/inicio_tipc.png", oculto=True, extra=hl("hc", 96, 396, 86, 36, 8))
       + cap("cM", "panel/inicio_mas.png", oculto=True)
       + cap("cT2", "panel/inicio_tipt.png", oculto=True, extra=hl("ht", 96, 468, 118, 34, 8))
       + cap("c2", "panel/servicios_activos.png", oculto=True, extra=hl("h4", 118, 519, 1380, 77))
       + cap("c3", "panel/servicios_tipp.png", oculto=True, extra=hl("h5", 118, 519, 1380, 77) + hl("hp", 96, 418, 182, 34, 8)))
escribir("02_panel", mac(pag, dominio="localhost", fav=AURA_FAV, hora="8:32", fecha="lun 14 dic"))
