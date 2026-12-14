# 01 · Gancho (0–13,4 s): un computador trabajando solo — terminal que escribe, navegador que abre la web publicada,
# Claude Code programando — y en «Rebobina» todo vuelve atrás y se desarma en wireframes.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

TERM = ventana_term("tt", CAJA_TERM, carpeta="~/proyectos")
NAV = ventana_nav("nv", CAJA_NAV, "", navegador_inicio("pg1") + f'<div class="h" id="pg2" style="position:absolute;inset:0">{pagina_reservas("rn1", "rf1", True)}</div>')
CC = ventana_cc("cc", CAJA_CC)
WIRES = (wireframe("w1", CAJA_TERM, "term") + wireframe("w2", CAJA_NAV, "nav") + wireframe("w3", CAJA_CC, "code"))
HUD = ('<div class="g1-hud" id="g1-hud"><svg width="34" height="22" viewBox="0 0 34 22"><path d="M16 2 L2 11 L16 20 Z M32 2 L18 11 L32 20 Z" fill="#cfd8ff"/></svg>'
       '<span id="g1-tc">00:11:24</span></div>')
SCAN = '<div class="g1-scan" id="g1-scan"></div>'

cuerpo = pantalla("cam", f'<div class="g1-stack">{TERM}{NAV}{CC}{WIRES}</div>' + CURSOR("cur"))
CSS1 = """
.g1-stack .ventana { will-change: transform; }
#nv-win, #cc-win { opacity: 0; }
.g1-hud { position: absolute; left: 72px; top: 292px; display: flex; align-items: center; gap: 14px; font: 600 30px var(--mono); color: #dfe5ff;
  letter-spacing: .06em; opacity: 0; z-index: 210; text-shadow: 0 0 14px rgba(150, 170, 255, .7); }
.g1-scan { position: absolute; left: 0; right: 0; top: 0; height: 260px; opacity: 0; z-index: 205; pointer-events: none;
  background: linear-gradient(180deg, rgba(160, 180, 255, 0) 0%, rgba(160, 180, 255, .16) 70%, rgba(220, 230, 255, .55) 100%); mix-blend-mode: screen; }
.wire { opacity: 0; }
"""
escribir_v("01_gancho", cuerpo + HUD + SCAN, CSS1)
