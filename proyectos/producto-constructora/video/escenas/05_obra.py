# 05 · La obra. iPhone del maestro: manda el parte del día con fotos. Panel real en Obras (lee la bitácora de obra):
# avance 70 % frente al 71 % del plan, «Hoy en obra» con el parte y sus fotos, y la alerta abierta «Falta cemento».
from base import *  # noqa: F403
HL = (hl3("h1", 440, 335, 480, 112, 10) + hl3("h2", 425, 585, 1050, 72, 8) + hl3("h3", 430, 1210, 1048, 188, 12))
PAG = capa("c1", "c/obras_alto", extra=HL) + fijo("f1", "c/obras")
FONO = fono("w", CHAT_OBRA, hora="16:08")
pantalla_escena("05_obra", PAG, extra=FONO)
