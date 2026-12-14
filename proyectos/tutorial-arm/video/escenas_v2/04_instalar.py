# 04 · VS Code + Claude Code: abre la carpeta, ejecuta claude, "instálalo y córrelo" → lee el README → revisa Node y Docker → .env → compose up → seed →
# le dice dónde abrirlo y con qué usuario. Salidas reales de la instalación (terminal/0*.txt); se muestran los puertos y el
# nombre de proyecto por defecto del repo (en este equipo se usaron +100 y otro nombre, por un segundo proyecto en paralelo).
from vs import *  # noqa: F403
T, OFF = "04_instalar", 0
DUR = voz(T, OFF)
ASK = "Instálalo y córrelo en local con datos de ejemplo"
PR = '<span class="gr">dayanne@MacBook-Pro bizzgrowth-arm %</span> '
TRANS = (tl_(f'{PR}<span class="tw" id="t-cl">claude</span>', "", "t-sh")
         + '<div class="h" id="g-ban">' + banner() + '</div>'
         + tl_(f'<span class="umsg" id="t-umsg">❯ {ASK}</span>', "h", "t-u")
         + herramienta("g-rd", "Read", "README.md", [f"{G}Read 204 lines</span>"], "d-rd")
         + herramienta("g-v", "Bash", "node -v &amp;&amp; docker compose version", ["v24.21.0", "Docker Compose version 2.40.3"], "d-v")
         + herramienta("g-env", "Bash", "npm run setup:env", ["+ infra/docker/.env creado", "+ apps/api/.env creado",
                                                            "+ apps/ai/.env creado", "+ apps/web/.env creado"], "d-env")
         + herramienta("g-up", "Bash", "docker compose -f infra/docker/compose.dev.yaml up -d --build",
                       ["Container arm-tutorial-db-1  Healthy", "Container arm-tutorial-api-1  Healthy", "Container arm-tutorial-web-1  Started",
                        f"{G}… +296 lines (ctrl+o to expand)</span>"], "d-up")
         + herramienta("g-sd", "Bash", "npm run dev:seed", ["[seed] tenant ceiba-propiedades", "[seed] fotos de ejemplo copiadas a /data/storage/seed",
                                                           "[seed] listo (usuarios y contraseñas en src/db/seed/README.md)"], "d-sd")
         + '<div class="h" id="g-ans">' + tl_("")
         + tl_('● Listo. <b>Bizzgrowth ARM</b> ya está corriendo en local, con datos de ejemplo:', "", "a-0") + tl_("")
         + tl_(f'  - <b>Portal y panel:</b> <span class="icode">http://localhost:5280</span>', "", "a-1")
         + tl_(f'  - <b>Usuario demo:</b> admin@ceiba-propiedades.test {G}/</span> Admin123!Dev', "", "a-2")
         + tl_(f'  - <b>Correos de prueba:</b> <span class="icode">http://localhost:8126</span>', "", "a-3")
         + '</div>'
         + f'<div class="h" id="t-spin">{tl_("")}{tl_(spinner("sp", "Installing… <span class=gr>(esc to interrupt)</span>"))}</div>'
         + '<div class="h" id="t-inw">' + tl_("")
         + input_box(f'❯ <span class="tw" id="t-ask">{ASK}</span><span class="caret"></span>', "t-in") + '</div>')
TERM = f'<div class="scr" id="t-scr" style="display:flex">{TRANS}</div>'
README = open("../repo/README.md", encoding="utf-8").read().splitlines()[:40]
VS = vscode("v", arbol(sel="README.md"), editor_texto("rd", [], "README.md", README), tab("tb", "README.md"), panel_html=TERM, panel_h=210, title="bizzgrowth-arm").replace("<em>zsh</em>", "<em>claude</em>")
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora="7:44 p. m.") + f'<div class="app" id="a-vs">{VS}</div>')
    + titulo("tt", 3, "Instalar con Claude", ""))
escribir_escena("04_instalar", T, OFF, cuerpo, css=CSS_VS + """
#v .term { font-size: 18px; line-height: 23px; } #v .tr { min-height: 23px; } #v .caret { width: 10px; height: 20px; }
""")
