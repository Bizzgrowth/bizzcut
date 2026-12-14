# 01 · Gancho (la pregunta): dos planos calmados con capturas reales de la app adaptada: el Empleado IA responde con un
# inmueble real y propone la visita (bandeja) → la ficha del portal con la marca y el botón para agendar por WhatsApp.
from comun import *  # noqa: F403
T, OFF = "01_gancho", 0
DUR = voz(T, OFF)
FAV = '<img src="assets/favicon.svg" alt=""/>'
PAG = shot("g4", "bandeja_conv.png") + shot("g2", "ficha.png", n=True)
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora="8:12 p. m.")
    + f'<div class="app">{safari("sf", "<span id=u1>localhost:5280/bandeja</span><span id=u2 style=display:none>localhost:5280/p/ceiba-propiedades/propiedades/491a593e…</span>", PAG, favicon=FAV, tinte="#f9fafb")}</div>'))
escribir_escena("01_gancho", T, OFF, cuerpo)
