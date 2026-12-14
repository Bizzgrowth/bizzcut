# 10 · Paso 4b: el agente de IA. Real: PATCH de la sección «comportamiento» (nombre Luz, identidad de Agencia Faro) y
# publicación (versión 2) por la API local; la pantalla de Inteligencia artificial › Comportamiento ya publicada.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

P2 = "configura el agente de IA para Agencia Faro: que conozca el negocio y sus servicios"
# historial real de la sesión (paso 4a), visible arriba para que el panel no quede vacío
HIST = (usuario("u1", ["adapta la identidad visual a mi empresa, Agencia Faro: nombre, logo y colores (#0f6e63)"], oculto=False)
        + hecho("Read", "docs/personalizar.md", ["Read 88 lines"])
        + hecho("Update", "frontend-crm/src/app/core/shared/components/logotipo/logotipo.component.ts", ["Updated with 3 additions and 3 removals"])
        + hecho("Update", "frontend-crm/src/styles/settings/_colors.scss", ["Updated with 20 additions and 20 removals"])
        + hecho("Bash", "docker compose up -d --build web", ["Container bizzgrowth-crm-web-1  Started"]))
B = (HIST + bloque("x0", tl_("") + w('<span class="dot ok">⏺</span> Listo: el panel ya dice <b>Faro CRM</b> y usa tu verde azulado.', 2), oculto=False)
     + usuario("u2", [P2])
     + herramienta("p1", "Bash", 'curl -s -X PATCH localhost:4000/api/ia/secciones/comportamiento -d \'{"valor":{"nombreAsistente":"Luz",…}}\'',
                   ['{"clave":"comportamiento","estado":"borrador","revision":2,…}'])
     + herramienta("p2", "Bash", "curl -s -X POST localhost:4000/api/ia/publicar", ['{"version":2,…}']))
TRANS = cc_panel(B, prompt=P2)
VS = armar_vs(arbol_repo(extra=[("f", ".env")]), "", tab("tb-rd", "README.md") + TABS_R, TRANS, modo="max").replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
capas = capa("c1", "despues_05_ia.png", extra=caja("r1", 336, 210, 200, 30) + caja("r2", 596, 516, 442, 132)
             + caja("r3", 596, 554, 442, 50) + caja("r4", 596, 645, 442, 142))
cuerpo = escena("s", 0, duracion("10_agente"), pantalla("cam",
    f'<div id="mb-v">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA, hora="20:07")}</div>'
    + f'<div id="mb-s" style="opacity:0">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora="20:07")}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>'
    + f'<div class="app" id="a-sf" style="opacity:0">{safari("sf", "localhost", capas, favicon=FAV_FARO)}</div>' + CURSOR("cur")))
escribir_escena("10_agente", cuerpo)
