# 01 · Gancho: «Arturo tiene sesenta y tres años y le tiene miedo a una sola cosa: el botón de grabar pantalla.»
# Sala soleada; en «miedo» se le arruga la cara; en «botón» CORTE al inserto: la pantalla real con la barra de grabación
# y el cursor que tiembla sin atreverse a apretar «Grabar».
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("01_gancho")
B = Beats(anos=E.w("años"), miedo=E.w("miedo"), sola=E.w("sola"), cosa=E.w("cosa:"), boton=E.w("botón"), grabar=E.w("grabar"),
          pantalla=E.w("pantalla."))
B["corte"] = round(round((B.boton - 0.12) * FPS) / FPS, 3)
sala_html = sala("a", persona("aa", "arturo", 520, boca="sonrisa"))
HOJA = hoja("h1", vacias=("B", "C", "D"), total=False)
PANT = (barra_mac("Navegador", grabando=False, rid="r1") + navegador_hoja("n1", HOJA) + barra_grabar("bg1"))
inserto = f'''<div class="vista ins-fondo" id="v-ins" style="opacity:0">
 <div class="bokeh"></div>
 {pantalla_v("p1", PANT, lh=560)}
</div>'''
cuerpo = f'<div class="vista" id="v-sala">{sala_html}</div>{inserto}'
CSS = """
.ins-fondo { background: radial-gradient(120% 70% at 50% 35%, #f9dfb3 0%, #efc07f 60%, #d99a5c 100%); }
.bokeh { position:absolute; inset:0; background:
  radial-gradient(90px 90px at 120px 1500px, rgba(255,246,220,.55), transparent),
  radial-gradient(140px 140px at 900px 1580px, rgba(255,246,220,.4), transparent),
  radial-gradient(70px 70px at 980px 180px, rgba(255,246,220,.5), transparent),
  radial-gradient(120px 120px at 160px 160px, rgba(43,179,163,.25), transparent),
  radial-gradient(160px 160px at 700px 1750px, rgba(232,97,60,.18), transparent); }
"""
E.s(0.0, "bank:swell_2", -30)
E.s(B.miedo, "ui:organic/warning", -26)
E.s(B.corte, "bank:whip_1", -27)
E.s(B.corte + 0.02, "ui:organic/open", -26)
generar(E, cuerpo, CSS, beats=B)
