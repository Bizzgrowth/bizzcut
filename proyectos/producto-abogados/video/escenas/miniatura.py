# Miniatura 16:9: un fotograma real del video (el chat de Inés junto a la reserva real de la IA) con un velo oscuro abajo
# y el nombre del producto, como las miniaturas de los otros videos de producto. No se incluye en el video.
from comun import *  # noqa: F403
cuerpo = escena("s", 0, 1, """
<img class="fondo" src="assets/mini_fondo.png" alt=""/>
<div class="velo"></div>
<div class="tx">
  <div class="k">CRM con IA para estudios jurídicos</div>
  <div class="t">Bizzgrowth Abogados</div>
  <div class="s">Cada consulta filtrada, agendada y pagada por WhatsApp,<br>y cada caso al día</div>
</div>""")
CSS_M = """
.fondo { position:absolute; inset:0; width:1920px; height:1080px; }
.velo { position:absolute; inset:0; background: linear-gradient(0deg, rgba(30,16,18,.96) 0%, rgba(30,16,18,.9) 40%, rgba(30,16,18,.55) 56%, rgba(30,16,18,0) 74%); }
.tx { position:absolute; left:96px; right:96px; bottom:84px; color:#fff; font-family: var(--ui); }
.k { font: 500 38px var(--ui); color:#e2c48d; margin-bottom: 8px; }
.t { font: 800 124px var(--ui); letter-spacing: -.035em; line-height: 1.02; }
.s { font: 500 42px var(--ui); margin-top: 22px; line-height: 1.25; opacity:.96; }
"""
open(os.path.join(AQUI, "miniatura.js"), "w").write("Motor.iniciar(\"escena\", (M) => {});\n")
TIEMPOS["miniatura"] = {"dur": 1, "pal": [], "texto": "", "fin": 1}
escribir("miniatura", cuerpo, CSS_M)
