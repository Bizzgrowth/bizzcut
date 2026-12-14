# 03 · Clonar: git clone real en la Terminal (salida real del clon, acortada a sus líneas finales).
from vs import *  # noqa: F403
T, OFF = "03_clonar", 0
DUR = voz(T, OFF)
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mt", "Terminal", TERMINAL_MENUS, fecha=FECHA, hora="7:42 p. m.")
    + f'<div class="app" id="a-t">{terminal("tr", carpeta="~/Documents", fs=19, ultimo_acceso="Last login: Sat Dec 12 19:38:02 on ttys000")}</div>')
    + titulo("tt", 2, "Clonar", ""))
escribir_escena("03_clonar", T, OFF, cuerpo, css=CSS_VS)
