import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_11 · La propuesta real de Casa Marea (el wow del día). Tramo 325.93–351.40 del montaje (25.47 s).
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048 libre de cifras clave durante toda la escena).
# Chrome claro (ya pintado en el fotograma 0) con la propuesta v4 que escribió Claude (v4_run2): captura real
# assets/bg_propuesta-casa-marea.png (3072 × 12034 = 1536 × 6017 px lógicos; hoja blanca x 328–1208 sobre crema).
# Recorrido con scroll y zooms sostenidos centrados en la hoja (s ≥ 1.75: sin bandas crema a los lados):
#   0–5.3    encabezado: logo B, PROPUESTA COMERCIAL, Casa Marea Hotel Boutique, franja Para/De/Fecha/Validez
#   5.3      "diagnóstico" → ② tarjetas 14 / ~70 % / ~18 % / ~6 años; 6.9 "los problemas" → baja a la cita
#   8.1      "servicios que vamos a ofrecer" → ③ Servicios que proponemos (baja a los mensuales desde 9.7)
#   11.15    "implementación" → ⑤ Cronograma (tabla por semanas)
#   12.3     "la inversión" → ⑥ tabla; 13.35 "tarifas reales" → recuadro $9.520.000 / $2.737.000 al mes
#   14.75    "siguientes pasos" → ⑧ Siguientes pasos + Aceptación
#   16.85    "cerrar el negocio" → firmas y "Gracias por la confianza, Valentina…", sostenido hasta el final
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 25.47

URL = f"file:///Users/dayanne/Documents/{CARPETA}/propuestas/propuesta-casa-marea.html"
CH = chrome("e11-ch", URL, pagina_img("e11-pg", PROPUESTA_CM, 1536), "Propuesta · Casa Marea", "B")
CUERPO = escena("s", 0, DUR, pantalla("e11-c", barra("e11-b", "Chrome") + app(CH)))

CSS_PROPIO = """
#e11-ch .ch-page, #e11-ch .pimg-w { background: #f6f3ec; }
"""

escribir("v2_11_propuesta", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
