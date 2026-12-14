# 04 · El panel recién instalado (Nativa Moda, la tienda de ejemplo), capturas reales al 125 %: Safari → localhost:3000 →
# inicio de sesión (autorrelleno de Safari) → Inicio (pedidos del día) → Productos e inventario › Tallas y colores →
# Pedidos › Envíos (guías) → Recompra y novedades. Clics en el menú lateral y en las pestañas, un solo plano.
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

N = "nativa/"
POS = json.load(open(os.path.join(RAIZ, "capturas", "nativa", "posiciones.json")))   # cajas medidas en las capturas (lógicas)
R = lambda k: resalte(k, *POS[k])
FIJO = dict(lado=369, barra=75)   # menú lateral y barra superior quietos mientras baja la página (capturas altas)
capas = (inicio_safari("ini") + cap3("c0", N + "entrar.png", oculto=True) + cap3("c1", N + "entrar_lleno.png", oculto=True)
         + cap3("c2", N + "inicio.png", oculto=True, extra=R("hl-pedidos"))
         + cap3("c3", N + "inventario.png", oculto=True) + cap3("c4", N + "tallas.png", oculto=True, extra=R("hl-tallas"))
         + cap3("c5", N + "pedidos.png", oculto=True)
         + capa("c6", N + "envios_alto.png", oculto=True, fijo=N + "envios2.png", extra=R("hl-guia"), **FIJO)
         + capa("c7", N + "recompra_alto.png", oculto=True, fijo=N + "recompra.png", extra=R("hl-recompra"), **FIJO))
cuerpo = escena("s", 0, duracion3("t04_nativa"), pantalla("cam",
    menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:15")
    + f'<div class="app" id="sf-app">{safari("sf", "", capas, favicon=FAV_NATIVA)}</div>' + CURSOR("cur"))
    + rotulo("rot", "El panel · localhost:3000")) + f"<script>const POS = {json.dumps(POS)};</script>"
escribir3("t04_nativa", cuerpo, CSS_INICIO + "#rot { left: 482px; } #sf-ph{display:none}")
