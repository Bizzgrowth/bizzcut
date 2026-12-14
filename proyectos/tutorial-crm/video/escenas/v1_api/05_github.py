# 05 · Paso 1: el repo público en GitHub (sin sesión) → botón Code → copiar la dirección HTTPS.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

COPIADO = ('<div class="copiado" id="ok"><svg width="16" height="16" viewBox="0 0 16 16"><path fill="#1a7f37" d="M13.78 4.22a.75.75 0 010 1.06l-7.25 '
           '7.25a.75.75 0 01-1.06 0L2.22 9.28a.75.75 0 011.06-1.06L6 10.94l6.72-6.72a.75.75 0 011.06 0z"/></svg></div>'
           '<div class="tip" id="tip">Copied!</div>')
capas = (capa("c1", "gh_larga.png", extra=caja("b1", 150, 182, 262, 44))
         + capa("c2", "gh_04_code.png", oculto=True, extra=caja("b2", 676, 382, 340, 40) + COPIADO))
cuerpo = escena("s", 0, duracion("05_github", 0.8, 1.4), pantalla("cam", safari_mac("sf", "github.com", capas, favicon=GH_FAV) + CURSOR("cur"))
                + titulo("tt", "PASO 1", "Encuéntralo en GitHub"))
CSS = """
#c1-s img { height: 2400px; }
.copiado { position: absolute; left: 1019px; top: 389px; width: 26px; height: 24px; background: #fff; display: flex; align-items: center; justify-content: center; opacity: 0; }
.tip { position: absolute; left: 998px; top: 352px; padding: 4px 9px; border-radius: 6px; background: #25292e; color: #fff; font: 500 12px var(--ui); opacity: 0; }
"""
escribir_escena("05_github", cuerpo, CSS, cola=0.8, voz0=1.4)
