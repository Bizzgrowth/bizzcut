# Escena 01 · Hook. Bloque del guion: 1 · Gancho (facturación de Nodo Digital)
#  0–8.7    "¿Cuánto tiempo… haciendo facturas? Buscas los datos del cliente, miras qué número sigue, sacas el IVA, la retención…"
#           → factura a mano: buscar al cliente en clientes.csv, FE-0142 → ?, calculadora con IVA 19 % y retención 4 %
#  8.7–16.6 "Y si se lo pides a tu IA, hoy te queda perfecta y mañana te cambia el formato, se inventa un precio o se salta un impuesto."
#           → pedido + la FE-0143 real (Hoy) | Mañana: tres facturas distintas (formato · precio · impuesto)
# 16.6–21.4 "Y una factura mal hecha no se borra: se anula. Y quedas mal con tu cliente." → sello ANULADA
# 21.4–32   "Hoy eso se acaba… a tu manera, siempre igual, y le pones a alguien que revise cada factura…"
#           → skill facturar + 3 facturas idénticas (fe-0143.png) + el auditor les pone ✓ (calma desde 29.2)
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F403

DUR = 32

# ---------------------------------------------------------------- la factura real (assets/fe-0143.png, 3072x2012)
# Recorte: la hoja de la página (x 717–2355) desde arriba hasta "Total a pagar".
FX, FY, FW, FH = 717, 65, 1638, 1385
CHECK = ('<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">'
         '<path class="hk-ckp" pathLength="1" d="M5.5 12.5l4.2 4.2 8.8-9.4"/></svg>')


def fe(cid, w, badge=True, scan=False):
    s = w / FW
    h = round(FH * s)
    b = f'<div class="hk-ok" id="{cid}-ok">{CHECK}</div>' if badge else ""
    sc = f'<i class="hk-scan" id="{cid}-scan"></i>' if scan else ""
    return (f'<div class="hk-fe" id="{cid}" style="width:{w}px">'
            f'<div class="hk-fimg" style="height:{h}px;border-radius:{max(8, round(24 * s))}px">'
            f'<img src="assets/fe-0143.png" alt="" style="width:{3072 * s:.1f}px;left:{-FX * s:.1f}px;top:{-FY * s:.1f}px"/>{sc}</div>{b}</div>')


# ---------------------------------------------------------------- beat 1 · la factura a mano
FORM = '''<div class="hk-form" id="form">
  <div class="hk-fhd"><div><b>Nodo Digital S.A.S.</b><span>NIT 901.458.372-1</span></div>
    <div class="hk-fnum"><small>FACTURA DE VENTA</small><div class="hk-fld n" id="fdNum"><span class="hk-q2" id="numQ">?</span><span class="hk-val" id="numV">FE-0143</span></div></div></div>
  <div class="hk-fsec">FACTURAR A</div>
  <div class="hk-fld c" id="fdCli"><span class="hk-val" id="cliV">Clínica Sonríe S.A.S. · NIT 900123456-8</span></div>
  <div class="hk-it"><span>Gestión de redes sociales · octubre 2026</span><span>$ 1.800.000</span></div>
  <div class="hk-it"><span>Soporte técnico · 3 horas</span><span>$ 285.000</span></div>
  <div class="hk-tot">
    <div class="hk-tr"><span>Subtotal</span><span>$ 2.085.000</span></div>
    <div class="hk-tr"><span>IVA (19 %)</span><div class="hk-fld t" id="fdIva"><span class="hk-val" id="ivaV">$ 396.150</span></div></div>
    <div class="hk-tr"><span>Retención (4 %)</span><div class="hk-fld t" id="fdRet"><span class="hk-val" id="retV">− $ 83.400</span></div></div>
    <div class="hk-tr b"><span>Total a pagar</span><div class="hk-fld t" id="fdTot"><span class="hk-val" id="totV">$ 2.397.750</span></div></div>
  </div>
</div>'''

LUPA = ('<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#6b7078" stroke-width="2.4" stroke-linecap="round">'
        '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5l5 5"/></svg>')
CLIENTES = [("Clínica Sonríe S.A.S.", "900123456"), ("Ferretería El Tornillo Ltda.", "830054291"), ("Café Origen S.A.S.", "901287645"),
            ("Óptica Visión Clara S.A.S.", "800197268"), ("Transportes Rápido Andino S.A.S.", "900765310")]
filas = "".join(f'<div class="hk-row" id="cr{k}"><span>{n}</span><code>{nit}</code></div>' for k, (n, nit) in enumerate(CLIENTES))
T_CLI = f'''<div class="hk-tool" id="tCli"><div class="hk-th">clientes.csv</div>
  <div class="hk-srch">{LUPA}<span class="tw" id="srq">Clínica</span><span class="hk-car"></span></div>{filas}</div>'''

REG = [("FE-0140", "Café Origen S.A.S."), ("FE-0141", "Ferretería El Tornillo Ltda."), ("FE-0142", "Óptica Visión Clara S.A.S.")]
rfilas = "".join(f'<div class="hk-row" id="rr{k}"><code>{n}</code><span>{c}</span></div>' for k, (n, c) in enumerate(REG))
T_REG = f'''<div class="hk-tool" id="tReg"><div class="hk-th">facturas/registro.csv</div>
  <div class="hk-rdots">· · ·</div>{rfilas}
  <div class="hk-next" id="nxt"><code>FE-0142</code><span class="hk-arr">→</span><b>?</b></div></div>'''

KEYS = ["C", "±", "%", "÷", "7", "8", "9", "×", "4", "5", "6", "−", "1", "2", "3", "+", "0", ".", "00", "="]
kid = {"%": "kPct", "×": "kMul", "=": "kEq"}
teclas = "".join(f'<i class="hk-key{" op" if k in "÷×−+=" else ""}"{f" id={chr(34)}{kid[k]}{chr(34)}" if k in kid else ""}>{k}</i>' for k in KEYS)
T_CALC = f'''<div class="hk-tool hk-calc" id="tCalc"><div class="hk-th">Calculadora</div>
  <div class="hk-disp"><div class="hk-ex"><span id="ex1">2.085.000 × 19 %</span><span id="ex2">2.085.000 × 4 %</span></div>
    <div class="hk-res"><span id="rs0">0</span><span id="rs1">396.150</span><span id="rs2">83.400</span></div></div>
  <div class="hk-keys">{teclas}</div></div>'''

GHOSTS = ('<div class="hk-gh" id="ghCli">Clínica Sonríe S.A.S. · NIT 900123456-8</div>'
          '<div class="hk-gh" id="ghIva">$ 396.150</div><div class="hk-gh" id="ghRet">− $ 83.400</div>')
B1 = f'<div class="hk-l" id="b1">{FORM}{T_CLI}{T_REG}{T_CALC}{GHOSTS}</div>'

# ---------------------------------------------------------------- beat 2 · hoy perfecta, mañana distinta (réplicas)
PILL = ('<div class="hk-pill" id="pill"><span class="hk-chev">❯</span>'
        '<span><span class="tw" id="pq">Factura a Clínica Sonríe la gestión de redes de octubre y 3 horas de soporte.</span>'
        '<span class="tw" id="pq2">Factura a Clínica Sonríe la gestión de redes de octubre y 3 horas de soporte.</span>'
        '<span class="hk-car" id="pcar"></span></span></div>')
SPIN = f'<div class="hk-spin" id="spw">{spinner("sp", "Thinking…")}</div>'
RING = '<svg class="hk-ring" viewBox="0 0 100 40" preserveAspectRatio="none"><path pathLength="1" d="M8 22C6 8 40 3 62 5s34 8 32 18-30 15-52 13S10 32 8 22z"/></svg>'

FORMATO = ('<div class="hk-m hk-plain" id="mA"><pre>'
           'factura 143\n'
           'clinica sonrie\n\n'
           'redes octubre    1800000\n'
           'soporte 3h        285000\n'
           'iva               396150\n'
           'rete              -83400\n'
           'TOTAL            2397750</pre></div>')

PRECIO = ('<div class="hk-m hk-blue" id="mB"><div class="hk-bh"><b>Nodo Digital</b><span>FE-0143</span></div>'
          '<div class="hk-bb"><div class="hk-bto">Clínica Sonríe S.A.S.</div>'
          '<div class="hk-br"><span>Gestión de redes · oct</span><span>$ 1.800.000</span></div>'
          f'<div class="hk-br"><span>Soporte · 3 h × $ 120.000</span><span class="hk-mk" id="mk0">$ 360.000{RING}</span></div>'
          '<div class="hk-br"><span>IVA (19 %)</span><span>$ 410.400</span></div>'
          '<div class="hk-br"><span>Retención (4 %)</span><span>− $ 86.400</span></div>'
          f'<div class="hk-br t"><span>Total</span><span class="hk-mk" id="mk1">$ 2.484.000{RING}</span></div></div></div>')

IMPUESTO = ('<div class="hk-m hk-gris" id="mC"><div class="hk-gh2">FACTURA FE-0143</div>'
            '<div class="hk-gb"><div class="hk-bto">Clínica Sonríe S.A.S.</div>'
            '<div class="hk-br"><span>Subtotal</span><span>$ 2.085.000</span></div>'
            '<div class="hk-br hk-miss" id="miss"><span>IVA (19 %)</span><span>?</span></div>'
            '<div class="hk-br"><span>Retención (4 %)</span><span>− $ 83.400</span></div>'
            '<div class="hk-br t"><span>Total</span><span class="hk-bad">$ 2.001.600</span></div></div></div>')

STAMP = '<div class="hk-stamp" id="stamp">ANULADA</div>'
B2 = f'''<div class="hk-l" id="b2">
  <div class="hk-slot" id="slotHoy"></div>
  <div class="hk-lab" id="lbHoy">Hoy</div>
  <div class="hk-lab acc" id="lbMan">Mañana</div>
  <i class="hk-div" id="div"></i>
  <div class="hk-mw" id="wA">{FORMATO}</div>
  <div class="hk-mw" id="wB">{PRECIO}{STAMP}</div>
  <div class="hk-mw" id="wC">{IMPUESTO}</div>
  <div class="hk-k" id="kA">Formato</div><div class="hk-k" id="kB">Precio</div><div class="hk-k" id="kC">Impuesto</div>
  <div class="hk-ctr" id="ctr"></div>
</div>'''

# ---------------------------------------------------------------- beat 4 · la skill, el auditor y tres facturas iguales
DOCSVG = ('<svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#d9653b" stroke-width="1.8" stroke-linejoin="round">'
          '<path d="M6 2.5h8l5 5v14H6z"/><path d="M14 2.5v5h5"/><path d="M9 12.5h6M9 15.5h6M9 18.5h4" stroke-linecap="round"/></svg>')
LUPAV = ('<svg width="50" height="50" viewBox="0 0 24 24" fill="none" stroke="#3f8f6b" stroke-width="2" stroke-linecap="round">'
         '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5l5 5"/><path d="M7.6 10.6l2 2 3.6-3.8" stroke-linejoin="round"/></svg>')
SKILL = (f'<div class="hk-card" id="skill"><div class="hk-si">{DOCSVG}</div>'
         '<div class="hk-st"><b>facturar</b><span>.claude/skills/facturar/SKILL.md</span></div></div>')
AUDIT = (f'<div class="hk-card v" id="audit"><div class="hk-si v">{LUPAV}</div>'
         '<div class="hk-st"><b>auditor</b><span>.claude/agents/auditor.md</span></div></div>')
DIAS = ["1.ª vez", "2.ª vez", "3.ª vez"]
fila = "".join(f'<div class="hk-fc" id="fc{k}"><div class="hk-fl" id="fl{k}">{d}</div>{fe(f"ff{k}", 480, scan=True)}</div>' for k, d in enumerate(DIAS))
B4 = f'''<div class="hk-l" id="b4">
  <div class="hk-fila">{fila}</div>
  <div class="hk-kw" id="kw">Siempre igual</div>
  <div class="hk-an" id="anCw"></div>
</div>'''

CLAWD = f'<div class="hk-cwm" id="cwm"><div class="hk-cw" id="cw">{clawd("ck", 16)}</div></div>'

CSS = """
.hk-l { position: absolute; inset: 0; }
.hk-chev { font-family: var(--mono); color: var(--accent); font-weight: 700; }
.hk-car { display: inline-block; width: 3px; height: 1.05em; background: var(--ink); vertical-align: -0.16em; margin-left: 3px; }
/* ---- beat 1: factura a mano ---- */
.hk-form { position: absolute; left: 990px; top: 150px; width: 740px; padding: 40px 46px 36px; background: #fff; border: 2px solid var(--line);
  border-radius: 18px; box-shadow: 0 18px 50px rgba(60, 45, 30, .10); font-size: 22px; }
.hk-fhd { display: flex; justify-content: space-between; align-items: flex-start; padding-bottom: 22px; border-bottom: 3px solid var(--ink); }
.hk-fhd b { display: block; font-size: 30px; font-weight: 800; letter-spacing: -.01em; }
.hk-fhd > div:first-child span { display: block; font-size: 19px; color: var(--muted); margin-top: 6px; }
.hk-fnum { text-align: right; }
.hk-fnum small { display: block; font-size: 15px; font-weight: 700; letter-spacing: .14em; color: var(--muted); margin-bottom: 8px; }
.hk-fld { position: relative; border-bottom: 2.5px dashed #cfc6b6; min-height: 38px; }
.hk-fld.n { width: 190px; margin-left: auto; height: 46px; font-size: 34px; font-weight: 800; color: var(--accent); }
.hk-fld.c { margin: 4px 0 22px; height: 40px; font-size: 23px; font-weight: 700; }
.hk-fld.t { width: 190px; text-align: right; height: 36px; }
.hk-val { position: absolute; right: 0; bottom: 4px; white-space: nowrap; }
.hk-fld.c .hk-val { left: 0; right: auto; }
.hk-q2 { position: absolute; right: 0; bottom: 0; color: var(--sun); font-size: 40px; font-weight: 800; }
.hk-fsec { margin-top: 24px; font-size: 15px; font-weight: 800; letter-spacing: .14em; color: var(--accent); }
.hk-it { display: flex; justify-content: space-between; padding: 14px 4px; border-bottom: 1.5px solid var(--line); font-size: 21px; }
.hk-tot { width: 470px; margin: 18px 0 0 auto; }
.hk-tr { display: flex; justify-content: space-between; align-items: flex-end; padding: 8px 0; font-size: 21px; color: #4a4d52; }
.hk-tr.b { margin-top: 6px; padding-top: 12px; border-top: 2.5px solid var(--ink); font-size: 25px; font-weight: 800; color: var(--ink); }
.hk-tool { position: absolute; left: 190px; top: 210px; width: 640px; padding: 0 0 18px; background: #fff; border: 2px solid var(--line);
  border-radius: 18px; box-shadow: 0 14px 40px rgba(60, 45, 30, .08); overflow: hidden; }
.hk-th { padding: 14px 26px; background: #f1ede4; font: 700 20px var(--mono); color: #4a4d52; border-bottom: 2px solid var(--line); }
.hk-srch { display: flex; align-items: center; gap: 12px; margin: 18px 22px 10px; padding: 10px 16px; border: 2px solid var(--line); border-radius: 12px;
  font-size: 24px; font-weight: 600; }
.hk-row { display: flex; justify-content: space-between; align-items: center; gap: 20px; margin: 0 14px; padding: 13px 14px; border-radius: 10px;
  font-size: 23px; font-weight: 600; }
.hk-row code { font: 600 21px var(--mono); color: var(--muted); }
#tReg .hk-row { justify-content: flex-start; gap: 26px; }
#tReg .hk-row code { color: var(--ink); font-size: 23px; }
.hk-row.on { background: #fbefd2; box-shadow: inset 0 0 0 2px var(--sun); }
.hk-rdots { padding: 12px 28px 2px; font-size: 22px; color: #b9b2a5; }
.hk-next { display: flex; align-items: center; gap: 22px; justify-content: center; margin-top: 26px; font-size: 56px; font-weight: 800; }
.hk-next code { font: 800 50px var(--mono); }
.hk-arr { color: var(--muted); }
.hk-next b { color: var(--sun); font-size: 70px; }
.hk-calc { width: 520px; left: 250px; top: 190px; }
.hk-disp { margin: 18px 22px 14px; padding: 14px 22px; border-radius: 14px; background: #f1ede4; text-align: right; height: 128px; position: relative; }
.hk-ex { position: relative; height: 32px; font: 600 24px var(--mono); color: var(--muted); }
.hk-res { position: relative; height: 70px; font-size: 60px; font-weight: 800; letter-spacing: -.02em; }
.hk-ex span, .hk-res span { position: absolute; right: 0; top: 0; }
.hk-keys { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; margin: 0 22px; }
.hk-key { display: grid; place-items: center; height: 58px; border-radius: 12px; background: #f4f1ea; font-style: normal; font-size: 26px; font-weight: 700; color: #4a4d52; }
.hk-key.op { background: var(--accent-soft); color: #a8451f; }
.hk-gh { position: absolute; left: 0; top: 0; white-space: nowrap; font-size: 23px; font-weight: 700; padding: 4px 10px; border-radius: 8px;
  background: #fbefd2; box-shadow: 0 8px 20px rgba(120, 90, 20, .18); }
#ghIva, #ghRet { font-size: 22px; font-weight: 600; }
/* ---- beat 2 ---- */
.hk-pill { position: absolute; left: 0; right: 0; margin: 0 auto; width: max-content; top: 70px; display: flex; align-items: center; gap: 18px; white-space: nowrap;
  min-width: 600px; padding: 18px 32px; background: #fff; border: 2px solid var(--line); border-radius: 22px;
  box-shadow: 0 10px 30px rgba(60, 45, 30, .06); font-size: 30px; font-weight: 600; }
.hk-spin { position: absolute; left: 0; right: 0; top: 176px; display: flex; justify-content: center; font-size: 28px; }
.hk-spin .sgw { width: 22px; height: 36px; }
.hk-fe { position: absolute; }
.hk-fimg { position: relative; overflow: hidden; background: #fff; box-shadow: 0 18px 50px rgba(60, 45, 30, .12), 0 0 0 1px rgba(60, 45, 30, .08); }
.hk-fimg img { position: absolute; max-width: none; }
.hk-ok { position: absolute; right: -22px; top: -22px; width: 66px; height: 66px; border-radius: 50%; background: var(--green);
  display: grid; place-items: center; box-shadow: 0 8px 20px rgba(63, 143, 107, .35); }
.hk-ok svg { width: 40px; height: 40px; }
.hk-ckp { stroke-dasharray: 1; stroke-dashoffset: 1; }
.hk-scan { position: absolute; left: 0; right: 0; top: 0; height: 70px; background: linear-gradient(to bottom, rgba(63, 143, 107, 0), rgba(63, 143, 107, .28));
  border-bottom: 3px solid var(--green); opacity: 0; }
#feA { left: 540px; top: 236px; }
.hk-slot { position: absolute; left: 70px; top: 360px; width: 380px; height: 10px; }
.hk-lab { position: absolute; top: 262px; font-size: 46px; font-weight: 800; letter-spacing: -.02em; color: var(--green); text-align: center; }
#lbHoy { left: 70px; width: 380px; }
#lbMan { left: 560px; width: 1280px; color: var(--accent); }
.hk-div { position: absolute; left: 505px; top: 276px; width: 0; height: 640px; border-left: 3px dashed #d8d0c1; }
.hk-mw { position: absolute; width: 400px; }
#wA { left: 560px; top: 372px; } #wB { left: 1000px; top: 360px; } #wC { left: 1440px; top: 380px; }
.hk-m { background: #fff; border: 2px solid var(--line); border-radius: 16px; overflow: hidden; box-shadow: 0 14px 40px rgba(60, 45, 30, .09); }
.hk-plain pre { margin: 0; padding: 28px 26px; font: 400 20px/1.6 var(--mono); color: #3a3d42; height: 380px; }
.hk-blue { border-radius: 10px; }
.hk-bh { display: flex; justify-content: space-between; align-items: baseline; padding: 18px 24px; background: #3a3d42; color: #fff; }
.hk-bh b { font-size: 24px; } .hk-bh span { font: 700 20px var(--mono); }
.hk-bb, .hk-gb { padding: 14px 24px 18px; }
.hk-bto { font-size: 21px; font-weight: 800; padding: 6px 0 10px; }
.hk-br { display: flex; justify-content: space-between; align-items: center; padding: 10px 0; border-bottom: 1px solid #e6e1d7; font-size: 19px; font-weight: 600; }
.hk-br:last-child { border-bottom: none; }
.hk-br.t { font-weight: 800; font-size: 22px; border-top: 2px solid #3a3d42; }
.hk-gris { border-radius: 4px; font-family: "Serif"; }
.hk-gh2 { padding: 18px 24px; background: #ece8df; font-size: 21px; letter-spacing: .08em; color: #4a4d52; }
.hk-gris .hk-bto, .hk-gris .hk-br { font-family: "Serif"; font-weight: 500; }
.hk-miss { margin: 4px -10px; padding: 10px; border: 2.5px dashed #c8432b; border-radius: 8px; color: #c8432b; background: #fdf0ec; }
.hk-miss span:last-child { font-size: 26px; font-weight: 800; }
.hk-mk { position: relative; color: #c8432b; font-weight: 800; }
.hk-bad { color: #c8432b; font-weight: 800; }
.hk-ring { position: absolute; left: -16px; top: -12px; width: calc(100% + 32px); height: calc(100% + 24px); overflow: visible; }
.hk-ring path { fill: none; stroke: #c8432b; stroke-width: 3; stroke-linecap: round; stroke-dasharray: 1; stroke-dashoffset: 1; vector-effect: non-scaling-stroke; }
.hk-k { position: absolute; top: 860px; width: 400px; text-align: center; font-size: 36px; font-weight: 800; color: var(--accent); letter-spacing: -.01em; }
#kA { left: 560px; } #kB { left: 1000px; } #kC { left: 1440px; }
.hk-ctr { position: absolute; left: 760px; top: 250px; width: 400px; height: 10px; }
/* ---- beat 3: sello ---- */
.hk-stamp { position: absolute; left: 50%; top: 46%; width: max-content; padding: 10px 28px; transform-origin: 50% 50%;
  border: 6px solid #c8432b; border-radius: 12px; color: #c8432b; font-size: 54px; font-weight: 800; letter-spacing: .12em;
  background: rgba(253, 240, 236, .85); mix-blend-mode: multiply; }
/* ---- beat 4 ---- */
.hk-card { position: absolute; top: 56px; width: 680px; display: flex; align-items: center; gap: 24px; padding: 22px 32px;
  background: #fff; border: 2.5px solid var(--accent); border-radius: 24px; box-shadow: 0 14px 40px rgba(217, 101, 59, .16); }
#skill { left: 230px; } #audit { left: 1010px; border-color: var(--green); box-shadow: 0 14px 40px rgba(63, 143, 107, .16); }
.hk-si { width: 80px; height: 80px; border-radius: 20px; background: var(--accent-soft); display: grid; place-items: center; flex: none; }
.hk-si.v { background: #dcefe5; }
.hk-st b { display: block; font-size: 44px; font-weight: 800; letter-spacing: -.02em; }
.hk-st span { display: block; font: 400 21px var(--mono); color: var(--muted); margin-top: 6px; }
.hk-fila { position: absolute; left: 180px; top: 262px; display: flex; gap: 60px; }
.hk-fc { position: relative; width: 480px; }
.hk-fc .hk-fe { position: relative; }
.hk-fc .hk-ok { right: -50px; top: -52px; }
.hk-fl { text-align: center; font-size: 34px; font-weight: 800; color: var(--muted); margin-bottom: 20px; }
.hk-kw { position: absolute; left: 0; right: 0; top: 862px; text-align: center; font-size: 92px; font-weight: 800; letter-spacing: -.035em; color: var(--accent); }
.hk-an { position: absolute; left: 400px; top: 880px; width: 160px; height: 100px; }
/* Clawd */
.hk-cwm { position: absolute; left: 150px; top: 820px; transform-origin: 0 0; }
.hk-cw { position: relative; }
"""

CUERPO = B1 + B2 + B4 + fe("feA", 840, badge=False) + SKILL + AUDIT + CLAWD + PILL + SPIN
escribir("01_hook", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
