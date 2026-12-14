# 02 · «Fue contador toda la vida. Ahora quiere enseñarles a la panadera y al de la ferretería a llevar su inventario
# en una hoja de cálculo.» Libro diario de 1987 (plano cenital) → la panadería → la ferretería → cuaderno tachado que se
# vuelve hoja de cálculo.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("02_barrio")
B = Beats(contador=E.w("contador"), vida=E.w("vida."), ahora=E.w("Ahora"), panadera=E.w("panadera"), ferre=E.w("ferretería"),
          inventario=E.w("inventario"), hoja=E.w("hoja"), calculo=E.w("cálculo."))
B["c1"] = round(round((B.ahora - 0.12) * FPS) / FPS, 3)
B["c2"] = round(round((B.ferre - 0.1) * FPS) / FPS, 3)

ASIENTOS = [("02/03", "Harina, 4 sacos", "312,00", ""), ("02/03", "Venta mostrador", "", "540,50"), ("03/03", "Luz y agua", "88,20", ""),
            ("04/03", "Levadura", "41,75", ""), ("05/03", "Venta mostrador", "", "612,00"), ("06/03", "Sueldos", "450,00", "")]
filas = "".join(f'<div class="ld-r" id="ld-r{k}"><span>{a}</span><span>{b}</span><span>{c}</span><span>{d}</span></div>' for k, (a, b, c, d) in enumerate(ASIENTOS))
LIBRO = f'''<div class="vista" id="v-libro"><div class="set" id="lb">
 <div class="lb-mesa"></div>
 <div class="lb-libro">
  <div class="lb-pag lb-izq"><div class="ld-t">LIBRO DIARIO · 1987</div><div class="ld-r ld-h"><span>Fecha</span><span>Concepto</span><span>Debe</span><span>Haber</span></div>{filas}</div>
  <div class="lb-pag lb-der"><div class="ld-t">&nbsp;</div><div class="ld-r ld-h"><span></span><span>Saldo</span><span></span><span></span></div>
   <div class="ld-suma" id="ld-suma">Saldo: <b>260,55</b> ✓</div><div class="ld-firma">A. Quispe M.</div></div>
  <i class="lb-lomo"></i>
 </div>
 <svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{DEFS_COMUNES}
  <g transform="translate(860 1310) rotate(-28)">{sombra(0, 8, 150, 12, .3)}<rect x="-150" y="-9" width="290" height="18" rx="9" fill="#f2c94c"/><path d="M140 -9 L174 0 L140 9Z" fill="#e8c9a0"/><path d="M166 -2 L174 0 L166 2Z" fill="#3b2a22"/><rect x="-150" y="-9" width="26" height="18" rx="4" fill="#e8613c"/></g>
  <g transform="translate(250 1560) rotate(8)">{sombra(0, 50, 120, 14, .3)}<rect x="-110" y="-90" width="220" height="190" rx="22" fill="#e9dfcb"/><rect x="-90" y="-72" width="180" height="46" rx="6" fill="#9fb59a"/>
   <text x="80" y="-38" text-anchor="end" font-family="JetBrains Mono" font-weight="600" font-size="30" fill="#2d3a2c">260.55</text>
   {''.join(f'<rect x="{-90 + i * 46}" y="{-10 + j * 34}" width="38" height="26" rx="6" fill="{"#e8613c" if (i, j) == (3, 2) else "#6d655c"}"/>' for i in range(4) for j in range(3))}</g>
  <g transform="translate(800 420) rotate(-12)" fill="none" stroke="#5a3a24" stroke-width="7">{sombra(0, 40, 120, 10, .25)}<rect x="-110" y="-30" width="96" height="62" rx="24"/><rect x="14" y="-30" width="96" height="62" rx="24"/><path d="M-14 -6 Q0 -16 14 -6"/></g>
 </svg>
</div></div>'''
CUADERNO = '''<div class="inv" id="inv">
 <div class="inv-cara inv-papel" id="inv-papel"><b>Inventario</b>
  <div>Pan francés <s>120</s> 104 ¿?</div><div>Cachitos <s>40</s> <s>38</s> ¿37?</div><div>Galletas … <s>90</s></div><div>Tortas ¿?</div><i class="inv-mancha"></i></div>
 <div class="inv-cara inv-hoja" id="inv-hoja"><div class="ih-top">''' + doc_icono(26) + '''<b>Inventario</b></div>
  <div class="ih-r ih-h"><span>Producto</span><span>Entra</span><span>Sale</span><span>Queda</span></div>
  <div class="ih-r"><span>Pan francés</span><span>120</span><span>104</span><span>16</span></div>
  <div class="ih-r"><span>Cachitos</span><span>40</span><span>37</span><span>3</span></div>
  <div class="ih-r"><span>Galletas</span><span>90</span><span>66</span><span>24</span></div></div>
</div>'''
pan = panaderia("pn", persona("pp", "panadera", 500, boca="sonrisa"), sobre_mostrador=registradora(860, 1112) + canasta(180, 1100, 190, hogaza(-40, -16, 1) + hogaza(36, -18, 1.05) + hogaza(0, -30, 0.9)))
fer = ferreteria("fe", persona("ff", "ferretero", 500, boca="sonrisa"), sobre_mostrador=caja_tornillos(210, 1112) + flexometro(860, 1112))
cuerpo = (LIBRO + f'<div class="vista" id="v-pan" style="opacity:0">{pan}</div><div class="vista" id="v-fer" style="opacity:0">{fer}</div>' + CUADERNO)
CSS = """
.lb-mesa { position:absolute; inset:0; background:repeating-linear-gradient(90deg, #a8703f 0 140px, #9c6538 140px 142px, #b07a48 142px 300px, #9c6538 300px 302px);
  box-shadow: inset 0 0 220px rgba(60,25,5,.45); }
.lb-libro { position:absolute; left:70px; top:520px; width:940px; height:640px; transform:rotate(-3deg); }
.lb-pag { position:absolute; top:0; width:470px; height:640px; background:#fbf3df; box-shadow:0 18px 40px rgba(50,20,0,.35); padding:30px 26px; font-family:serif; color:#3a3a6a; }
.lb-izq { left:0; border-radius:10px 0 0 10px; background:linear-gradient(90deg,#fbf3df 85%,#eadcc0); }
.lb-der { left:470px; border-radius:0 10px 10px 0; background:linear-gradient(270deg,#fbf3df 85%,#eadcc0); }
.lb-lomo { position:absolute; left:466px; top:0; width:8px; height:640px; background:#d8c7a6; }
.ld-t { font:700 28px serif; letter-spacing:.06em; color:#7a2e2e; margin-bottom:14px; }
.ld-r { display:grid; grid-template-columns:70px 1fr 100px 100px; height:66px; align-items:center; border-bottom:2px solid #c9d6e8; font:italic 26px serif; white-space:nowrap; }
.ld-r span:nth-child(n+3) { text-align:right; }
.ld-h { font:700 22px serif; font-style:normal; color:#7a2e2e; border-bottom:3px solid #c98f8f; height:44px; }
.ld-suma { margin-top:120px; font:italic 38px serif; color:#3a3a6a; }
.ld-suma b { font-weight:700; color:#1f6d3a; }
.ld-firma { margin-top:60px; font:italic 36px serif; color:#3a3a6a; transform:rotate(-4deg); }
.inv { position:absolute; left:190px; top:860px; width:700px; height:430px; perspective:1600px; z-index:60; }
.inv-cara { position:absolute; inset:0; border-radius:26px; backface-visibility:hidden; box-shadow:0 30px 70px rgba(60,25,5,.4); opacity:0; }
.inv-papel { background:#fffaf0 repeating-linear-gradient(180deg, transparent 0 62px, #c9d6e8 62px 64px); padding:26px 40px; font:italic 38px/64px serif; color:#3a3a6a; transform:rotate(-2deg); }
.inv-papel b { display:block; font:700 42px serif; font-style:normal; color:#7a2e2e; line-height:52px; margin-bottom:8px; }
.inv-papel s { color:#c0392b; text-decoration-thickness:4px; }
.inv-mancha { position:absolute; right:60px; bottom:50px; width:120px; height:120px; border-radius:50%; box-shadow:inset 0 0 0 10px rgba(140,80,30,.22); }
.inv-hoja { background:#fff; padding:28px 34px; font-family:var(--ui); }
.ih-top { display:flex; align-items:center; gap:14px; margin-bottom:10px; } .ih-top b { font-size:40px; color:#1f1f1f; }
.ih-r { display:grid; grid-template-columns:1.7fr 1fr 1fr 1fr; height:68px; align-items:center; border-bottom:2px solid #e9ebee; font-size:32px; padding:0 10px; }
.ih-r span:not(:first-child) { text-align:right; }
.ih-h { background:#fdf2e3; color:#5b3a1e; font-weight:700; border-radius:10px 10px 0 0; }
"""
E.s(B.contador - 0.05, "cc0:paper_2", -24)
for k in range(6):
    E.s(B.contador + 0.15 + k * 0.17, "bank:tick_%d" % (1 + k % 5), -30)
E.s(B.vida + 0.1, "ui:organic/check", -25)
E.s(B.c1, "bank:whip_2", -28)
E.s(B.c2, "bank:whip_3", -28)
E.s(B.inventario - 0.05, "cc0:paper_3", -23)
E.s(B.hoja, "bank:swish_2", -27)
E.s(B.hoja + 0.3, "ui:organic/success", -24)
generar(E, cuerpo, CSS, beats=B)
