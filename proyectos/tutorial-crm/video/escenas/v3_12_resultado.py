# v3 · 12 · El resultado: antes → después de la misma pantalla, a pantalla completa (inicio de sesión, tablero y embudo).
# Capturas reales al 125 % del panel original (git stash) y del panel de Agencia Faro, mismas rutas y mismo tamaño de ventana.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

A, D = "v3/antes/", "v3/despues/"
PARES = [("00_entrar.png", "00_entrar.png"), ("02_inicio.png", "02_inicio.png"), ("03_pipeline.png", "03_pipeline.png")]
capas = "".join(cap3(f"a{k}", A + a, oculto=k > 0) + cap3(f"d{k}", D + d, oculto=True) for k, (a, d) in enumerate(PARES))
FAV = f'<span id="fvA">{FAV_BIZZ}</span><span id="fvD" style="display:none">{FAV_FARO}</span>'
cuerpo = escena("s", 0, duracion("v3_12_resultado"), pantalla("cam", safari3("sf", "localhost", capas, favicon=FAV, hora="0:33") + CURSOR("cur"))
                + rotulo("rA", "Antes · el CRM original") + rotulo("rD", "Después · Agencia Faro"))
escribir3("v3_12_resultado", cuerpo, "#rA, #rD { left: 318px; }")
