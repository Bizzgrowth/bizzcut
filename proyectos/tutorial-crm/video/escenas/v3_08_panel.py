# v3 · 08 · El panel original (antes de personalizar), capturas reales al 125 %: Safari → localhost:3000 → inicio de sesión
# (autorrelleno de Safari) → tablero → Leads → Pipeline → Agenda, con clics en el menú lateral. Un solo plano continuo.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

A = "v3/antes/"
capas = inicio_safari("ini") + "".join(cap3(f"c{k}", A + f, oculto=True) for k, f in enumerate(
    ["00_entrar.png", "01_entrar_lleno.png", "02_inicio.png", "04_leads.png", "03_pipeline.png", "05_agenda.png"]))
cuerpo = escena("s", 0, duracion("v3_08_panel"), pantalla("cam",
    safari3("sf", "", capas, favicon=FAV_BIZZ, hora="0:19") + CURSOR("cur"))
    + rotulo("rot", "El panel · localhost:3000"))
escribir3("v3_08_panel", cuerpo, CSS_INICIO + "#rot { left: 318px; }")
