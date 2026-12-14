# Miniatura 16:9: un fotograma real del video (chat del maestro + presupuesto por audio) con un velo oscuro abajo y el
# nombre del producto, como la miniatura aprobada del tutorial del CRM. No se incluye en el video.
from base import *  # noqa: F403
cuerpo = escena("s", 0, 1, """
<img class="fondo" src="assets/mini_fondo.png" alt=""/>
<div class="velo"></div>
<div class="tx">
  <div class="k">CRM con IA para constructoras y remodelación</div>
  <div class="t">Bizzgrowth Constructora</div>
  <div class="s">Visitas técnicas agendadas por WhatsApp, presupuestos<br>desde una nota de voz y cada obra con sus fotos</div>
</div>""")
CSS = """
.fondo { position:absolute; inset:0; width:1920px; height:1080px; }
.velo { position:absolute; inset:0; background: linear-gradient(0deg, rgba(28,25,23,.96) 0%, rgba(28,25,23,.9) 40%, rgba(28,25,23,.55) 56%, rgba(28,25,23,0) 74%); }
.tx { position:absolute; left:96px; right:96px; bottom:84px; color:#fff; font-family: var(--ui); }
.k { font: 500 38px var(--ui); color:#fdba74; margin-bottom: 8px; }
.t { font: 800 124px var(--ui); letter-spacing: -.035em; line-height: 1.02; }
.s { font: 500 42px var(--ui); margin-top: 22px; line-height: 1.25; opacity:.96; }
"""
open(os.path.join(AQUI, "miniatura.js"), "w").write("Motor.iniciar(\"escena\", (M) => {});\n")
TIEMPOS["miniatura"] = {"dur": 1, "pal": [], "fin": 1}
escribir("miniatura", cuerpo, CSS)
