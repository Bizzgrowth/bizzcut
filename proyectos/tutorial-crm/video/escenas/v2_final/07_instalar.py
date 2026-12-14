# 07 · Paso 3: se ejecuta Claude Code en la carpeta y se le pide instalar y correr el proyecto. Comandos y salidas reales de
# esta instalación: lee el README (requisitos) → ./instalar.sh --completo falla (error de red de Docker) → lo resuelve con
# --subred → CRM en marcha. Salidas acortadas; textos de Claude escritos a partir de lo que pasó. (El reinicio de web por el
# 502 de nginx y los datos de demo también pasaron, pero no caben en la frase y no se muestran.)
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

PEDIDO = "lee el proyecto, instala las dependencias y pon a funcionar el CRM con Docker"
B = (usuario("u1", [PEDIDO])
     + herramienta("r1", "Read", "README.md", ["Read 210 lines"])
     + claude_texto("x1", "Requisitos: Docker con Compose v2 y openssl. Corro el instalador con el perfil completo: CRM, agente de IA, Chatwoot y Evolution.")
     + herramienta("b1", "Bash", "./instalar.sh --completo", [
         '<span class="t-err">failed to create network bizzgrowth-crm_default: Error response from daemon: all predefined</span>',
         '<span class="t-err" id="e-2">address pools have been fully subnetted</span>',
         '<span class="t-err">Docker se quedó sin rangos de red libres. Fija una subred propia y vuelve a correr el instalador.</span>',
         '<span class="t-err">ERROR: docker compose no pudo levantar la plataforma.</span>'])
     + herramienta("b2", "Bash", f'./instalar.sh --completo --subred <span class="hl-a">172.30.240.0/24</span>', [
         "<b>Bizzgrowth CRM está en marcha</b>", "Panel:     http://localhost:3000", "Chatwoot:  http://localhost:3010"],
         mas="… +36 lines (ctrl+o to expand)"))
TRANS = cc_panel(B, zsh=True, prompt=PEDIDO)
README = open(os.path.join(REPO, "README.md"), encoding="utf-8").read().splitlines()
TABS = tab("tb-rd", "README.md") + TABS_R
VS = armar_vs(arbol_repo(extra=[("f", ".env")], sel="README.md"), editor_md("rd", "README.md", README), TABS, TRANS, modo="cerrado")
VS = VS.replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
cuerpo = escena("s", 0, duracion("07_instalar"), pantalla("cam",
    menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA, hora="19:42") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    )
CSS = """
#x-_env { display: none; }
.hl-a { background: rgba(63,143,107,.18); }
.fin-ok { background: rgba(63,143,107,.0); transition: none; }
"""
escribir_escena("07_instalar", cuerpo, CSS)
