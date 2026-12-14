# 07 · Paso 3: Claude Code en la carpeta instala y corre el proyecto. Comandos y salidas reales de esta instalación:
# lee el README → ./instalar.sh --completo falla (Docker sin redes) → reintenta con --subred → reinicia web (502 de nginx)
# → node scripts/datos-demo.mjs → panel listo. Salidas acortadas; textos de Claude escritos a partir de lo que pasó.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

PEDIDO = "instálalo y córrelo, con datos de prueba"
B = (usuario("u1", [PEDIDO])
     + herramienta("r1", "Read", "README.md", ["Read 210 lines"])
     + claude_texto("x1", f"Solo pide Docker con Compose v2 y openssl. Corro el instalador con el perfil completo: CRM, agente de IA, Chatwoot y Evolution.")
     + herramienta("b1", "Bash", "./instalar.sh --completo", [
         '<span class="t-err">failed to create network bizzgrowth-crm_default: Error response from daemon: all predefined</span>',
         '<span class="t-err" id="e-2">address pools have been fully subnetted</span>',
         '<span class="t-err">Docker se quedó sin rangos de red libres. Fija una subred propia y vuelve a correr el instalador.</span>',
         '<span class="t-err">ERROR: docker compose no pudo levantar la plataforma.</span>'])
     + claude_texto("x2", "Docker no tiene rangos de red libres. Le doy al proyecto una subred propia que no choque con las que ya existen y lo vuelvo a correr.")
     + herramienta("b2", "Bash", f'./instalar.sh --completo --subred <span class="hl-a">172.30.240.0/24</span>', [
         "<b>Bizzgrowth CRM está en marcha</b>", "Panel:     http://localhost:3000", "Chatwoot:  http://localhost:3010"],
         mas="… +36 lines (ctrl+o to expand)")
     + herramienta("b3", "Bash", "docker compose restart web", ["Container bizzgrowth-crm-web-1  Started"])
     + herramienta("b4", "Bash", "node scripts/datos-demo.mjs", ["8 servicios · 15 leads repartidos en 5 etapas · 10 clientes · 10 citas",
                                                                   '<span class="t-ok">Listo: datos de demostración creados.</span>'])
     + bloque("x3", tl_("") + w('<span class="dot ok">⏺</span> Listo: el CRM está corriendo con datos de prueba.', 2)
              + w(f'  - <b>Panel:</b> <span class="fin-ok" id="url-ok">http://localhost:3000</span> · usuario {dato("owner@crm.local")}; la contraseña está en {dato("SEED_OWNER_PASSWORD")} de {dato(".env")}', 4)
              + w(f'  - <b>Chatwoot:</b> http://localhost:3010', 4)))
TRANS = cc_panel(B, zsh=True)
README = open(os.path.join(REPO, "README.md"), encoding="utf-8").read().splitlines()
TABS = tab("tb-rd", "README.md") + TABS_R
VS = armar_vs(arbol_repo(extra=[("f", ".env")], sel="README.md"), editor_md("rd", "README.md", README), TABS, TRANS, modo="cerrado")
VS = VS.replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
cuerpo = escena("s", 0, duracion("07_instalar", 0.9, 1.4), pantalla("cam",
    menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA, hora="19:42") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + titulo("tt", "PASO 3", "Instálalo con Claude Code"))
CSS = """
#x-_env { display: none; }
.hl-a { background: rgba(63,143,107,.18); }
.fin-ok { background: rgba(63,143,107,.0); transition: none; }
"""
escribir_escena("07_instalar", cuerpo, CSS, cola=0.9, voz0=1.4)
