# 07 · Audiencias y recordatorios. Martes 8:40. Consultas › Citas › Lista (todos los abogados): baja hasta el jueves 17,
# donde está la audiencia de conciliación de Marta Lucía (9:00–11:00 con Martín Andrade) → clic en una consulta por
# confirmar (Carolina Henao Vélez, viernes 18) → su detalle real con «Recordatorios: 24 h antes · Programado / 2 h antes ·
# Programado» (CRM_RECORDATORIO_HORAS=24,2).
from comun import *  # noqa: F403
pag = (scroll_cap("c1", "panel/lista.png", "panel/lista_alto.png", lado=370, barra=75,
                  extra=hl("hM", 401, 1352, 1106, 64) + hl("hC", 401, 1733, 1106, 64))
       + cap("c2", "panel/cita_carolina.png", oculto=True, extra=hl("hR", 956, 352, 556, 106)))
escribir("07_audiencias", mac(pag, dominio="localhost", fav=VEGA_FAV, hora="8:40", fecha="mar 15 dic"))
