# 08b · "¿El resultado?": atiende, califica y agenda sola (capturas reales), con tu marca, 24 horas; y esto es solo el comienzo.
from comun import *  # noqa: F403
T, OFF = "08b_resultado", 0
DUR = voz(T, OFF)
CSS = """
#rs { position:absolute; inset:0; padding: 90px 110px 0; }
#rs h1 { margin:0; font: 800 84px var(--font); letter-spacing:-.035em; color:#1e2229; }
#cards { position:absolute; left:110px; right:110px; top: 250px; display:flex; gap: 40px; }
.cd { flex:1; background:#fff; border-radius: 22px; border:1px solid #e9e3d7; box-shadow: 0 14px 44px rgba(60,45,30,.09); overflow:hidden; }
.cd .im { height: 440px; overflow:hidden; border-bottom:1px solid #eee; } .cd .im img { width:100%; height:100%; object-fit:cover; object-position: 0 0; display:block; transform-origin: 0 0; }
.cd .lb { padding: 22px 26px; font: 800 48px var(--font); color:#1e2229; display:flex; align-items:center; gap: 14px; }
.cd .lb i { width: 14px; height: 14px; border-radius: 50%; background:#4a866e; }
#mr { position:absolute; left:110px; right:110px; top: 880px; display:flex; gap: 18px; align-items:center; }
.ch { padding: 14px 32px; border-radius: 999px; background:#e3ece8; color:#2f6b55; font: 800 46px var(--font); }
.ch.v { background:#2f6b55; color:#fff; }
#co { position:absolute; inset:0; background:#f6f3ec; display:flex; flex-direction:column; align-items:center; justify-content:center; gap: 60px; opacity:0; }
#co h2 { margin:0; font: 800 96px var(--font); letter-spacing:-.04em; color:#1e2229; }
#co h2 em { font-style:normal; color:#2f6b55; }
#ops { display:flex; gap: 22px; }
.op { padding: 24px 36px; border-radius: 22px; background:#fff; border:1px solid #e4ded2; box-shadow: 0 12px 36px rgba(60,45,30,.08);
      font: 800 44px var(--font); color:#1e2229; display:flex; align-items:center; gap: 16px; }
.op b { width: 52px; height: 52px; border-radius: 14px; background:#e3ece8; color:#2f6b55; display:grid; place-items:center; font: 800 32px var(--font); }

#rs { padding: 50px 80px 0; } #rs h1 { font-size: 110px; }
#cards { left: 60px; right: 60px; top: 220px; gap: 30px; }
.cd .im { height: 600px; position: relative; }
.cd .im img { position:absolute; height:auto !important; object-fit: none; }
#c1 .im img { width: 270%; left: -112%; top: -10%; }
#c2 .im img { width: 220%; left: -40%; top: -8%; }
#c3 .im img { width: 220%; left: -40%; top: -8%; }
.cd .lb { font-size: 56px; }
#mr { top: 950px; left: 60px; gap: 24px; } .ch { font-size: 52px; padding: 16px 38px; }
#co h2 { font-size: 124px; } #co { gap: 80px; }
.op { font-size: 54px; padding: 34px 44px; border-radius: 28px; } .op b { width: 70px; height: 70px; font-size: 42px; }
#ops { gap: 28px; }

#c1 .im img { width: 282%; left: -659px; top: -255px; }
#c2 .im img { width: 210%; left: -208px; top: -90px; }
#c3 .im img { width: 210%; left: -208px; top: -90px; }
#ops { flex-wrap: wrap; justify-content: center; max-width: 1760px; gap: 22px; }
.op { font-size: 46px; padding: 28px 34px; }

#c1 .im img { width: 1594px; left: -642px; top: -249px; }
#c2 .im img { width: 1056px; left: -181px; top: -50px; }
#c3 .im img { width: 1056px; left: -181px; top: -50px; }

.cd .im img { object-fit: fill !important; max-width: none; }
#c1 .im img { top: -218px; }
#c2 .im img, #c3 .im img { width: 1250px; left: -215px; top: -40px; }
"""
def card(cid, img, txt):
    return f'<div class="cd" id="{cid}"><div class="im"><img src="capturas/{img}"/></div><div class="lb"><i></i>{txt}</div></div>'
cuerpo = escena("s", 0, DUR, f'''
<div id="rs"><h1 id="h">¿El resultado?</h1></div>
<div id="cards">{card("c1", "bandeja_conv.png", "Atiende")}{card("c2", "leads.png", "Califica")}{card("c3", "citas.png", "Agenda")}</div>
<div id="mr"><span class="ch" id="m1">Con tu marca</span><span class="ch v" id="m2">IA trabajando 24 horas</span></div>
<div id="co"><h2 id="ct">Y esto es solo <em>el comienzo</em></h2>
<div id="ops"><div class="op" id="o1"><b>✎</b>Modifícalo</div><div class="op" id="o2"><b>＋</b>Agrega funcionalidades</div><div class="op" id="o3"><b>⇄</b>Integra automatizaciones</div></div></div>''', grafica=True)
escribir_escena("08b_resultado", T, OFF, cuerpo, css=CSS)
