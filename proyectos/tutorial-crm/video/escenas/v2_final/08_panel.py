# 08 · El panel recién instalado (capturas reales con los datos de demo): entrar → leads → por etapa → conversaciones
# (bandeja de Chatwoot, conversación ficticia creada en local) → citas del equipo (agenda).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

TAPA = '<div class="tapa" style="left:640px;top:520px;width:470px;height:52px"></div>'
capas = (capa("c1", "antes_01_entrar_lleno.png")
         + capa("c2", "antes_02_inicio.png", oculto=True)
         + capa("c3", "antes_03_pipeline_alto.png", oculto=True, fijo="antes_03_pipeline.png",
                extra=caja("k1", 1029, 353, 123, 38) + caja("k2", 1155, 353, 123, 38) + caja("k3", 1281, 353, 120, 38)
                + caja("k5", 318, 700, 1200, 62) + caja("k6", 1138, 782, 360, 98, "ok"))
         + capa("c5", "cw_10_conversacion.png", oculto=True, extra=TAPA + caja("q1", 528, 128, 698, 398))
         + capa("c4", "antes_04b_agenda_semana.png", oculto=True, extra=caja("a1", 317, 233, 232, 48) + caja("a2", 832, 411, 224, 63, "ok")))
FAV = f'<span id="fv1">{FAV_BIZZ}</span><span id="fv2" style="display:none">{CW_FAV}</span>'
cuerpo = escena("s", 0, duracion("08_panel"), pantalla("cam", safari_mac("sf", "localhost", capas, favicon=FAV) + CURSOR("cur")))
escribir_escena("08_panel", cuerpo, "#c3-s img { height: 1500px; }\n.tapa { position: absolute; background: #fff; }")
