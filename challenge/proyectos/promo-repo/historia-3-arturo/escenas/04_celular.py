# 04 · «Una tarde, se rinde con la pantalla. Apoya el celular en el frutero, mira a la cámara y explica como lo haría
# en persona.» Cierra la laptop → primer plano: su mano apoya el celular en el frutero → lo que ve el celular: él, grabando.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("04_celular")
B = Beats(tarde=E.w("tarde,"), rinde=E.w("rinde"), pantalla=E.w("pantalla."), apoya=E.w("Apoya"), celular=E.w("celular"), frutero=E.w("frutero,"),
          mira=E.w("mira"), camara=E.w("cámara"), explica=E.w("explica"), persona=E.w("persona."), fin=E.w("persona.", fin=True))
B["c1"] = round(round((B.apoya - 0.2) * FPS) / FPS, 3)
B["c2"] = round(round((B.mira - 0.1) * FPS) / FPS, 3)
sala_html = sala("d", persona("da", "arturo", 520, boca="preocupada"))
# primer plano del frutero (todo en una capa; Arturo desenfocado detrás)
CERCA = f'''<div class="mundo" id="cc-m"><div class="set" id="cc">
 <div class="capa" style="background:linear-gradient(180deg,#f7d6a0 0%,#efc07f 52%,#4fa99d 52%,#3e9186 100%)"></div>
 <div class="capa" style="filter:blur(14px)"><div style="position:absolute;left:40px;top:120px;width:1000px">{persona("cb", "arturo", 1000, boca="sonrisa")}</div></div>
 <div class="capa"><svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{DEFS_COMUNES}
  <defs><linearGradient id="cc-mesa" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c0834f"/><stop offset="1" stop-color="#8f5732"/></linearGradient></defs>
  <rect x="0" y="1180" width="1080" height="740" fill="url(#cc-mesa)"/><path d="M0 1180 H1080" stroke="#fff" stroke-opacity=".25" stroke-width="5"/>
  <polygon points="0,1240 1080,1300 1080,1460 0,1380" fill="#fff4cf" opacity=".18"/>
  {frutero("cc-fru", 560, 1430, 2.5)}
  <g id="cc-cel">{sombra(540, 1504, 190, 16, 0.38)}<g id="cc-celg">{celular_espalda_svg(540, 1500, 300, "#e8613c", -3)}</g></g>
  <g id="cc-mano" transform="translate(0 0)"><g transform="translate(507 879) rotate(-3)">{mano_arriba("cc-m1")}</g></g>
 </svg></div>
</div></div>'''
POV = pov_celular("pv", persona("pa", "arturo", 900, boca="sonrisa"))
cuerpo = (f'<div class="vista" id="v-sala">{sala_html}</div><div class="vista" id="v-cerca" style="opacity:0">{CERCA}</div>'
          f'<div class="vista" id="v-pov" style="opacity:0">{POV}{ui_camara("uc4")}</div>')
E.s(B.rinde, "ui:organic/close", -24)
E.s(B.pantalla - 0.1, "ui:organic/sleep", -27)
E.s(B.c1, "bank:whip_2", -29)
E.s(B.frutero - 0.05, "cc0:card_2", -22)
E.s(B.c2 - 0.08, "ui:organic/start", -22)
E.s(B.c2, "cc0:shutter_2", -27)
generar(E, cuerpo, beats=B)
