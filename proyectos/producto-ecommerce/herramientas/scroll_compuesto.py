#!/usr/bin/env python3
"""Vista desplazada del panel a partir de capturas reales: la barra lateral y la barra superior quedan fijas
(como en el panel, donde solo se desplaza <main>) y el contenido viene de la captura alta sin desplazar.
Uso: scroll_compuesto.py <captura_630.png> <captura_alta.png> <scroll_css> <salida.png>"""
import sys
from PIL import Image
LAT, SUP = 738, 150          # px de la captura (2,5 x CSS): ancho de la barra lateral, alto de la barra superior
def compuesto(c630, alta, s_css):
    a, b = Image.open(c630).convert("RGB"), Image.open(alta).convert("RGB")
    s = round(s_css * 2.5)
    out = a.copy()
    out.paste(b.crop((LAT, SUP + s, 3072, 1575 + s)), (LAT, SUP))
    return out
if __name__ == "__main__":
    compuesto(sys.argv[1], sys.argv[2], float(sys.argv[3])).save(sys.argv[4])
