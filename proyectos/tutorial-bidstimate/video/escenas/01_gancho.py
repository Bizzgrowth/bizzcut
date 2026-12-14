# 01 · Gancho: el visor real con una hoja de planta (ID-806) a zoom medio, nítida y sin cajetín en cuadro → un clic en +
# ("leer planos") → se cierra el visor y la ficha sube a sus cifras ("lo hace la plataforma").
from base import *  # noqa: F403
CV = 'position:absolute;left:0;top:133px;width:1536px;height:550px;overflow:hidden;opacity:0;z-index:4'
zoomc = lambda i, n, vis=False: (f'<div id="{i}" style="{CV};opacity:{1 if vis else 0}"><img src="capturas/{n}.png" '
                                 f'style="position:absolute;left:0;top:-133px;width:1536px;transform-origin:768px 408px" alt=""/></div>')
PAG = (alta_multi("pa", ["detT_a"], "det_top", dentro=hl3("h-st", 725, 415, 729, 366, 14))
       + img("v0", "v806a", estilo="z-index:3") + zoomc("v0z", "v806a")
       + img("v1", "v806b", estilo="opacity:0;z-index:3"))
pantalla_escena("01_gancho", PAG)
