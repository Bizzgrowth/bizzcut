# 03 · Qué es: capturas reales. Tablero (sirve a cualquier negocio) → leads → agenda → cobros → todo en un panel →
# el agente de IA respondiendo en la bandeja (Chatwoot) → WhatsApp → lo que pasa a una persona.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

TAPA = '<div class="tapa" style="left:640px;top:520px;width:470px;height:52px"></div>'
capas = (capa("c1", "antes_02_inicio.png")
         + capa("c2", "antes_03_pipeline_alto.png", oculto=True, fijo="antes_03_pipeline.png", extra=caja("b2", 318, 700, 1200, 60))
         + capa("c3", "antes_04b_agenda_semana.png", oculto=True, extra=caja("b3", 8, 318, 276, 96))
         + capa("c4", "cw_10_conversacion.png", oculto=True, extra=TAPA + caja("b4", 748, 222, 476, 128) + caja("b5", 26, 234, 130, 26)
                + caja("b6", 292, 191, 138, 26) + caja("b7", 176, 217, 120, 26, "ok")))
FAV = f'<span id="fv1">{FAV_BIZZ}</span><span id="fv2" style="display:none">{CW_FAV}</span>'
NEG = [("🏠", "Inmobiliaria"), ("🎓", "Academia"), ("🛍️", "Tienda"), ("📣", "Agencia")]
ICON = {"Inmobiliaria": '<path d="M3 11l9-7 9 7v9a1 1 0 01-1 1h-5v-6H9v6H4a1 1 0 01-1-1z"/>',
        "Academia": '<path d="M2 9l10-5 10 5-10 5zM6 11v5c0 1.5 3 3 6 3s6-1.5 6-3v-5"/>',
        "Tienda": '<path d="M5 8h14l-1 12H6zM9 8V6a3 3 0 016 0v2"/>',
        "Agencia": '<path d="M3 10v4h3l6 4V6L6 10zM16 9a4 4 0 010 6M18.5 6.5a8 8 0 010 11"/>'}
pills = "".join(f'<span class="neg" id="n{k}"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#d9653b" stroke-width="1.8" '
                f'stroke-linejoin="round" stroke-linecap="round">{ICON[n]}</svg>{n}</span>' for k, (_, n) in enumerate(NEG))
cuerpo = escena("s", 0, duracion("03_que_es"), pantalla("cam", safari_mac("sf", "localhost", capas, favicon=FAV) + CURSOR("cur"))
                + f'<div class="negs" id="negs">{pills}</div>')
CSS = """
#c2-s img { height: 1500px; }
.tapa { position: absolute; background: #fff; }
.negs { position: absolute; left: 0; right: 0; bottom: 70px; display: flex; justify-content: center; gap: 22px; z-index: 50; }
.neg { display: inline-flex; align-items: center; gap: 14px; padding: 16px 32px 16px 24px; border-radius: 999px; background: #fff;
       font: 800 34px var(--font); color: var(--ink); box-shadow: 0 14px 40px rgba(30,34,41,.16), 0 0 0 2px var(--line); opacity: 0; }
"""
escribir_escena("03_que_es", cuerpo, CSS)
