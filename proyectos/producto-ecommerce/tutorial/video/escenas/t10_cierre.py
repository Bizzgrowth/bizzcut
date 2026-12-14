# 10 · Cierre: antes → después del inicio (Nativa Moda, la tienda de ejemplo → Calzado Rivera), capturas reales al 125 %;
# luego Calzado Rivera en su mejor momento: su catálogo con fotos (Tallas y colores), Lina respondiendo en Probar, otra vez
# el catálogo y cierra en el Inicio con las tareas y los pedidos del día.
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

POS = json.load(open(os.path.join(RAIZ, "capturas", "rivera", "posiciones.json")))
FT = dict(fijo="rivera/tallas.png", lado=369, barra=75)
FP = dict(fijo="rivera/probar_vacio.png", lado=369, barra=75)
capas = (cap3("a0", "nativa/inicio.png") + cap3("d0", "rivera/inicio.png", oculto=True)
         + capa("k1", "rivera/tallas_tenis_alto.png", oculto=True, **FT)
         + capa("p2", "rivera/probar_resp_alto.png", oculto=True, extra=resalte("hl-resp", *POS["hl-resp"]), **FP)
         + capa("k3", "rivera/tallas_alto.png", oculto=True, **FT)
         + cap3("d4", "rivera/inicio.png", oculto=True))
FAV = f'<span id="fvA">{FAV_NATIVA}</span><span id="fvD" style="display:none">{FAV_RIVERA}</span>'
cuerpo = escena("s", 0, duracion3("t10_cierre"), pantalla("cam", safari3("sf", "localhost", capas, favicon=FAV, hora="9:31") + CURSOR("cur"))
                + rotulo("rA", "Antes · Nativa Moda, la tienda de ejemplo") + rotulo("rD", "Después · Calzado Rivera"))
escribir3("t10_cierre", cuerpo, "#rA, #rD { left: 482px; }")
