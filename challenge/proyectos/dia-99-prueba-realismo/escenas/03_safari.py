# Escena 03 · Safari: cursor → enlace (mano) → clic → barra de carga. (ejemplo de navegador)
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F403

DUR = 6
PAGINA = ('<div style="padding:70px 90px;font-family:var(--ui)"><div style="font-size:44px;font-weight:700;color:#1d1d1f">Documentación</div>'
          '<p style="font-size:18px;color:#555;margin:14px 0 26px">Página de ejemplo dentro de Safari.</p>'
          '<span id="p-link" style="font-size:18px;color:#0a7aff;text-decoration:underline">Empezar ahora →</span></div>')
escribir("03_safari", DUR, escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS)
    + f'<div class="app">{safari("sf", "code.claude.com", PAGINA, favicon=burst(14, "#d97757"))}</div>'
    + CURSOR("cur"))))
