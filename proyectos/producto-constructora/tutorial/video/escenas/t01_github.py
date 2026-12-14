# 01 · GitHub: Safari abre el repositorio directamente en su README (título y lema), baja despacio hasta «Qué resuelve»
# con la fila «Los presupuestos se hacen de noche en Excel» resaltada; luego baja a «Instalación rápida» y se selecciona la
# dirección del git clone (⌘C). Nunca se ve la raíz del repositorio (commits, CI, «hace 2 horas»).
from base import *  # noqa: F403

SEL = f'<div class="selx" id="sel" style="left:{L(162)}px;top:{L(4937)}px;height:{L(19)}px;width:0"></div>'
HL = (resalte("h1", L(65) - 8, L(1428) - 8, L(787) + 16, L(268) + 14)        # título, lema y para qué sirve
      + resalte("h2", L(65) - 6, L(2388) - 6, L(787) + 12, L(100) + 12)      # «Los presupuestos se hacen de noche en Excel»
      + resalte("h3", L(65) - 6, L(4922) - 4, L(787) + 12, L(128) + 8)       # «Instalación rápida»: el bloque del git clone
      + SEL)
capas = (inicio_safari("ini") + cap3("c1", "github/gh_larga.png", oculto=True, extra=HL))
cuerpo = escena("s", 0, duracion_t("t01_github"), pantalla("cam",
    safari_t("sf", "", capas, favicon=GH_FAV, hora="15:30") + CURSOR("cur"))
    + rotulo("rot", "Paso 1 · Copiar la dirección del repositorio"))
escribir_t("t01_github", cuerpo, CSS_INICIO + ".selx{position:absolute;background:#b3d7ff;mix-blend-mode:multiply;border-radius:2px;z-index:15}" + "#sf-ph{position:absolute;left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;gap:6px;color:#8a8a8e;font-size:13px;pointer-events:none}")
