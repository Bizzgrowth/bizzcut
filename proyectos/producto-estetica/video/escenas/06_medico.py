# 06 · Lo médico no lo responde la IA. Otra clienta (Tatiana, ficticia) pregunta por WhatsApp si puede hacerse el láser
# estando embarazada; Clara responde el texto fijo de traspaso (scripts/ia-aura.mjs, alPasarAPersona). En el Mac, la
# bandeja real de Chatwoot: la conversación con la nota privada del traspaso y «Asignado a atención» (equipo de escalado).
from comun import *  # noqa: F403
T1 = "Hola, estoy embarazada, ¿puedo hacerme el láser?"
T2 = ("Gracias por contarme. Como es un tema de salud, prefiero que lo vea la profesional para darte una respuesta segura: "
      "ya le pasé tu mensaje y te escribe por aquí en cuanto pueda. Si es urgente, acude a tu médico.")
MSG = [("t1", "out", T1, "22:37"), ("t2", "in", T2, "22:37")]
PREV = ('<div class="tapa" id="tL" style="left:313px;top:446px;width:318px;height:26px;background:rgb(222,234,253);'
        'font:400 16px/26px var(--ui);color:#646a73;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">'
        'Hola, estoy embarazada, ¿puedo hacerme el láser?</div>')
pag = (cap("c1", "chatwoot/cw_tat_a.png", extra=PREV + tapa("tQ", 688, 246, 480, 100, "#fefefe") + tapa("tR", 826, 348, 696, 144, "#fefefe"))
       + cap("c2", "chatwoot/cw_tat.png", oculto=True, extra=hl("hN", 829, 206, 655, 210) + hl("hE", 56, 246, 186, 42, 8)))
fono = telefono("ph", wa_chat("w", "Aura Clínica Estética", MSG), 371, 106, 1.244, hora="22:37")
escribir("06_medico", mac(pag, dominio="localhost", fav=CW_FAV, hora="22:38", fecha="dom 13 dic") + fono)
