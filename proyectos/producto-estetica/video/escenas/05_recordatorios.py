# 05 · Confirmada y recordatorios. Agenda › Lo que agenda la IA: la reserva de Sara (sábado 19, 10:30) «Confirmada ·
# Abono de $50.000 recibido» → Citas › Semana de Laura Ríos: clic en una cita del sábado por confirmar → su detalle real
# con «Recordatorios: 24 h antes · Programado / 2 h antes · Programado» (CRM_RECORDATORIO_HORAS=24,2).
from comun import *  # noqa: F403
pag = (cap("c1", "panel/ia_reservas.png", extra=hl("hR", 118, 620, 1380, 108))
       + cap("c2", "panel/agenda_laura_antes.png", oculto=True)
       + cap("c3", "panel/cita_porconf.png", oculto=True, extra=hl("hC", 958, 358, 560, 104)))
escribir("05_recordatorios", mac(pag, dominio="localhost", fav=AURA_FAV, hora="8:41", fecha="lun 14 dic"))
