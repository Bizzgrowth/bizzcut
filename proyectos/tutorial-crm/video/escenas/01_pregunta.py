# 01 · La pregunta, sobre el resultado final (Faro CRM corriendo en localhost), en tres planos calmados con un zoom lento
# cada uno: leads con datos (tu propio CRM con IA) → inicio de sesión de Faro (tu marca, tus colores) → localhost.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

capas = (capa("c1", "despues_03b_leads.png")
         + capa("c2", "despues_01_entrar_lleno.png", oculto=True, extra=caja("b1", 66, 160, 168, 86) + caja("b2", 846, 482, 490, 64)))
cuerpo = escena("s", 0, duracion("01_pregunta"), pantalla("cam", safari_mac("sf", "localhost", capas, favicon=FAV_FARO)
                + '<div class="fx" id="bar" style="z-index:30"></div>' + CURSOR("cur")))
escribir_escena("01_pregunta", cuerpo)
