# Escena 10 · Terminal de macOS (ventana clara): cd + npm test con salida que hace scroll por filas y resultado resaltado.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F403

DUR = 11
escribir("10_terminal", DUR, escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Terminal", TERMINAL_MENUS, fecha="lun 9 nov")
    + terminal("tt", carpeta="~", fs=14, caja=(228, 96, 1080, 470))
    + CURSOR("cur"))))
