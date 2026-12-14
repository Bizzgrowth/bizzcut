# 11 · Resultado: antes/después (capturas reales: marca Bizzgrowth → Faro), la asistente Luz publicada, y lo único que falta
# para que responda de verdad: la clave del proveedor en .env (líneas reales 72–86 del .env, todas sin secretos).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

ENV = open(os.path.join(REPO, ".env"), encoding="utf-8").read().splitlines()[71:86]
assert ENV[2] == "DEEPSEEK_API_KEY=" and not any("MASTER" in l for l in ENV)
filas = ""
for k, l in enumerate(ENV):
    n = 72 + k
    if l.startswith("#"):
        h = f'<span class="e-c">{H.escape(l)}</span>'
    elif "=" in l:
        a, b = l.split("=", 1)
        h = f'<span class="e-k">{H.escape(a)}</span>=<span class="e-v">{H.escape(b)}</span>'
        if n == 74:
            h += '<span class="ecaret" id="ek"></span>'
    else:
        h = H.escape(l)
    filas += f'<div class="ml" id="ev-l{n}"><span class="n">{n}</span><span class="t">{h or " "}</span></div>'
EDITOR = (f'<div class="ed2" id="ev"><div class="bc"><span class="bc-f"><i class="ic-g ci">&#x{CI.get("gear", "eb51")};</i>.env</span></div>'
          f'<div class="ed-view"><div class="mdc" style="--wch:110ch;top:8px"><div class="fbox" id="ev-box"></div>{filas}</div></div></div>')
TABS = tab("tb-env", ".env", icono='<i class="ci ic-g">&#xeb51;</i>', prev=False) + TABS_R
VS = armar_vs(arbol_repo(extra=[("f", ".env")], sel=".env"), EDITOR, TABS, modo="sin").replace("<span>ai-challenge</span>", "<span>bizzgrowth-crm</span>")
capas = (capa("c1", "antes_00_entrar.png")
         + capa("c2", "despues_00_entrar.png", extra=caja("r1", 66, 160, 168, 86) + caja("r2", 846, 482, 490, 64))
         + capa("c3", "despues_05_ia.png", oculto=True, extra=caja("r3", 596, 424, 442, 48) + caja("r4", 596, 516, 442, 132)))
ETQ = '<div class="etq" id="et1">Antes</div><div class="etq dsp" id="et2">Después</div><div class="corte" id="corte"></div>'
cuerpo = escena("s", 0, duracion("11_resultado"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora="20:09")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA, hora="20:09")}</div>'
    + f'<div class="app" id="a-sf">{safari("sf", "localhost", capas, favicon=FAV_FARO)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur")) + ETQ)
CSS = """
#c2 { clip-path: inset(0 0 0 100%); }
.e-c { color: #008000; } .e-k { color: #0451a5; } .e-v { color: #a31515; }
.ecaret { display: inline-block; width: 2px; height: 15px; background: #000; vertical-align: -3px; opacity: 0; }
.etq { position: absolute; top: 150px; padding: 10px 26px; border-radius: 999px; background: #fff; font: 800 30px var(--font); color: var(--ink);
       box-shadow: 0 10px 30px rgba(30,34,41,.14); opacity: 0; z-index: 50; }
#et1 { left: 70px; } #et2 { right: 70px; background: #0f6e63; color: #fff; }
.corte { position: absolute; top: 0; bottom: 0; width: 4px; margin-left: -2px; background: #fff; box-shadow: 0 0 18px rgba(0,0,0,.25); left: 1920px; z-index: 45; }
"""
escribir_escena("11_resultado", cuerpo, CSS)
