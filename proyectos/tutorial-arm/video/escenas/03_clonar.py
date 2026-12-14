# 03 · Clonar: la app Terminal a pantalla completa, letra grande (sin acercamientos): pega la URL copiada, git clone
# (salida real del clon) y entra a la carpeta.
from v3 import *  # noqa: F403
T = "03_clonar"
DUR = voz(T, 0)
cuerpo = escena("s", 0, DUR, pantalla("cam",
    menubar("mt", "Terminal", TERMINAL_MENUS, fecha=FECHA, hora="7:42 p. m.")
    + f'<div class="app" id="a-t">{terminal("tr", carpeta="~/Documents", fs=36, ultimo_acceso="Last login: Sat Dec 12 19:38:02 on ttys000")}</div>')
    + rotulo("r2", 2, "Clonar"))
escribir_v3("03_clonar", T, cuerpo)
