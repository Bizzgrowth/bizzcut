# Piezas de la marca Restrepo Contadores (logo real del repo adaptado) y medidas de las capturas (puntos lógicos de la
# página de Safari, 1536 de ancho: píxel de la captura / 2).
import os
_A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")
MARCA_SVG = open(os.path.join(_A, "marca-restrepo.svg"), encoding="utf-8").read()
FONTS_MANROPE = "".join(f"@font-face{{font-family:Manrope;font-weight:{w};src:url(fonts/manrope-latin-{w}-normal.woff2)}}"
                        for w in (500, 700, 800))


def lockup(escala=1.0, iid="lk"):
    """Logo + nombre, como en la pantalla de entrada del panel adaptado."""
    s = escala
    svg = MARCA_SVG.replace("<svg ", f'<svg width="{int(96 * s)}" height="{int(96 * s)}" ', 1)
    return (f'<div class="lockup" id="{iid}" style="gap:{int(22 * s)}px">{svg}<div>'
            f'<div style="font:800 {int(58 * s)}px/1 Manrope;color:#16365C;letter-spacing:-.01em">Restrepo</div>'
            f'<div style="font:700 {int(19 * s)}px/1 Manrope;color:#23856b;letter-spacing:.32em;margin-top:{int(10 * s)}px">CONTADORES</div>'
            f'</div></div>')


CSS_MARCA = FONTS_MANROPE + ".lockup{display:flex;align-items:center}"

import json as _json
_M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "medidas.json")
MR = _json.load(open(_M)) if os.path.exists(_M) else {}


def caja(clave, pad=6):
    """Caja de medidas.json [x, y, w, h] con margen, para resalte()."""
    x, y, w_, h_ = MR[clave]
    return (x - pad, y - pad, w_ + 2 * pad, h_ + 2 * pad)

# Vega & Andrade (capturas de capturas/vega, 125 %): cajas medidas sobre las fotos
VEGA_COLS = (398, 576, 1110, 100)       # cabeceras de las etapas de Expedientes
VEGA_AUD = (398, 352, 1110, 432)        # la agenda del día con consultas y audiencias
VEGA_COBRAR = (402, 348, 1106, 140)     # «Por cobrar por cliente»

# Restrepo: cabeceras de las cuatro etapas del tablero de Procesos
R_COLS = (398, 578, 1110, 100)

LADO_R, BARRA_R = 370, 76      # menú lateral y barra superior del panel adaptado (puntos lógicos)


def alto_de(ruta):
    from PIL import Image
    d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "capturas", ruta)
    return Image.open(d).size[1] // 2


def caja_campo(clave, alto=None):
    """Etiqueta de un campo (medida) + su caja de texto debajo: [x, y, w, h] con margen."""
    x, y, w_, h_ = MR[clave]
    return (x - 10, y - 8, MR.get("campo_ancho", 744) + 20, alto or MR.get(clave + "_alto", 260))
