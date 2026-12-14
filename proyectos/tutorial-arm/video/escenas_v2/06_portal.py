# 06 · Resultados: el portal público ya adaptado (capturas reales) → ficha de un inmueble real del seed → botón de WhatsApp.
from comun import *  # noqa: F403
T, OFF = "06_portal", 0
DUR = voz(T, OFF)
PAG = shot("pt", "tenant_portal.png", n=True) + shot("fi", "ficha.png", n=True)
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora="7:54 p. m.")
    + f'<div class="app">{safari("sf", "<span id=u1>localhost:5280/p/ceiba-propiedades</span><span id=u2 style=display:none>localhost:5280/p/ceiba-propiedades/propiedades/491a593e…</span>", PAG, favicon=FAV_ARM, tinte="#f9fafb")}</div>'
    + CURSOR("cur")))
escribir_escena("06_portal", T, OFF, cuerpo)
