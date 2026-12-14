# 06 · El catálogo desde un Excel: VS Code: el Excel de la tienda
# (datos-rivera/catalogo-calzado-rivera.xlsx), el pedido de la voz y lo que hizo Claude de verdad en la copia local:
# lee la hoja, escribe scripts/datos-rivera.mjs y lo corre contra la API (salida real del registro).
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marca_comun import *  # noqa: F403

SALIDA = json.load(open(os.path.join(RAIZ, "..", "registro", "datos_rivera_video.json")))   # líneas reales, acortadas
P1 = ("Carga el catálogo de @datos-rivera/catalogo-calzado-rivera.xlsx: crea cada referencia con su precio y sus "
      "existencias por talla y color, con las fotos de datos-rivera/fotos")
B = (usuario("u1", [P1])
     + herramienta("r1", "Bash", "python3 -c \"…openpyxl… catalogo-calzado-rivera.xlsx\"", ["12 referencias · 21 colores · tallas T35 a T42 · precios en COP"])
     + herramienta("w1", "Write", "scripts/datos-rivera.mjs", [f"Wrote {LINEAS_DATOS} lines to scripts/datos-rivera.mjs"])
     + herramienta("b1", "Bash", "node scripts/datos-rivera.mjs", SALIDA)
     + claude_texto("x1", "Listo: <b>12 referencias</b> y <b>168 variantes</b> (talla × color) con sus pares en bodega, fotos, "
                    f"clientes y pedidos de ejemplo. Los Tenis Blancos Clásicos en talla 40 tienen {TBC40} pares."))
TRANS = cc_panel(B, prompt=P1)
TABS = tab("tb-lg", "logo-calzado-rivera.svg", icono='<i class="ic-svg">◇</i>', prev=False) + TABS_R
VS = vs_marca(TRANS, '<div class="img-pv"><img src="assets/logo-calzado-rivera.svg" alt=""/></div>', TABS, None, modo="max")
POS = json.load(open(os.path.join(RAIZ, "capturas", "rivera", "posiciones.json")))
capas = cap3("r1", "rivera/tallas.png")
cuerpo = escena("s", 0, duracion3("t06_catalogo"), pantalla("cam",
    f'<div id="mb-s" style="opacity:0">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:19")}</div>'
    + f'<div id="mb-v">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:19")}</div>'
    + f'<div class="app" id="sf-app" style="opacity:0">{safari("sf", "localhost", capas, favicon=FAV_RIVERA)}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 5 · El catálogo desde tu Excel"))
escribir3("t06_catalogo", cuerpo, CSS_MARCA)
