# 07 · Enseñarle al agente: Safari (Tallas y colores ya con el calzado y sus pares) → VS Code: el pedido de la voz a Claude Code.
# Lo que hace Claude (scripts/ia-rivera.mjs, real) sale al inicio de la 08, que sigue en la misma sesión.
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marca_comun import *  # noqa: F403

P2 = ("Enséñale al agente cómo es Calzado Rivera: las políticas de cambio, los tiempos de envío por ciudad y cómo "
      "recomendar la talla (horma y centímetros por talla). La asistente se llama Lina")
P1 = ("Carga el catálogo de @datos-rivera/catalogo-calzado-rivera.xlsx: crea cada referencia con su precio y sus "
      "existencias por talla y color, con las fotos de datos-rivera/fotos")
HIST = (usuario("u0", [P1], oculto=False)
        + hecho("Write", "scripts/datos-rivera.mjs", [f"Wrote {LINEAS_DATOS} lines to scripts/datos-rivera.mjs"])
        + hecho("Bash", "node scripts/datos-rivera.mjs", ["Listo: Calzado Rivera cargada."])
        + bloque("x0", tl_("") + w(f'<span class="dot ok">⏺</span> Listo: <b>12 referencias</b> y <b>168 variantes</b> (talla × color) con sus pares en bodega, fotos, clientes y pedidos de ejemplo. Los Tenis Blancos Clásicos en talla 40 tienen {TBC40} pares.', 2), oculto=False))


def panel_agente(extra=""):
    return cc_panel(HIST + usuario("u1", [P2]) + extra, prompt=P2)


def vs_agente(extra=""):
    TABS = tab("tb-lg", "logo-calzado-rivera.svg", icono='<i class="ic-svg">◇</i>', prev=False) + TABS_R
    return vs_marca(panel_agente(extra), '<div class="img-pv"><img src="assets/logo-calzado-rivera.svg" alt=""/></div>', TABS, None, modo="max")


if __name__ == "__main__":
    POS = json.load(open(os.path.join(RAIZ, "capturas", "rivera", "posiciones.json")))
    capas = cap3("r1", "rivera/tallas.png", extra=resalte("hl-existencias", *POS["hl-existencias"]))
    cuerpo = escena("s", 0, duracion3("t07_agente"), pantalla("cam",
        f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:21")}</div>'
        + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:21")}</div>'
        + f'<div class="app" id="sf-app">{safari("sf", "localhost", capas, favicon=FAV_RIVERA)}</div>'
        + f'<div class="app" id="a-vs" style="opacity:0">{vs_agente()}</div>' + CURSOR("cur"))
        + rotulo("rot", "Paso 6 · Enseñarle al agente"))
    escribir3("t07_agente", cuerpo, CSS_MARCA)
