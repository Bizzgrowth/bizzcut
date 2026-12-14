# 03 · Qué es: capturas reales con datos de demo, cortes limpios. Leads con su canal (WhatsApp, Instagram, Facebook) →
# tipos de negocio (fichas grandes) → clientes potenciales → conversaciones (Chatwoot) → citas (agenda) → procesos (etapas)
# → un solo lugar → la IA atendiendo en la bandeja → la ficha del lead.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

TAPA = '<div class="tapa" style="left:640px;top:520px;width:470px;height:52px"></div>'
capas = (capa("c1", "antes_03b_leads.png", extra=caja("k1", 1028, 396, 372, 34) + caja("k2", 334, 468, 46, 46, "ok") + caja("k3", 1138, 468, 46, 46, "ok")
              + caja("k4", 320, 452, 386, 340) + caja("k5", 330, 640, 1190, 44))
         + capa("c2", "antes_03_pipeline_alto.png", oculto=True, fijo="antes_03_pipeline.png", extra=caja("b2", 318, 700, 1200, 60))
         + capa("c3", "antes_04b_agenda_semana.png", oculto=True, extra=caja("b3", 832, 411, 224, 63, "ok"))
         + capa("c4", "cw_10_conversacion.png", oculto=True, extra=TAPA + caja("b4", 748, 222, 476, 128) + caja("b5", 1238, 46, 292, 186)))
FAV = f'<span id="fv1">{FAV_BIZZ}</span><span id="fv2" style="display:none">{CW_FAV}</span>'
IC = {"Inmobiliarias": '<path d="M3 11l9-7 9 7v9a1 1 0 01-1 1h-5v-6H9v6H4a1 1 0 01-1-1z"/>',
      "Agencias": '<path d="M3 10v4h3l6 4V6L6 10zM16 9a4 4 0 010 6M18.5 6.5a8 8 0 010 11"/>',
      "Clínicas": '<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
      "Academias": '<path d="M2 9l10-5 10 5-10 5zM6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/>',
      "E-commerce": '<path d="M5 8h14l-1 12H6zM9 8V6a3 3 0 016 0v2"/>'}
negs = "".join(f'<span class="neg" id="n{k}"><svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#d9653b" stroke-width="1.8" '
               f'stroke-linejoin="round" stroke-linecap="round">{d}</svg>{n}</span>' for k, (n, d) in enumerate(IC.items()))
cuerpo = escena("s", 0, duracion("03_que_es"), pantalla("cam", safari_mac("sf", "localhost", capas, favicon=FAV) + CURSOR("cur"))
                + f'<div class="negs" id="negs">{negs}</div>')
CSS = """
#c2-s img { height: 1500px; }
.tapa { position: absolute; background: #fff; }
.negs { position: absolute; left: 110px; right: 110px; bottom: 60px; display: flex; flex-wrap: wrap; justify-content: center; gap: 18px 20px; z-index: 50; }
.neg { display: inline-flex; align-items: center; gap: 16px; padding: 18px 38px 18px 28px; border-radius: 999px; background: #fff;
       font: 800 48px var(--font); color: var(--ink); box-shadow: 0 16px 44px rgba(30,34,41,.20), 0 0 0 2px var(--line); opacity: 0; }
"""
escribir_escena("03_que_es", cuerpo, CSS)
