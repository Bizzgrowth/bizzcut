# Miniatura de YouTube (1920x1080 → 1280x720): portal real ya adaptado + chat ilustrativo, sobre fondo claro.
from comun import *  # noqa: F403
from telefono import *  # noqa: F403
CSS = CSS_PH + """
#mt { position:absolute; left:90px; top:120px; width:820px; }
#mt .k { display:inline-block; padding: 12px 26px; border-radius:999px; background:#e3ece8; color:#2f6b55; font: 800 30px var(--font); letter-spacing:.08em; }
#mt h1 { margin: 30px 0 0; font: 900 112px/1.0 var(--font); letter-spacing:-.045em; color:#1e2229; }
#mt h1 em { font-style:normal; color:#1daa61; }
#mt p { margin: 34px 0 0; font: 700 40px var(--font); color:#4a5060; }
#mt img { width: 330px; margin-top: 54px; }
#sh { position:absolute; left:930px; top:170px; width:900px; height:560px; border-radius:22px; overflow:hidden; transform: rotate(2.5deg);
      box-shadow: 0 40px 90px rgba(60,45,30,.28), 0 0 0 1px rgba(0,0,0,.06); }
#sh img { width:100%; }
.ph { transform: scale(.78) rotate(-4deg); transform-origin: 0 0; }
"""
MSG = ('<div class="ch-day">Hoy</div>' + burbuja("b1", "out", "Hola 👋 ¿Sigue disponible el apartamento en Laureles?", "8:03 p. m.", True)
       + burbuja("b2", "in", "¡Hola! Sí, sigue disponible 😊 ¿Agendamos una visita?", "8:03 p. m."))
PH = telefono("ph", wa_chat("cw", "Ceiba Propiedades", '<img src="assets/arm-isotipo-color.svg" alt=""/>', MSG, "est"), "8:03", 1420, 330)
cuerpo = escena("s", 0, 1, f'''<div id="sh"><img src="capturas/tenant_portal_top.png"/></div>{PH}
<div id="mt"><span class="k">ARM · OPEN SOURCE</span><h1>Tu inmobiliaria con <em>IA en WhatsApp</em></h1><p>Instálalo y adáptalo con Claude</p>
<img src="assets/arm-logo-color.svg"/></div>''', grafica=True)
escribir_escena("miniatura", "01_gancho", 0, cuerpo, css=CSS, dur=1)
