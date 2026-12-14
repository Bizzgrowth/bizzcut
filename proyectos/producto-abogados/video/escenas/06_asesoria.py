# 06 · No da asesoría legal. Sigue el chat de Marta Lucía: «¿cree que vamos a ganar? ¿cuánto me toca?»; Inés responde el
# texto fijo de traspaso (alPasarAPersona, scripts/ia-vega.mjs). En el Mac, la bandeja real de Chatwoot (equipo
# «atención»): la nota privada del agente con el porqué y «Asignado a atención».
from comun import *  # noqa: F403
from chat_vega import MARTA
S = 420
# En la fila de la lista, Chatwoot encima la hora («Último mensaje ahora mismo») sobre el final de un nombre largo: se
# tapa esa línea y se repone el nombre con el de la cabecera de la misma captura (mismo tamaño y peso).
NOMBRE = (tapa("tA", 314, 418, 248, 24, "rgb(222,234,253)") + tapa("tB", 562, 418, 100, 17, "rgb(222,234,253)")
          + '<div class="rec" style="left:314px;top:421px;width:238px;height:22px;mix-blend-mode:multiply;z-index:7">'
            '<img src="capturas/chatwoot/cw_marta.png" style="left:-740.5px;top:-16px" alt=""/></div>')
pag = (scroll_cap("c1", "panel/expedientes_mas.png", "panel/expedientes_mas_alto.png", lado=370, barra=75,
                  extra=hl("hM", 487, 956, 276, 150))
       + cap("c2", "chatwoot/cw_marta.png", oculto=True, extra=NOMBRE + hl("hN", 831, 264, 652, 158) + hl("hE", 859, 421, 495, 44, 22)))
fono = telefono("ph", wa_chat("w", "Vega &amp; Andrade Abogados", MARTA), 24, 138.5, 1.1, hora="23:15")
css = "#w #t1, #w #t2 { display: block; } #hM { opacity: 1; }" + f" #c1-s {{ transform: translateY(-{S}px); }}"
escribir("06_asesoria", mac(pag, dominio="localhost", fav=VEGA_FAV, hora="23:15") + fono, css)
