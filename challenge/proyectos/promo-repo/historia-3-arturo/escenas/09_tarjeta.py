# 09 · Tarjeta final (escena aparte, fácil de cambiar): «¿Sabes explicar, pero te da miedo grabar pantalla? Escríbenos por DM.»
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("09_tarjeta")
B = Beats(sabes=E.w("¿Sabes"), pero=E.w("pero"), miedo=E.w("miedo"), grabar=E.w("grabar"), escribenos=E.w("Escríbenos"), dm=E.w("DM."))
AVION = '<svg width="46" height="46" viewBox="0 0 24 24"><path d="M2 11.5L21 3l-6.5 18-3.2-7.3z" fill="#fff8ee"/><path d="M11.3 13.7L21 3" stroke="#e8613c" stroke-width="1.6"/></svg>'
cuerpo = f'''<div class="vista tj">
 <div class="tj-sol"></div>
 <div class="tj-cel" id="tj-cel">{celular_frente("cl9", 300, tutorial_mini("tm9", 120), marco="#26262c")}</div>
 <div class="tj-t txt"><span class="l" id="tj-l1">¿Sabes explicar,</span><span class="l" id="tj-l2">pero te da miedo</span><span class="l" id="tj-l3"><em>grabar pantalla</em>?</span></div>
 <div class="tj-btn txt" id="tj-btn">{AVION}<span>Escríbenos por <b>DM</b></span></div>
</div>'''
CSS = """
.tj { background: radial-gradient(110% 70% at 50% 30%, #fbe6c2 0%, #f3cf96 55%, #e9aa68 100%); }
.tj-sol { position:absolute; left:540px; top:520px; width:900px; height:900px; margin:-450px; border-radius:50%; background:radial-gradient(closest-side, rgba(255,246,214,.9), rgba(255,246,214,0)); }
.tj-cel { position:absolute; left:390px; top:250px; transform:rotate(-6deg); }
.tj-t { position:absolute; left:72px; width:828px; top:930px; display:flex; flex-direction:column; align-items:center; font:800 74px/1.12 Jakarta; color:#3b2a22; text-align:center; letter-spacing:-.015em; }
.tj-t em { font-style:normal; color:#e8613c; }
.tj-t .l { display:block; opacity:0; }
.tj-btn { position:absolute; left:50%; top:1230px; transform:translateX(-50%); display:flex; align-items:center; gap:18px; padding:26px 46px; border-radius:60px;
  background:#e8613c; color:#fff8ee; font:800 54px Jakarta; white-space:nowrap; box-shadow:0 18px 40px rgba(232,97,60,.4); opacity:0; }
.tj-btn b { background:#fff8ee; color:#e8613c; padding:0 14px; border-radius:16px; margin-left:4px; }
"""
E.s(B.sabes - 0.05, "bank:swoosh_up_2", -28)
E.s(B.escribenos - 0.05, "ui:organic/send", -21)
E.s(B.dm, "bank:pop_soft_2", -26)
generar(E, cuerpo, CSS, beats=B, subs=False)
