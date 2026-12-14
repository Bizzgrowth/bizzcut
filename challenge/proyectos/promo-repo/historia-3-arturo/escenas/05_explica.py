# 05 · «Aquí anotas lo que entra. Aquí, lo que sale. Y aquí abajo, lo que te queda.» Lo que ve el celular: Arturo explica
# con las manos, como en persona (señala a un lado, al otro y abajo).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("05_explica")
B = Beats(aqui1=E.w("«Aquí"), entra=E.w("entra."), entra_f=E.w("entra.", fin=True), aqui2=E.w("Aquí, lo que sale."), sale=E.w("sale."), sale_f=E.w("sale.", fin=True),
          y3=E.w("Y aquí"), abajo=E.w("abajo,"), queda=E.w("queda.»"), queda_f=E.w("queda.»", fin=True))
E4 = Escena("04_celular")
B["seg0"] = round(E4.dur - (E4.w("mira") - 0.1), 2)   # segundos que ya lleva grabando
POV = pov_celular("pw", persona("pb", "arturo", 900, boca="sonrisa", brazo=True))
cuerpo = f'<div class="vista" id="v-pov">{POV}{ui_camara("uc5")}</div>'
E.s(B.entra, "bank:pop_soft_1", -30)
E.s(B.sale, "bank:pop_soft_2", -30)
E.s(B.abajo, "bank:pop_soft_3", -30)
generar(E, cuerpo, beats=B, extra_js="")
