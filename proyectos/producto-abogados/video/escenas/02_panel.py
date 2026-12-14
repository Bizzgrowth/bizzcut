# 02 · El panel (voz: Vega y Andrade; el día de la socia; cada expediente en su etapa). Safari con el panel real de
# Vega & Andrade Abogados (datos ficticios del repo, scripts/datos-vega.mjs), lunes 8:32: Inicio («Hola, Lucía…», Tu día)
# → clic en Expedientes → el tablero baja hasta las columnas → «Más etapas» hasta Sentencia / Acuerdo.
from comun import *  # noqa: F403
S = 420   # desplazamiento del tablero hasta las columnas (puntos lógicos)
pag = (cap("c1", "panel/inicio.png", extra=hl("hB", 14, 22, 214, 64) + hl("hD", 394, 198, 1118, 544))
       + scroll_cap("c2", "panel/expedientes.png", "panel/expedientes_alto.png", lado=370, barra=75, oculto=True,
                    extra=hl("hC", 397, 571, 628, 592))
       + scroll_cap("c3", "panel/expedientes_mas.png", "panel/expedientes_mas_alto.png", lado=370, barra=75, oculto=True,
                    extra=hl("hS", 1110, 571, 310, 592)))
escribir("02_panel", mac(pag, dominio="localhost", fav=VEGA_FAV, hora="8:32"), f"#c3-s {{ transform: translateY(-{S}px); }}")
