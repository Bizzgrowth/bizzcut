import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 07 · Lo que entregó el equipo (bloque 7 del guion, 07:30–09:00) · 11:55, mientras el revisor trabaja (sigue en 08).
# 1 Landing: explorador → clic derecho en entrega/web/index.html → Reveal in Finder → Finder en web/ → doble clic →
#   Safari con la captura real (assets/landing-aldaba-v1.png, la versión ANTES de corregir) ya pintada: portada (botones
#   Reservar y WhatsApp) → habitaciones y tarifas (recuadro en los tres precios) → qué incluye → políticas → contacto
#   (recuadro en el WhatsApp de recepción y en el botón flotante, que queda fijo en la ventana).
# 2 Vuelta a VS Code → clic derecho en calendario_diciembre.md → Open Preview (el panel se restaura) → se cierra el panel →
#   captura real de la vista previa (calendario-instagram-v1.png): "Resumen del mes" (tabla) → publicación 1 con su copy.
# 3 Clic derecho en guia_respuestas_recepcion.md → Open Preview → guia-whatsapp-v1.png: "Reglas de oro" → plantilla 3.2.
# 4 Cierre: el explorador con los tres entregables (recuadro suave) junto a la guía.
# Todas las coordenadas de las capturas están medidas sobre las imágenes (px lógicos = px / 2).
import runpy

_C = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "04_proyecto.py"), run_name="d5_comun")
globals().update({k: v for k, v in _C.items() if not k.startswith("__")})

DUR = 66
HORA = "11:55"
URL = "file:///Users/dayanne/Documents/ai-challenge/entrega/web/index.html"
IMG_L = "assets/landing-aldaba-v1.png"        # 1536 x 3067 lógicos
IMG_CAL = "assets/calendario-instagram-v1.png"
IMG_GU = "assets/guia-whatsapp-v1.png"

# ---------------------------------------------------------------- transcript: lo que había al terminar 06 + el revisor trabajando
REV_ID, REV_D, REV_P, REV_H = REV
REV_ROW = agente(REV_ID, REV_D, REV_P, REV_H, oculto=False)
TRANS = ('<div id="flow">' + banner() + usuario("u1", PEDIDO, oculto=False) + LEE_HECHO + plan(oculto=False)
         + usuario("u2", [DALE], oculto=False) + equipo(final=True) + listos(oculto=False) + REV_ROW
         + spin_block(["Orchestrating…"]).replace('class="h" id="t-spin"', 'id="t-spin"') + entrada("") + '</div>')

# ---------------------------------------------------------------- editor: brief (de 05) + vistas previas
CAJAS_CAL = [("cal-a", 318, 1095, 900, 529), ("cal-b", 318, 2300, 900, 529),          # paradas (encuadres exactos)
             ("cal-r1", 322, 1212, 892, 42), ("cal-cp", 322, 2452, 892, 152)]           # recuadros: fila 1 · copy de la publicación 1
CAJAS_GU = [("gu-a", 318, 570, 900, 529), ("gu-b", 318, 1820, 900, 529),
            ("gu-rg", 322, 588, 892, 226), ("gu-tp", 322, 1922, 892, 280)]              # Reglas de oro · plantilla de precios
EDITOR = ('<div class="ed-stack">'
          f'<div id="w-br">{editor_md("br", "brief_hotel.md", BRIEF)}</div>'
          f'<div class="h" id="w-cal">{preview_md("pv-cal", IMG_CAL, CAJAS_CAL)}</div>'
          f'<div class="h" id="w-gu">{preview_md("pv-gu", IMG_GU, CAJAS_GU)}</div></div>')
PV_IC = ci("preview", "ic-pv")
TABS = (tab("tb-br", "brief_hotel.md") + tab("tb-cal", "Preview calendario_diciembre.md", PV_IC, oculto=True)
        + tab("tb-gu", "Preview guia_respuestas_recepcion.md", PV_IC, oculto=True) + TABS_R)
ARBOL = arbol(TODO, abierta=True).replace('<div class="ex-tree">', '<div class="ex-tree"><div class="fbox ok" id="exbox"></div>', 1)
VS = armar_vs(ARBOL, EDITOR, TABS, TRANS, modo="max")

# ---------------------------------------------------------------- Finder en entrega/web
FINDER = finder("fd", "web", "", finder_iconos("fd-v", [("fd-idx", HTML_DOC, "index.html"), ("fd-css", CSS_DOC, "styles.css")])).replace(
    '<span class="fd-r">', f'<span class="fd-r">{FD_BOTONES}', 1)

# ---------------------------------------------------------------- Safari: la landing real, paradas y recuadros
PARADAS = [("st-1", 0, 640), ("st-2", 602, 1242), ("st-3", 1400, 2040), ("st-4", 1942, 2582), ("st-5", 2427, 3067)]
FOCOS = [("f-btn", 208, 458, 404, 68),        # Reservar · Escríbenos por WhatsApp
         ("f-pre", 226, 1068, 1090, 72),      # $480.000 · $620.000 · $890.000 por noche (la suite baja una línea)
         ("f-con", 208, 2706, 320, 54)]       # WhatsApp de recepción +57 300 555 0142


def caja(cid, l, t, w_, h_, cls):
    return f'<div class="{cls}" id="{cid}" style="left:{l}px;top:{t}px;width:{w_}px;height:{h_}px"></div>'


PAG = (f'<div id="lp" class="lp"><img src="{IMG_L}" alt=""/>'
       '<div class="tapa"></div>'                                   # el botón flotante de la captura se tapa: va fijo en la ventana
       + "".join(caja(i, 198, a, 1140, b - a, "hot") for i, a, b in PARADAS)
       + "".join(caja(i, l, t, w_, h_, "foco") for i, l, t, w_, h_ in FOCOS) + '</div>'
       '<div class="fab" id="fab"></div><div class="fab-ring" id="fab-ring"></div>')
SAFARI = safari("sf", URL, PAG)

cuerpo = escena("s", 0, DUR, pantalla("cam",
    f'<div id="mb-c">{menubar("mc", "Code", VSCODE_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-vs">{VS}</div>'
    + macmenu("ctx", 0, CTX_ARCHIVO) + macmenu("ctxm", 0, CTX_MD)
    + f'<div id="mb-f">{menubar("mf", "Finder", FINDER_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-fd">{FINDER}</div>'
    + f'<div id="mb-s">{menubar("ms", "Safari", SAFARI_MENUS, fecha=FECHA, hora=HORA)}</div>'
    + f'<div class="app" id="a-sf">{SAFARI}</div>'
    + CURSOR("cur")))

CSS = CSS_COMUN + """
#u1, #plan, #u2, #t-ok { display: block; }
.ex-tree { position: relative; }
#exbox { border-radius: 4px; }
.lp { position: absolute; left: 0; top: 0; width: 1536px; }
.lp img { width: 1536px; display: block; }
.tapa { position: absolute; left: 1436px; top: 690px; width: 100px; height: 110px; background: rgb(247,240,227); }
.hot { position: absolute; }
.foco { position: absolute; border: 2px solid #d9653b; background: rgba(217,101,59,.08); border-radius: 8px; opacity: 0; }
.fab { position: absolute; right: 16px; bottom: 16px; width: 56px; height: 56px; border-radius: 50%;
       background: url(assets/landing-aldaba-v1.png) no-repeat; background-size: 1536px auto; background-position: -1464.5px -716px;
       box-shadow: 0 6px 16px rgba(0,0,0,.18); }
.fab-ring { position: absolute; right: 8px; bottom: 8px; width: 68px; height: 68px; border-radius: 50%; border: 3px solid #d9653b;
            background: rgba(217,101,59,.08); opacity: 0; }
#a-sf .sf-addr { width: 640px; margin-left: -320px; font-size: 12px; }
"""
escribir("07_entregables", DUR, cuerpo, css_extra=CSS)
