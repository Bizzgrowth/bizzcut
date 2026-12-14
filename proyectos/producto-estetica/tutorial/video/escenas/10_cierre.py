# T10 · «Y así, tu spa tiene su propio sistema»: antes → después (Aura se convierte en Serena Spa con una cortina), luego la
# agenda, la seña, los recordatorios y la marca, cada uno en su palabra, y de noche el Inicio sigue sumando citas de la IA.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vs_claude import *  # noqa: F403

c = lambda k: cj("10", k)  # noqa: E731
capas = (cap3("c-aura", "aura3/inicio.png")
         + cap3("c-ser", "serena3/inicio.png", extra=resalte("h-ia", *c("ia")))
         + cap3("c-age", "serena3/agenda.png", oculto=True)
         + cap3("c-pag", "serena3/pagos.png", oculto=True, extra=resalte("h-pag", *c("pagos")))
         + cap3("c-seg", "serena3/seguimiento.png", oculto=True, extra=resalte("h-seg", *c("seg")))
         + cap3("c-ent", "serena3/01_entrar_lleno.png", oculto=True))
FAVS = f'<span id="fv1">{FAV_AURA}</span><span id="fv2" style="display:none">{FAV_SERENA}</span>'
cuerpo = escena("s", 0, duracion("10_cierre"), pantalla("cam",
    f'<div id="mb-d">{menubar("md", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="9:24")}</div>'
    + f'<div id="mb-n" style="opacity:0">{menubar("mn", "Safari", SAFARI_MENUS, fecha=FECHA3, hora="11:48 p. m.")}</div>'
    + f'<div class="app" id="sf-app">{safari("sf", "localhost", capas, favicon=FAVS)}</div>')
    + f'<div class="etq" id="e-antes">Antes · Aura, la clínica de ejemplo</div><div class="etq" id="e-desp">Después · Serena Spa</div>'
    + scr_js("10"))
CSS = CSS_VS + """
#c-ser { clip-path: inset(0 0 0 100%); }
.etq { position: absolute; bottom: 28px; z-index: 900; padding: 9px 16px; border-radius: 10px; background: rgba(28,28,30,.72);
       color: #fff; font: 500 21px -apple-system, "SF Pro Text", "Inter", sans-serif; opacity: 0; }
#e-antes { left: 30px; } #e-desp { right: 30px; }
"""
escribir3("10_cierre", cuerpo, CSS)
