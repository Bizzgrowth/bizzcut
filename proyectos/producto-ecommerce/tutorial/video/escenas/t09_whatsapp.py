# 09 · WhatsApp y el modelo: Probar (la respuesta de Lina, como acabó la 08) → VS Code: el pedido de la voz; Claude enciende
# los números por QR y los oficiales de Meta y deja la clave del modelo en .env (enmascarada: nunca se ve) → Chatwoot ›
# Números por QR con el código real de Evolution para escanear con el WhatsApp de la tienda (base limpia).
import os, sys, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t08_probar import EXTRA, POS, FIJO, P2, HIST  # noqa: F401
from marca_comun import *  # noqa: F403

P3 = ("Conecta nuestro número de WhatsApp por código QR y deja lista la API oficial de Meta. Activa el modelo de IA con "
      "esta clave de DeepSeek: sk-••••••••••••••••")
CAMBIOS = [(".env", [("+", "CRM_NUMEROS_QR=encendido"), ("+", "CRM_NUMEROS_OFICIALES=encendido"),
                     ("+", "DEEPSEEK_API_KEY=sk-•••••••••••• (oculta)"), ("+", "AGENTE_CEREBRO=herramientas")])]


def dif_env(lineas):
    return "".join(tl_(f'      <span class="dif-a"> {s} {H.escape(tx)} </span>') for s, tx in lineas)


B = (HIST + usuario("u1", [P2], oculto=False) + EXTRA + usuario("u3", [P3])
     + (f'<div class="h" id="e1">' + tl_("") + tl_('<span class="dot run" id="e1-d">⏺</span> <b>Update</b>(.env)')
        + '<div class="h" id="e1-r">' + tl_('  <span class="gr">⎿</span>  Updated <b>.env</b> with 4 additions') + dif_env(CAMBIOS[0][1]) + '</div></div>')
     + herramienta("b1", "Bash", "docker compose --profile completo up -d --force-recreate llm agente api", ["Container calzado-rivera-api-1  Started", "Container calzado-rivera-agente-1  Started"])
     + claude_texto("x1", "Listo. En Chatwoot › <b>Números por QR</b> escaneas el código con el WhatsApp de la tienda; la API de Meta "
                    "queda en <b>Números oficiales</b>. Para vender de verdad, instálalo en una <b>base limpia</b>, sin la tienda de ejemplo."))
TRANS = cc_panel(B, prompt=P3)
TABS = tab("tb-lg", "logo-calzado-rivera.svg", icono='<i class="ic-svg">◇</i>', prev=False) + TABS_R
VS = vs_marca(TRANS, '<div class="img-pv"><img src="assets/logo-calzado-rivera.svg" alt=""/></div>', TABS, None, modo="max")
QR = json.load(open(os.path.join(RAIZ, "capturas", "rivera", "cw", "pos_qr.json")))["img"]
capas = (capa("c9", "rivera/probar_resp_alto.png", extra=resalte("hl-resp", *POS["hl-resp"]), **FIJO)
         + cap3("q0", "rivera/cw/cw_qr.png", oculto=True, extra=resalte("hl-qr", *[round(v * 1.25 + d, 1) for v, d in zip(QR, (-10, -10, 20, 20))])))
FAV = f'<span id="fvA">{FAV_RIVERA}</span><span id="fvD" style="display:none">{CW_FAV}</span>'
DOM = '<span id="dA">localhost</span><span id="dD" style="display:none">localhost:3010</span>'
cuerpo = escena("s", 0, duracion3("t09_whatsapp"), pantalla("cam",
    f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:26")}</div>'
    + f'<div id="mb-v" style="opacity:0">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA3, hora="9:26")}</div>'
    + f'<div class="app" id="sf-app">{safari("sf", DOM, capas, favicon=FAV)}</div>'
    + f'<div class="app" id="a-vs" style="opacity:0">{VS}</div>' + CURSOR("cur"))
    + rotulo("rot", "Paso 8 · WhatsApp y el modelo de IA")) + "<script>const DY = 300;</script>"
escribir3("t09_whatsapp", cuerpo, CSS_MARCA)
