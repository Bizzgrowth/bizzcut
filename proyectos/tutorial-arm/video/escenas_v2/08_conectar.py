# 08 · Conectar tu propio modelo: consola de la plataforma → IA → proveedor → clave de ejemplo (enmascarada, no real).
from comun import *  # noqa: F403
T, OFF = "08_conectar", 0
DUR = voz(T, OFF)
PAG = (shot("pi", "plat_ia.png", extra='<div id="kc" style="position:absolute;left:330px;top:340px;width:480px;height:28px;background:#fff;z-index:3"></div>')
       + hl("h1", 296, 240, 560, 36, 10) + hl("h2", 303, 329, 563, 48, 12) + hl("h3", 303, 406, 166, 50, 12))
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora="7:56 p. m.")
    + f'<div class="app">{safari("sf", "localhost:5280/plataforma/ia", PAG, favicon=FAV_ARM, tinte="#f9fafb")}</div>' + CURSOR("cur")))
escribir_escena("08_conectar", T, OFF, cuerpo, css=".hl { z-index: 5; }")
