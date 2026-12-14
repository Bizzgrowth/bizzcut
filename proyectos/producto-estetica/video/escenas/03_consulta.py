# 03 · La consulta de la noche. Mac: Agenda › Semana real de Laura Ríos (la cosmiatra del láser) con los huecos del
# sábado 19. Entra el iPhone de la clienta: pregunta por WhatsApp y Clara responde con el precio por sesión y por paquete
# y las tres franjas libres reales (10:00, 10:30 y 11:30, de /interno/agente/agenda-ia/franjas); en el Mac se marcan.
from comun import *  # noqa: F403
from chat_sara import MENSAJES
HL = hl("hA", 1284, 557, 206, 68, 8) + hl("hB", 1284, 665, 206, 34, 8)
pag = cap("c1", "panel/agenda_laura_antes.png", extra=HL)
fono = telefono("ph", wa_chat("w", "Aura Clínica Estética", MENSAJES), 24, 138.5, 1.1, hora="22:34")
escribir("03_consulta", mac(pag, dominio="localhost", fav=AURA_FAV, hora="22:34", fecha="dom 13 dic") + fono)
