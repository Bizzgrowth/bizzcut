# 04 · El panel original (Vega & Andrade, capturas reales al 125 %): localhost:3000 → entrar (autorrelleno de Safari) →
# Inicio (la marca del estudio) → Expedientes por etapa → Consultas (consultas y audiencias) → Honorarios por cobrar.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa: F403
from marcas import *  # noqa: F403

capas = inicio_safari("ini") + "".join(cap3(f"c{k}", "vega/" + f, oculto=True, extra=x) for k, (f, x) in enumerate([
    ("entrar.png", ""), ("entrar_lleno.png", ""), ("inicio.png", resalte("hm", 10, 8, 282, 70)),
    ("expedientes.png", resalte("he", *VEGA_COLS)), ("agenda.png", resalte("ha", *VEGA_AUD)), ("pagos.png", resalte("hp", *VEGA_COBRAR))]))
cuerpo = escena("s", 0, dur_de("04_panel"), pantalla("cam", safari_t("sf", "localhost:3000/entrar", capas, favicon=FAV_VEGA, hora="9:06") + CURSOR("cur")))
escribir_t("04_panel", cuerpo, CSS_INICIO)
