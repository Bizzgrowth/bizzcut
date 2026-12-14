# 02 · Hoy: lámina limpia con el proyecto (isotipo real del repo y nombre) → open source → GitHub → Claude Code.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

GH = GH_FAV.replace('width="14" height="14"', 'width="30" height="30"')
cuerpo = escena("s", 0, duracion("02_hoy"), f"""
<div class="pres">
  <div class="logo-w"><img id="logo" src="assets/isotipo-bizz.svg" alt=""/></div>
  <div class="ttl" id="ttl">Bizzgrowth CRM</div>
  <div class="chips"><span class="chip" id="ch1">Open source</span>
  <span class="chip chipgh" id="ch2">{GH}GitHub</span>
  <span class="chip" id="ch3"><span class="cl">{clawd("cwc", 3)}</span>Claude Code</span></div>
</div>""", grafica=True)
CSS = """
.pres { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 30px; padding-bottom: 30px; }
.logo-w img { width: 160px; height: 160px; display: block; filter: drop-shadow(0 16px 30px rgba(44,75,134,.25)); }
.ttl { font-size: 136px; font-weight: 800; letter-spacing: -.04em; line-height: 1; }
.chips { display: flex; gap: 20px; margin-top: 22px; }
.chip { display: inline-flex; align-items: center; gap: 14px; padding: 15px 32px; border-radius: 999px; background: #fff; border: 2px solid var(--line);
        font-size: 34px; font-weight: 800; color: var(--ink); }
.chip .cl { display: inline-flex; width: 44px; height: 36px; align-items: center; justify-content: center; }
"""
escribir_escena("02_hoy", cuerpo, CSS)
