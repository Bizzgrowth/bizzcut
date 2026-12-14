# 12 · Cierre: antes → después de la misma pantalla. «Presupuesto por audio» del ejemplo (Horizonte, en dólares) se funde
# en el de Pinturas Medina (pesos, partidas de pintura) y termina en el PDF real con el logo de Pinturas Medina.
from base import *  # noqa: F403

CIERRE_HL = hl("hc1", 1255, 500, 230, 288)
CIERRE_PDF_HL = hl("hc2", *PDF_LOGO_HL)

capas = (cap3("a0", "promo/presup_aprobado.png") + cap3("d0", "m/presup_aprobado.png", oculto=True, extra=CIERRE_HL)
         + '<div class="cap" id="pdf" style="opacity:0;z-index:9"><div class="cap-s" id="pdf-s" style="height:1900px;background:#8a8a8a">'
           '<img src="' + PDF_IMG + '" id="pdf-img" alt=""/>' + CIERRE_PDF_HL + '</div></div>')
FAV = f'<span id="fvA">{FAV_H}</span><span id="fvD" style="display:none">{FAV_M}</span>'
cuerpo = escena("s", 0, duracion_t("t12_cierre"), pantalla("cam", safari_t("sf", "localhost", capas, favicon=FAV, hora="15:52") + CURSOR("cur"))
                + rotulo("rA", "Antes · el ejemplo") + rotulo("rD", "Después · Pinturas Medina"))
escribir_t("t12_cierre", cuerpo, "#rA, #rD { left: 400px; } #pdf-img { position: absolute; left: 318px; top: 24px; width: 900px; box-shadow: 0 3px 14px rgba(0,0,0,.35); }")
