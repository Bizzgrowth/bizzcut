# 03 · Análisis y Scope of Work: la solicitud recién importada se procesa en vivo (paso 3 de 10, hoja por hoja, con la
# hoja que se está leyendo) y pasa a extraer el alcance; la página se actualiza con el Scope of Work terminado, baja a los
# ítems de un cuarto y despliega el detalle de uno: cuarto, elemento, material, hoja y vista.
from base import *  # noqa: F403
# Barrido de lectura sobre la hoja (como el de la interfaz real, recortado a la hoja: x 558, y 361, 499×423).
BARRIDO = ('<div id="sw-c" style="position:absolute;left:558px;top:361px;width:499px;height:423px;overflow:hidden;z-index:4">'
           '<div id="sw" style="position:absolute;top:0;bottom:0;left:0;width:34%;background:linear-gradient(90deg,transparent 0%,'
           'rgba(28,148,210,.14) 45%,rgba(28,148,210,.26) 50%,rgba(28,148,210,.14) 55%,transparent 100%)"></div></div>')
PROC = ('<div id="pr" style="position:absolute;left:0;top:0;width:1536px;height:788px;overflow:hidden;z-index:5">'
        + "".join(img(f"pr-{k}", f"pr_{k}", estilo=f"opacity:{1 if k == 'a' else 0}") for k in "abcd")
        + BARRIDO + '<img class="fab" src="capturas/mascota.png" alt=""/></div>')
PAG = alta_multi("pa", ["detT_b", "detT_c"], "det_top") + PROC
pantalla_escena("03_sow", PAG)
