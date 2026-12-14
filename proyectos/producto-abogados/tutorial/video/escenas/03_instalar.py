# 03 · VS Code a pantalla completa: se abre la terminal integrada, arranca Claude Code, el pedido de la voz; lee el README
# y el guion de la demo, el instalador construye las imágenes y falla al crear la red de Docker (pasó de verdad en este
# equipo), lo resuelve con --subred, carga el estudio de ejemplo y su asistente y entrega direcciones y dónde están las
# contraseñas (sin mostrarlas). Comandos y salidas reales de instalar.sh y de los scripts del repo (acortadas).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

PEDIDO = ("Instala este proyecto con Docker, con el estudio de ejemplo, su asistente y el simulador de WhatsApp. "
          "Luego dime cómo entro")
OK = '<span style="color:#3fa96b">✔</span>'
B = (usuario("u1", [PEDIDO])
     + herramienta("r1", "Read", "README.md", ["Read 142 lines"])
     + herramienta("r2", "Read", "docs/guion-demo.md", ["Read 52 lines"])
     + claude_texto("x1", "Requisitos: Docker con Compose v2 y openssl. Instalo el perfil completo con el simulador de "
                    "WhatsApp y después cargo el estudio de ejemplo y su asistente.")
     + herramienta("b1", "Bash", "./instalar.sh --completo --simulador", [
         f"{OK} api      Built", f"{OK} web      Built", f"{OK} agente   Built", f"{OK} meta-simulador  Built",
         '<span class="t-err">failed to create network abogados_default: Error response from daemon:</span>',
         '<span class="t-err">all predefined address pools have been fully subnetted</span>'])
     + claude_texto("x2", "Docker se quedó sin rangos de red libres. Le doy al proyecto una subred propia y vuelvo a correr el instalador.")
     + herramienta("b2", "Bash", "./instalar.sh --completo --simulador --subred 10.86.0.0/24", [
         "<b>Bizzgrowth CRM está en marcha</b>"])
     + herramienta("b3", "Bash", "node scripts/datos-vega.mjs && node scripts/ia-vega.mjs && node scripts/sincronizar-ia.mjs", [
         "Equipo… Abogados… Servicios… Pipeline… Clientes… Consultas de la semana… Honorarios… Listo.",
         "Datos del negocio… Comportamiento… Conocimiento… Publicar… Listo.", "200 el agente ve Vega &amp; Andrade"])
     + bloque("x3", tl_("") + w('<span class="dot ok">⏺</span> Listo: Bizzgrowth Abogados está corriendo con el estudio de ejemplo, '
                                '<b>Vega &amp; Andrade Abogados</b>, y su asistente Inés.', 2)
              + tl_("") + tl_('  Panel del estudio:        <span class="icode">http://localhost:3000</span>', "", "x3-a")
              + tl_('  Bandeja del equipo:       <span class="icode">http://localhost:3010</span>   (Chatwoot)', "", "x3-b")
              + tl_('  Simulador de WhatsApp:    <span class="icode">http://localhost:4301</span>', "", "x3-c")
              + tl_("") + w('  Usuarios y contraseñas en <span class="icode">.env</span>: <b>SEED_OWNER_EMAIL</b> y <b>SEED_OWNER_PASSWORD</b> '
                                '(panel), <b>CHATWOOT_ADMIN_PASSWORD</b> y <b>SIMULADOR_CLAVE</b>.', 2, "", "x3-d")))
TRANS = cc_panel(B, zsh=True, prompt=PEDIDO, ruta="~/bizzgrowth-abogados").replace("bizzgrowth-crm %", "bizzgrowth-abogados %")
TABS = tab("tb-rd", "README.md") + TABS_R
VS = vs_ab(arbol_ab(sel="README.md"), editor_md("rd", "README.md", readme_ab()), TABS, TRANS, modo="cerrado")
cuerpo = escena("s", 0, dur_de("03_instalar"), pantalla("cam",
    menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="9:03") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur")))
CSS = """
#v-term { zoom: 1.15; padding: 4px 12px; }
#v-term .w { width: auto !important; }
#flow { left: 12px; right: 12px; }
"""
escribir_t("03_instalar", cuerpo, CSS)
