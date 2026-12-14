# 11 · WhatsApp por Chatwoot + proveedor de IA. Real: Chatwoot local con el QR real de Evolution API; «¡Conectado!» es la
# interfaz real con el estado simulado (no se escaneó con un teléfono real); las líneas del .env son las reales (sin clave).
# Ilustrativo: el teléfono (escaneo y chat) y la conversación (ficticia, creada en el Chatwoot local; respuestas guionadas).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403

R1 = ("¡Hola! Soy la asistente virtual del negocio 😊 Para un lanzamiento tenemos la Estrategia de lanzamiento y el Curso de redes "
      "sociales: uno lo hacemos contigo y en el otro aprendes a hacerlo tú. ¿Ya tienes fecha para lanzar?")
MSGS = [("m1", "out", "¡Hola! Quiero lanzar mi tienda de ropa en redes. ¿Cómo me pueden ayudar?", "20:03"), ("m2", "in", R1, "20:03")]
TAPAS = "".join(f'<div class="tapa" id="tp{k}" style="left:524px;top:{y}px;width:702px;height:{h}px"></div>'
                for k, (y, h) in enumerate([(131, 92), (223, 125), (348, 67), (415, 107)]))
capas = (capa("c3", "cw_05_qr.png", extra=caja("q1", 548, 138, 211, 213))
         + capa("c4", "cw_06_conectado.png", oculto=True, extra=caja("q2", 538, 129, 460, 106, "ok"))
         + capa("c5", "cw_10_conversacion.png", oculto=True, extra=TAPAS + '<div class="tapa" style="left:524px;top:522px;width:702px;height:50px"></div>'
                + caja("q3", 528, 128, 698, 222)))
ENV = open(os.path.join(REPO, ".env"), encoding="utf-8").read().splitlines()[71:74]
assert ENV[2] == "DEEPSEEK_API_KEY=", ENV
ENVC = ('<div class="envc" id="envc"><div class="envh"><i class="ci ic-g">&#xeb51;</i>.env</div>'
        + "".join(f'<div class="el"><span class="n">{72 + k}</span><span class="{"e-c" if l.startswith("#") else "e-k"}">{H.escape(l[:56] + ("…" if len(l) > 56 else ""))}</span>'
                  + ('<span class="ecaret" id="ek"></span>' if k == 2 else "") + "</div>" for k, l in enumerate(ENV)) + "</div>")
FONO = telefono("ph", wa_escaner("w3", "../assets/qr_real.png") + wa_dispositivos("w4", vinculado=True).replace('class="ph-scr wa-ios"', 'class="ph-scr wa-ios" style="opacity:0"')
                + wa_chat("w5", "Agencia Faro", MSGS), 1500, 106, 0.86)
cuerpo = escena("s", 0, duracion("11_whatsapp"), pantalla("cam", safari_mac("sf", "localhost", capas, favicon=CW_FAV) + CURSOR("cur"))
                + ENVC + FONO)
CSS = """
.tapa { position: absolute; background: #fff; }
.envc { position: absolute; left: 80px; bottom: 70px; width: 1040px; background: #fff; border-radius: 18px; overflow: hidden; z-index: 60;
        box-shadow: 0 24px 60px rgba(30,34,41,.22), 0 0 0 1px rgba(0,0,0,.06); font: 400 27px var(--mono); opacity: 0; }
.envh { padding: 14px 22px; background: #f3f3f3; border-bottom: 1px solid #e3e3e3; font: 600 24px var(--ui); color: #333; display: flex; gap: 10px; align-items: center; }
.el { display: flex; gap: 22px; padding: 7px 22px; white-space: pre; } .el .n { color: #999; width: 34px; text-align: right; }
.e-c { color: #008000; } .e-k { color: #0451a5; }
.el:last-child { background: rgba(63,143,107,.12); }
.ecaret { display: inline-block; width: 3px; height: 30px; background: #000; vertical-align: -6px; opacity: 0; }
"""
escribir_escena("11_whatsapp", cuerpo, CSS)
