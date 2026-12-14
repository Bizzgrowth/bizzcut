# 09 · La prueba, como la haría el maestro: el simulador de WhatsApp real (página de meta-simulador, localhost:4301) con
# Wilson Rincón, maestro de Pinturas Medina: manda la nota de voz → el borrador por partidas con los precios nuevos y las
# preguntas (respuestas REALES del CRM: registro/flujo_*.json) → responde → «Aprobar» → presupuesto creado y su PDF real
# con el logo de Pinturas Medina, abierto en Safari.
from base import *  # noqa: F403

S = "sim/"
# posiciones lógicas (página de Safari) medidas en las capturas del simulador
POS = json.load(open(os.path.join(RAIZ_T, "assets", "sim_pos.json"), encoding="utf-8"))
PDF_HL = hl("hpdf", *PDF_LOGO_HL)
PRECIOS_HL = hl("hen", *POS["entendi"]) + hl("hpr", *POS["precios"])
PREG_HL = hl("hpq", *POS["preguntas"])
capas = (cap3("p0", "m/reglas_b.png")
         + cap3("s0", S + "s0_lista.png", oculto=True) + cap3("s1", S + "s1_chat.png", oculto=True)
         + cap3("s1b", S + "s1b_menu.png", oculto=True) + cap3("s2", S + "s2.png", oculto=True)
         + cap3("s3a", S + "s3_arriba.png", oculto=True, extra=PRECIOS_HL) + cap3("s3", S + "s3.png", oculto=True, extra=PREG_HL)
         + cap3("s5", S + "s5.png", oculto=True)
         + f'<div class="tecla" id="tk" style="left:{POS["caja"][0]}px;top:{POS["caja"][1]}px"><span class="tw" id="tw-ap">Aprobar</span></div>'
         + cap3("s6", S + "s6.png", oculto=True) + cap3("s7", S + "s7.png", oculto=True)
         + '<div class="cap" id="pdf" style="opacity:0;z-index:9"><div class="cap-s" id="pdf-s" style="height:1900px;background:#8a8a8a">'
           '<img src="' + PDF_IMG + '" id="pdf-img" alt=""/>' + PDF_HL + '</div></div>')
cuerpo = escena("s", 0, duracion_t("t09_prueba"), pantalla("cam",
    safari_t("sf", "localhost", capas, favicon=FAV_M, hora="15:47") + CURSOR("cur"))
    + rotulo("rot", "Paso 7 · La prueba: nota de voz del maestro"))
CSS = """
.tecla { position: absolute; z-index: 8; font: 18px/40px "Noto Sans", "Segoe UI", sans-serif; color: #111b21; opacity: 0;
         width: 930px; height: 40px; padding-left: 14px; background: #fff; border-radius: 8px; box-sizing: border-box; }
#pdf-img { position: absolute; left: 318px; top: 24px; width: 900px; box-shadow: 0 3px 14px rgba(0,0,0,.35); }
#rot { left: 400px; }
"""
escribir_t("t09_prueba", cuerpo, CSS, js={"POS_AQUI": json.dumps(POS)})
