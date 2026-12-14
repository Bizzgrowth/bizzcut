import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_04 · Bienvenida al Día 4 · tramo 64.47–96.87 del montaje · 32.40 s · gráfica.
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048): ahí no va nada.
#  1  0–3.3    "Bienvenidos al día número 4": Clawd + "Día 4" + "Prompt & AI engineering" (armado en el fotograma 0)
#  2  3.4–10.6 "Ayer… skills… tareas específicas… revisar su propio trabajo… el auditor": Skill facturar + Agente auditor (Día 3)
#  3  10.8–17.2 "Hoy… algo fundamental… comunicarnos con nuestra IA… resultados mucho mejor": Tú ↔ tu IA + medidor
#  4  17.4–26  "la diferencia: pedirle una cosa / enseñarle cómo funciona tu negocio, tu día a día": Pedir vs Enseñar
#  5  26.3–32.4 "dos conceptos: Prompt engineering (≈29.6) y AI engineering (≈30.35)": dos tarjetas grandes, quietas
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 32.40

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=48, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


CHECK = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
LUPA_B = ('<svg width="30" height="30" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="4.6" stroke-linecap="round" stroke-linejoin="round">'
          '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/></g></svg>')
FLECHA = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M5 15h18M16 7l8 8-8 8" fill="none" stroke="#fff" stroke-width="3.6" '
          'stroke-linecap="round" stroke-linejoin="round"/></svg>')
SUBE = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M15 25V6M7 13l8-8 8 8" fill="none" stroke="#fff" stroke-width="3.8" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>')
I_CHAT = '<path d="M8 10h32a3 3 0 0 1 3 3v18a3 3 0 0 1-3 3H22l-9 7v-7H8a3 3 0 0 1-3-3V13a3 3 0 0 1 3-3z"/>'
I_PERSONA = '<circle cx="24" cy="16" r="8"/><path d="M8 42c1.5-9 7.6-14 16-14s14.5 5 16 14"/>'
I_EMPRESA = '<path d="M8 42V10l16-4v36"/><path d="M24 16h16v26"/><path d="M14 16h4M14 24h4M14 32h4M30 24h4M30 32h4"/><path d="M4 42h40"/>'
I_CLIENTES = ('<circle cx="18" cy="17" r="6.5"/><path d="M5 40c1-7.5 6-11.5 13-11.5S30 32.5 31 40"/>'
              '<circle cx="34" cy="19" r="5"/><path d="M33 28.5c5.5 0 9.2 3.4 10 9.5"/>')
I_TARIFA = '<path d="M6 24V8h16l20 20-14 14z"/><circle cx="15" cy="17" r="3"/>'
I_DIA = '<rect x="6" y="10" width="36" height="32" rx="4"/><path d="M6 19h36M16 5v9M32 5v9"/><path d="M14 27h5M24 27h5M14 34h5"/>'
I_LIBRO = '<path d="M6 10c6-2 12-2 18 2v30c-6-4-12-4-18-2z"/><path d="M42 10c-6-2-12-2-18 2v30c6-4 12-4 18-2z"/>'
I_DOC = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>'


def chip_ok(cid, cls=""):
    return f'<span class="e04-ok {cls}" id="{cid}">{CHECK}</span>'


# ================================================================ 1 · Día 4
DOTS = "".join(f'<i class="e04-dot{" hecho" if k < 3 else (" hoy" if k == 3 else "")}" id="e04-dot{k}"></i>' for k in range(30))
HERO = f'''<div class="e04-l" id="e04-H">
  <div class="e04-hcw" id="e04-hcwm"><div id="e04-hcww">{clawd("e04hc", 18)}</div></div>
  <div class="e04-hk">AI CHALLENGE · 30 DÍAS</div>
  <div class="e04-hd"><span>Día</span> <span class="e04-n" id="e04-h4">4</span></div>
  <div class="e04-hs"><em>Prompt</em> &amp; <em>AI engineering</em></div>
  <div class="e04-dots" id="e04-dots">{DOTS}</div>
</div>'''

# ================================================================ encabezado (2–5)
HEAD = '''<div class="e04-head" id="e04-hd">
  <div class="e04-kw"><span class="e04-k" id="e04-k-ayer">AYER · DÍA 3</span><span class="e04-k hoy" id="e04-k-hoy">HOY · DÍA 4</span></div>
  <div class="e04-tw">
    <div class="e04-t" id="e04-t-ayer">Skills y <em>agentes</em></div>
    <div class="e04-t" id="e04-t-fund">Algo <em>fundamental</em></div>
    <div class="e04-t" id="e04-t-com">Comunicarte con <em>tu IA</em></div>
    <div class="e04-t" id="e04-t-dif">La <em>diferencia</em></div>
    <div class="e04-t" id="e04-t-dos">Dos <em>conceptos</em></div>
  </div>
</div>'''


# Composición (bloques 2–5): tarjetas de x 96 a 1380 e y 280 a 990; la esquina BR (x ≥ 1420, y ≥ 698) queda libre.
# Las tarjetas que todavía no se nombran entran "tenues" (.e04-cin.tenue) y se encienden cuando ella las dice.

# ================================================================ 2 · ayer: skill + agente auditor
def mini(fid, num, cli, tot, cls=""):
    return (f'<div class="e04-mf {cls}" id="{fid}"><div class="e04-mfl"><span class="e04-mono">{num}</span><b class="e04-mono e04-mt">{tot}</b></div>'
            f'<b class="e04-mfc">{cli}</b>{chip_ok(fid + "-ok", "xs")}</div>')


FAN = (mini("e04-m0", "FOL-2026-0015", "Logística Río Claro", "$ 546.250", "f0")
       + mini("e04-m1", "FOL-2026-0016", "Imprenta Senda", "$ 886.550", "f1")
       + mini("e04-m2", "FOL-2026-0017", "Clínica Sonríe", "$ 2.397.750", "f2"))
AYER = f'''<div class="e04-l" id="e04-Y">
  <div class="e04-card e04-mem" id="e04-sk"><div class="e04-cin">
    <div class="e04-mh"><span class="e04-mcw" id="e04-skcw">{clawd("e04sc", 14)}</span>
      <div class="e04-mid" id="e04-skid"><span class="e04-tag">SKILL</span><b class="e04-mono">facturar</b></div></div>
    <div class="e04-big" id="e04-skbig">Tareas <em>específicas</em></div>
    <div class="e04-fan">{FAN}</div>
  </div></div>
  <span class="e04-fl" id="e04-fl">{FLECHA}</span>
  <div class="e04-card e04-mem" id="e04-ag"><div class="e04-cin tenue" id="e04-agin">
    <div class="e04-mh"><span class="e04-mcw" id="e04-agcw">{clawd("e04ac", 14)}<span class="e04-lupa" id="e04-lupa">{LUPA_B}</span></span>
      <div class="e04-mid" id="e04-agid"><span class="e04-tag">AGENTE</span><b class="e04-mono">auditor</b></div></div>
    <div class="e04-big" id="e04-agbig">Revisa <em>su trabajo</em></div>
    <div class="e04-rev" id="e04-rev"><i class="e04-scan" id="e04-scan"></i></div>
    <div class="e04-chk" id="e04-chk"><span class="e04-ok xs on">{CHECK}</span>Correcta</div>
  </div></div>
</div>'''


# ================================================================ 3 · hoy: comunicarte con tu IA
def lineas(ws, cls=""):
    return "".join(f'<i class="e04-ln {cls}" style="width:{w}%"></i>' for w in ws)


COM = f'''<div class="e04-l" id="e04-C">
  <svg class="e04-canal" width="1920" height="1080" viewBox="0 0 1920 1080"><path id="e04-canal" d="M0 0" pathLength="1"/></svg>
  <div class="e04-card e04-actor" id="e04-tu"><span class="e04-av">{ico(I_PERSONA, 130, 3.2)}</span><b>Tú</b></div>
  <div class="e04-card e04-actor" id="e04-ia">
    <div class="e04-spw" id="e04-spw">{spinner("e04sp", "Thinking…")}</div>
    <span class="e04-iacw" id="e04-iacwm"><span id="e04-iacw">{clawd("e04ic", 19)}</span></span><b>Tu IA</b></div>
  <div class="e04-bub out" id="e04-b1"><span class="e04-bic">{ico(I_CHAT, 60)}</span><div class="e04-bl">{lineas([92, 70, 84])}</div></div>
  <div class="e04-bub in" id="e04-b2"><div class="e04-bl">{lineas([88, 64, 76], "ok")}</div>{chip_ok("e04-b2ok", "sm on")}</div>
  <div class="e04-card e04-met" id="e04-met">
    <b class="e04-metl">Resultados</b>
    <div class="e04-track"><i class="e04-fill" id="e04-fill"></i></div>
    <span class="e04-up" id="e04-up">{SUBE}<span>mejores</span></span>
  </div>
</div>'''

# ================================================================ 4 · la diferencia: pedir vs enseñar
CTX = [("Empresa", I_EMPRESA), ("Clientes", I_CLIENTES), ("Tarifas", I_TARIFA), ("Día a día", I_DIA)]
chips = "".join(f'<div class="e04-cx" id="e04-cx{k}"><span class="e04-ic">{ico(p, 52)}</span><b>{n}</b></div>' for k, (n, p) in enumerate(CTX))
FOLDER = ('<svg class="e04-fsvg" width="620" height="520" viewBox="0 0 620 520">'
          '<path d="M4 34a24 24 0 0 1 24-24h190l30 30h344a24 24 0 0 1 24 24v428a24 24 0 0 1-24 24H28a24 24 0 0 1-24-24z" '
          'fill="#eceeff" stroke="#5a63e8" stroke-width="4"/></svg>')
DIF = f'''<div class="e04-l" id="e04-D">
  <div class="e04-card e04-col" id="e04-pe"><div class="e04-cin tenue" id="e04-pein">
    <div class="e04-colh"><span class="e04-ic g">{ico(I_CHAT, 56)}</span><b>Pedir</b></div>
    <div class="e04-suelta" id="e04-suelta">Hazme una propuesta para un hotel.</div>
    <div class="e04-pcw" id="e04-pcwm"><span id="e04-pcw">{clawd("e04pc", 14)}</span>
      <i class="e04-q" id="e04-q0">?</i><i class="e04-q" id="e04-q1">?</i><i class="e04-q" id="e04-q2">?</i></div>
  </div></div>
  <span class="e04-vs" id="e04-vs">vs</span>
  <div class="e04-card e04-col" id="e04-en"><div class="e04-cin tenue" id="e04-enin">
    <div class="e04-colh"><span class="e04-ic">{ico(I_LIBRO, 56)}</span><b>Enseñar</b>
      <span class="e04-ecw" id="e04-ecwm"><span id="e04-ecw">{clawd("e04ec", 9)}</span>{chip_ok("e04-eok", "sm")}</span></div>
    <div class="e04-fold" id="e04-fold">{FOLDER}<span class="e04-ftab">Tu negocio</span><div class="e04-cxs">{chips}</div></div>
  </div></div>
</div>'''

# ================================================================ 5 · dos conceptos
PZ = [PIEZA[k][1] for k in ("rol", "contexto", "tarea", "formato", "limites")]
prompt_rows = "".join(f'<div class="e04-pr"><i style="background:{c}"></i><span style="width:{w}%"></span></div>'
                      for c, w in zip(PZ, [74, 90, 62, 80, 56]))
VIS1 = f'<div class="e04-pcard"><div class="e04-pk">› PROMPT</div>{prompt_rows}</div>'
VIS2 = (f'<div class="e04-env"><span class="e04-envl">entorno</span>'
        f'<span class="e04-envcw" id="e04-envcwm"><span id="e04-envcw">{clawd("e04nc", 12)}</span></span>'
        f'<div class="e04-cmd"><div class="e04-cmdh"><span class="e04-mdic">M↓</span><b class="e04-mono">CLAUDE.md</b></div>'
        f'{lineas([86, 70, 92, 60])}</div>'
        f'<div class="e04-tags"><span>reglas</span><span>contexto</span></div></div>')


def concepto(n, titulo, sub, vis):
    return (f'<div class="e04-card e04-con" id="e04-co{n}"><span class="e04-num off" id="e04-num{n}">{n}</span>'
            f'<div class="e04-cin tenue" id="e04-coin{n}"><b class="e04-cot">{titulo}</b>'
            f'<span class="e04-cos">{sub}</span>{vis}</div></div>')


DOS = f'''<div class="e04-l" id="e04-P">
  {concepto(1, "Prompt<br><em>engineering</em>", "Instrucciones claras", VIS1)}
  {concepto(2, "AI<br><em>engineering</em>", "Contexto y reglas", VIS2)}
</div>'''

CSS_PROPIO = r'''
.e04-l { position: absolute; inset: 0; }
.e04-mono { font-family: var(--mono); }
.e04-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 36px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 30px 56px -24px rgba(52, 58, 150, .28); }
.e04-cin { position: absolute; inset: 0; }
.e04-cin.tenue { opacity: .16; }
.e04-ic { width: 96px; height: 96px; flex: none; border-radius: 28px; background: #eceeff; color: #5a63e8; display: grid; place-items: center; }
.e04-ic.g { background: #f1ede4; color: #6b7078; }
.e04-ic svg, .e04-ok svg, .e04-fl svg, .e04-up svg, .e04-lupa svg { display: block; }
.e04-ok { position: absolute; width: 70px; height: 70px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 0 0 6px #fff, 0 10px 20px -6px rgba(63, 143, 107, .55); opacity: 0; }
.e04-ok svg { width: 38px; height: 38px; }
.e04-ok.sm { width: 62px; height: 62px; }
.e04-ok.xs { width: 54px; height: 54px; box-shadow: 0 0 0 4px #fff, 0 6px 14px -6px rgba(63, 143, 107, .55); }
.e04-ok.xs svg { width: 30px; height: 30px; }
.e04-ok.on { position: relative; opacity: 1; box-shadow: none; }
/* ---------- 1 · hero ---------- */
.e04-hcw { position: absolute; left: 0; right: 0; top: 78px; display: flex; justify-content: center; }
.e04-hcw .clawd { display: block; }
.e04-hk { position: absolute; left: 0; right: 0; margin: 0 auto; top: 250px; width: max-content; padding: 12px 28px; border-radius: 999px;
  background: #eceeff; color: #4a52c9; font: 800 28px var(--font); letter-spacing: .16em; }
.e04-hd { position: absolute; left: 0; right: 0; top: 304px; text-align: center; font: 800 250px/1 var(--font); letter-spacing: -.05em; color: var(--ink); }
.e04-hd span { display: inline-block; }
.e04-n { color: #5a63e8; }
.e04-hs { position: absolute; left: 0; right: 0; top: 568px; text-align: center; font: 800 100px/1 var(--font); letter-spacing: -.04em; color: var(--ink); }
.e04-hs em { font-style: normal; color: #5a63e8; }
.e04-dots { position: absolute; left: 0; right: 0; margin: 0 auto; top: 744px; width: max-content; display: flex; gap: 8px; align-items: center; }
.e04-dot { display: block; width: 20px; height: 20px; border-radius: 50%; border: 3px solid #dcd4c5; }
.e04-dot.hecho { background: #3f8f6b; border-color: #3f8f6b; }
.e04-dot.hoy { width: 30px; height: 30px; background: #5a63e8; border-color: #5a63e8; box-shadow: 0 0 0 6px rgba(90, 99, 232, .18); }
/* ---------- encabezado ---------- */
.e04-head { position: absolute; left: 96px; top: 50px; }
.e04-kw { position: relative; height: 56px; }
.e04-k { position: absolute; left: 0; top: 0; display: inline-flex; align-items: center; padding: 12px 26px; border-radius: 999px; background: #eceeff; color: #4a52c9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; opacity: 0; }
.e04-k.hoy { background: #5a63e8; color: #fff; }
.e04-tw { position: relative; margin-top: 14px; height: 110px; }
.e04-t { position: absolute; left: 0; top: 0; font: 800 104px/1 var(--font); letter-spacing: -.04em; color: var(--ink); white-space: nowrap; opacity: 0; }
.e04-t em { font-style: normal; color: #5a63e8; }
/* ---------- 2 · ayer (tarjetas 612 × 710) ---------- */
.e04-mem { top: 280px; width: 612px; height: 710px; opacity: 0; overflow: visible; }
.e04-mem .e04-cin { padding: 40px 44px; }
#e04-sk { left: 96px; } #e04-ag { left: 768px; }
.e04-mh { display: flex; align-items: center; gap: 34px; height: 120px; }
#e04-ag .e04-mh { gap: 50px; }
.e04-mcw { position: relative; display: block; width: 154px; height: 112px; flex: none; }
.e04-mcw .clawd { display: block; }
.e04-tag { display: inline-block; padding: 6px 15px; border-radius: 9px; background: #5a63e8; color: #fff; font: 800 22px var(--font); letter-spacing: .14em; }
.e04-mid b { display: block; margin-top: 8px; font-size: 54px; font-weight: 700; color: var(--ink); }
.e04-lupa { position: absolute; right: -26px; bottom: -12px; width: 62px; height: 62px; border-radius: 50%; background: #5a63e8; display: grid; place-items: center;
  box-shadow: 0 0 0 5px #fff; }
.e04-lupa svg { width: 34px; height: 34px; }
.e04-big { margin-top: 34px; font: 800 58px var(--font); letter-spacing: -.035em; white-space: nowrap; opacity: 0; }
.e04-big em { font-style: normal; color: #5a63e8; }
.e04-fan { position: absolute; left: 36px; right: 36px; bottom: 50px; height: 290px; }
.e04-mf { position: absolute; left: 0; right: 0; height: 180px; display: flex; flex-direction: column; justify-content: center; gap: 14px; padding: 0 30px; border-radius: 24px;
  background: #fff; border: 2px solid #e6e7f6; border-top: 8px solid #5a63e8; box-shadow: 0 16px 30px -16px rgba(52, 58, 150, .38); opacity: 0; }
.e04-mfl { display: flex; justify-content: space-between; align-items: baseline; white-space: nowrap; }
.e04-mf span.e04-mono { font-size: 28px; font-weight: 700; color: #4a52c9; }
.e04-mfc { display: block; font: 800 46px var(--font); letter-spacing: -.025em; color: var(--ink); white-space: nowrap; }
.e04-mt { font-size: 32px; font-weight: 700; color: var(--ink); }
.e04-mf.f0 { top: 0; transform: scale(.9); } .e04-mf.f1 { top: 46px; transform: scale(.95); } .e04-mf.f2 { top: 110px; }
.e04-mf .e04-ok { right: -20px; top: -26px; }
.e04-mf.f0 > *, .e04-mf.f1 > * { opacity: 0; }
.e04-fl { position: absolute; left: 702px; top: 598px; width: 64px; height: 64px; border-radius: 50%; background: #5a63e8; display: grid; place-items: center;
  box-shadow: 0 0 0 7px #f6f3ec, 0 10px 20px -8px rgba(90, 99, 232, .6); opacity: 0; z-index: 3; }
.e04-rev { position: absolute; left: 36px; right: 36px; bottom: 150px; height: 180px; border-radius: 24px; border: 3px dashed #dcd4c5; overflow: hidden; }
.e04-scan { position: absolute; left: 0; top: 0; bottom: 0; width: 110px; background: linear-gradient(to right, rgba(90, 99, 232, 0), rgba(90, 99, 232, .24));
  border-right: 4px solid #5a63e8; opacity: 0; z-index: 2; }
.e04-chk { position: absolute; left: 44px; bottom: 48px; display: flex; align-items: center; gap: 18px; font: 800 50px var(--font); letter-spacing: -.03em; color: #2d6b50; opacity: 0; }
/* ---------- 3 · comunicarte ---------- */
.e04-canal { position: absolute; left: 0; top: 0; }
.e04-canal path { fill: none; stroke: #b8bdf2; stroke-width: 6; stroke-linecap: round; stroke-dasharray: .012 .02; }
.e04-actor { top: 280px; width: 440px; height: 450px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 30px; opacity: 0; }
.e04-actor b { font: 800 76px var(--font); letter-spacing: -.04em; line-height: 1; }
#e04-tu { left: 96px; } #e04-ia { left: 940px; }
.e04-av { width: 230px; height: 230px; border-radius: 50%; background: #f1ede4; color: #1e2229; display: grid; place-items: center; }
.e04-av svg { display: block; }
.e04-iacw { height: 230px; display: flex; align-items: center; }
.e04-iacw .clawd { display: block; }
.e04-spw { position: absolute; left: 50%; top: -36px; transform: translateX(-50%); display: flex; justify-content: center; opacity: 0;
  padding: 10px 26px; border-radius: 999px; background: #fff; border: 2px solid #f0d9cf; box-shadow: 0 12px 24px -14px rgba(215, 119, 87, .5); white-space: nowrap; }
.e04-spw .spin { font: 600 34px var(--mono); color: #d77757; gap: 12px; }
.e04-spw .sgw { width: 32px; height: 42px; }
.e04-spw .sg { top: 0; line-height: 42px; font-size: 32px; }
.e04-bub { position: absolute; display: flex; align-items: center; gap: 24px; padding: 34px 34px; border-radius: 32px; opacity: 0; z-index: 2;
  box-shadow: 0 22px 44px -22px rgba(52, 58, 150, .4); }
.e04-bub.out { left: 506px; top: 300px; width: 400px; background: #fff; border: 2px solid #ebe5da; border-bottom-left-radius: 8px; }
.e04-bub.in { left: 570px; top: 556px; width: 400px; background: #eceeff; border: 2px solid #cfd3fb; border-bottom-right-radius: 8px; }
.e04-bic { color: #6b7078; flex: none; } .e04-bic svg { display: block; }
.e04-bl { flex: 1; display: flex; flex-direction: column; gap: 16px; }
.e04-ln { display: block; height: 20px; border-radius: 10px; background: #e6e1d6; }
.e04-ln.ok { background: #b8bdf2; }
.e04-met { left: 96px; top: 776px; width: 1284px; height: 214px; display: flex; align-items: center; gap: 44px; padding: 0 52px; opacity: 0; }
.e04-metl { font: 800 64px var(--font); letter-spacing: -.035em; white-space: nowrap; }
.e04-track { position: relative; flex: 1; height: 52px; border-radius: 26px; background: #efeae0; overflow: hidden; }
.e04-fill { position: absolute; left: 0; top: 0; bottom: 0; width: 100%; border-radius: 26px; background: linear-gradient(90deg, #8f9dff, #5a63e8);
  transform-origin: 0 50%; transform: scaleX(.22); }
.e04-up { display: inline-flex; align-items: center; gap: 14px; padding: 14px 32px 14px 16px; border-radius: 999px; background: #3f8f6b; color: #fff;
  font: 800 46px var(--font); letter-spacing: -.02em; opacity: 0; }
.e04-up svg { width: 52px; height: 52px; background: rgba(255, 255, 255, .2); border-radius: 50%; padding: 7px; }
/* ---------- 4 · diferencia ---------- */
.e04-col { top: 280px; height: 710px; opacity: 0; overflow: visible; }
.e04-col .e04-cin { padding: 40px 44px; }
#e04-pe { left: 96px; width: 540px; } #e04-en { left: 680px; width: 700px; }
.e04-colh { position: relative; display: flex; align-items: center; gap: 28px; }
.e04-colh b { font: 800 76px var(--font); letter-spacing: -.04em; }
.e04-suelta { position: absolute; left: 44px; top: 196px; width: 452px; padding: 28px 34px; border-radius: 30px; border-bottom-left-radius: 8px;
  background: #f6f3ec; border: 2px solid #e4ded2; font: 700 42px/1.22 var(--font); letter-spacing: -.02em; color: #1e2229; opacity: 0; }
.e04-pcw { position: absolute; left: 56px; bottom: 60px; width: 154px; height: 112px; }
.e04-pcw .clawd { display: block; }
.e04-q { position: absolute; width: 64px; height: 64px; border-radius: 50%; background: #d98a1c; color: #fff; font: 800 44px/64px var(--font); font-style: normal;
  text-align: center; opacity: 0; box-shadow: 0 0 0 5px #fff; }
#e04-q0 { left: 196px; top: -14px; } #e04-q1 { left: 286px; top: -74px; } #e04-q2 { left: 360px; top: 6px; }
.e04-vs { position: absolute; left: 616px; top: 594px; width: 84px; height: 84px; border-radius: 50%; background: #1e2229; color: #fff; display: grid; place-items: center;
  font: 800 34px var(--font); letter-spacing: -.02em; box-shadow: 0 0 0 7px #f6f3ec; opacity: 0; z-index: 3; }
.e04-ecw { position: absolute; right: 56px; top: 0; width: 99px; height: 72px; }
.e04-ecw .clawd { display: block; }
.e04-ecw .e04-ok { right: -56px; top: -24px; }
.e04-fold { position: absolute; left: 40px; top: 160px; width: 620px; height: 520px; opacity: 0; }
.e04-fsvg { position: absolute; inset: 0; }
.e04-ftab { position: absolute; left: 32px; top: 10px; font: 800 30px var(--font); letter-spacing: .01em; color: #4a52c9; }
.e04-cxs { position: absolute; left: 28px; right: 28px; top: 78px; bottom: 28px; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 22px; }
.e04-cx { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 16px; background: #fff; border-radius: 26px; border: 2px solid #dfe1fa;
  box-shadow: 0 14px 26px -16px rgba(52, 58, 150, .4); opacity: 0; }
.e04-cx .e04-ic { width: 92px; height: 92px; border-radius: 26px; }
.e04-cx b { font: 800 46px var(--font); letter-spacing: -.03em; white-space: nowrap; }
/* ---------- 5 · dos conceptos (tarjetas 622 × 710) ---------- */
.e04-con { top: 280px; width: 622px; height: 710px; opacity: 0; }
#e04-co1 { left: 96px; } #e04-co2 { left: 758px; }
.e04-con .e04-cin { padding: 44px 44px 44px 172px; }
.e04-num { position: absolute; left: 44px; top: 44px; width: 104px; height: 104px; border-radius: 50%; display: grid; place-items: center;
  font: 800 60px var(--font); background: #5a63e8; color: #fff; box-shadow: 0 12px 24px -10px rgba(90, 99, 232, .6); }
.e04-num.off { background: #ebe6db; color: #a69d8a; box-shadow: none; }
.e04-cot { display: block; font: 800 74px/1 var(--font); letter-spacing: -.04em; white-space: nowrap; }
.e04-cot em { font-style: normal; color: #5a63e8; }
.e04-cos { display: block; margin: 22px 0 0 -128px; font: 700 40px var(--font); color: #6b7078; letter-spacing: -.02em; }
.e04-pcard { position: absolute; left: 44px; right: 44px; bottom: 44px; height: 340px; border-radius: 26px; background: #fbfaf7; border: 2px solid #ebe5da;
  padding: 26px 36px; display: flex; flex-direction: column; gap: 18px; }
.e04-pk { font: 800 28px var(--mono); letter-spacing: .12em; color: #4a52c9; }
.e04-pr { display: flex; align-items: center; gap: 22px; }
.e04-pr i { width: 30px; height: 30px; border-radius: 9px; flex: none; }
.e04-pr span { display: block; height: 22px; border-radius: 11px; background: #e6e1d6; }
.e04-env { position: absolute; left: 44px; right: 44px; bottom: 44px; height: 340px; border-radius: 26px; border: 3px dashed #8f9dff; background: rgba(236, 238, 255, .6); }
.e04-envl { position: absolute; left: 26px; top: -24px; padding: 6px 20px; border-radius: 999px; background: #5a63e8; color: #fff; font: 800 28px var(--font); letter-spacing: .04em; }
.e04-envcw { position: absolute; left: 40px; top: 100px; }
.e04-envcw .clawd { display: block; }
.e04-cmd { position: absolute; right: 30px; top: 34px; width: 290px; height: 186px; background: #fff; border-radius: 20px; border: 2px solid #dfe1fa;
  padding: 20px 26px; display: flex; flex-direction: column; gap: 14px; box-shadow: 0 14px 26px -16px rgba(52, 58, 150, .4); }
.e04-cmdh { display: flex; align-items: center; gap: 12px; margin-bottom: 4px; }
.e04-cmdh b { font-size: 34px; font-weight: 700; color: var(--ink); }
.e04-mdic { font: 800 20px var(--ui); color: #2b7a8c; }
.e04-cmd .e04-ln { height: 14px; }
.e04-tags { position: absolute; left: 34px; bottom: 30px; display: flex; gap: 16px; }
.e04-tags span { padding: 10px 24px; border-radius: 999px; background: #fff; border: 2px solid #cfd3fb; font: 800 34px var(--font); color: #4a52c9; }
'''

CUERPO = escena("s", 0, DUR, HERO + HEAD + AYER + COM + DIF + DOS, grafica=True)
escribir("v2_04_bienvenida", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
