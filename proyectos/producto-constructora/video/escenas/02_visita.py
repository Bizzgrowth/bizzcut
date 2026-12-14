# 02 · La visita técnica. iPhone de Gabriela (WhatsApp con Constructora Horizonte) junto al panel real en Visitas técnicas:
# la semana de Julio Quispe con el martes 15 a las 10:00 libre; la IA aparta esa franja (reserva real por la API del CRM),
# aparece en «Lo que agenda la IA › Reservas» como «Apartada por la IA» y el equipo la confirma con un clic.
from base import *  # noqa: F403
PAG = (capa("c1", "c/agenda_antes", extra=hl3("h0", 648, 594, 166, 70, 6))
       + capa("c2", "c/reservas", oculto=True, extra=hl3("h1", 408, 1152, 322, 62, 8))
       + capa("c3", "c/reservas_confirmar", oculto=True, extra=hl3("h2", 408, 1108, 300, 62, 8))
       + fijo("f1", "c/reservas_corta"))
FONO = fono("w", CHAT_GABY, hora="16:06")
pantalla_escena("02_visita", PAG, extra=FONO)
