# 10 · Frase final en una lámina limpia y grande.
from comun import *  # noqa: F403
T, OFF = "10_frase", 0
DUR = voz(T, OFF)
CSS = """
#fr { position:absolute; inset:0; display:flex; flex-direction:column; justify-content:center; padding: 0 170px; gap: 6px; }
#fr p { margin:0; font: 800 92px var(--font); letter-spacing:-.04em; line-height:1.12; color:#1e2229; }
#fr p.g { color:#2f6b55; }
#fr p.s { color:#8b8f96; }

#fr { align-items: center; text-align: center; padding: 0 80px; gap: 10px; }
#fr p { font-size: 124px; }
"""
cuerpo = escena("s", 0, DUR, '''<div id="fr">
<p id="l1">Porque el futuro de los negocios</p>
<p id="l2" class="s">no es tener más herramientas,</p>
<p id="l3" class="g">es construir sistemas</p>
<p id="l4" class="g">que trabajen por ti.</p></div>''', grafica=True)
escribir_escena("10_frase", T, OFF, cuerpo, css=CSS)
