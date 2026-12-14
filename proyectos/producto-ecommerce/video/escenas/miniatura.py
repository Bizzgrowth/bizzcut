# Miniatura 16:9: un fotograma real del video (chat + panel) con un velo oscuro a la izquierda y el nombre del producto,
# como la miniatura aprobada del tutorial del CRM. No se incluye en el video.
from base import *  # noqa: F403
cuerpo = escena("s", 0, 1, """
<img class="fondo" src="assets/mini_fondo.png" alt=""/>
<div class="velo"></div>
<div class="tx">
  <div class="k">Atención con IA para tiendas que venden por WhatsApp</div>
  <div class="t">Bizzgrowth Ecommerce</div>
  <div class="s">Stock por talla y color, pedidos cerrados en el chat<br>y contraentrega confirmada</div>
</div>""")
CSS = """
.fondo { position:absolute; inset:0; width:1920px; height:1080px; }
.velo { position:absolute; inset:0; background: linear-gradient(90deg, rgba(24,14,44,.0) 0%, rgba(24,14,44,0) 38%, rgba(24,14,44,.0) 100%),
        linear-gradient(0deg, rgba(22,12,40,.96) 0%, rgba(22,12,40,.9) 40%, rgba(22,12,40,.55) 55%, rgba(22,12,40,0) 72%); }
.tx { position:absolute; left:96px; right:96px; bottom:84px; color:#fff; font-family: var(--ui); }
.k { font: 500 38px var(--ui); opacity:.92; margin-bottom: 8px; }
.t { font: 800 128px var(--ui); letter-spacing: -.035em; line-height: 1.02; }
.s { font: 500 44px var(--ui); margin-top: 22px; line-height: 1.25; opacity:.96; }
"""
open(os.path.join(AQUI, "miniatura.js"), "w").write("Motor.iniciar(\"escena\", (M) => {});\n")
TIEMPOS["miniatura"] = {"dur": 1, "pal": [], "fin": 1}
escribir("miniatura", cuerpo, CSS)
