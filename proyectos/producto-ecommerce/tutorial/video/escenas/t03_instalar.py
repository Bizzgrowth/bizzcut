# 03 · Instalar con Claude Code: VS Code, terminal integrada, claude, el pedido de la voz, lee el README, corre el
# instalador completo, falla la red de Docker (salida real de esta instalación) → subred propia → en marcha → carga la
# tienda de ejemplo (salida real de datos-nativa.mjs) → enlace del panel y dónde están las contraseñas (sin mostrarlas).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

PEDIDO = "Instala este proyecto con Docker, carga la tienda de ejemplo y avísame cuando esté listo"
B = (usuario("u1", [PEDIDO])
     + herramienta("r1", "Read", "README.md", ["Read 233 lines"])
     + claude_texto("x1", "Requisitos: Docker con Compose v2 y openssl. Instalo el perfil completo: panel, agente de IA y bandeja de Chatwoot.")
     + herramienta("b1", "Bash", "./instalar.sh --completo", [
         '<span class="t-err">failed to create network bizzgrowth-crm_default: Error response from daemon:</span>',
         '<span class="t-err">all predefined address pools have been fully subnetted</span>'])
     + claude_texto("x2", "Docker se quedó sin rangos de red libres. Como indica el README, le doy una subred propia y lo corro otra vez.")
     + herramienta("b2", "Bash", "./instalar.sh --completo --subred 10.81.0.0/24", [
         "<b>Bizzgrowth CRM está en marcha</b>", "Panel:     http://localhost:3000", "Agente:    http://localhost:4100",
         "Chatwoot:  http://localhost:3010"])
     + herramienta("b3", "Bash", "node scripts/datos-nativa.mjs", [
         "20 prendas en el catálogo · 163 variantes · 12 pedidos", "Listo: Nativa Moda cargada."])
     + claude_texto("x3", "Listo, ya está en marcha con la tienda de ejemplo <b>Nativa Moda</b>. Panel: "
                    "<b>http://localhost:3000</b> · usuario <b>owner@crm.local</b>. Las contraseñas quedaron en <b>.env</b> "
                    "(SEED_OWNER_PASSWORD; la de Chatwoot, en CHATWOOT_ADMIN_PASSWORD)."))
TRANS = cc_panel(B, zsh=True, prompt=PEDIDO)
README = open(os.path.join(REPO, "README.md"), encoding="utf-8").read().splitlines()
TABS = tab("tb-rd", "README.md") + TABS_R
VS = armar_vs(arbol_repo(sel="README.md"), editor_md("rd", "README.md", README), TABS, TRANS, modo="cerrado")
VS = VS.replace("<span>ai-challenge</span>", "<span>bizzgrowth-ecommerce</span>")
cuerpo = escena("s", 0, duracion3("t03_instalar"), pantalla("cam",
    menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:13") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 3 · Instalar con Claude Code"))
CSS = """
#v-term { zoom: 1.15; padding: 4px 12px; }
#v-term .w { width: auto !important; }
#flow { left: 12px; right: 12px; }
"""
escribir3("t03_instalar", cuerpo, CSS)
