# 04 · El panel de ejemplo (Constructora Horizonte), capturas reales al 125 %: Safari → localhost:3000 → inicio de sesión
# (autorrelleno) → Inicio → Pipeline → Visitas técnicas → Presupuesto por audio → Obras, con clics en el menú lateral.
from base import *  # noqa: F403

capas = (cap3("c0", "h/entrar.png") + cap3("c1", "h/entrar_lleno.png", oculto=True)
         + "".join(cap3(f"c{k + 2}", "promo/" + f, oculto=True) for k, f in enumerate(
             ["inicio.png", "pipeline.png", "agenda_antes.png", "presup_aprobado.png", "obras.png"])))
cuerpo = escena("s", 0, duracion_t("t04_panel"), pantalla("cam",
    safari_t("sf", "localhost", capas, favicon=FAV_H, hora="15:41") + CURSOR("cur"))
    + rotulo("rot", "El panel de ejemplo · localhost:3000"))
escribir_t("t04_panel", cuerpo, "#rot { left: 400px; }")
