# 08 · Versiones y Excel: el selector de versión de la ficha (menú nativo de macOS dibujado con las tres versiones reales)
# → v1 con su comparación contra la actual → vuelta a la actual → Download Excel (descarga en Safari).
from base import *  # noqa: F403
O = "opacity:0;z-index:3"
it = lambda i, t, ok=False: f'<div class="mi" id="{i}"><span class="ck">{"✓" if ok else ""}</span>{t}</div>'
MENU = ('<div id="menu" class="menu-sel">' + it("m3", "v3 · Oct 14, 06:51 PM · current", True)
        + it("m2", "v2 · Oct 14, 06:36 PM") + it("m1", "v1 · Oct 09, 09:13 PM") + '</div>')
CSS = """
.menu-sel { position:absolute; left:1205px; top:316px; width:268px; z-index:9; opacity:0; padding:5px; border-radius:7px;
  background: rgba(244,244,244,.97); box-shadow: 0 0 0 .5px rgba(0,0,0,.22), 0 10px 28px rgba(0,0,0,.22);
  font: 400 13.5px var(--ui); color:#1d1d1f; }
.menu-sel .mi { height:23px; line-height:23px; padding: 0 10px 0 4px; border-radius:4px; white-space:nowrap; }
.menu-sel .ck { display:inline-block; width:18px; text-align:center; }
"""
PAG = img("d0", "det_top") + MENU + img("d1", "det_v1", estilo=O) + img("d2", "det_top", estilo=O)
pantalla_escena("08_versiones", PAG, dl=True, css=CSS)
