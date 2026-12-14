# 04b · Conectar WhatsApp por QR (Evolution API). Mac: capturas reales del panel (Conectores → QR real de Evolution →
# Conectada con +57 300 000 0000, número de ejemplo). Celular: ilustrativo (WhatsApp → Dispositivos vinculados → escanear).
# El QR es de una instancia local que ya se apagó: no sirve para vincular nada.
from comun import *  # noqa: F403
from telefono import *  # noqa: F403
T, OFF = "04b_whatsapp", 0
DUR = voz(T, OFF)
HORA = "7:46"
PAG = shot("c1", "wa_conectores.png") + shot("c2", "wa_qr.png") + shot("c3", "wa_conectado.png")
MAC = pantalla("cam", menubar("m", "Safari", SAFARI_MENUS, fecha=FECHA, hora="7:46 p. m.")
               + f'<div class="app">{safari("sf", "localhost:5280/conectores", PAG, favicon=FAV_ARM, tinte="#f9fafb")}</div>' + CURSOR("cur"))
LOCK = ('<div class="lk" id="lk"><div class="lk-d">sábado, 12 de diciembre</div><div class="lk-h">7:46</div>'
        '<div class="lk-n"><b>Bizzgrowth ARM</b><span>Escanea el código QR desde WhatsApp para conectar tu número.</span></div><i class="lk-bar"></i></div>')
PH = telefono("ph", LOCK + wa_ajustes("aj") + wa_dispositivos("dv", "dv-dev") + wa_camara("cm"), HORA, 1440, 158, barra_blanca_id="ph-sbw")
CSS = CSS_PH + """
#macw { position:absolute; left:70px; top:158px; width:1267px; height:713px; border-radius:16px; overflow:hidden;
        box-shadow: 0 30px 80px rgba(60,45,30,.22), 0 0 0 1px rgba(0,0,0,.08); }
#macin { width:1920px; height:1080px; transform: scale(.66); transform-origin: 0 0; }
.lk { position:absolute; inset:0; background: linear-gradient(165deg, #efe9dd 0%, #d6e8de 55%, #bcd7ca 100%); display:flex; flex-direction:column; align-items:center; padding-top:92px; }
.lk-d { font: 600 19px var(--ui); color:#2d3b35; } .lk-h { font: 700 92px var(--ui); color:#1f2d27; letter-spacing:-.03em; line-height:1.05; }
.lk-n { margin-top: 40px; width: 340px; background: rgba(255,255,255,.72); border-radius: 20px; padding: 13px 16px; font: 400 14px var(--ui); color:#1f2d27; }
.lk-n b { display:block; font: 600 14.5px var(--ui); margin-bottom: 2px; }
#aj, #dv, #cm, #dv-dev, #cm-ok, #ph-sbw { display: none; }
.lk-bar { position:absolute; bottom:9px; left:50%; width:136px; height:5px; margin-left:-68px; border-radius:3px; background:#1f2d27; }
"""
cuerpo = escena("s", 0, DUR,
    f'<div class="ph-lbl" style="left:72px;top:108px">Tu panel</div><div class="ph-lbl" style="left:1446px;top:108px">Tu celular</div>'
    f'<div id="macw"><div id="macin">{MAC}</div></div>{PH}'
    + titulo("tt", "", "Conecta WhatsApp", ""), grafica=True)
escribir_escena("04b_whatsapp", T, OFF, cuerpo, css=CSS)
