# 07 · Que vuelvan. Seguimiento de tratamientos real: «Vienen después» (Valentina y Daniela: «Agendar la próxima sesión
# del paquete · Próxima sesión de láser») → menú Campañas → las dos campañas de recompra que trae el repo (borradores
# «Paquetes a medias: próxima sesión» y «Te extrañamos: vuelve a tu tratamiento»).
from comun import *  # noqa: F403
pag = (cap("c1", "panel/seguimiento.png", extra=hl("hS", 118, 405, 1380, 262))
       + cap("cM", "panel/seguimiento_mas.png", oculto=True)
       + cap("cT", "panel/seguimiento_tipcamp.png", oculto=True, extra=hl("hk", 96, 384, 92, 34, 8))
       + cap("c2", "panel/campanas.png", oculto=True, extra=hl("h1", 118, 172, 1380, 303) + hl("h2", 118, 487, 1380, 296)))
escribir("07_vuelvan", mac(pag, dominio="localhost", fav=AURA_FAV, hora="8:45", fecha="lun 14 dic"))
