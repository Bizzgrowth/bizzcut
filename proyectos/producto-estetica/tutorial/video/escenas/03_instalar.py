# T03 · VS Code a pantalla completa: se abre la terminal integrada, arranca Claude Code y se escribe el pedido de la voz.
# Lee el README, revisa requisitos, el instalador falla por la red de Docker (error real de este equipo), lo resuelve con
# --subred, carga la clínica de ejemplo y su asistente, y termina con las direcciones y DÓNDE están las contraseñas.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

PEDIDO = "Instala este proyecto con Docker, con la clínica de ejemplo y su asistente, y dime cómo entro al panel"
B = (usuario("u1", [PEDIDO])
     + herramienta("r1", "Read", "README.md", ["Read 206 lines"])
     + herramienta("b0", "Bash", "docker compose version &amp;&amp; node --version", ["Docker Compose version 2.40.3", "v24.21.0"])
     + herramienta("b1", "Bash", "./instalar.sh --completo", [
         '<span class="t-err">failed to create network bizzgrowth-crm_default: all predefined address pools</span>',
         '<span class="t-err">have been fully subnetted</span>'])
     + claude_texto("x2", "Docker se quedó sin rangos de red libres. Le doy una subred propia y vuelvo a correrlo.")
     + herramienta("b2", "Bash", "./instalar.sh --completo --subred 10.83.0.0/24", [
         "==&gt; construyendo y levantando la plataforma completa", "<b>Bizzgrowth CRM está en marcha</b>"])
     + herramienta("b3", "Bash", "node scripts/datos-aura.mjs &amp;&amp; node scripts/ia-aura.mjs", ["33 citas · 17 señas · Listo.", "Configuración de la asistente publicada · Listo."])
     + bloque("x3", tl_("") + w('<span class="dot ok">⏺</span> Listo, todo en marcha con Aura, la clínica de ejemplo:', 2)
              + tl_('    Panel      <span class="url">http://localhost:3000</span>   usuario <b>owner@crm.local</b>')
              + tl_('    Bandeja    <span class="url">http://localhost:3010</span>   (Chatwoot, la del equipo)')
              + tl_('    Contraseñas: en <b>.env</b> → <b>SEED_OWNER_PASSWORD</b> y <b>CHATWOOT_ADMIN_PASSWORD</b>')))
TRANS = cc_panel(B, zsh=True, prompt=PEDIDO)
README = open(os.path.join(REPO, "README.md"), encoding="utf-8").read().splitlines()
TABS = tab("tb-rd", "README.md") + TABS_R
VS = armar_vs(arbol_repo(sel="README.md"), editor_md("rd", "README.md", README), TABS, TRANS, modo="cerrado")
VS = VS.replace("<span>ai-challenge</span>", "<span>bizzgrowth-estetica</span>")
if __name__ == "__main__":
    cuerpo = escena("s", 0, duracion("03_instalar"), pantalla("cam",
        menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:12") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
        + rotulo("rot", "Paso 3 · Instalar con Claude Code"))
    CSS = """
    #v-term { zoom: 1.15; padding: 4px 12px; }
    #v-term .w { width: auto !important; }
    #flow { left: 12px; right: 12px; }
    .url { color: #4aa3ff; text-decoration: underline; }
    """
    escribir3("03_instalar", cuerpo, CSS)
