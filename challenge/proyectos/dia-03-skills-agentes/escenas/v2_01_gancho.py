import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_01 · Gancho (0:05.3–0:42.0 del montaje, 36.7 s). Gráfica, un beat por frase de Dayanne:
#  A  0–10    "un empleado (1.6) que sepa cada tarea (3.5) · siga las instrucciones (5.4) · otros agentes (7.8) revisando (8.7)"
#             → gafete de Clawd "Empleado", tarjeta de tareas, las tareas se hacen, dos Clawd auditores las aprueban ✓
#  B  10–14.6 "eso es lo que vamos a construir (11.8) el día de hoy" → "Lo construimos hoy" + Clawd salta
#  C  14.9–20 "pedirle una instrucción a ChatGPT (16.9) no significa (17.4) un sistema (19.0)"
#             → chat genérico (sin marcas) con el pedido y una factura de Folio; "Un chat ≠ sistema"
#  D  20–29.9 "si mañana (20.3) otra IA (22.6)… diferente (26.1) · formato (27.9) · errores (28.9)"
#             → la misma factura sale distinta: formato cambiado, un precio en rojo, una línea que falta
#  E  29.9–36.7 "pero hoy (30.1) a trabajar (32.2) a nuestra manera (33.3) · skill (34.8) y agente (~36)"
#             → tres facturas de Folio idénticas + tarjeta Skill + tarjeta Agente que las aprueba ✓
# Zona de Dayanne: abajo derecha (x ≥ 1418, y ≥ 698): ahí no va nada.
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 36.7

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=48):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S}>{paths}</g></svg>'


CHECK = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
EQUIS = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M9 9l12 12M21 9L9 21" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round"/></svg>')
I_DOC = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>'
I_TAG = '<path d="M6 24V8h16l20 20-14 14z"/><circle cx="15" cy="17" r="3"/>'
I_CHART = '<path d="M7 41h34"/><rect x="11" y="24" width="6" height="13" rx="1.5"/><rect x="21" y="15" width="6" height="22" rx="1.5"/><rect x="31" y="8" width="6" height="29" rx="1.5"/>'
I_CHAT = '<path d="M8 10h32v22H22l-9 7v-7H8z"/><path d="M15 19h18M15 25h11"/>'
I_LIST = '<rect x="9" y="7" width="30" height="36" rx="4"/><path d="M17 6v-1h14v1"/><path d="M16 18l3 3 5-6M28 18h5M16 30l3 3 5-6M28 30h5"/>'
I_GEAR = ('<circle cx="24" cy="24" r="6"/><path d="M24 5v6M24 37v6M5 24h6M37 24h6M10.6 10.6l4.2 4.2M33.2 33.2l4.2 4.2M10.6 37.4l4.2-4.2M33.2 14.8l4.2-4.2"/>'
          '<circle cx="24" cy="24" r="13"/>')
I_FORMA = '<rect x="6" y="6" width="15" height="15" rx="3"/><circle cx="34.5" cy="13.5" r="7.5"/><path d="M13.5 28l8 13h-16z"/><path d="M28 30h13M28 37h9"/>'
I_PESO = '<circle cx="24" cy="24" r="17"/><path d="M29.5 17.5c-1.2-1.6-3.2-2.5-5.5-2.5-3.2 0-5.5 1.8-5.5 4.4 0 6 11.5 3.2 11.5 9.4 0 2.6-2.5 4.4-6 4.4-2.4 0-4.6-1-5.8-2.7M24 11v4M24 33v4"/>'
I_FALTA = '<rect x="6" y="9" width="36" height="9" rx="2.5"/><path d="M6 30h7M18 30h7M30 30h5M39 30h3" stroke-dasharray="0"/><path d="M6 38h36" opacity=".35"/>'
I_LUPA_B = ('<svg width="30" height="30" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/></g></svg>')
I_IA = ('<svg width="64" height="64" viewBox="0 0 48 48"><path d="M24 7l3.6 9.8L37 20.5l-9.4 3.7L24 34l-3.6-9.8L11 20.5l9.4-3.7z" fill="#fff"/>'
        '<path d="M36 30l1.6 4.2 4.2 1.6-4.2 1.6L36 41.6l-1.6-4.2-4.2-1.6 4.2-1.6z" fill="#fff" opacity=".8"/></svg>')
I_IA_S = I_IA.replace('width="64" height="64"', 'width="34" height="34"')
I_ENVIAR = ('<svg width="30" height="30" viewBox="0 0 48 48"><path d="M42 6L20 28M42 6L28 42l-8-14-14-8z" fill="none" stroke="#fff" stroke-width="4" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>')


def tile(paths, px=50, cls=""):
    return f'<span class="g1-ic {cls}">{ico(paths, px)}</span>'


# ================================================================ A · el empleado, sus tareas y los que revisan
BADGE = (f'<div class="g1-card g1-badge" id="a-badge"><div class="g1-band"><i class="g1-slot"></i></div>'
         f'<div class="g1-cw" id="a-cw">{clawd("emp", 20)}</div>'
         '<div class="g1-name">Clawd</div><div class="g1-role" id="a-role">EMPLEADO</div>'
         f'<div class="g1-instr" id="a-instr">{tile(I_DOC, 40, "s")}<span>Instrucciones</span></div></div>')

TAREAS = [("Facturar", I_DOC), ("Cotizar", I_TAG), ("Reportes", I_CHART), ("Responder clientes", I_CHAT)]
filas = "".join(f'<div class="g1-row" id="a-r{k}">{tile(p, 46)}<b>{n}</b>'
                f'<span class="g1-st"><i class="g1-bar"><i id="a-b{k}"></i></i><span class="g1-ok sm" id="a-ok{k}">{CHECK}</span></span></div>'
                for k, (n, p) in enumerate(TAREAS))
TASKS = (f'<div class="g1-card g1-tasks" id="a-tasks"><div class="g1-th">{tile(I_LIST, 50)}<span>Cada <em>tarea</em></span></div>'
         f'{filas}<i class="g1-scan" id="a-scan"></i></div>')

REV = (f'<div class="g1-card g1-rev" id="a-rev"><div class="g1-revs">'
       f'<span class="g1-rc" id="a-rc0">{clawd("rv0", 11)}<span class="g1-lupa">{I_LUPA_B}</span></span>'
       f'<span class="g1-rc" id="a-rc1">{clawd("rv1", 11)}<span class="g1-lupa">{I_LUPA_B}</span></span></div>'
       '<div class="g1-rt">Agentes</div><div class="g1-rs">que <em>revisan</em></div></div>')

A = f'''<div class="g1-l" id="A">
  <div class="g1-t" id="a-t"><span id="a-t1">Un <em>empleado</em></span><span id="a-t2">Lo <em>construimos</em> hoy</span></div>
  <div class="g1-slot2 on" id="a-sl0" style="left:600px;top:262px;width:770px;height:630px"></div>
  <div class="g1-slot2 on" id="a-sl1" style="left:1414px;top:262px;width:420px;height:400px"></div>
  {BADGE}{TASKS}{REV}
</div>'''

# ================================================================ C · un chat no es un sistema
PEDIDO = "Hazme la factura de Clínica Sonríe: redes de octubre y 3 horas de soporte."
MINI_CHAT = ('<div class="g1-cfx" id="c-fx"><div class="g1-cfh"><i>F</i><div><b>Taller Norte S.A.S.</b><span>FOL-2026-0017</span></div></div>'
             '<div class="g1-cfc">Clínica Sonríe S.A.S.</div>'
             '<div class="g1-cft"><span>Total a pagar</span><b>$ 2.397.750</b></div></div>')
CHAT = (f'<div class="g1-card g1-chat" id="c-chat"><div class="g1-chh"><i></i><i></i><i></i><span>Nuevo chat</span></div>'
        f'<div class="g1-chb"><div class="g1-bu" id="c-bu"><span class="tw" id="c-q">{PEDIDO}</span><span class="g1-car" id="c-car"></span></div>'
        f'<div class="g1-re" id="c-re"><span class="g1-av">{I_IA_S}</span><div class="g1-dots" id="c-dots"><i></i><i></i><i></i></div>{MINI_CHAT}</div></div>'
        '<div class="g1-chi"><span>Escribe un mensaje…</span><i>↑</i></div></div>')
SIS = (f'<div class="g1-card g1-sis" id="c-sis"><span class="g1-gear">{ico(I_GEAR, 86)}</span><b>Sistema</b>'
       f'<span class="g1-x" id="c-x">{EQUIS}</span></div>')
C = f'''<div class="g1-l" id="C">
  <div class="g1-t" id="c-t">Un <em>chat</em> <span class="g1-ne" id="c-ne">≠</span> <span id="c-t3">sistema</span></div>
  {CHAT}{SIS}
</div>'''

# ================================================================ D · mañana, otra IA: la misma factura sale distinta
RING = ('<svg class="g1-ring" viewBox="0 0 100 40" preserveAspectRatio="none"><path pathLength="1" '
        'd="M8 22C6 8 40 3 62 5s34 8 32 18-30 15-52 13S10 32 8 22z"/></svg>')
V1 = ('<div class="g1-crop plano" id="d-v0"><pre>FACTURA 17        clinica sonrie\n'
      'redes oct ........ 1800000\nsoporte 3h ........ 285000      TOTAL 2397750</pre></div>')
V2 = ('<div class="g1-crop" id="d-v1"><div class="g1-ch">FOL-2026-0017 · Clínica Sonríe S.A.S.</div>'
      '<div class="g1-cr"><span>Soporte técnico</span><span class="g1-mono">3 h × <em class="g1-mk">$ 120.000' + RING.replace('g1-ring', 'g1-ring r0') + '</em></span>'
      '<b class="g1-mono g1-bad">$ 360.000</b></div></div>')
V3 = ('<div class="g1-crop" id="d-v2"><div class="g1-ch">FOL-2026-0017 · Clínica Sonríe S.A.S.</div>'
      '<div class="g1-cr"><span>Redes sociales · octubre 2026</span><b class="g1-mono">$ 1.800.000</b></div>'
      '<div class="g1-cr miss" id="d-miss"><span>Soporte técnico · 3 horas</span><b class="g1-mono">?</b></div></div>')
ETQ = [("Formato", I_FORMA), ("Precio", I_PESO), ("Falta una línea", I_FALTA)]
rows = ""
for k, (n, p) in enumerate(ETQ):
    rows += (f'<div class="g1-dl" id="d-l{k}" style="top:{258 + k * 222}px">{tile(p, 46, "rojo")}<b>{n}</b></div>'
             f'<div class="g1-dw" id="d-w{k}" style="top:{250 + k * 222}px">{[V1, V2, V3][k]}</div>')
IA = (f'<div class="g1-card g1-ia" id="d-ia"><div class="g1-iah"><span class="g1-cal" id="d-cal"><small>OCT</small><span class="g1-cn"><b id="d-c30">30</b><b id="d-c31">31</b></span></span>'
      f'<span class="g1-avw"><span class="g1-avph" id="d-avph">?</span><span class="g1-av big" id="d-av">{I_IA}</span></span></div><i class="g1-ph" id="d-ph0" style="top:196px;width:230px;height:48px"></i><i class="g1-ph" id="d-ph1" style="top:282px;width:352px;height:98px"></i><b class="g1-iat" id="d-iat">Otra IA</b>'
      f'<div class="g1-pill" id="d-pill"><span class="g1-chev">❯</span><span class="tw" id="d-q">Factura a Clínica Sonríe: redes y soporte</span></div></div>')
D = f'''<div class="g1-l" id="D">
  <div class="g1-t" id="d-t"><span id="d-t1">Mañana,</span> <em id="d-t2">otra IA</em></div>
  {rows}{IA}
</div>'''


# ================================================================ E · a nuestra manera: skill + agente, siempre igual
def mfx(fid, vez):
    filas = "".join(f'<div class="g1-mr"><span>{c}</span><span class="g1-mono">{v}</span></div>' for c, v in
                    [("Redes sociales", "$ 1.800.000"), ("Soporte · 3 h", "$ 285.000")])
    tots = "".join(f'<div class="g1-mr s"><span>{c}</span><span class="g1-mono">{v}</span></div>' for c, v in
                   [("Subtotal", "$ 2.085.000"), ("IVA 19 %", "$ 396.150"), ("Retención 4 %", "− $ 83.400")])
    return (f'<div class="g1-mw" id="{fid}"><div class="g1-vez" id="{fid}-v">{vez}</div><div class="g1-mfx">'
            f'<div class="g1-mh"><i>F</i><div><b>Taller Norte</b><span class="g1-mono">FOL-2026-0017</span></div></div>'
            f'<div class="g1-mc"><small>FACTURAR A</small><b>Clínica Sonríe S.A.S.</b></div>{filas}<div class="g1-sep"></div>{tots}'
            f'<div class="g1-mt"><span>Total</span><b class="g1-mono">$ 2.397.750</b></div></div>'
            f'<span class="g1-ok" id="{fid}-ok">{CHECK}</span></div>')


slots_e = "".join(f'<div class="g1-slot2" id="e-sl{k}" style="left:{k * 440}px;top:66px;width:400px;height:570px"></div>' for k in range(3))
facts = "".join(mfx(f"e-f{k}", v) for k, v in enumerate(["1.ª vez", "2.ª vez", "3.ª vez"]))
SK = (f'<div class="g1-card g1-pc" id="e-sk">{tile(I_DOC, 52)}<div><span class="g1-tag">SKILL</span><b class="g1-mono">facturar</b>'
      '<small>Hace el trabajo</small></div></div>')
AG = (f'<div class="g1-card g1-pc" id="e-ag"><span class="g1-acw" id="e-acw">{clawd("aud", 8)}<span class="g1-lupa">{I_LUPA_B}</span></span>'
      '<div><span class="g1-tag">AGENTE</span><b class="g1-mono">auditor</b><small>Revisa antes de enviar</small></div></div>')
E = f'''<div class="g1-l" id="E">
  <div class="g1-t" id="e-t"><span id="e-t1">Hoy,</span> <span id="e-t2">a nuestra <em>manera</em></span></div>
  <div class="g1-facts">{slots_e}{facts}</div>
  <div class="g1-slot2" id="e-sl3" style="left:1414px;top:262px;width:420px;height:190px"></div>
  <div class="g1-slot2" id="e-sl4" style="left:1414px;top:476px;width:420px;height:190px"></div>{SK}{AG}
</div>'''

CSS = r'''
.g1-l { position: absolute; inset: 0; }
.g1-t { position: absolute; left: 96px; top: 74px; font: 800 104px var(--font); letter-spacing: -.04em; line-height: 1; color: var(--ink); white-space: nowrap; }
.g1-t em { font-style: normal; color: #5b3fd9; }
#a-t > span { position: absolute; left: 0; top: 0; }
.g1-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 32px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 26px 50px -22px rgba(62, 44, 140, .24); }
.g1-ic { width: 86px; height: 86px; flex: none; border-radius: 24px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.g1-ic svg { display: block; }
.g1-ic.s { width: 64px; height: 64px; border-radius: 18px; }
.g1-ic.rojo { background: #fde7ef; color: #d6336c; }
.g1-ok { position: absolute; width: 70px; height: 70px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 0 0 6px #fff, 0 10px 20px -6px rgba(63, 143, 107, .55); opacity: 0; }
.g1-ok svg { display: block; }
.g1-mono { font-family: var(--mono); }
.g1-lupa { position: absolute; right: -18px; bottom: -10px; width: 50px; height: 50px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 0 0 4px #fff; }
.g1-lupa svg { display: block; }
/* ---------- A ---------- */
.g1-badge { left: 96px; top: 262px; width: 460px; height: 630px; overflow: hidden; text-align: center; }
.g1-band { height: 170px; background: linear-gradient(160deg, #ece8ff, #ddd5ff); position: relative; }
.g1-slot { position: absolute; left: 50%; top: 26px; width: 96px; height: 20px; margin-left: -48px; border-radius: 10px; background: #fff; box-shadow: inset 0 2px 3px rgba(62, 44, 140, .25); }
.g1-cw { position: absolute; left: 0; right: 0; top: 92px; display: flex; justify-content: center; }
.g1-cw .clawd { display: block; }
.g1-name { margin-top: 112px; font: 800 64px var(--font); letter-spacing: -.035em; }
.g1-role { display: inline-block; margin-top: 10px; padding: 10px 26px; border-radius: 999px; background: #5b3fd9; color: #fff; font: 800 28px var(--font); letter-spacing: .16em; opacity: 0; }
.g1-instr { position: absolute; left: 40px; right: 40px; bottom: 40px; display: flex; align-items: center; gap: 18px; padding: 14px 18px; border-radius: 22px;
  background: #faf9fe; border: 2px solid #e8e3f6; font: 800 36px var(--font); letter-spacing: -.02em; opacity: 0; }
.g1-tasks { left: 600px; top: 262px; width: 770px; height: 630px; padding: 36px 40px; overflow: hidden; opacity: 0; }
.g1-th { display: flex; align-items: center; gap: 22px; font: 800 52px var(--font); letter-spacing: -.035em; margin-bottom: 18px; }
.g1-th em { font-style: normal; color: #5b3fd9; }
.g1-row { display: flex; align-items: center; gap: 24px; height: 114px; border-top: 2px solid #f0ece4; opacity: 0; }
.g1-row b { font: 800 42px var(--font); letter-spacing: -.03em; }
.g1-row .g1-ic { width: 78px; height: 78px; border-radius: 22px; }
.g1-st { margin-left: auto; position: relative; width: 150px; height: 70px; display: flex; align-items: center; justify-content: flex-end; }
.g1-bar { position: relative; display: block; width: 150px; height: 16px; border-radius: 8px; background: #f0ece4; overflow: hidden; }
.g1-bar i { position: absolute; inset: 0; background: #5b3fd9; border-radius: 8px; transform: scaleX(0); transform-origin: 0 50%; }
.g1-ok.sm { width: 62px; height: 62px; right: 0; top: 4px; box-shadow: 0 0 0 5px #fff, 0 8px 16px -6px rgba(63, 143, 107, .55); }
.g1-scan { position: absolute; left: 0; right: 0; top: 0; height: 90px; background: linear-gradient(to bottom, rgba(91, 63, 217, 0), rgba(91, 63, 217, .16));
  border-bottom: 4px solid #5b3fd9; opacity: 0; }
.g1-rev { left: 1414px; top: 262px; width: 420px; height: 400px; padding: 40px 38px; opacity: 0; }
.g1-revs { display: flex; gap: 50px; height: 110px; align-items: flex-end; }
.g1-rc { position: relative; display: block; }
.g1-rc .clawd { display: block; }
.g1-rt { margin-top: 44px; font: 800 64px var(--font); letter-spacing: -.035em; line-height: 1; }
.g1-rs { margin-top: 10px; font: 800 44px var(--font); letter-spacing: -.03em; color: #6b7078; }
.g1-rs em { font-style: normal; color: #3f8f6b; }
/* ---------- C ---------- */
.g1-ne { color: #d6336c; display: inline-block; }
#c-t3 { display: inline-block; }
.g1-chat { left: 96px; top: 262px; width: 1270px; height: 640px; overflow: hidden; opacity: 0; }
.g1-chh { height: 70px; display: flex; align-items: center; gap: 10px; padding: 0 28px; border-bottom: 2px solid #f0ece4; }
.g1-chh i { width: 16px; height: 16px; border-radius: 50%; background: #e4ded2; }
.g1-chh span { margin-left: 18px; font: 600 28px var(--ui); color: #6b7078; }
.g1-chb { padding: 22px 40px; display: flex; flex-direction: column; gap: 18px; }
.g1-bu { align-self: flex-end; max-width: 1040px; padding: 22px 32px; border-radius: 32px 32px 8px 32px; background: #ece8ff; font: 600 40px/1.32 var(--ui); color: #1e2229; opacity: 0; }
.g1-car { display: inline-block; width: 3px; height: 1.05em; background: #5b3fd9; vertical-align: -0.16em; margin-left: 3px; }
.g1-re { display: flex; gap: 22px; align-items: flex-start; opacity: 0; }
.g1-av { width: 72px; height: 72px; flex: none; border-radius: 50%; background: #8d95a3; display: grid; place-items: center; }
.g1-av svg { display: block; }
.g1-av.big { width: 120px; height: 120px; border-radius: 34px; background: linear-gradient(150deg, #8d95a3, #6b7280); }
.g1-dots { display: flex; gap: 12px; padding: 28px 30px; border-radius: 26px; background: #f3f0e8; }
.g1-dots i { width: 18px; height: 18px; border-radius: 50%; background: #bdb6a8; }
.g1-cfx { position: relative; width: 780px; padding: 22px 30px 20px; border-radius: 22px; background: #fff; border: 2px solid #e8e3f6; overflow: hidden; display: none;
  box-shadow: 0 16px 34px -18px rgba(62, 44, 140, .3); }
.g1-cfx::before, .g1-mfx::before, .g1-crop:not(.plano)::before { content: ""; position: absolute; left: 0; right: 0; top: 0; height: 7px; background: linear-gradient(90deg, #5b3fd9, #a891f5); }
.g1-cfh, .g1-mh { display: flex; align-items: center; gap: 16px; }
.g1-cfh i, .g1-mh i { width: 64px; height: 64px; flex: none; border-radius: 50%; background: #5b3fd9; color: #fff; font: italic 500 30px "Serif", serif; display: grid; place-items: center; }
.g1-cfh b, .g1-mh b { display: block; font: 500 36px "Serif", serif; color: #151229; }
.g1-cfh span { display: block; font: 600 28px var(--mono); color: #4a33c4; margin-top: 2px; }
.g1-cfc { margin: 10px 0 12px; font: 700 36px var(--ui); color: #151229; }
.g1-cft, .g1-mt { display: flex; justify-content: space-between; align-items: center; padding: 14px 20px; border-radius: 14px; background: #5b3fd9; color: #fff; font: 600 26px var(--ui); }
.g1-cft { font-size: 30px; padding: 14px 24px; }
.g1-cft b { font: 700 38px var(--mono); }
.g1-chi { position: absolute; left: 40px; right: 40px; bottom: 22px; height: 70px; border-radius: 37px; border: 2px solid #e4ded2; display: flex; align-items: center;
  padding: 0 14px 0 30px; font: 500 26px var(--ui); color: #9a9488; }
.g1-chi i { margin-left: auto; width: 50px; height: 50px; border-radius: 50%; background: #d8d3c8; color: #fff; font-style: normal; font-size: 28px; display: grid; place-items: center; }
.g1-sis { left: 1414px; top: 262px; width: 420px; height: 400px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 22px;
  border: 3px dashed #d4ccbd; box-shadow: none; background: rgba(255, 255, 255, .55); opacity: 0; }
.g1-gear { width: 140px; height: 140px; border-radius: 40px; background: #f0ece4; color: #9a9488; display: grid; place-items: center; }
.g1-gear svg { display: block; }
.g1-sis b { font: 800 56px var(--font); letter-spacing: -.035em; color: #6b7078; }
.g1-x { position: absolute; right: 26px; top: 26px; width: 70px; height: 70px; border-radius: 50%; background: #d6336c; display: grid; place-items: center;
  box-shadow: 0 0 0 6px #fff, 0 10px 20px -6px rgba(214, 51, 108, .55); opacity: 0; }
.g1-x svg { display: block; }
/* ---------- D ---------- */
.g1-dl { position: absolute; left: 96px; height: 180px; width: 330px; display: flex; align-items: center; gap: 20px; opacity: 0; }
.g1-dl b { font: 800 40px/1.08 var(--font); letter-spacing: -.03em; color: #d6336c; }
.g1-dw { position: absolute; left: 440px; width: 940px; height: 196px; }
.g1-crop { position: relative; height: 196px; padding: 26px 34px; border-radius: 26px; background: #fff; border: 2px solid #e8e3f6; overflow: hidden;
  box-shadow: 0 22px 44px -22px rgba(62, 44, 140, .26); opacity: 0; transition: none; }
.g1-crop.plano { border-radius: 6px; border: 2px solid #d9d4ca; background: #fdfcf9; box-shadow: 0 18px 36px -22px rgba(30, 34, 41, .25); }
.g1-crop pre { margin: 0; font: 400 28px/1.5 var(--mono); color: #4a4d52; }
.g1-crop.bad { box-shadow: 0 0 0 4px #d6336c, 0 22px 44px -22px rgba(214, 51, 108, .4); }
.g1-ch { font: 700 22px var(--mono); color: #4a33c4; letter-spacing: .02em; margin: 2px 0 14px; }
.g1-cr { display: flex; align-items: center; justify-content: space-between; gap: 30px; white-space: nowrap; height: 62px; padding: 0 10px; font: 600 32px var(--ui); color: #151229; border-top: 2px solid #f0edf8; }
.g1-cr b { font-size: 32px; font-weight: 700; }
.g1-cr .g1-mono { font-size: 30px; }
.g1-cr.miss { border: 3px dashed #d6336c; border-radius: 12px; color: #d6336c; background: #fdf0f4; height: 56px; margin-top: 4px; opacity: 0; }
.g1-cr.miss b { font-size: 36px; }
.g1-mk { position: relative; font-style: normal; color: #d6336c; font-weight: 700; }
.g1-bad { color: #d6336c; }
.g1-ring { position: absolute; left: -18px; top: -14px; width: calc(100% + 36px); height: calc(100% + 28px); overflow: visible; }
.g1-ring path { fill: none; stroke: #d6336c; stroke-width: 4; stroke-linecap: round; stroke-dasharray: 1; stroke-dashoffset: 1; vector-effect: non-scaling-stroke; }
.g1-ia { left: 1414px; top: 262px; width: 420px; height: 420px; padding: 32px 34px; opacity: 0; }
.g1-iah { display: flex; align-items: center; gap: 26px; height: 120px; }
.g1-cal { width: 104px; height: 116px; border-radius: 24px; background: #fff; border: 3px solid #e4ded2; overflow: hidden; text-align: center; opacity: 0;
  box-shadow: 0 12px 24px -14px rgba(30, 34, 41, .3); }
.g1-cal small { display: block; background: #d6336c; color: #fff; font: 800 22px var(--font); letter-spacing: .12em; padding: 4px 0; }
.g1-cn { position: relative; display: block; height: 76px; }
.g1-cal b { position: absolute; left: 0; right: 0; top: 0; display: block; font: 800 54px/76px var(--font); letter-spacing: -.03em; }
#d-av { opacity: 0; position: absolute; left: 0; top: 0; }
.g1-ph { position: absolute; left: 34px; border-radius: 16px; background: #f3f0e8; }
.g1-avw { position: relative; width: 120px; height: 120px; }
.g1-avph { position: absolute; inset: 0; border-radius: 34px; border: 3px dashed #d4ccbd; display: grid; place-items: center; font: 800 56px var(--font); color: #c4bcae; }
.g1-iat { display: block; margin-top: 22px; font: 800 60px var(--font); letter-spacing: -.035em; opacity: 0; }
.g1-pill { margin-top: 20px; display: flex; gap: 12px; align-items: flex-start; padding: 14px 20px; border-radius: 18px; background: #f3f0e8; font: 600 27px/1.3 var(--ui);
  opacity: 0; }
.g1-chev { color: #5b3fd9; font: 700 28px var(--mono); }
/* ---------- E ---------- */
.g1-slot2 { position: absolute; border: 3px dashed #dcd4c5; border-radius: 30px; opacity: 0; }
.g1-slot2.on { opacity: 1; }
.g1-facts { position: absolute; left: 96px; top: 262px; display: flex; gap: 40px; }
.g1-mw { position: relative; width: 400px; opacity: 0; }
.g1-vez { text-align: center; font: 800 34px var(--font); letter-spacing: -.02em; color: #6b7078; margin-bottom: 16px; }
.g1-mfx { position: relative; height: 570px; padding: 34px 30px 28px; border-radius: 24px; background: #fff; border: 2px solid #e8e3f6; overflow: hidden;
  box-shadow: 0 24px 46px -22px rgba(62, 44, 140, .28); }
.g1-mh i { width: 50px; height: 50px; font-size: 28px; }
.g1-mh b { font-size: 30px; }
.g1-mh span { display: block; font-size: 22px; font-weight: 700; color: #4a33c4; margin-top: 2px; }
.g1-mc { margin: 22px 0 14px; padding: 14px 16px; border-radius: 14px; background: #faf9ff; }
.g1-mc small { display: block; font: 600 16px var(--ui); letter-spacing: .12em; color: #6b6880; }
.g1-mc b { display: block; margin-top: 2px; font: 700 27px var(--ui); color: #151229; }
.g1-mr { display: flex; justify-content: space-between; white-space: nowrap; padding: 9px 4px; font: 500 24px var(--ui); color: #151229; }
.g1-mr .g1-mono { font-size: 22px; }
.g1-mr.s { color: #4b4860; padding: 6px 4px; }
.g1-sep { height: 2px; background: #ece8f8; margin: 6px 0; }
.g1-mt { position: absolute; left: 30px; right: 30px; bottom: 28px; font-size: 26px; }
.g1-mt b { font-size: 28px; font-weight: 700; }
.g1-mw .g1-ok { right: -22px; top: 32px; }
.g1-pc { left: 1414px; width: 420px; height: 190px; display: flex; align-items: center; gap: 24px; padding: 0 30px; opacity: 0; }
#e-sk { top: 262px; } #e-ag { top: 476px; }
.g1-pc b { display: block; margin-top: 6px; font-size: 40px; font-weight: 700; color: var(--ink); }
.g1-pc small { display: block; margin-top: 4px; font: 600 24px var(--font); color: #6b7078; white-space: nowrap; }
.g1-tag { display: inline-block; padding: 5px 13px; border-radius: 8px; background: #5b3fd9; color: #fff; font: 800 18px var(--font); letter-spacing: .14em; }
.g1-acw { position: relative; width: 86px; height: 86px; flex: none; display: grid; place-items: center; margin-right: 6px; }
.g1-acw .clawd { display: block; }
.g1-acw .g1-lupa { width: 44px; height: 44px; right: -16px; bottom: 0; }
.g1-acw .g1-lupa svg { width: 26px; height: 26px; }
'''

CUERPO = A + C + D + E
escribir("v2_01_gancho", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + CSS)
