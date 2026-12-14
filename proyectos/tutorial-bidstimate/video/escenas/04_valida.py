# 04 · Validación: el ítem 3 ("TO VERIFY": el plano no lo confirma) y el ítem 4 ("VERIFIED", con su cadena abierta: cada dato
# contra el texto impreso en la hoja, y la cantidad "Not confirmed") → clic en "⌖ Evidence on ID-804" → el visor real abre
# la hoja ID-804 a 5,6× con el recuadro naranja sobre esa nota.
from base import *  # noqa: F403
HL = hl3("h-ok", 160, 2836, 1296, 512, 14) + hl3("h-rev", 160, 2659, 1296, 177, 14)
PAG = alta_multi("pa", ["detT_c"], "det_top", dentro=HL) + img("ev", "vw_ev", estilo="opacity:0;z-index:4")
pantalla_escena("04_valida", PAG)
