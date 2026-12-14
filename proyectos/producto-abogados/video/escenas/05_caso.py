# 05 · «¿Cómo va mi caso?». Mac: Expedientes (tablero real, «Más etapas») con la tarjeta de Marta Lucía Cifuentes en
# «Demanda radicada». Entra el iPhone de Marta Lucía (clienta ficticia del repo): pregunta cómo va su caso e Inés responde
# con la etapa y la próxima fecha reales de su expediente (ficha: audiencia de conciliación, jueves 17, 9:00 a. m.).
from comun import *  # noqa: F403
from chat_vega import MARTA
S = 420
pag = scroll_cap("c1", "panel/expedientes_mas.png", "panel/expedientes_mas_alto.png", lado=370, barra=75,
                 extra=hl("hM", 487, 956, 276, 150) + hl("hD", 490, 586, 170, 66, 8))
fono = telefono("ph", wa_chat("w", "Vega &amp; Andrade Abogados", MARTA), 24, 138.5, 1.1, hora="23:14")
escribir("05_caso", mac(pag, dominio="localhost", fav=VEGA_FAV, hora="23:14") + fono, f"#c1-s {{ transform: translateY(-{S}px); }}")
