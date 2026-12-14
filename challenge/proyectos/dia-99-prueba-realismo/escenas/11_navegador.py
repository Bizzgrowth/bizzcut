# Escena 11 · Navegador genérico: escribir una dirección, cargar y llenar un formulario de reserva con el cursor del kit.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F403

DUR = 12
FORM = formulario_web("rf", "Reserva tu clase", [
    ("nombre", "Nombre", "Tu nombre", "Dayanne"),
    ("correo", "Correo", "tucorreo@ejemplo.com", "dayanne@ejemplo.com")],
    "Reservar clase", exito=("¡Reserva confirmada!", "Te enviamos los detalles a tu correo."),
    subtitulo="Yoga suave · jueves 7:00 p. m. · 6 cupos libres")
SITIO = (f'<div class="h" id="pg2" style="position:absolute;inset:0;background:#f7f5fb;font-family:var(--ui)">'
         f'<div style="height:60px;display:flex;align-items:center;gap:12px;padding:0 48px;background:#fff;border-bottom:1px solid #ece9f3">'
         f'{favicon_letra("L")}<b style="font-size:17px;color:#2a2440">Estudio Luna</b>'
         f'<span style="margin-left:auto;display:flex;gap:26px;font-size:14px;color:#5d5870">'
         f'<span>Clases</span><span>Horarios</span><span>Precios</span></span></div>'
         f'<div style="display:flex;justify-content:center;padding-top:56px">{FORM}</div></div>')
escribir("11_navegador", DUR, escena("s", 0, DUR, pantalla("cam",
    menubar("m", "Chrome", NAVEGADOR_MENUS, fecha="lun 9 nov")
    + f'<div class="app">{navegador("nv", "", navegador_inicio("pg1") + SITIO, pestanas=[("Nueva pestaña", None)])}</div>'
    + CURSOR("cur"))))
