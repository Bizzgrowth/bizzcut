# 02 · Subida: la bandeja (lo que llega por correo) → Upload → archivos (planos y especificaciones) → pestaña Drive link
# con el enlace pegado → categorías a cotizar (Millwork, Doors & frames, Wall finishes, y luego todas) → botón de importar.
# Todo es la página real; el formulario nunca se envía (la plataforma no se toca: los estados son capturas locales).
from base import *  # noqa: F403
E = "opacity:0;z-index:2"
PAG = (img("i0", "inbox_m") + img("u0", "up_top", estilo=E) + img("u1", "up_files", estilo=E)
       + img("u2", "up_drive_vacio", estilo=E) + img("u3", "up_drive_foco", estilo=E) + img("u4", "up_drive_lleno", estilo=E)
       + alta_multi("pd", ["upD0", "upD1", "upD2", "upD3", "upD4", "upD6"], "up_top", z=3, oculto=True))
pantalla_escena("02_subida", PAG)
