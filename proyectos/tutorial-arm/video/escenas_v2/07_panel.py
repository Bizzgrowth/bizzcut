# 07 · El panel del equipo (capturas reales ya adaptadas): login → dashboard → leads calificados → Empleado IA sin programar.
from comun import *  # noqa: F403
T, OFF = "07_panel", 0
DUR = voz(T, OFF)
PAG = (shot("lg", "login.png") + shot("db", "dashboard.png") + shot("ld", "leads.png") + shot("em", "empleado.png")
       + hl("h1", 588, 197, 300, 244, 16) + hl("h2", 895, 197, 300, 244, 16) + hl("h3", 1199, 197, 300, 244, 16)
       + hl("h4", 557, 434, 174, 92, 12) + hl("h5", 928, 434, 172, 92, 12) + hl("h6", 1050, 580, 172, 108, 12) + hl("h7", 781, 303, 102, 36, 10))
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora="7:55 p. m.")
    + f'<div class="app">{safari("sf", "localhost:5280", PAG, favicon=FAV_ARM, tinte="#f9fafb")}</div>'))
escribir_escena("07_panel", T, OFF, cuerpo, css=".hl { z-index: 5; }")
