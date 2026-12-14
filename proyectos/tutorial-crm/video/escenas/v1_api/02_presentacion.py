# 02 · Presentación: lámina limpia con el proyecto: isotipo real del repo + «Bizzgrowth CRM» → open source / MIT → qué hace → ruta del repo.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

cuerpo = escena("s", 0, duracion("02_presentacion", 1.0), f"""
<div class="pres">
  <div class="logo-w"><img id="logo" src="assets/isotipo-bizz.svg" alt=""/></div>
  <div class="ttl" id="ttl">Bizzgrowth CRM</div>
  <div class="tag" id="tag">Instálalo y adáptalo a tu negocio: leads, agenda, cobros y un agente de IA<br/>que atiende por WhatsApp, Instagram y Facebook.</div>
  <div class="chips"><span class="chip" id="ch1">Open source</span><span class="chip" id="ch2">Licencia MIT</span>
  <span class="chip chipgh" id="ch3">{GH_FAV.replace('width="14" height="14"', 'width="26" height="26"')}github.com/Bizzgrowth/bizzgrowth-crm</span></div>
</div>
""", grafica=True)
CSS = """
.pres { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 26px; padding-bottom: 40px; }
.logo-w img { width: 150px; height: 150px; display: block; filter: drop-shadow(0 16px 30px rgba(44,75,134,.25)); }
.ttl { font-size: 128px; font-weight: 800; letter-spacing: -.04em; line-height: 1; }
.tag { font-size: 34px; font-weight: 600; color: var(--muted); text-align: center; line-height: 1.35; }
.chips { display: flex; gap: 18px; margin-top: 14px; }
.chip { display: inline-flex; align-items: center; gap: 12px; padding: 13px 28px; border-radius: 999px; background: #fff; border: 2px solid var(--line);
        font-size: 28px; font-weight: 800; color: var(--ink); }
.chip.chipgh { font-family: var(--ui); font-weight: 600; }
"""
escribir_escena("02_presentacion", cuerpo, CSS, cola=1.0)
