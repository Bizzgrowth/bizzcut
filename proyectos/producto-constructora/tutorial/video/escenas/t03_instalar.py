# 03 · VS Code: se abre la terminal integrada, arranca Claude Code y se le pide la instalación. Lee el README (el párrafo
# del transcriptor se resalta en el editor), revisa Docker, corre el instalador con el perfil completo y el simulador;
# el transcriptor no arranca (la descarga del modelo se cortó), lo reinicia, prueba una nota de voz y deja el resumen
# con las direcciones y dónde están las contraseñas (sin mostrarlas).
from base import *  # noqa: F403

PEDIDO = "Instala este proyecto con Docker, con la empresa de ejemplo, el simulador de WhatsApp y el transcriptor de notas de voz"
B = (usuario("u1", [PEDIDO])
     + herramienta("r1", "Read", "README.md", ["Read 190 lines"])
     + claude_texto("x1", "El transcriptor es el servicio <b>whisper</b> del perfil completo. Reviso Docker y corro el instalador con el simulador.")
     + herramienta("b0", "Bash", "docker --version && docker compose version", ["Docker version 28.4.0, build d8eb465", "Docker Compose version v2.39.2"])
     + herramienta("b1", "Bash", "./instalar.sh --completo --simulador && node scripts/horizonte/partidas.mjs && node scripts/horizonte/configurar.mjs", [
         "==> construyendo y levantando la plataforma completa", "<b>Bizzgrowth CRM está en marcha</b>",
         "Servicios: 47 partidas · Pipeline «Remodelación» · 12 leads de ejemplo"])
     + herramienta("b2", "Bash", "docker compose ps whisper", [
         '<span class="t-err">whisper   Restarting (1) 6 seconds ago</span>',
         '<span class="t-err">LocalEntryNotFoundError: connection timed out (Systran/faster-whisper-small)</span>'])
     + claude_texto("x2", "El transcriptor no arrancó: se cortó la descarga de su modelo (unos 500 MB). Lo reinicio para que la retome.")
     + herramienta("b3", "Bash", "docker compose --profile completo up -d whisper && docker compose logs whisper --tail 2", [
         'INFO:     Application startup complete.', 'INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)'])
     + claude_texto("x3", "Listo, todo en marcha:<br>"
                    "   Panel        <b>http://localhost:3000</b><br>"
                    "   Simulador    <b>http://localhost:4301</b><br>"
                    "   Chatwoot     <b>http://localhost:3010</b><br>"
                    "Usuario: el de <b>SEED_OWNER_EMAIL</b>; la contraseña está en <b>.env</b>, en <b>SEED_OWNER_PASSWORD</b>."))
TRANS = cc_panel(B, zsh=True, prompt=PEDIDO, ruta="~/bizzgrowth-constructora")
TABS = tab("tb-rd", "README.md") + TABS_R
VS = vs_c(arbol_c(sel="README.md"), editor_md("rd", "README.md", README_C), TABS, TRANS, modo="cerrado")
cuerpo = escena("s", 0, duracion_t("t03_instalar"), pantalla("cam",
    menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="15:32") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 3 · Instalar con Claude Code"))
CSS = """
#v-term { zoom: 1.15; padding: 4px 12px; }
#v-term .w { width: auto !important; }
#flow { left: 12px; right: 12px; }
#rd-box { opacity: 0; }
"""
escribir_t("t03_instalar", cuerpo, CSS)
