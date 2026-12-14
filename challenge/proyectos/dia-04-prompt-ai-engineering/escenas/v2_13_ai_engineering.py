import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_13 · AI engineering · tramo 372.63–401.27 del montaje · 28.64 s · gráfica.
# Esquina de Dayanne: BR (x 1420–1888, y 698–1048): ahí no va nada.
#  1  0–5.3    "el AI Engineering" (3.50): título grande, armado en el fotograma 0
#  2  5.5–8.5  "¿Qué pasa si mañana llega otro cliente?" (6.32 / 7.14): Casa Marea ✓ y entra "Cliente nuevo"
#  3  8.5–15.3 "volverle a explicar a Claude": quiénes somos (9.92) · qué vendemos (10.72) · cuánto cobramos (11.56)
#              · cómo hacemos propuestas (13.05); bucle (13.6–14.7) y "que no" (14.84): se tachan
#  4  15.4–18.6 "del prompt engineering (16.73) al AI engineering (18.03)": dos tarjetas (las de v2_04) y flecha
#  5  18.6–28.64 la tarjeta 2 se vuelve el entorno con Clawd; "las mismas instrucciones" (20.1–22.2) caen dentro;
#              "construir" (24.19) · "entorno" (24.79) · "reglas" (26.81) · "contexto" (27.49) · quieta desde 28.1
from componentes import *  # noqa
from comun4 import *  # noqa

DUR = 28.64

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=48, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


CHECK = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
FLECHA = ('<svg width="40" height="40" viewBox="0 0 30 30"><path d="M5 15h18M16 7l8 8-8 8" fill="none" stroke="#fff" stroke-width="3.6" '
          'stroke-linecap="round" stroke-linejoin="round"/></svg>')
LOOP = ('<svg width="34" height="34" viewBox="0 0 48 48"><g fill="none" stroke="currentColor" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M38 20a15 15 0 0 0-27-5M10 28a15 15 0 0 0 27 5"/><path d="M11 6v9h9M37 42v-9h-9"/></g></svg>')

I_EMPRESA = '<path d="M8 42V10l16-4v36"/><path d="M24 16h16v26"/><path d="M14 16h4M14 24h4M14 32h4M30 24h4M30 32h4"/><path d="M4 42h40"/>'
I_SERV = '<rect x="6" y="14" width="36" height="26" rx="4"/><path d="M18 14v-4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v4M6 24h36"/>'
I_TARIFA = '<path d="M6 24V8h16l20 20-14 14z"/><circle cx="15" cy="17" r="3"/>'
I_DOC = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>'
I_HOTEL = ('<path d="M9 42V15l15-8 15 8v27"/><path d="M4 42h40"/><path d="M20 42v-9h8v9"/>'
           '<path d="M16 20h3M29 20h3M16 27h3M29 27h3"/>')
I_PERSONA = '<circle cx="24" cy="16" r="8"/><path d="M8 42c1.5-9 7.6-14 16-14s14.5 5 16 14"/>'
I_CANDADO = '<rect x="9" y="21" width="30" height="21" rx="4"/><path d="M15 21v-6a9 9 0 0 1 18 0v6"/><circle cx="24" cy="31.5" r="2.4"/>'
I_CARPETA = '<path d="M5 14a3 3 0 0 1 3-3h11l4 5h17a3 3 0 0 1 3 3v19a3 3 0 0 1-3 3H8a3 3 0 0 1-3-3Z"/>'
I_NO = '<circle cx="24" cy="24" r="17"/><path d="M12 12l24 24"/>'
I_PREGUNTA = '<circle cx="24" cy="24" r="18"/><path d="M18.5 19a5.5 5.5 0 1 1 7.6 5.1c-1.3.6-2.1 1.7-2.1 3.1V29"/><path d="M24 35.5h.1"/>'

TEMAS = [("Quiénes somos", I_EMPRESA), ("Qué vendemos", I_SERV), ("Cuánto cobramos", I_TARIFA), ("Cómo hacemos propuestas", I_DOC)]
REGLAS = [("Precios reales", I_TARIFA), ("No inventar", I_NO), ("Si falta algo, pregunta", I_PREGUNTA)]


def lineas(ws, cls=""):
    return "".join(f'<i class="e13-ln {cls}" style="width:{w}%"></i>' for w in ws)


# ================================================================ encabezado (kicker + títulos que se relevan)
TITULOS = [("e13-t0", 'Otro <em>cliente</em>'), ("e13-t1", 'Otra <em>vez</em>'), ("e13-t2", 'Un paso <em>más</em>'),
           ("e13-t3", 'Sin <em>repetir</em>'), ("e13-t4", 'Un <em>entorno</em>')]
HEAD = ('<div class="e13-head" id="e13-hd"><span class="e13-k" id="e13-k">AI ENGINEERING</span><div class="e13-tw">'
        + "".join(f'<div class="e13-t" id="{i}">{h}</div>' for i, h in TITULOS)
        + '<i class="e13-ttach" id="e13-ttach"></i></div></div>')

# ================================================================ 1 · título
HERO = f'''<div class="e13-l" id="e13-H">
  <div class="e13-hcw" id="e13-hcwm"><div id="e13-hcww">{clawd("e13hc", 18)}</div></div>
  <div class="e13-hk">CONCEPTO 2</div>
  <div class="e13-ht"><span id="e13-hta">AI</span> <em id="e13-htb">engineering<i id="e13-hsub"></i></em></div>
  <div class="e13-hs" id="e13-hs">Contexto y reglas</div>
</div>'''

# ================================================================ 2–3 · otro cliente · otra vez
CLIENTES = f'''<div class="e13-l" id="e13-C">
  <div class="e13-card e13-cm" id="e13-cm"><span class="e13-ic">{ico(I_HOTEL, 54)}</span>
    <div class="e13-cmx"><b>Casa Marea</b><span><span class="e13-okm">{CHECK}</span>Propuesta lista</span></div></div>
  <div class="e13-card e13-nv" id="e13-nv">
    <span class="e13-man">MAÑANA</span>
    <div class="e13-nvi"><span class="e13-ic big">{ico(I_PERSONA, 110, 3)}</span><span class="e13-q">?</span></div>
    <b class="e13-nvn">Cliente nuevo</b>
    <div class="e13-nvl">{lineas([90, 72, 82])}</div>
  </div>
</div>'''

N_RONDAS = 3
burbujas = ""
for r in range(N_RONDAS):
    for k, (tx, p) in enumerate(TEMAS):
        burbujas += (f'<div class="e13-bw"><div class="e13-bub" id="e13-b{r * 4 + k}"><span class="e13-bic">{ico(p, 46, 3.6)}</span>'
                     f'<span class="e13-btx">{tx}</span><i class="e13-tach" id="e13-x{r * 4 + k}"></i></div></div>')
CHAT = f'''<div class="e13-card e13-chat" id="e13-chat">
  <div class="e13-ch"><span class="e13-chcw">{clawd("e13cc", 6)}</span><b>Tu IA</b>
    <span class="e13-cnt" id="e13-cnt">{LOOP}<span class="e13-cnw"><span id="e13-cn2">×2</span><span id="e13-cn3">×3</span></span></span></div>
  <div class="e13-cb" id="e13-cb"><div class="e13-feed" id="e13-feed">{burbujas}</div></div>
</div>'''

# ================================================================ 4 · prompt engineering → AI engineering (como v2_04)
PZ = [PIEZA[k][1] for k in ("rol", "contexto", "tarea", "formato", "limites")]
prompt_rows = "".join(f'<div class="e13-pr"><i style="background:{c}"></i><span style="width:{w}%"></span></div>'
                      for c, w in zip(PZ, [74, 90, 62, 80, 56]))
VIS1 = f'<div class="e13-pcard"><div class="e13-pk">› PROMPT</div>{prompt_rows}</div>'
VIS2 = (f'<div class="e13-menv"><span class="e13-menvcw">{clawd("e13mc", 12)}</span>'
        f'<div class="e13-mtiles"><i></i><i></i><i></i><i></i></div></div>')


def concepto(n, titulo, sub, vis):
    return (f'<div class="e13-card e13-con" id="e13-co{n}"><span class="e13-num off" id="e13-num{n}">{n}</span>'
            f'<div class="e13-cin tenue" id="e13-coin{n}"><b class="e13-cot">{titulo}</b>'
            f'<span class="e13-cos">{sub}</span>{vis}</div></div>')


DOS = f'''<div class="e13-l" id="e13-P">
  {concepto(1, "Prompt<br><em>engineering</em>", "Instrucciones claras", VIS1)}
  {concepto(2, "AI<br><em>engineering</em>", "Contexto y reglas", VIS2)}
  <span class="e13-fl" id="e13-fl">{FLECHA}</span>
</div>'''


# ================================================================ 5 · el entorno
def tarjeta(tid, tx, p, cls):
    return f'<div class="e13-tj {cls}" id="{tid}"><span class="e13-tic">{ico(p, 40, 3.6)}</span><b>{tx}</b><span class="e13-tok" id="{tid}-ok">{CHECK}</span></div>'


reglas = "".join(tarjeta(f"e13-r{k}", tx, p, "rg") for k, (tx, p) in enumerate(REGLAS))
contexto = "".join(tarjeta(f"e13-c{k}", tx, p, "cx") for k, (tx, p) in enumerate(TEMAS))
ENV = f'''<div class="e13-l" id="e13-E">
  <div class="e13-env" id="e13-env">
    <svg class="e13-muro" id="e13-muro" width="1284" height="738" viewBox="0 0 1284 738"><rect id="e13-murr" x="2.5" y="2.5" width="1279" height="733" rx="36" pathLength="1"/></svg>
  </div>
  <div class="e13-col rg" id="e13-colr"><div class="e13-colh" id="e13-hr"><span class="e13-chi">{ico(I_CANDADO, 40, 3.6)}</span><b>Reglas</b></div>
    <div class="e13-slots"><i></i><i></i><i></i></div>{reglas}</div>
  <div class="e13-col cx" id="e13-colc"><div class="e13-colh" id="e13-hc"><span class="e13-chi">{ico(I_CARPETA, 40, 3.6)}</span><b>Contexto</b></div>
    {contexto}</div>
  <div class="e13-mid">
    <div class="e13-glow" id="e13-glow"></div>
    <div class="e13-ecw" id="e13-ecwm"><div id="e13-ecww">{clawd("e13ec", 17)}</div></div>
    <div class="e13-doc" id="e13-doc"><i class="e13-dfold"></i>{lineas([78, 92, 64, 86, 54])}<span class="e13-dname"></span></div>
  </div>
</div>'''

CSS_PROPIO = r'''
.e13-l { position: absolute; inset: 0; }
.e13-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 36px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 30px 56px -24px rgba(52, 58, 150, .28); }
.e13-ic { width: 96px; height: 96px; flex: none; border-radius: 28px; background: #eceeff; color: #5a63e8; display: grid; place-items: center; }
.e13-ic svg, .e13-fl svg, .e13-cnt svg, .e13-bic svg, .e13-tic svg, .e13-chi svg, .e13-tok svg, .e13-okm svg { display: block; }
.e13-ln { display: block; height: 20px; border-radius: 10px; background: #ece7dd; }
/* ---------- encabezado ---------- */
.e13-head { position: absolute; left: 96px; top: 50px; }
.e13-k { display: inline-flex; align-items: center; padding: 12px 26px; border-radius: 999px; background: #eceeff; color: #4a52c9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; opacity: 0; }
.e13-tw { position: relative; margin-top: 14px; height: 110px; }
.e13-t { position: absolute; left: 0; top: 0; font: 800 104px/1 var(--font); letter-spacing: -.04em; color: var(--ink); white-space: nowrap; opacity: 0; }
.e13-t em { font-style: normal; color: #5a63e8; }
.e13-ttach { position: absolute; left: -10px; top: 50px; height: 12px; width: 520px; border-radius: 6px; background: #1e2229;
  transform: scaleX(0); transform-origin: 0 50%; }
/* ---------- 1 · título ---------- */
.e13-hcw { position: absolute; left: 0; right: 0; top: 150px; display: flex; justify-content: center; }
.e13-hcw .clawd { display: block; }
.e13-hk { position: absolute; left: 0; right: 0; margin: 0 auto; top: 336px; width: max-content; padding: 12px 28px; border-radius: 999px;
  background: #eceeff; color: #4a52c9; font: 800 30px var(--font); letter-spacing: .16em; }
.e13-ht { position: absolute; left: 0; right: 0; top: 408px; text-align: center; font: 800 184px/1 var(--font); letter-spacing: -.05em; color: var(--ink);
  white-space: nowrap; }
.e13-ht span, .e13-ht em { display: inline-block; }
.e13-ht em { position: relative; font-style: normal; color: #5a63e8; }
.e13-ht em i { position: absolute; left: 4px; right: 4px; bottom: -30px; height: 16px; border-radius: 8px; background: #e2a535;
  transform: scaleX(0); transform-origin: 0 50%; }
.e13-hs { position: absolute; left: 0; right: 0; top: 668px; text-align: center; font: 700 56px var(--font); letter-spacing: -.025em; color: #6b7078; }
/* ---------- 2 · clientes ---------- */
.e13-cm { left: 96px; top: 300px; width: 470px; height: 170px; display: flex; align-items: center; gap: 26px; padding: 0 34px; opacity: 0; }
.e13-cmx b { display: block; font: 800 50px/1 var(--font); letter-spacing: -.035em; white-space: nowrap; }
.e13-cmx > span { display: flex; align-items: center; gap: 10px; margin-top: 12px; font: 700 30px var(--font); color: #2d6b50; white-space: nowrap; }
.e13-okm { width: 38px; height: 38px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; }
.e13-okm svg { width: 24px; height: 24px; }
.e13-nv { left: 96px; top: 500px; width: 470px; height: 460px; padding: 40px 40px; opacity: 0; border: 3px solid #5a63e8; }
.e13-man { display: inline-block; padding: 8px 20px; border-radius: 10px; background: #5a63e8; color: #fff; font: 800 26px var(--font); letter-spacing: .14em; }
.e13-nvi { position: relative; margin-top: 26px; width: 150px; height: 150px; }
.e13-ic.big { width: 150px; height: 150px; border-radius: 40px; }
.e13-q { position: absolute; right: -22px; top: -18px; width: 66px; height: 66px; border-radius: 50%; background: #e2a535; color: #fff;
  font: 800 46px/66px var(--font); text-align: center; box-shadow: 0 0 0 6px #fff; }
.e13-nvn { position: absolute; left: 230px; top: 160px; font: 800 58px/1.02 var(--font); letter-spacing: -.035em; width: 220px; }
.e13-nvl { position: absolute; left: 40px; right: 40px; bottom: 44px; display: flex; flex-direction: column; gap: 18px; }
/* ---------- 3 · chat ---------- */
.e13-chat { left: 620px; top: 300px; width: 760px; height: 660px; opacity: 0; overflow: hidden; }
.e13-ch { height: 104px; display: flex; align-items: center; gap: 18px; padding: 0 36px; border-bottom: 2px solid #efeae0; }
.e13-chcw .clawd { display: block; }
.e13-ch b { font: 800 40px var(--font); letter-spacing: -.02em; }
.e13-cnt { margin-left: auto; display: inline-flex; align-items: center; gap: 10px; padding: 10px 22px 10px 16px; border-radius: 999px; background: #fbeed3;
  color: #b06d10; font: 800 36px var(--mono); opacity: 0; }
.e13-cnw { position: relative; display: inline-block; width: 52px; height: 40px; }
.e13-cnw span { position: absolute; left: 0; top: 0; line-height: 40px; }
#e13-cn3 { opacity: 0; }
.e13-cb { position: absolute; left: 0; right: 0; top: 106px; bottom: 0; overflow: hidden; }
.e13-feed { position: absolute; left: 36px; right: 36px; top: 26px; display: flex; flex-direction: column; gap: 20px; }
.e13-bw { display: flex; justify-content: flex-end; height: 112px; }
.e13-bub { position: relative; display: inline-flex; align-items: center; gap: 18px; padding: 0 34px 0 26px; border-radius: 30px; border-bottom-right-radius: 8px;
  background: #5a63e8; color: #fff; box-shadow: 0 16px 30px -16px rgba(52, 58, 150, .55); opacity: 0; white-space: nowrap; }
.e13-bic { width: 62px; height: 62px; border-radius: 18px; background: rgba(255, 255, 255, .18); display: grid; place-items: center; }
.e13-btx { font: 800 46px var(--font); letter-spacing: -.03em; }
.e13-tach { position: absolute; left: 16px; right: 16px; top: 50%; height: 8px; margin-top: -4px; border-radius: 4px; background: #1e2229;
  transform: scaleX(0); transform-origin: 0 50%; }
/* ---------- 4 · dos conceptos (igual que v2_04) ---------- */
.e13-cin { position: absolute; inset: 0; }
.e13-cin.tenue { opacity: .16; }
.e13-con { top: 280px; width: 622px; height: 710px; opacity: 0; }
#e13-co1 { left: 96px; } #e13-co2 { left: 758px; }
.e13-con .e13-cin { padding: 44px 44px 44px 172px; }
.e13-num { position: absolute; left: 44px; top: 44px; width: 104px; height: 104px; border-radius: 50%; display: grid; place-items: center;
  font: 800 60px var(--font); background: #5a63e8; color: #fff; box-shadow: 0 12px 24px -10px rgba(90, 99, 232, .6); z-index: 2; }
.e13-num.off { background: #ebe6db; color: #a69d8a; box-shadow: none; }
.e13-cot { display: block; font: 800 74px/1 var(--font); letter-spacing: -.04em; white-space: nowrap; }
.e13-cot em { font-style: normal; color: #5a63e8; }
.e13-cos { display: block; margin: 22px 0 0 -128px; font: 700 40px var(--font); color: #6b7078; letter-spacing: -.02em; }
.e13-pcard { position: absolute; left: 44px; right: 44px; bottom: 44px; height: 340px; border-radius: 26px; background: #fbfaf7; border: 2px solid #ebe5da;
  padding: 26px 36px; display: flex; flex-direction: column; gap: 18px; }
.e13-pk { font: 800 28px var(--mono); letter-spacing: .12em; color: #4a52c9; }
.e13-pr { display: flex; align-items: center; gap: 22px; }
.e13-pr i { width: 30px; height: 30px; border-radius: 9px; flex: none; }
.e13-pr span { display: block; height: 22px; border-radius: 11px; background: #e6e1d6; }
.e13-menv { position: absolute; left: 44px; right: 44px; bottom: 44px; height: 340px; border-radius: 26px; border: 3px dashed #8f9dff; background: rgba(236, 238, 255, .6); }
.e13-menvcw { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); }
.e13-menvcw .clawd { display: block; }
.e13-mtiles i { position: absolute; width: 120px; height: 62px; border-radius: 16px; background: #fff; border: 2px solid #dfe1fa; }
.e13-mtiles i:nth-child(1) { left: 30px; top: 40px; } .e13-mtiles i:nth-child(2) { right: 30px; top: 40px; }
.e13-mtiles i:nth-child(3) { left: 30px; bottom: 40px; } .e13-mtiles i:nth-child(4) { right: 30px; bottom: 40px; }
.e13-fl { position: absolute; left: 706px; top: 600px; width: 64px; height: 64px; border-radius: 50%; background: #5a63e8; display: grid; place-items: center;
  box-shadow: 0 0 0 7px #f6f3ec, 0 10px 20px -8px rgba(90, 99, 232, .6); opacity: 0; z-index: 3; }
/* ---------- 5 · entorno (caja x 96–1380, y 262–1000) ---------- */
.e13-env { position: absolute; left: 96px; top: 262px; width: 1284px; height: 738px; border-radius: 38px; border: 3px dashed #b8bdf2;
  background: rgba(236, 238, 255, .35); opacity: 0; }
.e13-muro { position: absolute; left: -3px; top: -3px; overflow: visible; }
.e13-muro rect { fill: none; stroke: #5a63e8; stroke-width: 5; stroke-linecap: round; stroke-dasharray: 1 1; stroke-dashoffset: 1; }
.e13-col { position: absolute; top: 330px; width: 466px; z-index: 2; }
.e13-col.rg { left: 138px; } .e13-col.cx { left: 872px; }
.e13-colh { display: flex; align-items: center; gap: 16px; height: 70px; margin-bottom: 16px; opacity: 0; }
.e13-colh b { font: 800 50px var(--font); letter-spacing: -.035em; }
.e13-chi { width: 64px; height: 64px; border-radius: 20px; display: grid; place-items: center; color: #fff; }
.rg .e13-chi { background: #5a63e8; box-shadow: 0 10px 20px -8px rgba(90, 99, 232, .6); } .rg .e13-colh b { color: #4a52c9; }
.cx .e13-chi { background: #3f8f6b; box-shadow: 0 10px 20px -8px rgba(63, 143, 107, .6); } .cx .e13-colh b { color: #2d6b50; }
.e13-slots { position: absolute; left: 0; right: 0; top: 86px; }
.e13-slots i { display: block; height: 118px; margin-bottom: 18px; border-radius: 24px; border: 3px dashed #cfd3fb; }
.e13-tj { position: relative; display: flex; align-items: center; gap: 18px; height: 118px; margin-bottom: 18px; padding: 0 26px 0 22px; border-radius: 24px;
  background: #fff; border: 2px solid #e6e3f3; box-shadow: 0 16px 30px -18px rgba(52, 58, 150, .45); opacity: 0; }
.rg .e13-tj { position: absolute; left: 0; right: 0; margin: 0; }
#e13-r0 { top: 86px; } #e13-r1 { top: 222px; } #e13-r2 { top: 358px; }
.e13-tj b { font: 800 37px/1.08 var(--font); letter-spacing: -.03em; color: var(--ink); }
.e13-tic { width: 66px; height: 66px; flex: none; border-radius: 20px; display: grid; place-items: center; }
.rg .e13-tj { border-left: 8px solid #5a63e8; } .rg .e13-tic { background: #eceeff; color: #5a63e8; }
.cx .e13-tj { border-left: 8px solid #3f8f6b; } .cx .e13-tic { background: #e3f1ea; color: #3f8f6b; }
.e13-tok { position: absolute; right: -16px; top: -16px; width: 44px; height: 44px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 0 0 4px #fff; opacity: 0; }
.e13-tok svg { width: 26px; height: 26px; }
.e13-mid { position: absolute; left: 604px; top: 262px; width: 268px; height: 738px; }
.e13-glow { position: absolute; left: 50%; top: 340px; width: 420px; height: 420px; margin: -210px 0 0 -210px; border-radius: 50%;
  background: radial-gradient(closest-side, rgba(143, 157, 255, .30), rgba(143, 157, 255, 0)); opacity: 0; }
.e13-ecw { position: absolute; left: 0; right: 0; top: 196px; display: flex; justify-content: center; opacity: 0; }
.e13-ecw .clawd { display: block; }
.e13-doc { position: absolute; left: 50%; top: 420px; width: 170px; height: 214px; margin-left: -85px; padding: 46px 24px 0; background: #fff; border: 3px solid #dfe1fa;
  border-radius: 16px; display: flex; flex-direction: column; gap: 14px; box-shadow: 0 18px 32px -18px rgba(52, 58, 150, .45); opacity: 0; }
.e13-doc .e13-ln { height: 12px; background: #e9e7f6; }
.e13-dfold { position: absolute; right: -3px; top: -3px; width: 40px; height: 40px; background: #efeffa; border-left: 3px solid #dfe1fa; border-bottom: 3px solid #dfe1fa;
  border-bottom-left-radius: 10px; }
.e13-dname { position: absolute; left: 50%; bottom: -66px; width: 190px; height: 44px; margin-left: -95px; border-radius: 12px; border: 3px dashed #b8bdf2; }
'''

CUERPO = escena("s", 0, DUR, HEAD + HERO + CLIENTES + CHAT + DOS + ENV, grafica=True)
escribir("v2_13_ai_engineering", DUR, CUERPO, css_extra=CSS4 + CSS_PROPIO)
