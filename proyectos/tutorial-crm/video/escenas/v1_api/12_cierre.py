# 12 · Cierre: open source (MIT) → el repo en GitHub (Bizzgrowth/bizzgrowth-crm) → link en la descripción → escríbenos para implementarlo.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

GH = GH_FAV.replace('width="14" height="14"', 'width="54" height="54"')
cuerpo = escena("s", 0, duracion("12_cierre", 1.3), f"""
<div class="cz">
  <div class="kicker" id="k1">OPEN SOURCE · LICENCIA MIT</div>
  <div class="busca" id="bu">{GH}<span class="bt"><span class="tw" id="tw-r">Bizzgrowth/bizzgrowth-crm</span><span class="bcar" id="bk"></span></span></div>
  <div class="link" id="lk"><span class="flecha">↓</span>Link en la descripción</div>
  <div class="cta" id="cta"><b>¿Lo quieres en tu negocio?</b><span class="esc" id="esc">Escríbenos y te lo implementamos</span></div>
</div>""", grafica=True)
CSS = """
.cz { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 46px; }
.busca { display: flex; align-items: center; gap: 26px; width: 1180px; height: 132px; padding: 0 44px; border-radius: 30px; background: #fff;
         box-shadow: 0 20px 60px rgba(30,34,41,.12), 0 0 0 2px var(--line); }
.bt { font: 600 60px var(--ui); color: var(--ink); letter-spacing: -.01em; display: flex; align-items: center; }
.bcar { display: inline-block; width: 4px; height: 64px; background: var(--accent); margin-left: 4px; }
.link { display: inline-flex; align-items: center; gap: 14px; margin-top: -14px; padding: 12px 30px; border-radius: 999px; background: #fff; border: 2px solid var(--line);
        font-size: 32px; font-weight: 700; color: var(--muted); }
.link .flecha { color: var(--accent); font-weight: 800; }
.cta { display: flex; flex-direction: column; align-items: center; gap: 22px; margin-top: 30px; }
.cta b { display: block; font-size: 60px; font-weight: 800; letter-spacing: -.03em; }
.cta .esc { display: inline-block; padding: 16px 40px; border-radius: 999px; background: var(--accent); color: #fff; font-size: 38px; font-weight: 700; }
"""
escribir_escena("12_cierre", cuerpo, CSS, cola=1.3)
