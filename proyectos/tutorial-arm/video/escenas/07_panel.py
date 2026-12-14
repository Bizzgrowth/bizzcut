# 07 · El panel en un plano continuo de Safari (capturas reales al 125 %): Dashboard → Leads (calificados, con lo que buscan
# y su presupuesto) → Empleado IA (el flujo editable: reglas, tono, agenda) → Plataforma › IA: pega la clave y queda
# Conectado. En el flujo, clic en el «+» de React Flow (captura real con el flujo acercado): sin zoom de cámara.
# La clave es ficticia (sk-ejemplo…): en la captura de "Conectado" se ocultaron los avisos de saldo/modelos que
# da una clave falsa.
from v3 import *  # noqa: F403
T = "v3_panel"
DUR = fusion(T, ["07_panel", "08_conectar"])
PAG = (img("dash", "v3_dashboard") + panel_pag("ld", "v3_leads", "v3_leads_alto") + panel_pag("em", "v3_empleado", "v3_empleado_alto").replace("</div></div>", '<img id="em-z" src="capturas/v3/v3_empleado_alto_zoom.png" style="opacity:0" alt=""/><img id="em-z3" src="capturas/v3/v3_empleado_alto_zoom3.png" style="opacity:0" alt=""/></div></div>')
       + img("ia0", "v3_plat_ia_vacia") + img("ia1", "v3_plat_ia") + img("ia2", "v3_plat_ia_ok")
       + hl3("h-kpi", 644, 256, 840, 292) + hl3("h-lead", 358, 407, 556, 238)
       + hl3("h-reg", 600, 0, 160, 106, 10) + hl3("h-ton", 960, 0, 160, 84, 10) + hl3("h-age", 1080, 0, 162, 98, 10)
       + hl3("h-ok", 650, 318, 134, 36, 18))
cuerpo = escena("s", 0, DUR, mac_safari("localhost", PAG, "8:08 p. m.") + rotulo("r6", 6, "Proveedor de IA"))
escribir_v3("07_panel", T, cuerpo, dur=DUR)
