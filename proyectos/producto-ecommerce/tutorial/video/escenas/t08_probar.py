# 08 · Probarlo: VS Code (Claude termina lo de la 07: escribe y corre scripts/ia-rivera.mjs, salida real) → Safari: la
# IA de Calzado Rivera › Probar y revisar → la pregunta de la voz escrita palabra a palabra (capturas reales del campo) →
# Enviar → la respuesta de Lina con la traza: consultar_stock con el stock real de la talla 40.
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t07_agente import *  # noqa: F403

POS = json.load(open(os.path.join(RAIZ, "capturas", "rivera", "posiciones.json")))
LOG = [l.strip() for l in open(os.path.join(RAIZ, "..", "registro", "ia_rivera.log")) if l.strip() and not l.startswith("Conectando")]
EXTRA = (herramienta("w2", "Write", "scripts/ia-rivera.mjs", [f"Wrote {LINEAS_IA} lines to scripts/ia-rivera.mjs"])
         + herramienta("b2", "Bash", "node scripts/ia-rivera.mjs", [H.escape(l) for l in LOG])
         + claude_texto("x2", "Listo: <b>Lina</b> ya conoce Calzado Rivera: cambios y devoluciones, envíos por ciudad y la guía de "
                        "tallas en centímetros. Pruébala en <b>Inteligencia artificial › Probar y revisar</b>."))
R = "rivera/"
FIJO = dict(fijo=R + "probar_vacio.png", lado=369, barra=75)
PAL_P = ["¿Tienen", "los", "tenis", "blancos", "en", "talla", "cuarenta?"]
capas = (cap3("c0", R + "ia.png")
         + capa("c1", R + "probar_vacio_alto.png", oculto=True, **FIJO)
         + "".join(capa(f"p{i + 1}", R + f"probar_p{i + 1}_alto.png", oculto=True, **FIJO) for i in range(len(PAL_P)))
         + capa("c9", R + "probar_resp_alto.png", oculto=True, extra=resalte("hl-stock", *POS["hl-stock"]) + resalte("hl-resp", *POS["hl-resp"]), **FIJO))
if __name__ == "__main__":
    cuerpo = escena("s", 0, duracion3("t08_probar"), pantalla("cam",
        f'<div id="mb-s" style="opacity:0">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:24")}</div>'
        + f'<div id="mb-v">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:24")}</div>'
        + f'<div class="app" id="sf-app" style="opacity:0">{safari("sf", "localhost", capas, favicon=FAV_RIVERA)}</div>'
        + f'<div class="app" id="a-vs">{vs_agente(EXTRA)}</div>' + CURSOR("cur"))
        + rotulo("rot", "Paso 7 · Probarlo antes de conectarlo")) + f"<script>const POS = {json.dumps(POS)}; const NP = {len(PAL_P)};</script>"
    escribir3("t08_probar", cuerpo, CSS_MARCA + "#rot { left: 482px; }")
