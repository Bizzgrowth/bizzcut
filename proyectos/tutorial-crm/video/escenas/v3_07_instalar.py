# v3 · 07 · Paso 3: VS Code a pantalla completa. Se abre la terminal integrada (maximizada, letra 18 como se configura
# terminal.integrated.fontSize), arranca Claude Code, el pedido, lee el README, el instalador falla por la red de Docker,
# lo resuelve con --subred y queda en marcha. Comandos y salidas reales de esta instalación (acortadas).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

PEDIDO = "lee el proyecto, instala las dependencias y pon a funcionar el CRM con Docker"
B = (usuario("u1", [PEDIDO])
     + herramienta("r1", "Read", "README.md", ["Read 210 lines"])
     + claude_texto("x1", "Requisitos: Docker con Compose v2 y openssl. Corro el instalador con el perfil completo.")
     + herramienta("b1", "Bash", "./instalar.sh --completo", [
         '<span class="t-err">failed to create network bizzgrowth-crm_default: all predefined address pools</span>',
         '<span class="t-err">have been fully subnetted</span>'])
     + claude_texto("x2", "Docker se quedó sin rangos de red libres. Le doy una subred propia y vuelvo a correrlo.")
     + herramienta("b2", "Bash", './instalar.sh --completo --subred 172.30.240.0/24', [
         "<b>Bizzgrowth CRM está en marcha</b>", "Panel:     http://localhost:3000", "Chatwoot:  http://localhost:3010"]))
TRANS = cc_panel(B, zsh=True, prompt=PEDIDO)
README = open(os.path.join(REPO, "README.md"), encoding="utf-8").read().splitlines()
TABS = tab("tb-rd", "README.md") + TABS_R
VS = armar_vs(arbol_repo(sel="README.md"), editor_md("rd", "README.md", README), TABS, TRANS, modo="cerrado")
VS = VS.replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
cuerpo = escena("s", 0, duracion("v3_07_instalar"), pantalla("cam",
    menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="0:13") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 3 · Instalar con Claude Code"))
CSS = """
#v-term { zoom: 1.15; padding: 4px 12px; }
#v-term .w { width: auto !important; }
#flow { left: 12px; right: 12px; }
"""
escribir3("v3_07_instalar", cuerpo, CSS)
