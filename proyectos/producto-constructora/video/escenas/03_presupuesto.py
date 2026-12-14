# 03 · Presupuesto desde la obra. iPhone del maestro (WhatsApp con el cotizador de Constructora Horizonte): nota de voz y
# fotos → borrador P-0133 por partidas con preguntas → respuesta y «Aprobar» → presupuesto aprobado (orden #7) y su PDF.
# Panel real: Presupuesto por audio (borrador y aprobado) y el PDF que generó el CRM, abierto en Safari.
from base import *  # noqa: F403
PAG = (capa("c0", "c/reservas_confirmar") + fijo("f0", "c/reservas_corta")
       + capa("c1", "c/presup_borrador_alto", oculto=True,
              extra=hl3("h1", 845, 385, 628, 115, 10) + hl3("h2", 1268, 865, 108, 470, 6))
       + capa("c2", "c/presup_aprobado", oculto=True, extra=hl3("h3", 842, 380, 633, 90, 10))
       + fijo("f1", "c/presup_borrador", oculto=True)
       + pdf_capa("c3", "c/pdf_p1", extra=hl3("h4", 325, 64, 882, 156, 6) + hl3("h5", 852, 1116, 348, 78, 6)))
FONO = fono("w", CHAT_MAESTRO, hora="16:20")
pantalla_escena("03_presupuesto", PAG, extra=FONO)
