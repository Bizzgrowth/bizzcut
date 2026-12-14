# 02 · La persona (13,4–19,6 s): los wireframes se levantan y debajo solo hay una persona ilustrada hablando,
# una cámara (visor, REC) y su voz (onda real de la narración).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

WIRES = (wireframe("w1", CAJA_TERM, "term") + wireframe("w2", CAJA_NAV, "nav") + wireframe("w3", CAJA_CC, "code"))
x, y, w, h = WAVE
cuerpo = (tarjeta_cam("tc") + pantalla("cam", f'<div class="p2-w">{WIRES}</div>')
          + f'<div class="p2-onda" id="p2-onda" style="left:{x}px;top:{y}px">{onda("ond", w, h, centro=True)}</div>')
CSS2 = """
.p2-onda { position: absolute; opacity: 0; }
#tc { opacity: 0; }
"""
escribir_v("02_persona", cuerpo, CSS2)
