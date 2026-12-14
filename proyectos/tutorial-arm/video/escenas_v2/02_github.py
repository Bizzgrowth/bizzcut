# 02 · GitHub: la página pública real del repo (sin sesión), el README, Code y copiar la URL.
from comun import *  # noqa: F403
T, OFF = "02_github", 0
DUR = voz(T, OFF)
CSS = """
#copied { position:absolute; left: 990px; top: 352px; padding: 6px 10px; border-radius: 6px; background:#25292e; color:#fff; font: 600 12px var(--ui); opacity:0; }
#copied:after { content:""; position:absolute; left: 50%; bottom: -5px; margin-left:-5px; border: 5px solid transparent; border-bottom:0; border-top-color:#25292e; }
"""
PAG = (shot("gh", "github.png") + f'<div class="shotw" id="ghc" style="top:0"><img src="capturas/github_code.png"/></div>'
       + '<div id="copied">Copied!</div>')
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora="7:41 p. m.")
    + f'<div class="app">{safari("sf", "github.com/Bizzgrowth/bizzgrowth-arm", PAG, tinte="#f6f8fa")}</div>'
    + CURSOR("cur")) + titulo("tt", 1, "GitHub", ""))
escribir_escena("02_github", T, OFF, cuerpo, css=CSS)
