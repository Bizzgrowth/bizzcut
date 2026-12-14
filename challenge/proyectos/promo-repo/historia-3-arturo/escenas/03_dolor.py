# 03 · «Pero aprieta grabar… y le tiembla el pulso. Se le cuela una ventana que no era. El video dura cuarenta minutos.
# Arturo lo borra. Otra vez.» Inserto de la pantalla real (sigue del gancho) → la sala: suspiro.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("03_dolor")
B = Beats(aprieta=E.w("aprieta"), grabar=E.w("grabar…"), tiembla=E.w("tiembla"), pulso=E.w("pulso."), cuela=E.w("cuela"),
          ventana=E.w("ventana"), era=E.w("era."), video=E.w("video"), dura=E.w("dura"), cuarenta=E.w("cuarenta"), minutos=E.w("minutos."),
          arturo=E.w("Arturo"), borra=E.w("borra."), otra=E.w("Otra"), vez=E.w("vez."))
B["corte"] = round(round((B.otra - 0.16) * FPS) / FPS, 3)
HOJA = hoja("h3", vacias=("B", "C", "D"), total=False)
PANT = barra_mac("Navegador", grabando=False, rid="r3") + navegador_hoja("n3", HOJA) + barra_grabar("bg3") + aviso_chat("ch3") + dialogo_borrar("dl3")
PILDORA = '<div class="pil" id="pil"><i></i><b id="pil-t">01:16</b></div>'
inserto = f'<div class="vista ins-fondo" id="v-ins"><div class="bokeh"></div>{pantalla_v("p3", PANT, lh=560)}{PILDORA}</div>'
sala_html = sala("c", persona("ca", "arturo", 520, boca="preocupada", sudor=True))
cuerpo = f'{inserto}<div class="vista" id="v-sala" style="opacity:0">{sala_html}</div>'
CSS = """
.pil { position:absolute; left:540px; top:740px; height:200px; transform:translate(-50%,-50%); display:flex; align-items:center; gap:30px; padding:0 64px 0 56px;
  border-radius:100px; background:#ff3b30; color:#fff; font:800 132px/1 Jakarta; font-variant-numeric:tabular-nums; letter-spacing:.01em; white-space:nowrap;
  box-shadow:0 0 0 8px #fff8ee, 0 30px 70px rgba(150,30,10,.45); opacity:0; z-index:50; }
.pil i { width:58px; height:58px; border-radius:14px; background:#fff; }
.ins-fondo { background: radial-gradient(120% 70% at 50% 35%, #f9dfb3 0%, #efc07f 60%, #d99a5c 100%); }
.bokeh { position:absolute; inset:0; background:
  radial-gradient(90px 90px at 120px 1500px, rgba(255,246,220,.55), transparent),
  radial-gradient(140px 140px at 900px 1580px, rgba(255,246,220,.4), transparent),
  radial-gradient(70px 70px at 980px 180px, rgba(255,246,220,.5), transparent),
  radial-gradient(120px 120px at 160px 160px, rgba(43,179,163,.25), transparent),
  radial-gradient(160px 160px at 700px 1750px, rgba(232,97,60,.18), transparent); }
"""
E.s(B.grabar + 0.02, "ui:organic/start", -21)
for k in range(5):
    E.s(B.tiembla + 0.08 + k * 0.22, "bank:click_%d" % (1 + k % 5), -29 + k * 0.5)
E.s(B.ventana - 0.04, "ui:organic/notification", -20)
import math
RACE = []   # (t, segundos) del cronómetro grande: 01:16 en «video», 40:00 en «cuarenta», 40:12 en «minutos»
n1 = 16
for k in range(n1 + 1):
    u = k / n1
    RACE.append((B.video + (B.cuarenta - B.video) * u, round(76 + (40 * 60 - 76) * u ** 2.2)))
for k in range(1, 13):
    RACE.append((B.cuarenta + (B.minutos - B.cuarenta) * k / 12, 40 * 60 + k))
B["race"] = [[round(t, 3), s] for t, s in RACE]
for k, (t, s) in enumerate(RACE[1:n1 + 1]):
    E.s(t, "bank:tick_%d" % (1 + k % 5), -30 + k * 0.25)
E.s(B.video - 0.05, "ui:organic/expand", -25)
E.s(B.minutos + 0.05, "ui:organic/warning", -24)
E.s(B.arturo - 0.25, "ui:organic/open", -26)
E.s(B.borra + 0.02, "ui:organic/press", -22)
E.s(B.borra + 0.12, "ui:organic/delete", -21)
E.s(B.corte, "bank:whoosh_3", -30)
generar(E, cuerpo, CSS, beats=B)
