# 10 · Conectar: el pedido (WhatsApp por QR o API oficial de Meta, y la clave del modelo) → el panel: WhatsApp y
# conexiones (las dos formas) e IA › Proveedores y claves → Claude recuerda empezar sobre una base limpia.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cc_ab import *  # noqa: F403
from marcas import *  # noqa: F403

P1 = ("Conecta el WhatsApp del estudio, por código QR o con la API oficial de Meta, y activa el modelo de IA con "
      "nuestra clave")
B = (HIST_INSTALA
     + usuario("u1", [P1])
     + herramienta("r1", "Read", "README.md", ["Read 142 lines"])
     + bloque("x1", tl_("") + w('<span class="dot ok">⏺</span> Antes de conectar el número real hay que empezar sobre una '
                                '<b id="x1-b">base limpia, sin el estudio de ejemplo</b>: trae teléfonos inventados y los '
                                'recordatorios saldrían a esos números.', 2)
              + tl_("") + w('  1. Reinstalo con la base vacía y cargo solo lo de Restrepo: etapas, servicios, horarios y la asistente, sin clientes de ejemplo.', 2)
              + w('  2. WhatsApp: en <b>WhatsApp y conexiones</b> escaneas el código QR con el teléfono del estudio, o pegas el '
                  'token y el ID del número de la API oficial de Meta.', 2)
              + w('  3. Modelo de IA: tu clave va en <span class="icode">.env</span> como <b>DEEPSEEK_API_KEY</b> y recreo '
                  '<span class="icode">llm</span> y <span class="icode">agente</span>.', 2)
              + tl_("") + w('  ¿Sigo con la base limpia?', 2)))
VS, _ = vs_cc(B, P1)
capas = (capa("c0", "restrepo/conexiones_alto.png", alto=alto_de("restrepo/conexiones_alto.png"),
              extra=resalte("hq", *MR["con_qr"]) + resalte("hm", *MR["con_meta"]), fijo="restrepo/conexiones.png", lado=LADO_R, barra=BARRA_R)
         + capa("c1", "restrepo/ia_claves_alto.png", oculto=True, alto=alto_de("restrepo/ia_claves_alto.png"),
                extra=resalte("hk", *MR["claves"]), fijo="restrepo/ia_claves.png", lado=LADO_R, barra=BARRA_R))
cuerpo = escena("s", 0, dur_de("10_whatsapp"), pantalla("cam",
    f'<div id="mb-v">{menubar("mv", "Code", VSCODE_MENUS, fecha=FECHA_T, hora="9:16")}</div>'
    + f'<div id="mb-s" style="opacity:0">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA_T, hora="9:16")}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>'
    + f'<div class="app" id="a-sf" style="opacity:0">{safari("sf", "localhost:3000/panel/conexiones", capas, favicon=FAV_RC)}</div>'
    + CURSOR("cur")))
escribir_t("10_whatsapp", cuerpo, CSS_CC + "#x1-b{background:transparent;transition:none}")
