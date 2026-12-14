# 07 · «Esa semana, la panadera lo ve en su celular, entre pan y pan. El de la ferretería, también.»
# Primer plano: el tutorial en el celular de la panadera (mano con harina) → la panadería → la ferretería.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("07_vecinos")
B = Beats(semana=E.w("semana,"), panadera=E.w("panadera"), ve=E.w("ve"), celular=E.w("celular,"), entre=E.w("entre"), pan1=E.w("pan"),
          pan2=E.w("pan.", E.t0 + 3.8), ferre=E.w("ferretería,"), tambien=E.w("también."))
B["c1"] = round(round((B.entre - 0.2) * FPS) / FPS, 3)
B["c2"] = round(round((E.w("El de la") - 0.14) * FPS) / FPS, 3)
CX, CY, CW = 290, 330, 500
det, dela = mano_sostiene("mn", CX, CY, CW, harina=True)
CERCA = f'''<div class="mundo" id="vc-m"><div class="set" id="vc">
 <div class="capa" style="filter:blur(16px);transform:scale(1.25);transform-origin:540px 700px">{panaderia("pb", persona("pq", "panadera", 500, boca="sonrisa"))}</div>
 <div class="capa"><svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{det}</svg></div>
 <div class="capa"><div style="position:absolute;left:{CX}px;top:{CY}px">{celular_frente("cv7", CW, tutorial_mini("tm7", 120), marco="#26262c")}</div></div>
 <div class="capa"><svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{dela}</svg></div>
</div></div>'''
pan = panaderia("pn7", persona("pp7", "panadera", 500, boca="sonrisa", cel=True, cel_caso="#d9468f"),
                sobre_mostrador=canasta(180, 1100, 190, hogaza(-40, -16, 1) + hogaza(36, -18, 1.05) + hogaza(0, -30, 0.9))
                + '<g id="pn7-vap" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round" opacity=".55"><path d="M150 1020 C138 1000 162 990 150 966"/><path d="M196 1016 C184 996 208 986 196 960"/></g>'
                + registradora(860, 1112))
fer = ferreteria("fe7", persona("ff7", "ferretero", 500, boca="sonrisa", cel=True, cel_caso="#2f6aa3"), sobre_mostrador=caja_tornillos(210, 1112) + flexometro(860, 1112))
cuerpo = (f'<div class="vista" id="v-cerca">{CERCA}</div><div class="vista" id="v-pan" style="opacity:0">{pan}</div>'
          f'<div class="vista" id="v-fer" style="opacity:0">{fer}</div>')
E.s(0.05, "bank:swell_3", -31)
E.s(B.ve, "ui:organic/play", -26)
E.s(B.c1, "bank:whip_1", -29)
E.s(B.c2, "bank:whip_2", -29)
E.s(B.tambien, "ui:organic/reaction", -24)
generar(E, cuerpo, beats=B)
