# 07 · Servicios, precio de la primera asesoría y quién atiende y cuándo (datos reales de datos-restrepo.mjs, capturas
# reales): Procesos → Servicios activos (Primera asesoría $120.000) → Asesorías (los contadores con sus citas de hoy)
# → Horario de los contadores.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403
from marcas import *  # noqa: F403

sa = MR["serv_ases"]
fila = (402, sa[1] - 16, 1102, sa[3] + 34)
capas = (cap3("c0", "restrepo/procesos.png")
         + capa("c1", "restrepo/servicios_alto.png", oculto=True, alto=alto_de("restrepo/servicios_alto.png"),
                extra=resalte("ha", *fila), fijo="restrepo/servicios.png", lado=LADO_R, barra=BARRA_R)
         + cap3("c2", "restrepo/agenda.png", oculto=True)
         + cap3("c3", "restrepo/horario.png", oculto=True))
cuerpo = escena("s", 0, dur_de("07_servicios"), pantalla("cam",
    safari_t("sf", "localhost:3000/panel/pipeline-asesoras", capas, favicon=FAV_RC, hora="9:12") + CURSOR("cur")))
escribir_t("07_servicios", cuerpo)
