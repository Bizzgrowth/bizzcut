# 01 · Gancho: el resultado final (Faro CRM corriendo en localhost) con zooms: tablero → la asistente Luz → la marca → localhost.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

capas = (capa("c1", "despues_02_inicio_alto.png", extra=caja("b1", 316, 812, 1206, 160), fijo="despues_02_inicio.png")
         + capa("c2", "despues_05_ia.png", oculto=True, extra=caja("b2", 596, 424, 442, 48) + caja("b3", 596, 516, 442, 132))
         + caja("b4", 10, 6, 170, 50))
cuerpo = escena("s", 0, duracion("01_gancho"), pantalla("cam", safari_mac("sf", "localhost", capas, favicon=FAV_FARO)
                + '<div class="fx" id="bar" style="z-index:30"></div>' + CURSOR("cur")))
escribir_escena("01_gancho", cuerpo, "#c1-s img { height: 1500px; }")
