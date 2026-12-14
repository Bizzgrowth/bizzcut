# 04 · VS Code con la carpeta del proyecto → terminal integrada → claude → "instálalo y ponlo a funcionar" → lee el README,
# revisa Node y Docker, crea los .env, docker compose up, datos de ejemplo → dónde abrirlo. Un plano continuo, sin zoom:
# vista natural (README arriba, terminal abajo a media altura, 21 px reales); cuando la salida llena el panel, clic en
# maximizar. Salidas de la instalación real de
# este clon (proyecto de compose arm-tutorial, puertos +100: 5280, 8126).
from v3 import *  # noqa: F403
from vs import *  # noqa: F403
T = "04_instalar"
DUR = voz(T, 0)
ASK = "Instálalo y ponlo a funcionar en local con datos de ejemplo"
PR = '<span class="gr">dayanne@MacBook-Pro bizzgrowth-arm %</span> '
TRANS = (tl_(f'{PR}<span class="tw" id="t-cl">claude</span>', "", "t-sh")
         + '<div class="h" id="g-ban">' + banner() + '</div>'
         + tl_(f'<span class="umsg" id="t-umsg">❯ {ASK}</span>', "h", "t-u")
         + herramienta("g-rd", "Read", "README.md", [f"{G}Read 204 lines</span>"], "d-rd")
         + herramienta("g-v", "Bash", "node -v &amp;&amp; docker compose version", ["v24.21.0", "Docker Compose version 2.40.3"], "d-v")
         + herramienta("g-env", "Bash", "npm run setup:env", ["+ infra/docker/.env  (contraseñas aleatorias)", "+ apps/api/.env",
                                                            "+ apps/ai/.env", "+ apps/web/.env"], "d-env")
         + herramienta("g-up", "Bash", "docker compose -f infra/docker/compose.dev.yaml up -d --build",
                       ["Container arm-tutorial-db-1   Healthy", "Container arm-tutorial-api-1  Healthy", "Container arm-tutorial-web-1  Started"], "d-up")
         + herramienta("g-sd", "Bash", "npm run dev:seed", ["[seed] tenant andina-propiedades (38d5b822-1226-53c3-a761-5d63e9d3059a)", "[seed] tenant caribe-hogar (5d6261ca-bcfc-51bf-b30a-006567f736ad)"], "d-sd")
         + '<div class="h" id="g-ans">' + tl_("")
         + tl_('● Listo. <b>Bizzgrowth ARM</b> ya está corriendo en local:', "", "a-0")
         + tl_(f'  - <b>Portal y panel:</b> <span class="icode">http://localhost:5280</span>', "", "a-1")
         + tl_(f'  - <b>Usuario demo:</b> admin@andina-propiedades.test', "", "a-2")
         + '</div>'
         + f'<div class="h" id="t-spin">{tl_("")}{tl_(spinner("sp", "Installing… <span class=gr>(esc to interrupt)</span>"))}</div>'
         + '<div class="h" id="t-inw">' + tl_("")
         + input_box(f'❯ <span class="tw" id="t-ask">{ASK}</span><span class="caret"></span>', "t-in") + '</div>')
TERM = f'<div id="t-scr" style="flex:none">{TRANS}</div><div style="flex:1 1 0"></div>'
README = open("../repo/README.md", encoding="utf-8").read().splitlines()[:40]
VS = vscode("v", arbol(sel="README.md"), editor_texto("rd", [], "README.md", README), tab("tb", "README.md"), panel_html=TERM,
            panel_h=390, title="bizzgrowth-arm").replace("<em>zsh</em>", "<em>claude</em>")
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora="7:44 p. m.") + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + rotulo("r3", 3, "Instalar con Claude Code"))
escribir_v3("04_instalar", T, cuerpo, css=CSS_VS + CSS_CC + "#v-panel { display: none; }")
