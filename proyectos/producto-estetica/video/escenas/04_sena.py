# 04 · La seña. Sigue el chat: la clienta elige 10:30 y da sus datos; Clara aparta el cupo y pide la seña de $50.000
# (texto fijo de scripts/ia-aura.mjs); la clienta manda la foto del comprobante. En el Mac, la seña llega a Pagos y señas
# «Por validar» y recepción la valida (diálogo real «Validar el pago») → queda en Validados.
from comun import *  # noqa: F403
from chat_sara import MENSAJES
pag = (cap("c1", "panel/agenda_laura_antes.png", extra=hl("hA", 1284, 593, 206, 34, 8))
       + cap("c2", "panel/pagos_antes.png", oculto=True, extra=hl("hP", 118, 512, 1380, 186))
       + cap("c3", "panel/pagos_clic.png", oculto=True)
       + cap("c4", "panel/pagos_validados.png", oculto=True, extra=hl("hV", 118, 616, 1380, 82)))
fono = telefono("ph", wa_chat("w", "Aura Clínica Estética", MENSAJES), 24, 138.5, 1.1, hora="22:35")
css = "#w #m1, #w #m2 { display: block; }"
escribir("04_sena", mac(pag, dominio="localhost", fav=AURA_FAV, hora="22:35", fecha="dom 13 dic") + fono, css)
