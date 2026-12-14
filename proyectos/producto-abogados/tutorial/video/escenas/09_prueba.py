# 09 · La prueba, como un cliente: el simulador de WhatsApp del proyecto (localhost:4301, capturas reales). Carla, clienta
# registrada, escribe «Hola, ¿cómo va mi declaración de renta?»; Clara responde con la etapa y la próxima fecha.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403
from marcas import *  # noqa: F403

S = MR.get("sim", {})
def fr(k):
    r = S["frases"][k]; x0 = min(a[0] for a in r); y0 = min(a[1] for a in r)
    x1 = max(a[0] + a[2] for a in r); y1 = max(a[1] + a[3] for a in r)
    return (x0 - 4, y0 - 3, x1 - x0 + 8, y1 - y0 + 6)
tx = S["texto"]
TIPEO = (f'<div id="tp" style="position:absolute;left:{tx[0]}px;top:{tx[1]}px;width:{tx[2]}px;height:{tx[3]}px;'
         f'display:flex;align-items:center;padding-left:{S.get("pad", 14)}px;font:{S.get("fs", 18)}px/1 Inter,system-ui,sans-serif;color:#111b21">'
         f'<span class="tw" id="tw-m">Hola, ¿cómo va mi declaración de renta?</span><span class="caret" id="tp-k"></span></div>'
         f'<div id="tp-tapa" style="position:absolute;left:{tx[0] + 2}px;top:{tx[1] + 2}px;width:{tx[2] - 4}px;height:{tx[3] - 4}px;background:#fff;border-radius:{S.get("rad", 8)}px"></div>')
capas = (cap3("c0", "restrepo/sim_chat.png", extra=TIPEO)
         + cap3("c1", "restrepo/sim_pregunta.png", oculto=True, extra=resalte("hr", *S["cab_caja"]))
         + cap3("c2", "restrepo/sim_respuesta.png", oculto=True, extra=resalte("he", *fr("«En revisión»")) + resalte("hf", *fr("jueves 17 de diciembre a las 10:00 a. m."))))
cuerpo = escena("s", 0, dur_de("09_prueba"), pantalla("cam",
    safari_t("sf", "localhost:4301", capas, favicon=SIM_FAV, hora="9:14") + CURSOR("cur")))
escribir_t("09_prueba", cuerpo, "#tp{z-index:3} #tp-tapa{z-index:2} #tp,#tp-tapa{display:none}")
