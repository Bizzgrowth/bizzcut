# 14 · Frase final en lámina limpia y grande.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

cuerpo = escena("s", 0, duracion("14_frase"), """
<div class="fr">
  <div class="l1" id="l1">El futuro de los negocios<br/>no es tener más herramientas,</div>
  <div class="l2" id="l2">es construir <span class="ac" id="ac">sistemas</span><br/><span class="ac" id="ac2">que trabajen por ti.</span></div>
</div>""", grafica=True)
CSS = """
.fr { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 34px; padding: 0 150px; text-align: center; }
.l1 { font-size: 64px; font-weight: 700; color: var(--muted); letter-spacing: -.02em; line-height: 1.22; }
.l2 { font-size: 104px; font-weight: 800; letter-spacing: -.035em; line-height: 1.14; color: var(--ink); }
.ac { color: var(--accent); background-image: linear-gradient(var(--accent), var(--accent)); background-repeat: no-repeat;
      background-position: 0 100%; background-size: 0% 6px; padding-bottom: 6px; }
"""
escribir_escena("14_frase", cuerpo, CSS, cola=0.0)
