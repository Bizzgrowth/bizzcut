# 03 · La consulta de la noche. Mac: Consultas › Citas › Semana real de Martín Andrade · Laboral (lunes 23:04). Entra el
# iPhone de Sebastián (ficticio): escribe que lo despidieron y pregunta el valor; Inés se presenta, dice el valor y pide
# lo justo; él da sus datos e Inés ofrece las tres franjas libres reales del miércoles 16 (9:00, 12:00 y 1:00 p. m.).
from comun import *  # noqa: F403
from chat_vega import SEBASTIAN
HL = hl("hA", 889, 518, 200, 70, 8) + hl("hB", 889, 736, 200, 48, 8)
pag = cap("c1", "panel/semana_martin.png", extra=HL)
fono = telefono("ph", wa_chat("w", "Vega &amp; Andrade Abogados", SEBASTIAN), 24, 138.5, 1.1, hora="23:02")
escribir("03_consulta", mac(pag, dominio="localhost", fav=VEGA_FAV, hora="23:03") + fono)
