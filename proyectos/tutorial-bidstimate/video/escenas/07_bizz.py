# 07 · Bizz: el asistente real de la plataforma sobre la ficha del proyecto. Se abre, se escribe la pregunta, el cursor
# pasa por la llamada de voz y el adjunto de imagen, y llega la respuesta (conversación compuesta sobre la interfaz real).
from base import *  # noqa: F403
O = "opacity:0;z-index:3"
PAG = (img("b0", "bz_cerrado") + img("b1", "bz_abierto", estilo=O) + img("b2", "bz_escrito", estilo=O)
       + recorte("tq", "bz_vacio", 1044, 543, 392, 30, "opacity:0;z-index:7")
       + img("b3", "bz_respuesta", estilo=O) + tapa("tr", 1045, 206, 418, 208, "#fff", "opacity:0"))
pantalla_escena("07_bizz", PAG)
