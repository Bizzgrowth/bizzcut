import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_03 · Skill vs. agente en la cocina de Clawd (1:17.1–2:14.6 del montaje, 57.53 s). Gráfica.
#  0     "dos conceptos": tarjeta Skill + tarjeta Agente
#  7.4   "un restaurante": la cocina (encimera, chef, mesa del comedor)
#  9.5   "un skill… la receta": la receta de la casa; el chef la sigue paso a paso → plato 1
# 20.9   "no importa quién lo prepare… cuántas veces": otro cocinero, misma receta → platos 2 y 3 · "Siempre igual"
# 26.3   "un agente… el empleado especializado": entra el ayudante con su tarea; revisa cada plato y lo pasa a la mesa
# 38.6   "la diferencia": la receta se vuelve la factura FOL-2026-0017 (Skill · cómo se trabaja) y la tarea, la hoja
#        del auditor (Agente · una función); el auditor revisa punto por punto y la aprueba
# 51.5   "en lenguaje natural… sin miles de líneas de código": tarjeta Lenguaje natural ✓ · código ✗
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 57.53

# ------------------------------------------------------------------ estilo de la familia v2 (13 · 15 · 17 · 19)
S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=54, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


FAM = '''
.fm-head { position: absolute; left: 96px; top: 44px; z-index: 20; }
.fm-k { display: inline-flex; align-items: center; gap: 10px; padding: 12px 26px; border-radius: 999px; background: #ece8ff; color: #5b3fd9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.fm-t { margin-top: 16px; font: 800 100px var(--font); letter-spacing: -.035em; line-height: 1.02; color: var(--ink); white-space: nowrap; }
.fm-t em { font-style: normal; color: #5b3fd9; }
.fm-t em.g { color: #3f8f6b; }
.fm-t .dot { color: #c9c1b2; }
.fm-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 30px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 24px 46px -20px rgba(62, 44, 140, .22); }
.fm-mono { font-family: var(--mono); }
'''

# ------------------------------------------------------------------ plato de pasta (ícono plano, vista lateral)
PLATO = ('<svg width="170" height="119" viewBox="0 0 160 112">'
         '<ellipse cx="80" cy="104" rx="66" ry="6" fill="#e2d9c7"/>'
         '<ellipse cx="80" cy="90" rx="76" ry="18" fill="#ffffff" stroke="#ddd4c3" stroke-width="2.5"/>'
         '<ellipse cx="80" cy="88" rx="52" ry="10" fill="#f1ece2"/>'
         '<path d="M30 89 C31 60 52 42 80 42 C108 42 129 60 130 89 C112 95 48 95 30 89Z" fill="#f2cd78"/>'
         '<g fill="none" stroke="#dcab45" stroke-width="2.6" stroke-linecap="round">'
         '<path d="M38 82 C46 70 58 66 66 74 C72 80 84 80 90 72"/>'
         '<path d="M70 88 C78 80 92 78 102 84 C108 88 116 86 122 80"/>'
         '<path d="M42 70 C48 58 60 54 70 58"/>'
         '<path d="M96 60 C106 56 116 62 120 72"/>'
         '<path d="M50 88 C56 84 62 84 66 88"/></g>'
         '<path d="M52 60 C56 48 70 42 82 42 C96 42 108 48 110 58 C104 66 96 62 88 66 C80 70 70 64 62 68 C56 70 52 66 52 60Z" fill="#d9653b"/>'
         '<path d="M60 56 C66 48 76 46 84 46" fill="none" stroke="#ec8a5f" stroke-width="3" stroke-linecap="round"/>'
         '<circle cx="74" cy="58" r="4" fill="#b84a26"/><circle cx="94" cy="54" r="3.5" fill="#b84a26"/><circle cx="86" cy="62" r="2.6" fill="#b84a26"/>'
         '<g fill="#fff8e6"><rect x="66" y="50" width="5" height="2.4" rx="1" transform="rotate(-20 68 51)"/>'
         '<rect x="98" y="60" width="5" height="2.4" rx="1" transform="rotate(25 100 61)"/>'
         '<rect x="80" y="56" width="4" height="2.2" rx="1"/></g>'
         '<path d="M80 44 C78 34 86 28 94 30 C94 38 88 44 80 44Z" fill="#3f8f6b"/>'
         '<path d="M80 44 C88 40 91 35 93 31" fill="none" stroke="#2d6b50" stroke-width="1.6" stroke-linecap="round"/>'
         '<path d="M80 44 C72 38 64 40 62 46 C68 50 76 48 80 44Z" fill="#4fa57d"/>'
         '</svg>')
CHECK = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
CROSS = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M9 9l12 12M21 9L9 21" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round"/></svg>')
# mesa del comedor (vista lateral), 410 px de ancho
MESA = ('<svg width="410" height="220" viewBox="0 0 410 220">'
        '<rect x="34" y="40" width="16" height="180" rx="4" fill="#cdb894"/><rect x="360" y="40" width="16" height="180" rx="4" fill="#cdb894"/>'
        '<rect x="0" y="0" width="410" height="20" rx="7" fill="#cdb894"/>'
        '<rect x="8" y="20" width="394" height="46" fill="#ece8ff"/><rect x="8" y="60" width="394" height="7" fill="#5b3fd9"/>'
        '<rect x="0" y="216" width="410" height="4" rx="2" fill="#e2d9c7"/></svg>')

# ------------------------------------------------------------------ íconos
I_DOC = ico('<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>', 96, 3)
I_CANDADO = ('<svg width="30" height="34" viewBox="0 0 22 26"><path d="M6 11V7.5a5 5 0 0 1 10 0V11" fill="none" stroke="#2d6b50" stroke-width="2.6"/>'
             '<rect x="2" y="11" width="18" height="13" rx="3" fill="#2d6b50"/><circle cx="11" cy="17" r="2" fill="#fff"/></svg>')
I_CODE = ico('<path d="M17 14L7 24l10 10M31 14l10 10-10 10M27 9l-6 30"/>', 46, 3.4)

# ------------------------------------------------------------------ 0 · dos conceptos
CONCEPTOS = (f'<div class="fm-card k-cc" id="k-cs" style="left:96px"><span class="k-cci">{I_DOC}</span>'
             f'<b class="k-ccw">Skill</b><span class="k-ccn">01</span></div>'
             f'<div class="fm-card k-cc" id="k-ca" style="left:776px"><span class="k-cci g">{clawd("k-cac", 11)}</span>'
             f'<b class="k-ccw g">Agente</b><span class="k-ccn">02</span></div>')

# ------------------------------------------------------------------ la receta
PASOS = ["Hervir agua con sal", "Cocinar la pasta 10 min", "Sofreír ajo y tomate", "Mezclar pasta y salsa", "Servir con albahaca"]
pasos = "".join(f'<div class="k-st" id="k-rs{k}"><span class="k-n" id="k-rn{k}">{k + 1}</span><span>{p}</span></div>'
                for k, p in enumerate(PASOS))
RECETA = (f'<div class="k-sh" id="k-rc"><i class="k-pin"></i><div class="k-k">RECETA DE LA CASA</div>'
          f'<div class="k-t">Pasta al pomodoro</div><div class="k-steps"><div class="k-hl" id="k-hl"></div>{pasos}</div></div>')
TAREAS = ["Sabor y temperatura", "Que se vea perfecto", "Si algo falla, avisa", "Solo revisa: no cocina"]
tareas = "".join(f'<div class="k-st{" k-regla" if k == 3 else ""}"><span class="k-b"></span><span>{t}</span></div>' for k, t in enumerate(TAREAS))
TARJETA = (f'<div class="k-sh ag" id="k-card" style="left:96px"><i class="k-pin g"></i><div class="k-k g">SU TAREA</div>'
           f'<div class="k-t">Revisar cada plato</div><div class="k-steps">{tareas}</div></div>')

# ------------------------------------------------------------------ la diferencia: factura de Folio + hoja del auditor
FILAS = [("Redes sociales · octubre", "$ 1.800.000", ""), ("Soporte técnico · 3 h", "$ 285.000", ""),
         ("IVA 19 %", "$ 396.150", "sep"), ("Retención 4 %", "− $ 83.400", "")]
filas = "".join(f'<div class="k-fr {c}" id="k-fr{k}"><span>{a}</span><b>{b}</b></div>' for k, (a, b, c) in enumerate(FILAS))
FACTURA = ('<div class="k-sh fac" id="k-fac">'
           '<div class="k-fh"><div class="k-fe"><i>F</i><b>Taller Norte S.A.S.</b></div>'
           '<div class="k-fn"><small>FACTURA DE VENTA</small><b class="fm-mono" id="k-fnum">FOL-2026-0017</b></div></div>'
           '<div class="k-para" id="k-para"><small>FACTURAR A</small><b>Clínica Sonríe S.A.S.</b></div>'
           f'<div class="k-ft" id="k-ft">{filas}</div><div class="k-tot" id="k-frT"><span>Total a pagar</span><b class="fm-mono">$ 2.397.750</b></div>'
           f'<span class="k-ok big" id="k-facok">{CHECK}</span></div>')
REVISA = ["Número que sigue", "Datos del cliente", "Precios e impuestos", "Cobro duplicado"]
revisa = "".join(f'<div class="k-st" id="k-au{k}"><span class="k-b" id="k-aub{k}"></span><span class="k-ac" id="k-auc{k}">{CHECK}</span>'
                 f'<span>{t}</span></div>' for k, t in enumerate(REVISA))
AUDITOR = (f'<div class="k-sh ag" id="k-aud"><i class="k-pin g"></i><div class="k-k g">AGENTE AUDITOR</div>'
           f'<div class="k-t">Revisar antes de enviar</div><div class="k-steps">{revisa}'
           f'<div class="k-st k-regla"><span class="k-lk">{I_CANDADO}</span><span>Solo lee: no cambia nada</span></div></div></div>')
NATURAL = (f'<div class="fm-card k-nat" id="k-nat"><span class="k-aa">Aa<span class="k-ok nk" id="k-nok">{CHECK}</span></span><b class="k-nt">Lenguaje<br/><em>natural</em></b>'
           f'<div class="k-code" id="k-code"><span class="k-ci">{I_CODE}</span><b>Código</b><i class="k-strike" id="k-strike"></i>'
           f'<span class="k-x" id="k-x">{CROSS}</span></div></div>')

# ------------------------------------------------------------------ cocina
SLOTS = [960, 1130, 1300]          # centros de los platos sobre la encimera (borde superior y=860)
platos = "".join(f'<div class="k-pk" id="k-pk{k}" style="left:{x - 85}px">{PLATO}<span class="k-ok" id="k-ok{k}">{CHECK}</span></div>'
                 for k, x in enumerate(SLOTS))
mesa_slots = "".join(f'<i class="k-ms" id="k-ms{k}" style="left:{88 + k * 117 - 47}px"></i>' for k in range(3))

TITULOS = [("k-t0", 'Dos <em>conceptos</em>'), ("k-t1", 'Un <em>restaurante</em>'),
           ("k-t2", '<em>Skill</em><span class="dot"> · </span>la receta'),
           ("k-t3", '<em class="g">Agente</em><span class="dot"> · </span>el empleado'),
           ("k-t4", 'La <em>diferencia</em>')]
titulos = "".join(f'<div class="fm-t k-tt" id="{i}">{h}</div>' for i, h in TITULOS)

CUERPO = f'''
  <div class="fm-head"><div class="fm-k">SKILLS Y AGENTES</div><div class="k-tw">{titulos}</div></div>
  {CONCEPTOS}

  <div class="k-counter" id="k-counter"></div>
  <div class="k-mesa" id="k-mesa">{MESA}{mesa_slots}<b>Mesa</b></div>
  <div class="k-pillw"><div class="k-pill" id="k-igual"><i><svg width="30" height="30" viewBox="0 0 30 30"><path d="M6 11h18M6 19h18" stroke="#fff" stroke-width="4.4" stroke-linecap="round"/></svg></i>Siempre igual</div></div>

  {RECETA}
  {TARJETA}
  {FACTURA}
  {AUDITOR}
  {NATURAL}
  {platos}

  <div class="k-cw" id="k-chef">{clawd("k-ck", 16, hat=True)}</div>
  <div class="k-cw" id="k-chef2">{clawd("k-ck2", 16, hat=True)}</div>
  <div class="k-cw" id="k-hlp">{clawd("k-ha", 12)}<span class="k-ok hb" id="k-hok">{CHECK}</span></div>

  <!-- destinos (solo para medir) -->
  <div class="k-fin" id="k-fin-chef" style="left:130px;top:806px;width:176px;height:208px"></div>
  <div class="k-fin" id="k-fin-hlp" style="left:812px;top:858px;width:132px;height:96px"></div>
  <div class="k-fin" id="k-fin-c2" style="left:150px;top:652px;width:176px;height:208px"></div>
  <div class="k-fin" id="k-pase" style="left:1025px;top:741px;width:170px;height:119px"></div>

  <div class="k-cap" id="k-cap0" style="left:330px;width:420px"><b class="acc">Skill</b><span>cómo se trabaja</span></div>
  <div class="k-cap" id="k-cap1" style="left:970px;width:420px"><b class="sal">Agente</b><span>una función</span></div>
'''

CSS = '''
.k-tw { position: relative; height: 102px; }
.k-tt { position: absolute; left: 0; top: 0; opacity: 0; }
#k-t0 { opacity: 1; }
/* 0 · dos conceptos */
.k-cc { top: 262px; width: 600px; height: 620px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 40px; }
.k-cci { width: 210px; height: 210px; border-radius: 52px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.k-cci svg { display: block; }
.k-cci.g { background: #e8f3ec; }
.k-cci .clawd { width: 143px; height: 104px; }
.k-ccw { font: 800 120px var(--font); letter-spacing: -.04em; color: #5b3fd9; line-height: 1; }
.k-ccw.g { color: #3f8f6b; }
.k-ccn { position: absolute; left: 34px; top: 28px; font: 800 30px var(--mono); color: #c9c1b2; }
/* cocina */
.k-counter { position: absolute; left: 0; top: 860px; width: 1400px; height: 240px; background: #f0e8db; border-top: 22px solid #dccdb4;
  border-radius: 0 16px 0 0; z-index: 7; }
.k-mesa { position: absolute; left: 1450px; top: 452px; width: 410px; height: 220px; opacity: 0; }
.k-mesa svg { display: block; }
.k-mesa b { position: absolute; left: 0; right: 0; top: 118px; text-align: center; font: 800 36px var(--font); color: #8a7f6e; }
.k-ms { position: absolute; top: 0; width: 94px; height: 2px; }
.k-pk { position: absolute; top: 741px; width: 170px; height: 119px; opacity: 0; z-index: 6; }
.k-pk svg { display: block; }
.k-ok { position: absolute; right: -14px; top: -12px; width: 56px; height: 56px; border-radius: 50%; background: var(--green);
  display: grid; place-items: center; opacity: 0; box-shadow: 0 0 0 4px var(--ground); }
.k-ok svg { display: block; }
.k-ok.big { right: -30px; top: auto; bottom: -34px; width: 92px; height: 92px; }
.k-ok.big svg { width: 50px; height: 50px; }
.k-ok.nk { right: -26px; top: -18px; width: 50px; height: 50px; }
.k-ok.nk svg { width: 26px; height: 26px; }
.k-ok.hb { right: -34px; top: -38px; width: 62px; height: 62px; }
.k-cw { position: absolute; z-index: 5; }
.k-cw .clawd { display: block; }
#k-chef { left: 700px; top: 652px; }
#k-chef2 { left: 700px; top: 652px; opacity: 0; }
#k-hlp { left: 1220px; top: 764px; opacity: 0; }
.k-pillw { position: absolute; left: 880px; width: 510px; top: 930px; display: flex; justify-content: center; z-index: 8; }
.k-pill { display: flex; align-items: center; gap: 16px; white-space: nowrap; padding: 14px 32px 14px 16px; border-radius: 999px; background: #fff;
  border: 2px solid #e4dccd; font: 800 40px var(--font); letter-spacing: -.02em; opacity: 0; box-shadow: 0 14px 30px -16px rgba(62, 44, 140, .3); }
.k-pill i { width: 58px; height: 58px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center; }
.k-pill svg { display: block; }
/* hojas escritas */
.k-sh { position: absolute; left: 96px; top: 262px; width: 600px; padding: 34px 38px 26px; background: #fff; border: 2px solid #ebe5da;
  border-radius: 28px; box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 24px 46px -20px rgba(62, 44, 140, .22); opacity: 0; z-index: 3; }
.k-sh.ag { left: 790px; width: 590px; }
.k-sh.fac { width: 640px; padding: 0 0 26px; overflow: visible; }
.k-pin { position: absolute; left: 50%; top: -14px; width: 28px; height: 28px; margin-left: -14px; border-radius: 50%; background: #5b3fd9; box-shadow: inset 0 -4px 0 #3e27a8; }
.k-pin.g { background: var(--green); box-shadow: inset 0 -4px 0 #2d6b50; }
.k-k { font: 800 24px var(--font); letter-spacing: .14em; color: #5b3fd9; }
.k-k.g { color: #2d6b50; }
.k-t { margin: 8px 0 16px; font: 800 46px var(--font); letter-spacing: -.03em; line-height: 1.08; }
.k-steps { position: relative; }
.k-st { position: relative; display: flex; align-items: center; gap: 20px; height: 70px; padding: 0 14px; font: 700 34px var(--font); letter-spacing: -.015em; white-space: nowrap; }
.k-n { width: 50px; height: 50px; flex: none; border-radius: 50%; border: 3px solid #5b3fd9; color: #5b3fd9; display: grid; place-items: center; font: 800 25px var(--font); }
.k-b { width: 18px; height: 18px; margin: 0 16px; flex: none; border-radius: 50%; background: var(--green); }
.k-ac { position: absolute; left: 14px; top: 13px; width: 44px; height: 44px; border-radius: 50%; background: var(--green); display: grid; place-items: center; opacity: 0; }
.k-ac svg { display: block; width: 26px; height: 26px; }
.k-regla { margin-top: 10px; border-top: 2px dashed #e4ddcf; color: #2d6b50; font-size: 30px; }
.k-lk { width: 50px; flex: none; display: grid; place-items: center; }
.k-lk svg { display: block; }
.k-hl { position: absolute; left: 0; right: 0; top: 0; height: 70px; border-radius: 16px; background: #ece8ff; opacity: 0; }
/* factura (diseño Folio) */
.k-sh.fac::before { content: ""; position: absolute; left: 0; right: 0; top: 0; height: 8px; border-radius: 28px 28px 0 0; background: linear-gradient(90deg, #5b3fd9, #a891f5); }
.k-fh { display: flex; justify-content: space-between; align-items: center; padding: 34px 36px 20px; }
.k-fe { display: flex; align-items: center; gap: 14px; }
.k-fe i { width: 50px; height: 50px; border-radius: 50%; background: #5b3fd9; color: #fff; font: italic 500 28px "Serif", serif; display: grid; place-items: center; }
.k-fe b { font: 500 30px "Serif", serif; color: #151229; }
.k-fn { text-align: right; }
.k-fn small { display: block; font: 700 15px var(--font); letter-spacing: .12em; color: #6b6880; }
.k-fn b { display: block; margin-top: 4px; font-size: 27px; font-weight: 700; color: #4a33c4; }
.k-para { margin: 0 36px 14px; padding: 14px 20px; border-radius: 14px; background: #faf9ff; }
.k-para small { display: block; font: 700 15px var(--font); letter-spacing: .12em; color: #6b6880; }
.k-para b { font: 800 32px var(--font); letter-spacing: -.02em; color: #151229; }
.k-ft { margin: 0 36px; }
.k-fr { position: relative; display: flex; justify-content: space-between; align-items: center; height: 52px; padding: 0 12px;
  font: 600 28px var(--font); color: #2a2640; border-radius: 10px; }
.k-fr b { font: 600 27px var(--mono); }
.k-fr.sep { margin-top: 6px; border-top: 2px dashed #e7e2f3; }
.k-tot { display: flex; justify-content: space-between; align-items: center; margin: 12px 36px 0; height: 66px; padding: 0 20px;
  border-radius: 14px; background: #5b3fd9; color: #fff; font: 800 30px var(--font); }
.k-tot b { font-size: 31px; font-weight: 700; }
/* cierre */
.k-fin { position: absolute; visibility: hidden; }
.k-cap { position: absolute; top: 816px; opacity: 0; }
.k-cap b { display: block; font: 800 78px var(--font); letter-spacing: -.04em; line-height: 1.02; }
.k-cap b.acc { color: #5b3fd9; } .k-cap b.sal { color: #3f8f6b; }
.k-cap span { display: block; margin-top: 6px; font: 700 42px var(--font); letter-spacing: -.02em; color: var(--ink); white-space: nowrap; }
.k-nat { left: 1440px; top: 262px; width: 420px; height: 420px; padding: 36px 36px; display: flex; flex-direction: column; align-items: flex-start; opacity: 0; }
.k-aa { position: relative; width: 96px; height: 96px; border-radius: 28px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; font: 800 46px var(--font); }
.k-nt { margin-top: 20px; font: 800 58px var(--font); letter-spacing: -.04em; line-height: 1.02; color: var(--ink); }
.k-nt em { font-style: normal; color: #5b3fd9; }
.k-code { position: relative; margin-top: auto; width: 100%; height: 80px; display: flex; align-items: center; gap: 14px; padding: 0 16px; border-radius: 20px;
  background: #fbe7ee; color: #b0284f; opacity: 0; }
.k-code b { flex: 1; font: 800 38px var(--font); letter-spacing: -.02em; }
.k-ci svg { display: block; }
.k-strike { position: absolute; left: 76px; top: 39px; width: 146px; height: 5px; border-radius: 3px; background: #d6336c; transform-origin: 0 50%; transform: scaleX(0); }
.k-x { width: 50px; height: 50px; flex: none; border-radius: 50%; background: #d6336c; display: grid; place-items: center; opacity: 0; }
.k-x svg { display: block; }
'''

escribir("v2_03_cocina", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + FAM + CSS)
