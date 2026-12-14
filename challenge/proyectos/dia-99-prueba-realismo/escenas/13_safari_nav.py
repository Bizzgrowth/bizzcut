# Escena 13 · Safari: M.navegar (URL vieja seleccionada, tecleo, Enter, barra de carga, la página cambia de golpe).
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F403

DUR = 6
P1 = '<div id="sp1" style="padding:70px 90px;font:700 40px var(--ui)">Inicio</div>'
P2 = '<div id="sp2" class="h" style="padding:70px 90px;font:700 40px var(--ui);color:#3f8f6b">Documentación de la API</div>'
escribir("13_safari_nav", DUR, escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS, fecha="lun 9 nov")
    + f'<div class="app">{safari("sf", "ejemplo.com", P1 + P2)}</div>' + CURSOR("cur"))))
