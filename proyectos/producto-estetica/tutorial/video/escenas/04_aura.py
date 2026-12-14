# T04 · «Entramos»: desde el resumen de Claude Code (⌘clic en la dirección del panel) a Safari: la entrada de Aura con el
# correo ya puesto, Entrar, y el Inicio (diseño nuevo). Resaltes en las citas de hoy, las señas por validar y los
# seguimientos de paquete, cada uno en su palabra. Sin zoom: la barra lateral nunca se corta.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vs_claude import *  # noqa: F403

FAV_AURA = '<img src="assets/fav-aura.svg" style="width:14px;height:14px" alt=""/>'
hist = ya_hecho(M03["B"]).replace('<span class="url">http://localhost:3000</span>', '<span class="url" id="url-panel">http://localhost:3000</span>', 1)
TRANS = cc_panel(hist, prompt="")
README = open(os.path.join(REPO, "README.md"), encoding="utf-8").read().splitlines()
VS = armar_vs(arbol_repo(sel="README.md"), editor_md("rd", "README.md", README), tab("tb-rd", "README.md") + TABS_R, TRANS, modo="rest")
VS = VS.replace("<span>ai-challenge</span>", "<span>bizzgrowth-estetica</span>").replace(f'id="v-panel" style="height:{PANEL_H}px"', 'id="v-panel" style="height:560px"', 1)
# en capturas (lógicos): subtítulo con el nombre, tarjetas «Citas de hoy», «Señas pendientes», «Seguimientos para hoy»
c = lambda k: cj("04", k)  # noqa: E731
HL = resalte("h0", *c("h0")) + resalte("h1", *c("h1")) + resalte("h2", *c("h2")) + resalte("h3", *c("h3"))
capas = (cap3("c0", "aura3/01_entrar_lleno.png", extra=caja("btn0", *c("btn0")))
         + cap3("c1", "aura3/inicio.png", oculto=True, extra=HL))
cuerpo = escena("s", 0, duracion("04_aura"), pantalla("cam",
    f'<div id="mb-v">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:14")}</div>'
    + f'<div id="mb-s" style="opacity:0">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:14")}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>'
    + f'<div class="app" id="sf-app" style="opacity:0">{safari("sf", "localhost", capas, favicon=FAV_AURA)}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 4 · La clínica de ejemplo"))
escribir3("04_aura", cuerpo, CSS_VS + ".fx{position:absolute;opacity:0}")
