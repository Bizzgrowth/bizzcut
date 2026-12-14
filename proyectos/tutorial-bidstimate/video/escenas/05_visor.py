# 05 · Visor de planos (hojas nítidas a zoom medio; el cajetín nunca entra en cuadro): ID-808 a 3,7× → + dos veces →
# hoja siguiente (ID-809) y anterior (ID-808) → buscar "WB-1" (código del zócalo de madera): lista y salto a la primera
# coincidencia → siguiente coincidencia. Al cambiar de hoja el visor real abre la hoja entera: en el montaje se pasa
# directo a la misma hoja ya acercada (así el cajetín, con el nombre y la dirección del proyecto, no aparece).
from base import *  # noqa: F403
CV = 'position:absolute;left:0;top:133px;width:1536px;height:550px;overflow:hidden;opacity:0;z-index:4'
zoomc = lambda i, n: f'<div id="{i}" style="{CV}"><img src="capturas/{n}.png" style="position:absolute;left:0;top:-133px;width:1536px;transform-origin:768px 408px" alt=""/></div>'
O = "opacity:0;z-index:3"
PAG = (img("a", "v808a") + zoomc("az", "v808a") + img("b", "v808b", estilo=O) + zoomc("bz", "v808b")
       + img("c", "v808c", estilo=O) + img("n", "v809a", estilo=O) + img("p", "v808a2", estilo=O)
       + img("fo", "v808_foco", estilo=O)
       + tapa("ta", 543, 82, 287, 27, "rgb(61,63,66)", "opacity:0") + recorte("tb", "v808_lista", 543, 82, 0, 27)
       + img("li", "v808_lista", estilo=O) + img("h1", "v808_hit1", estilo=O) + img("h2", "v808_hit2", estilo=O))
pantalla_escena("05_visor", PAG)
