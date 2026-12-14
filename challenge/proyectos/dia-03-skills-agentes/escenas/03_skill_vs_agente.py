import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
# 03 · Skills y Agentes en 1 minuto (bloque 3 del guion, 01:30–03:00). Gráfica, la cocina de Clawd.
#  0–13.4   Skill: la receta de la casa cuelga en la pared; Clawd chef la sigue paso a paso y salen 3 platos de pasta
#           iguales (hoy · mañana · en un mes).
# 13.6–25.2 Agente: entra un ayudante con su tarjeta de tarea ("Probar antes de servir"); prueba cada plato, da el
#           visto bueno y el plato pasa a la mesa.
# 25.3–41   Facturación: la receta se vuelve una factura y la tarjeta del ayudante, la hoja del auditor (Skill · cómo se factura /
#           Agente · el auditor); revisa número, cliente, precios y cobro duplicado y da el ✓; "Texto en español · sin código"; calma 34–41.
from componentes import *  # noqa: E402,F403

DUR = 41

# ------------------------------------------------------------------ plato de pasta (ícono plano, vista lateral)
PLATO = ('<svg width="184" height="129" viewBox="0 0 160 112">'
         # sombra y plato
         '<ellipse cx="80" cy="104" rx="66" ry="6" fill="#e2d9c7"/>'
         '<ellipse cx="80" cy="90" rx="76" ry="18" fill="#ffffff" stroke="#ddd4c3" stroke-width="2.5"/>'
         '<ellipse cx="80" cy="88" rx="52" ry="10" fill="#f1ece2"/>'
         # montaña de pasta
         '<path d="M30 89 C31 60 52 42 80 42 C108 42 129 60 130 89 C112 95 48 95 30 89Z" fill="#f2cd78"/>'
         '<g fill="none" stroke="#dcab45" stroke-width="2.6" stroke-linecap="round">'
         '<path d="M38 82 C46 70 58 66 66 74 C72 80 84 80 90 72"/>'
         '<path d="M70 88 C78 80 92 78 102 84 C108 88 116 86 122 80"/>'
         '<path d="M42 70 C48 58 60 54 70 58"/>'
         '<path d="M96 60 C106 56 116 62 120 72"/>'
         '<path d="M50 88 C56 84 62 84 66 88"/></g>'
         # salsa de tomate
         '<path d="M52 60 C56 48 70 42 82 42 C96 42 108 48 110 58 C104 66 96 62 88 66 C80 70 70 64 62 68 C56 70 52 66 52 60Z" fill="#d9653b"/>'
         '<path d="M60 56 C66 48 76 46 84 46" fill="none" stroke="#ec8a5f" stroke-width="3" stroke-linecap="round"/>'
         '<circle cx="74" cy="58" r="4" fill="#b84a26"/><circle cx="94" cy="54" r="3.5" fill="#b84a26"/><circle cx="86" cy="62" r="2.6" fill="#b84a26"/>'
         # queso rallado
         '<g fill="#fff8e6"><rect x="66" y="50" width="5" height="2.4" rx="1" transform="rotate(-20 68 51)"/>'
         '<rect x="98" y="60" width="5" height="2.4" rx="1" transform="rotate(25 100 61)"/>'
         '<rect x="80" y="56" width="4" height="2.2" rx="1"/></g>'
         # albahaca
         '<path d="M80 44 C78 34 86 28 94 30 C94 38 88 44 80 44Z" fill="#3f8f6b"/>'
         '<path d="M80 44 C88 40 91 35 93 31" fill="none" stroke="#2d6b50" stroke-width="1.6" stroke-linecap="round"/>'
         '<path d="M80 44 C72 38 64 40 62 46 C68 50 76 48 80 44Z" fill="#4fa57d"/>'
         '</svg>')
CHECK = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
CHECK_S = ('<svg width="20" height="20" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="5" '
           'stroke-linecap="round" stroke-linejoin="round"/></svg>')
MESA = ('<svg width="300" height="170" viewBox="0 0 300 170">'
        '<rect x="24" y="40" width="14" height="130" rx="4" fill="#cdb894"/><rect x="262" y="40" width="14" height="130" rx="4" fill="#cdb894"/>'
        '<rect x="0" y="0" width="300" height="18" rx="6" fill="#cdb894"/>'
        '<rect x="6" y="18" width="288" height="40" fill="#f8e3d8"/><rect x="6" y="52" width="288" height="6" fill="#d9653b"/></svg>')

PASOS = ["Hervir agua con sal", "Cocinar la pasta 10 min", "Sofreír ajo y tomate", "Mezclar pasta y salsa", "Servir con albahaca"]
pasos = "".join(f'<div class="sv-st" id="sv-rs{k}"><span class="sv-n" id="sv-rn{k}">{k + 1}</span><span>{p}</span></div>'
                for k, p in enumerate(PASOS))
RECETA = (f'<div class="sv-sh" id="sv-rc"><i class="sv-pin"></i><div class="sv-k">RECETA DE LA CASA</div>'
          f'<div class="sv-t">Pasta al pomodoro</div><div class="sv-steps"><div class="sv-hl" id="sv-hl"></div>{pasos}</div></div>')

TAREAS = ["Prueba cada plato", "Si algo falla, avisa", "Da el visto bueno", "Solo prueba: no cocina"]
tareas = "".join(f'<div class="sv-st"><span class="sv-b"></span><span>{t}</span></div>' for t in TAREAS)
HOJA_AYUDANTE = (f'<div class="sv-sh ag" id="sv-agsh"><i class="sv-pin g"></i><div class="sv-k g">AYUDANTE DE COCINA</div>'
                 f'<div class="sv-t">Probar antes de servir</div><div class="sv-steps">{tareas}</div></div>')
TARJETA = ('<div class="sv-card" id="sv-card"><i class="sv-pin g"></i><div class="sv-k g">TAREA</div>'
           '<div class="sv-ct">Probar antes de servir</div></div>')

# ------------------------------------------------------------------ facturación (beat final)
FILAS = [("Gestión de redes · octubre", "$1.800.000", ""), ("Soporte técnico · 3 h", "$285.000", ""),
         ("IVA 19 %", "$396.150", "sep"), ("Retención 4 %", "−$83.400", "")]
filas = "".join(f'<div class="sv-fr {c}" id="sv-fr{k}"><span>{a}</span><b>{b}</b></div>' for k, (a, b, c) in enumerate(FILAS))
FACTURA = ('<div class="sv-sh fac" id="sv-fac"><i class="sv-pin"></i>'
           '<div class="sv-fh"><div class="sv-k">FACTURA DE VENTA</div><div class="sv-num">FE-0143</div></div>'
           '<div class="sv-t">Nodo Digital S.A.S.</div>'
           '<div class="sv-para">Para: <b>Clínica Sonríe S.A.S.</b></div>'
           f'<div class="sv-ft">{filas}<div class="sv-fr tot" id="sv-frT"><span>Total a pagar</span><b>$2.397.750</b></div></div>'
           f'<span class="sv-ok big" id="sv-facok">{CHECK}</span></div>')
REVISA = ["Número que sigue", "Datos del cliente", "Precios e impuestos", "Cobro duplicado"]
CANDADO = ('<svg width="22" height="26" viewBox="0 0 22 26"><path d="M6 11V7.5a5 5 0 0 1 10 0V11" fill="none" stroke="#2d6b50" stroke-width="2.6"/>'
           '<rect x="2" y="11" width="18" height="13" rx="3" fill="#2d6b50"/><circle cx="11" cy="17" r="2" fill="#fff"/></svg>')
revisa = "".join(f'<div class="sv-st" id="sv-au{k}"><span class="sv-b" id="sv-aub{k}"></span><span class="sv-ac" id="sv-auc{k}">{CHECK_S}</span>'
                 f'<span>{t}</span></div>' for k, t in enumerate(REVISA))
AUDITOR = (f'<div class="sv-sh ag" id="sv-aud"><i class="sv-pin g"></i><div class="sv-k g">AGENTE AUDITOR</div>'
           f'<div class="sv-t">Revisar antes de enviar</div><div class="sv-steps">{revisa}'
           f'<div class="sv-st sv-regla"><span class="sv-lk">{CANDADO}</span><span>Solo lee: no cambia nada</span></div></div></div>')

SLOTS = [990, 1175, 1360]          # centros de los platos sobre la encimera (borde superior y=830)
DIAS = ["hoy", "mañana", "en un mes"]
platos = "".join(f'<div class="sv-pk" id="sv-pk{k}" style="left:{x - 92}px">{PLATO}<span class="sv-ok" id="sv-ok{k}">{CHECK}</span></div>'
                 for k, x in enumerate(SLOTS))
dias = "".join(f'<div class="sv-dia" id="sv-dia{k}" style="left:{x - 110}px">{d}</div>' for k, (x, d) in enumerate(zip(SLOTS, DIAS)))
mesa_slots = "".join(f'<i class="sv-ms" id="sv-ms{k}" style="left:{55 + k * 95 - 41}px"></i>' for k in range(3))

CUERPO = f'''
  <div class="sv-lb" id="sv-lb1"><span class="acc">Skill</span><span class="dot"> · </span>la receta</div>
  <div class="sv-lb" id="sv-lb2"><span class="sal">Agente</span><span class="dot"> · </span>el ayudante</div>

  <div class="sv-counter" id="sv-counter"></div>
  {dias}
  <div class="sv-mesa" id="sv-mesa">{MESA}{mesa_slots}<b>Mesa</b></div>

  {RECETA}
  {TARJETA}
  {FACTURA}
  {AUDITOR}
  {platos}

  <div class="sv-cw" id="sv-chef">{clawd("sv-ck", 16, hat=True)}</div>
  <div class="sv-cw" id="sv-hlp">{clawd("sv-ha", 12)}<span class="sv-ok hb" id="sv-hok">{CHECK}</span></div>

  <!-- composición final (solo para medir destinos) -->
  <div class="sv-fin" id="sv-fin-rec" style="left:330px;top:140px;width:580px;height:10px"></div>
  <div class="sv-fin" id="sv-fin-chef" style="left:128px;width:176px;height:208px"></div>
  <div class="sv-fin" id="sv-fin-hlp" style="left:1622px;width:132px;height:96px"></div>

  <div class="sv-cap" id="sv-cap0" style="left:330px"><b class="acc">Skill</b><span>cómo se factura</span></div>
  <div class="sv-cap" id="sv-cap1" style="left:1010px"><b class="sal">Agente</b><span>el auditor</span></div>
  <div class="sv-pillw"><div class="sv-pill" id="sv-pill"><i>Aa</i>Texto en español<span class="dot"> · </span>sin código</div></div>
'''

CSS = '''
.sv-lb { position: absolute; left: 0; right: 0; top: 64px; text-align: center; font: 800 84px var(--font); letter-spacing: -.03em; opacity: 0; }
.sv-lb .acc, .sv-cap .acc { color: var(--accent); }
.sv-lb .sal, .sv-cap .sal { color: var(--green); }
.dot { color: #b9b2a5; }
/* cocina */
.sv-counter { position: absolute; left: 40px; top: 830px; width: 1540px; height: 260px; background: #f0e8db; border-top: 20px solid #dccdb4; border-radius: 14px 14px 0 0; }
.sv-dia { position: absolute; top: 890px; width: 220px; text-align: center; font: 800 32px var(--font); color: #8a7f6e; opacity: 0; }
.sv-mesa { position: absolute; left: 1585px; top: 830px; width: 300px; height: 230px; opacity: 0; }
.sv-mesa svg { display: block; }
.sv-mesa b { position: absolute; left: 0; right: 0; top: 182px; text-align: center; font: 800 32px var(--font); color: #8a7f6e; }
.sv-ms { position: absolute; top: 0; width: 82px; height: 2px; }
.sv-pk { position: absolute; top: 701px; width: 184px; height: 129px; opacity: 0; z-index: 6; }
.sv-pk svg { display: block; }
.sv-ok { position: absolute; right: -14px; top: -10px; width: 52px; height: 52px; border-radius: 50%; background: var(--green);
  display: grid; place-items: center; opacity: 0; box-shadow: 0 0 0 4px var(--ground); }
.sv-ok svg { display: block; }
.sv-ok.big { right: -64px; top: auto; bottom: -30px; width: 84px; height: 84px; }
.sv-ok.big svg { width: 46px; height: 46px; }
.sv-ok.hb { right: -30px; top: -34px; width: 58px; height: 58px; }
.sv-cw { position: absolute; z-index: 5; }
.sv-cw .clawd { display: block; }
#sv-chef { left: 690px; top: 622px; }
#sv-hlp { left: 1458px; top: 734px; opacity: 0; }
/* hojas escritas */
.sv-sh { position: absolute; left: 80px; top: 238px; width: 580px; padding: 34px 38px 28px; background: #fff; border: 3px solid var(--line);
  border-radius: 22px; box-shadow: 0 6px 0 #ebe4d6; opacity: 0; z-index: 3; }
.sv-sh.ag { left: 1010px; top: 140px; }
.sv-sh.fac { left: 330px; top: 140px; }
.sv-pin { position: absolute; left: 50%; top: -13px; width: 26px; height: 26px; margin-left: -13px; border-radius: 50%; background: var(--sun); box-shadow: inset 0 -4px 0 #b7811c; }
.sv-pin.g { background: var(--green); box-shadow: inset 0 -4px 0 #2d6b50; }
.sv-k { font: 800 20px var(--font); letter-spacing: .14em; color: #a8451f; }
.sv-k.g { color: #2d6b50; }
.sv-t { margin: 6px 0 14px; font: 800 42px var(--font); letter-spacing: -.025em; line-height: 1.1; }
.sv-steps { position: relative; }
.sv-st { position: relative; display: flex; align-items: center; gap: 18px; height: 62px; padding: 0 14px; font: 600 28px var(--font); white-space: nowrap; }
.sv-n { width: 44px; height: 44px; flex: none; border-radius: 50%; border: 3px solid var(--accent); color: var(--accent); display: grid; place-items: center; font: 800 22px var(--font); }
.sv-b { width: 16px; height: 16px; margin: 0 14px; flex: none; border-radius: 50%; background: var(--green); }
.sv-ac { position: absolute; left: 18px; top: 13px; width: 36px; height: 36px; border-radius: 50%; background: var(--green); display: grid; place-items: center; opacity: 0; }
.sv-ac svg { display: block; }
.sv-regla { margin-top: 8px; border-top: 2px dashed #e4ddcf; height: 60px; color: #2d6b50; }
.sv-lk { width: 36px; margin: 0 0 0 4px; flex: none; display: grid; place-items: center; }
.sv-lk svg { display: block; }
#sv-aud .sv-st { height: 56px; }
#sv-aud .sv-ac { top: 10px; }
.sv-hl { position: absolute; left: 0; right: 0; top: 0; height: 62px; border-radius: 14px; background: var(--accent-soft); opacity: 0; }
.sv-card { position: absolute; left: 1374px; top: 400px; width: 300px; padding: 22px 26px 20px; background: #fff; border: 3px solid var(--line);
  border-radius: 18px; box-shadow: 0 5px 0 #ebe4d6; opacity: 0; z-index: 3; }
.sv-card .sv-k { font-size: 17px; }
.sv-ct { margin-top: 4px; font: 800 30px var(--font); letter-spacing: -.02em; line-height: 1.15; }
/* factura */
.sv-fh { display: flex; justify-content: space-between; align-items: baseline; }
.sv-num { font: 800 24px var(--font); color: var(--ink); letter-spacing: .02em; }
.sv-fac .sv-t { font-size: 38px; margin-bottom: 4px; }
.sv-para { font: 500 23px var(--font); color: #6b6458; margin-bottom: 14px; }
.sv-para b { font-weight: 700; color: var(--ink); }
.sv-ft { border-top: 2px solid #ece5d8; padding-top: 6px; }
.sv-fr { position: relative; display: flex; justify-content: space-between; align-items: center; height: 46px; padding: 0 10px;
  font: 600 24px var(--font); border-radius: 10px; }
.sv-fr b { font-weight: 700; font-variant-numeric: tabular-nums; }
.sv-fr.sep { margin-top: 6px; border-top: 2px dashed #e4ddcf; }
.sv-fr.tot { margin-top: 8px; height: 54px; background: var(--accent-soft); font: 800 27px var(--font); }
.sv-fr.tot b { font-weight: 800; color: #a8451f; }
/* cierre */
.sv-fin { position: absolute; top: 0; visibility: hidden; }
#sv-fin-chef { top: 418px; }
#sv-fin-hlp { top: 530px; }
.sv-cap { position: absolute; top: 690px; width: 580px; text-align: center; opacity: 0; }
.sv-cap b { display: block; font: 800 72px var(--font); letter-spacing: -.03em; line-height: 1.05; }
.sv-cap span { display: block; margin-top: 6px; font: 600 42px var(--font); color: var(--ink); }
.sv-pillw { position: absolute; left: 0; right: 0; top: 890px; display: flex; justify-content: center; }
.sv-pill { display: flex; align-items: center; gap: 18px; white-space: nowrap;
  padding: 18px 36px 18px 20px; border-radius: 999px; background: #fff; border: 3px solid var(--line); font: 800 38px var(--font); opacity: 0; }
.sv-pill i { width: 62px; height: 62px; border-radius: 50%; background: var(--accent-soft); color: #a8451f; display: grid; place-items: center;
  font: 800 28px var(--font); font-style: normal; }
'''

escribir("03_skill_vs_agente", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
