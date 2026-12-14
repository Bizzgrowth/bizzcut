# 01c · Qué es, para quién y qué resuelve: tres tarjetas con capturas reales (antes de adaptarlo).
from comun import *  # noqa: F403
T, OFF = "01c_que_es", 0
DUR = voz(T, OFF)
CSS = """
#qe { position:absolute; inset:0; padding: 96px 110px 0; }
#qe .k { display:inline-block; padding: 11px 24px; border-radius: 999px; background:#e3ece8; color:#2f6b55; font: 800 24px var(--font); letter-spacing:.12em; }
#qe h1 { margin: 0; font: 800 82px var(--font); letter-spacing:-.035em; color:#1e2229; line-height:1.08; }
#qe h1 em { font-style: normal; color:#2f6b55; display:block; }
#va { display:flex; gap: 18px; margin-top: 30px; }
.vk { padding: 14px 34px; border-radius: 999px; background:#1c3259; color:#fff; font: 800 46px var(--font); }
#cards { position:absolute; left:110px; right:110px; top: 400px; display:flex; gap: 40px; }
.cd { flex:1; background:#fff; border-radius: 22px; border:1px solid #e9e3d7; box-shadow: 0 14px 44px rgba(60,45,30,.09); overflow:hidden; }
.cd .im { height: 440px; overflow:hidden; border-bottom:1px solid #eee; } .cd .im img { width:100%; height:100%; object-fit:cover; display:block; transform-origin: 0 0; }
.cd .lb { padding: 20px 26px; font: 800 44px var(--font); color:#1e2229; display:flex; align-items:center; gap: 14px; }
.cd .lb i { width: 14px; height: 14px; border-radius: 50%; background:#4a866e; }
#wa { position:absolute; right: 150px; top: 440px; z-index:3; padding: 16px 26px; border-radius: 20px 20px 4px 20px; background:#25d366; color:#fff; font: 800 44px var(--font);
      box-shadow: 0 12px 34px rgba(37,211,102,.35); }

#qe { padding: 56px 90px 0; }
#qe h1 { font-size: 76px; }
#va { position:absolute; right: 90px; top: 70px; margin:0; }
#cards { left: 60px; right: 60px; top: 300px; gap: 30px; }
.cd .im { height: 610px; position: relative; }
.cd .im img { position:absolute; height:auto !important; object-fit: none; }
#c1 .im img { width: 210%; left: 0; top: 0; }
#c2 .im img { width: 240%; left: -48%; top: -6%; }
#c3 .im img { width: 270%; left: -112%; top: -10%; }
.cd .lb { font-size: 54px; padding: 22px 30px; }
#wa { font-size: 50px; top: 330px; right: 90px; }

#va { position: static; margin-top: 18px; }
#cards { top: 350px; } .cd .im { height: 560px; }
#c1 .im img { width: 199%; left: -10px; top: -40px; }
#c2 .im img { width: 258%; left: -281px; top: -180px; }
#c3 .im img { width: 282%; left: -659px; top: -255px; }
#wa { top: 380px; }

#c1 .im img { width: 1100px; left: -10px; top: 0; }
#c2 .im img { width: 1440px; left: -270px; top: -177px; }
#c3 .im img { width: 1594px; left: -642px; top: -249px; }
.cd .lb { font-size: 46px; white-space: nowrap; }

.cd .im img { object-fit: fill !important; max-width: none; }
"""
def card(cid, img, txt, pos="0 0"):
    return f'<div class="cd" id="{cid}"><div class="im"><img src="capturas/{img}" style="object-position:{pos}"/></div><div class="lb"><i></i>{txt}</div></div>'
cuerpo = escena("s", 0, DUR, f'''
<div id="qe"><h1><span id="h0">ARM, de código abierto,</span><em id="h1">para inmobiliarias que venden y arriendan</em></h1><div id="va"><span class="vk" id="v1">Venta</span><span class="vk" id="v2">Arriendo</span></div></div>
<div id="cards">{card("c1", "antes_tenant_portal_top.png", "Portal de inmuebles")}{card("c2", "antes_dashboard.png", "Panel de tu equipo")}{card("c3", "wa_bandeja.png", "Empleado IA")}</div>
<div id="wa">Responde en segundos · 24/7</div>''', grafica=True)
escribir_escena("01c_que_es", T, OFF, cuerpo, css=CSS)
