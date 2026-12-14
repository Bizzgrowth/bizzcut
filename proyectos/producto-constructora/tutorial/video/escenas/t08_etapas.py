# 08 · Las etapas de venta. Claude termina la marca (resultado del pedido anterior) mientras se escribe el pedido de las
# etapas, cada etapa al decirla; Claude las crea con scripts/medina/configurar.mjs y en Safari aparece el panel ya de
# Pinturas Medina: el pipeline «Pintura» con sus etapas y, en «Presupuesto enviado», sus recordatorios de seguimiento.
from sesion import *  # noqa: F403

TABS = (tab("tb-tx", "precios-pinturas-medina.txt", icono=IC_TXT, activa=False)
        + tab("tb-svg", "isotipo.svg", icono=f'<i class="ci ic-svg">&#x{CI.get("file-media", CI.get("file", "eb60"))};</i>', activa=True) + TABS_R)
ED = editor_md("tx", "precios-pinturas-medina.txt", PRECIOS_TXT, 96) + vista_imagen("ip", "assets/favicon_medina.svg", "marca-medina › isotipo.svg", oculto=False)
TRANS = flujo(["instalar", "precios"], ["marca", "etapas"], "etapas")
VS = vs_c(arbol_marca(sel="isotipo.svg", abierta=True), ED, TABS, TRANS, modo="rest").replace("{ } Markdown", "SVG")

# el pedido en tramos: cada etapa se escribe cuando la voz la nombra
P = PEDIDOS["etapas"]
CORTES = [P.index("contacto"), P.index("visita"), P.index("presupuesto"), P.index("aprobado"), P.index("en ejecución"), P.index(" Al enviar")]
viejo = f'<span class="tw" id="tw-p">{H.escape(P)}</span>'
assert viejo in VS
trozos, a = [], 0
for c in CORTES + [len(P)]:
    trozos.append(P[a:c]); a = c
VS = VS.replace(viejo, "".join(f'<span class="tw" id="tw-p{i}">{H.escape(x)}</span>' for i, x in enumerate(trozos)))

S = 250   # scroll lógico del tablero en Safari (columnas a la vista)
PIPE_HL = hl("hp1", 400, 666, 1136, 120)
capas = (cap3("c1", "m/pipeline_alto.png", extra=PIPE_HL, fijo="m/pipeline.png")
         + cap3("c2", "m/reglas.png", oculto=True) + cap3("c3", "m/reglas_b.png", oculto=True))
cuerpo = escena("s", 0, duracion_t("t08_etapas"), pantalla("cam",
    f'<div id="mb-v">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="15:46")}</div>'
    + f'<div id="mb-s" style="opacity:0">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA_T, hora="15:46")}</div>'
    + f'<div class="app" id="sf-app" style="opacity:0">{safari("sf", "localhost", capas, favicon=FAV_M)}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 6 · Etapas y seguimiento"))
escribir_t("t08_etapas", cuerpo, CSS_SES + CSS_IMG + "#tx .mdc { font-size: 15.5px; line-height: 23px; }"
           )
S_JS = S
