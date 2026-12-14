# 08 · Recorrido del panel recién instalado (capturas reales con los datos de demo): entrar → leads por canal y temperatura →
# agenda por profesional → inteligencia artificial (cómo habla la asistente).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

capas = (capa("c1", "antes_01_entrar_lleno.png")
         + capa("c2", "antes_02_inicio.png", oculto=True)
         + capa("c3", "antes_03_pipeline_alto.png", oculto=True, fijo="antes_03_pipeline.png",
                extra=caja("k1", 1029, 353, 123, 38) + caja("k2", 1155, 353, 123, 38) + caja("k3", 1281, 353, 120, 38)
                + caja("k4", 415, 186, 183, 43) + caja("k5", 318, 700, 1200, 62) + caja("k6", 1138, 782, 360, 98, "ok"))
         + capa("c4", "antes_04b_agenda_semana.png", oculto=True, extra=caja("a1", 317, 233, 232, 48) + caja("a2", 832, 411, 224, 63, "ok"))
         + capa("c5", "antes_05_ia.png", oculto=True, extra=caja("i1", 596, 340, 444, 44) + caja("i2", 596, 515, 444, 272)))
cuerpo = escena("s", 0, duracion("08_recorrido"), pantalla("cam", safari_mac("sf", "localhost", capas, favicon=FAV_BIZZ) + CURSOR("cur")))
escribir_escena("08_recorrido", cuerpo, "#c3-s img { height: 1500px; }")
