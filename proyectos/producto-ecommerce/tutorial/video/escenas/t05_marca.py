# 05 · Convertirla en Calzado Rivera: VS Code con el logo de la marca abierto (datos-rivera/), el pedido de la voz a Claude
# Code y los cambios reales de la copia local (tutorial/marca, rama calzado-rivera, sin subir): perfil «calzado», paleta
# cuero y terracota, letra Outfit, logo; reconstruye el panel → Safari: el inicio de sesión de Calzado Rivera → Inicio →
# Calzado e inventario › Tallas y colores (tallas 35 a 42).
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marca_comun import *  # noqa: F403

P1 = ("Cambia la marca a Calzado Rivera, con este logo (@datos-rivera/logo-calzado-rivera.svg) y estos colores: cuero #9C5A32 "
      "y terracota #C2410C. Las tallas van del 35 al 42, sin colores de ropa")


FS = "frontend-crm/src/styles/settings/"
B = (usuario("u1", [P1])
     + herramienta("r1", "Read", "datos-rivera/logo-calzado-rivera.svg", ["Read 9 lines"])
     + upd("e1", "frontend-crm/src/app/core/config/perfil-panel.ts", "perfil-panel.ts", "34 additions and 1 removal",
           [(219, "+", "calzado: {"), (229, "+", "'/panel/inventario': 'Calzado e inventario',"),
            (234, "+", "inventario: 'Cada referencia por talla (35 a 42) y color, con sus pares en bodega.',"),
            (241, "+", "marca: { nombre: 'Calzado Rivera', sufijo: 'Tienda de calzado', inicial: 'R', color: '#9c5a32', logo: 'marca/isotipo.svg' },")])
     + upd("e2", FS + "_rivera.scss", "_rivera.scss", "18 additions and 18 removals",
           [(9, "-", "$violeta: #7c3aed;"), (9, "+", "$violeta: #9c5a32;"), (11, "+", "$serif: 'Outfit Variable', 'Outfit', system-ui, sans-serif;")])
     + upd("e3", FS + "_colors.scss", "_colors.scss", "87 additions and 87 removals")
     + herramienta("w1", "Write", "frontend-crm/public/marca/isotipo.svg", ["Wrote 6 lines"])
     + herramienta("b1", "Bash", "docker compose up -d --build web", ["Container calzado-rivera-web-1  Started"])
     + claude_texto("x1", "Listo: el panel ya es <b>Calzado Rivera</b>. 41 archivos: el perfil «calzado» (nombre, logo y textos de "
                    "<b>tallas 35 a 42</b>, sin colores de ropa), la paleta cuero y terracota, la letra Outfit y el favicon."))
TRANS = cc_panel(B, prompt=P1)
EDITOR = '<div class="img-pv" id="lg"><img src="assets/logo-calzado-rivera.svg" alt=""/></div>'
TABS = tab("tb-lg", "logo-calzado-rivera.svg", icono='<i class="ic-svg">◇</i>', prev=False) + TABS_R
VS = armar_vs(arbol_rivera("logo-calzado-rivera.svg"), EDITOR, TABS, TRANS, modo="rest").replace("<span>ai-challenge</span>", "<span>bizzgrowth-ecommerce</span>")
POS = json.load(open(os.path.join(RAIZ, "capturas", "rivera", "posiciones.json")))
R = lambda k: resalte(k, *POS[k])
FIJO_T = dict(fijo="rivera/tallas.png", lado=369, barra=75)
capas = (cap3("n0", "nativa/inicio.png")
         + cap3("r1", "rivera/entrar_lleno.png", oculto=True)
         + cap3("r2", "rivera/inicio.png", oculto=True)
         + capa("r3", "rivera/tallas_alto.png", oculto=True, extra=R("hl-talla"), **FIJO_T))
cuerpo = escena("s", 0, duracion3("t05_marca"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:16")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:16")}</div>'
    + f'<div class="app" id="sf-app">{safari("sf", "localhost", capas, favicon=FAV_NATIVA)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 4 · Tu marca: Calzado Rivera")) + f"<script>const POS = {json.dumps(POS)};</script>"
escribir3("t05_marca", cuerpo, CSS_MARCA)
