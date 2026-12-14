# 04b · Conectar WhatsApp por QR (Evolution API). Mac a pantalla completa con capturas reales al 125 %: Conectores (scroll
# hasta la línea de WhatsApp) → Conectar → QR real y grande de Evolution → Conectada / Atendiendo. Un iPhone entra en primer
# plano: WhatsApp → Ajustes → Dispositivos vinculados → Vincular → escanea → listo (celular ilustrativo; el QR es de una
# instancia local, no sirve para vincular nada).
from v3 import *  # noqa: F403
from telefono import *  # noqa: F403
T = "04b_whatsapp"
DUR = voz(T, 0)
NAV = ('<div id="nav" style="position:absolute;left:352px;top:112px;width:288px;height:144px;overflow:hidden">'
       '<img src="capturas/v3/v3a_conectores_s.png" style="position:absolute;left:-352px;top:-112px;width:1536px"/></div>')
PAG = (img("dash", "v3a_dashboard") + panel_pag("con", "v3a_conectores", "v3a_conectores_alto").replace("</div></div>", "</div>" + NAV + "</div>")
       + img("qr", "v3a_qr") + img("ok", "v3a_conectado_s")
       + hl3("h-evo", 868, 672, 112, 32, 8) + hl3("h-cq", 730, 362, 704, 136) + hl3("h-ok", 798, 402, 182, 32, 8))
LOCK = ('<div class="lk" id="lk"><div class="lk-d">sábado, 12 de diciembre</div><div class="lk-h">7:46</div></div>')
PH = telefono("ph", LOCK + wa_ajustes("aj") + wa_dispositivos("dv", "dv-dev") + wa_camara("cm", qr="capturas/v3/qr_crop3.png"),
              "7:46", 1460, 70, barra_blanca_id="ph-sbw")
CSS = CSS_PH + """
.ph { transform: scale(1.1); transform-origin: 0 0; z-index: 60; }
.lk { position:absolute; inset:0; background: linear-gradient(165deg, #9fb6d9 0%, #c9b8dc 55%, #e9c9b5 100%); display:flex; flex-direction:column; align-items:center; padding-top:92px; }
.lk-d { font: 600 19px var(--ui); color:#fff; } .lk-h { font: 700 92px var(--ui); color:#fff; letter-spacing:-.03em; line-height:1.05; }
#aj, #dv, #cm, #dv-dev, #cm-ok, #ph-sbw { display: none; }
"""
cuerpo = escena("s", 0, DUR, mac_safari("localhost", PAG, "7:46 p. m.") + PH + rotulo("r4", 4, "Conectar WhatsApp"))
escribir_v3("04b_whatsapp", T, cuerpo, css=CSS)
