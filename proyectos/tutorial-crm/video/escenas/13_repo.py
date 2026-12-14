# 13 · El repositorio: open source (MIT), la ruta en GitHub y «link en la descripción».
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

GH = GH_FAV.replace('width="14" height="14"', 'width="54" height="54"')
cuerpo = escena("s", 0, duracion("13_repo"), f"""
<div class="cz">
  <div class="kicker" id="k1">OPEN SOURCE · LICENCIA MIT</div>
  <div class="busca" id="bu">{GH}<span class="bt"><span class="tw" id="tw-r">github.com/Bizzgrowth/bizzgrowth-crm</span><span class="bcar" id="bk"></span></span></div>
  <div class="link" id="lk"><span class="flecha">↓</span>Link en la descripción</div>
</div>""", grafica=True)
CSS = """
.cz { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 50px; }
.busca { display: flex; align-items: center; gap: 26px; width: 1340px; height: 132px; padding: 0 44px; border-radius: 30px; background: #fff;
         box-shadow: 0 20px 60px rgba(30,34,41,.12), 0 0 0 2px var(--line); }
.bt { font: 600 54px var(--ui); color: var(--ink); letter-spacing: -.01em; display: flex; align-items: center; }
.bcar { display: inline-block; width: 4px; height: 60px; background: var(--accent); margin-left: 4px; }
.link { display: inline-flex; align-items: center; gap: 16px; padding: 16px 38px; border-radius: 999px; background: var(--accent); color: #fff;
        font-size: 40px; font-weight: 800; }
.link .flecha { font-weight: 800; }
"""
escribir_escena("13_repo", cuerpo, CSS)
