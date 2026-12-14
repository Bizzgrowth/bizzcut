# v3 · 11 · Paso 6: WhatsApp por Chatwoot. Real: Chatwoot local de Agencia Faro con el QR real de Evolution API, encima de la
# conversación #6 con Mariana Ríos; «¡Conectado!» es la interfaz real con el estado simulado (no se escaneó con un teléfono
# real, número de ejemplo). El iPhone es ilustrativo; su chat repite los mensajes reales de esa conversación.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v3_comun import *  # noqa: F403

D = "v3/despues/"
R1 = ("¡Hola, Mariana! Soy Luz, la asistente virtual de Agencia Faro ✨ Para una colección nueva tenemos el Lanzamiento de "
      "producto: armamos contigo el calendario, los mensajes, las piezas y la pauta. ¿Para cuándo tienes el lanzamiento?")
R2 = ("¡Listo, Mariana! Dejé anotado que prefieres el jueves en la mañana para la Reunión de diagnóstico, con tu marca y tu "
      "presupuesto de pauta, para que el equipo de estrategia llegue preparado.")
MSGS = [("m0", "out", "¡Hola! Tengo una marca de ropa y quiero lanzar mi nueva colección en redes. ¿Cómo me pueden ayudar?", "0:30"),
        ("m1", "in", R1, "0:30"), ("m2", "out", "Sí, el jueves en la mañana", "0:31"), ("m3", "in", R2, "0:31")]
capas = (cap3("c3", D + "cw_conv6.png", extra='<div class="tapa" id="tp" style="left:428px;top:222px;width:700px;height:190px"></div>')
         + cap3("c1", D + "cw_qr.png") + cap3("c2", D + "cw_conectado.png", oculto=True))
FONO = telefono("ph", wa_escaner("w3", "../assets/qr_v3.png") + wa_chat("w5", "Agencia Faro", MSGS), 65, 106, 1.12).replace("<span>9:41</span>", "<span>0:31</span>")
cuerpo = escena("s", 0, duracion("v3_11_whatsapp"), pantalla("cam", safari3("sf", "localhost", capas, favicon=CW_FAV, hora="0:31") + CURSOR("cur"))
                + FONO + rotulo("rot", "Paso 6 · WhatsApp con Chatwoot"))
CSS = """
.tapa { position: absolute; background: #fefefe; }
#rot { left: 540px; }
#ph { box-shadow: 0 0 0 2px #3a3a3c, 0 50px 110px rgba(0,0,0,.35), 0 16px 36px rgba(0,0,0,.22); }
#w5 .wa-m { display: block; }
#w5 #m3, #w5 #m2, #w5 #w5-typ { display: none; }
"""
escribir3("v3_11_whatsapp", cuerpo, CSS)
