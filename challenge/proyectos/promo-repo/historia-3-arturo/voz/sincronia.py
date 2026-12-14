"""Sincronía palabra → evento: para los eventos clave de cada escena, el tiempo GLOBAL del evento visual y de la palabra."""
import json, re, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "escenas"))
from comun import PLAN, PAL  # noqa
CLAVES = {
    "01_gancho": [("miedo", "miedo", "cejas de miedo"), ("corte", "botón", "corte a la pantalla real")],
    "02_barrio": [("c1", "Ahora", "corte a la panadería"), ("c2", "ferretería", "corte a la ferretería"), ("inventario", "inventario", "cuaderno tachado"), ("hoja", "hoja", "se vuelve hoja de cálculo")],
    "03_dolor": [("grabar", "grabar…", "clic en Grabar"), ("ventana", "ventana", "se cuela el chat"), ("minutos", "minutos.", "cronómetro en 40:12"), ("borra", "borra.", "clic en Eliminar")],
    "04_celular": [("rinde", "rinde", "cierra la laptop"), ("frutero", "frutero,", "apoya el celular"), ("c2", "mira", "vista del celular")],
    "05_explica": [("aqui1", "«Aquí", "mano: aquí (entra)"), ("aqui2", "Aquí,", "mano: aquí (sale)"), ("y3", "Y", "mano: aquí abajo")],
    "06_tutorial": [("entra", "entra»,", "columna Entra se llena"), ("sale", "sale»,", "columna Sale se llena"), ("enter", "fórmulas.", "aparece la fórmula (Enter)"),
                    ("tot", "queda»,", "fila Total"), ("pinta", "pinta", "total en verde"), ("esquina", "esquina.", "guiño en el recuadro")],
    "07_vecinos": [("c1", "entre", "corte a la panadería"), ("c2", "El", "corte a la ferretería")],
    "08_sofi": [("suena", "suena", "vibra el celular"), ("c1", "«¡Abuelo,", "videollamada"), ("c2", "Arturo", "Arturo sonríe")],
    "09_tarjeta": [("escribenos", "Escríbenos", "botón DM")],
}
AQ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
peor = 0
for esc, items in CLAVES.items():
    h = open(os.path.join(AQ, esc + ".html"), encoding="utf-8").read()
    B = json.loads(re.search(r"const B = (\{.*?\});\n", h).group(1))
    t0 = PLAN[esc][0]
    for k, pal, que in items:
        tv = t0 + B[k]
        cand = [p for p in PAL if p["w"] == pal and abs(p["g0"] - tv) < 1.0]
        tw = min(cand, key=lambda p: abs(p["g0"] - tv))["g0"] if cand else None
        d = (tv - tw) if tw is not None else None
        if d is not None: peor = max(peor, abs(d))
        print(f"{esc:12s} {que:32s} evento {tv:6.2f} s · palabra «{pal}» {tw:6.2f} s · Δ {d * 1000:+5.0f} ms")
print(f"máx |Δ| = {peor * 1000:.0f} ms (negativo = el evento se prepara antes de la palabra)")
