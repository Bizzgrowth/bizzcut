# Logo de Calzado Rivera: texto convertido a trazos (Outfit, OFL) para que el SVG no dependa de fuentes.
# Uso: ft/bin/python logo.py <Outfit.ttf> <carpeta de salida>
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

TTF, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
ESPRESSO, CUERO, ARENA = "#2a1e17", "#9c5a32", "#f6efe7"
_cache = {}
def fuente(w):
    if w not in _cache:
        _cache[w] = instancer.instantiateVariableFont(TTFont(TTF), {"wght": w})
    return _cache[w]

def trazo(texto, w, tam, x0, y0, espaciado=0.0):
    """Devuelve (d, ancho) del texto en tamaño tam con la línea base en y0."""
    f = fuente(w); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    s = tam / upm; pen = SVGPathPen(gs); x = x0
    for ch in texto:
        g = cmap[ord(ch)]
        tp = TransformPen(pen, (s, 0, 0, -s, x, y0))
        gs[g].draw(tp)
        x += gs[g].width * s + espaciado * tam
    return pen.getCommands(), x - x0 - espaciado * tam

def caja(texto, w, tam):
    f = fuente(w); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    bp = BoundsPen(gs); gs[cmap[ord(texto)]].draw(bp); return [v * tam / upm for v in bp.bounds], gs[cmap[ord(texto)]].width * tam / upm

# --- isotipo 48x48: baldosa de cuero, R blanca y la suela (una línea) bajo la letra
(xmin, ymin, xmax, ymax), _ = caja("R", 600, 34)
ancho_r = xmax - xmin
xr = 24 - ancho_r / 2 - xmin
d_r, _ = trazo("R", 600, 34, xr, 32.2)
iso_cuerpo = (f'<rect width="48" height="48" rx="11" fill="{CUERO}"/>'
              f'<path d="{d_r}" fill="#ffffff"/>'
              f'<rect x="13.5" y="36.4" width="21" height="2.6" rx="1.3" fill="#ffffff" fill-opacity="0.72"/>')
iso = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" role="img" aria-label="Calzado Rivera">{iso_cuerpo}</svg>\n'
open(os.path.join(OUT, "isotipo.svg"), "w").write(iso)
open(os.path.join(OUT, "favicon.svg"), "w").write(iso)

# --- logotipo horizontal: isotipo + CALZADO (pequeño, cuero) sobre RIVERA (grande, espresso)
d_cal, w_cal = trazo("CALZADO", 500, 15, 0, 0, 0.34)
d_riv, w_riv = trazo("RIVERA", 600, 40, 0, 0, 0.10)
X = 74
d_cal, w_cal = trazo("CALZADO", 500, 15, X + 2, 23, 0.34)
d_riv, w_riv = trazo("RIVERA", 600, 40, X, 60, 0.10)
W = int(X + max(w_cal, w_riv) + 6)
logo = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 64" role="img" aria-label="Calzado Rivera">'
        f'<g transform="translate(0 4) scale(1.1667)">{iso_cuerpo}</g>'
        f'<path d="{d_cal}" fill="{CUERO}"/><path d="{d_riv}" fill="{ESPRESSO}"/></svg>\n')
open(os.path.join(OUT, "logo-calzado-rivera.svg"), "w").write(logo)
print("ok", W)
