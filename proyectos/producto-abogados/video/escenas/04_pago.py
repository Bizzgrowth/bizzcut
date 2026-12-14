# 04 · El pago. Sigue el chat: Sebastián elige el miércoles a las 9:00; Inés aparta la consulta (Consultas › Lo que agenda
# la IA: «Apartada por la IA · Espera abono de $150.000», reserva real) y pide el pago por anticipado (texto pedirAbono de
# scripts/ia-vega.mjs) y los documentos; llega la foto del comprobante (imagen ficticia). En el Mac, Honorarios y cuotas
# (al 100 %, donde la tabla cabe entera): el pago «Por validar» → Validar → diálogo real «Validar el pago» → «Pago validado».
from comun import *  # noqa: F403
from chat_vega import SEBASTIAN
S = 745   # desplazamiento de Lo que agenda la IA hasta «Reservas de la IA»
pag = (cap("c1", "panel/semana_martin.png", extra=hl("hA", 889, 518, 200, 70, 8))
       + scroll_cap("c2", "panel/agenda_ia.png", "panel/agenda_ia_alto.png", lado=370, barra=75, oculto=True,
                    extra=hl("hR", 398, 1098, 1112, 214))
       + cap("c3", "panel/pagos_antes.png", oculto=True, extra=hl("hP", 318, 504, 1196, 110))
       + cap("c4", "panel/pagos_dialogo.png", oculto=True)
       + cap("c5", "panel/pagos_tras.png", oculto=True, extra=hl("hV", 1230, 722, 293, 54) + hl("hQ", 318, 160, 304, 106)))
fono = telefono("ph", wa_chat("w", "Vega &amp; Andrade Abogados", SEBASTIAN), 24, 138.5, 1.1, hora="23:04")
css = "#w #s1, #w #s2, #w #s3, #w #s4 { display: block; }" + f" #c2-s {{ transform: translateY(-{S}px); }}"
escribir("04_pago", mac(pag, dominio="localhost", fav=VEGA_FAV, hora="23:04") + fono, css)
