# 06 · «Y esa explicación se convierte en el tutorial. Dice «lo que entra», y la columna se llena. Dice «lo que sale», y
# aparecen las fórmulas. Dice «lo que te queda», y el total se pinta de verde. Cada cosa, en la palabra exacta. Y Arturo,
# tranquilo, en una esquina.» Lo que grabó el celular se encoge al recuadro de la esquina y la pantalla real hace cada
# cosa en la palabra exacta.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("06_tutorial")
B = Beats(convierte=E.w("convierte"), tutorial=E.w("tutorial."),
          entra=E.w("entra»,"), entra_f=E.w("entra»,", fin=True), llena=E.w("llena."),
          sale=E.w("sale»,"), aparecen=E.w("aparecen"), formulas=E.w("fórmulas."), formulas_f=E.w("fórmulas.", fin=True),
          queda=E.w("queda»,"), total=E.w("el total"), pinta=E.w("pinta"), verde=E.w("verde."),
          cada=E.w("Cada cosa,"), palabra=E.w("palabra"), exacta=E.w("exacta."), arturo=E.w("Y Arturo,"), tranquilo=E.w("tranquilo,"),
          esquina=E.w("esquina."))
r3 = lambda x: round(x, 3)
B.update(clicD2=r3(B.sale + 0.68), tipo=r3(B.sale + 0.76), enter=r3(B.formulas + 0.05), arr0=r3(B.formulas + 0.32), arr1=r3(B.formulas + 0.78),
         selTot=r3(B.queda - 0.45), tot=r3(B.queda), tag0=r3(B.cada + 0.15))
HOJA = hoja("h6", vacias=("B", "C", "D"), total=True)
PANT = barra_mac("Navegador", grabando=False, rid="r6") + navegador_hoja("n6", HOJA)
TAGS = "".join(f'<span class="tg6" id="tg6-{k}">«{t}»</span>' for k, t in enumerate(("entra", "sale", "te queda")))
BOX = f'''<div class="box6" id="box6"><div class="box6-in" id="box6-in">{pov_celular("pz", persona("pc", "arturo", 900, boca="sonrisa"))}</div>{ui_camara("uc6")}</div>'''
cuerpo = f'''<div class="vista ins-fondo" id="v-tut"><div class="bokeh"></div>
 <div id="tut" style="position:absolute;inset:0">{pantalla_v("p6", PANT + TAGS, lh=530, y=240)}</div>
</div>{BOX}'''
CSS = """
.ins-fondo { background: radial-gradient(120% 70% at 50% 35%, #f9dfb3 0%, #efc07f 60%, #d99a5c 100%); }
.bokeh { position:absolute; inset:0; background:
  radial-gradient(90px 90px at 120px 1500px, rgba(255,246,220,.55), transparent),
  radial-gradient(140px 140px at 900px 1640px, rgba(255,246,220,.4), transparent),
  radial-gradient(70px 70px at 980px 160px, rgba(255,246,220,.5), transparent),
  radial-gradient(120px 120px at 160px 140px, rgba(43,179,163,.25), transparent),
  radial-gradient(160px 160px at 700px 1750px, rgba(232,97,60,.18), transparent); }
.box6 { position:absolute; left:0; top:0; width:1080px; height:1920px; overflow:hidden; z-index:80; background:#efc07f; }
.box6-in { position:absolute; left:0; top:0; width:1080px; height:1920px; transform-origin:0 0; }
.tg6 { position:absolute; top:0; left:0; padding:2px 9px; border-radius:9px; background:#e8613c; color:#fff8ee; font:700 15px var(--ui); white-space:nowrap; opacity:0; z-index:20;
  box-shadow:0 3px 10px rgba(232,97,60,.35); }
.h6-ok { }
"""
# sonido
for k in range(6):
    E.s(B.entra + k * 0.2, "cc0:key_%d" % (1 + k % 5), -27)
for k in range(6):
    E.s(B.sale + k * 0.15, "cc0:key_%d" % (1 + (k + 2) % 5), -27)
E.s(B.clicD2, "ui:organic/press", -26)
E.s(B.tipo, "cc0:typing_bed", -27, dur=0.42)
E.s(B.enter, "cc0:key_3", -22)
E.s(B.arr0, "ui:organic/drag-start", -27)
E.s(B.arr1 + 0.02, "ui:organic/drop", -24)
E.s(B.selTot, "ui:organic/press", -27)
E.s(B.tot, "ui:organic/paste", -25)
E.s(B.pinta + 0.1, "ui:organic/success", -19)
for k in range(3):
    E.s(B.tag0 + k * 0.45, "bank:chime_%d" % (k + 1), -27)
E.s(B.exacta, "bank:reveal_3", -28)
E.s(B.esquina, "ui:organic/reaction", -25)
E.s(B.convierte - 0.05, "bank:swoosh_up_1", -26)
E.s(B.convierte + 0.6, "bank:reveal_2", -27)
generar(E, cuerpo, CSS, beats=B)
