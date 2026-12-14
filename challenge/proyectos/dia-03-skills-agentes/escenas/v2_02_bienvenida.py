import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_02 · Bienvenida (0:42.0–1:17.07 del montaje, 35.07 s). Gráfica, un beat por frase de Dayanne:
#  1  0–3.9    "Bienvenido al día (1.09) número 3 (1.69) · ya tienes tu stack (2.91)"
#              → Clawd + "Día 3 · Skills y Agentes" + la fila del stack (VS Code, Terminal, Claude Code)
#  2  4.0–10.4 "ayer (4.09) conectamos (4.33) la IA con correo (7.49), calendario (8.07) y las del día a día (8.7)"
#              → "Ayer · IA conectada": Claude al centro y sus conexiones (íconos genéricos de Google/Notion)
#  3  10.5–27  "un paso más (11.2) · un pequeño equipo (12.8) · un sistema (16.7) que genere facturas (17.8) automáticamente (18.5)
#              · un agente auditor (19.9) que revise (21.5) correcta (23.2) antes de enviar (24.5)"
#              → equipo de dos Clawd: Skill facturar (salen facturas de Folio) → Agente auditor (revisa ✓) → al cliente
#  4  27.2–35  "aplicar esto (28.2) a cualquier proceso (30.2) · de tu negocio (32.3) · que lo vendas a otros negocios (33.6)"
#              → rejilla de procesos (Facturación ✓ + ventas, cotizaciones, reportes…) y "Véndelo a otros negocios"
# Zona de Dayanne: abajo derecha (x ≥ 1418, y ≥ 698): ahí no va nada.
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 35.07

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=48):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S}>{paths}</g></svg>'


def tile(paths, px=50, cls=""):
    return f'<span class="g2-ic {cls}">{ico(paths, px)}</span>'


CHECK = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
I_LUPA_B = ('<svg width="30" height="30" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/></g></svg>')
I_FLECHA = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M5 15h18M16 7l8 8-8 8" fill="none" stroke="#fff" stroke-width="3.6" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>')
I_DOC = '<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>'
I_SALES = '<path d="M6 38l11-12 8 7 15-17"/><path d="M31 16h9v9"/>'
I_TAG = '<path d="M6 24V8h16l20 20-14 14z"/><circle cx="15" cy="17" r="3"/>'
I_CHART = '<path d="M7 41h34"/><rect x="11" y="24" width="6" height="13" rx="1.5"/><rect x="21" y="15" width="6" height="22" rx="1.5"/><rect x="31" y="8" width="6" height="29" rx="1.5"/>'
I_HEAD = '<path d="M9 28v-4a15 15 0 0 1 30 0v4"/><rect x="6" y="27" width="8" height="11" rx="3"/><rect x="34" y="27" width="8" height="11" rx="3"/><path d="M38 38c0 3-3 5-8 5h-4"/>'
I_BOX = '<path d="M24 5l17 9v20l-17 9-17-9V14z"/><path d="M7 14l17 9 17-9M24 23v20"/>'
I_MAIL = '<rect x="6" y="11" width="36" height="26" rx="4"/><path d="M7 13l17 13 17-13"/>'
I_SHOP = ('<path d="M7 19l3-10h28l3 10"/><path d="M7 19c0 3 2.3 5 5.3 5s5.4-2 5.4-5c0 3 2.3 5 5.3 5s5.4-2 5.4-5c0 3 2.3 5 5.3 5S41 22 41 19"/>'
          '<path d="M10 24v16h28V24"/><path d="M20 40V31h8v9"/>')


# ================================================================ 1 · bienvenida
STACK = "".join(f'<span class="g2-app" id="h-ap{k}">{app_icon(a, 104)}<small>{n}</small></span>'
                for k, (a, n) in enumerate([("code", "VS Code"), ("terminal", "Terminal"), ("claude", "Claude Code")]))
HERO = f'''<div class="g2-l" id="H">
  <div class="g2-hcw" id="h-cwm"><div id="h-cw">{clawd("hc", 16)}</div></div>
  <div class="g2-hk" id="h-k">AI CHALLENGE · 30 DÍAS</div>
  <div class="g2-hd" id="h-d"><span id="h-d1">Día</span> <span class="g2-n" id="h-d3">3</span></div>
  <div class="g2-hs" id="h-s"><em>Skills</em> y <em>Agentes</em></div>
  <div class="g2-stack" id="h-st"><span class="g2-stl">Tu stack</span>{STACK}<span class="g2-ok sm" id="h-ok">{CHECK}</span></div>
</div>'''

# ================================================================ 2 · ayer: la IA conectada
SAT = [("Correo", "gmail", 110, 300), ("Calendario", "gcal", 110, 640), ("Documentos", "gdrive", 1040, 300), ("Notas", "notion", 1040, 640)]
sats = "".join(f'<div class="g2-card g2-sat" id="y-s{k}" style="left:{x}px;top:{y}px">{marca(m, 84)}<b>{n}</b></div>' for k, (n, m, x, y) in enumerate(SAT))
LINEAS = ('<svg class="g2-lines" width="1920" height="1080" viewBox="0 0 1920 1080">'
          + "".join(f'<path id="y-ln{k}" d="M0 0" pathLength="1"/>' for k in range(4)) + '</svg>')
AYER = f'''<div class="g2-l" id="Y">
  {LINEAS}
  <div class="g2-hub" id="y-hub">{burst(128, "#fff")}<b>IA</b></div>
  {sats}
</div>'''


# ================================================================ 3 · hoy: un equipo (skill + agente) que factura y revisa
def mini(fid, num, cli, tot, cls=""):
    return (f'<div class="g2-mf {cls}" id="{fid}"><div class="g2-mfl"><span class="g2-mono">{num}</span><b class="g2-mono g2-mt">{tot}</b></div>'
            f'<b class="g2-mfc">{cli}</b><span class="g2-ok xs" id="{fid}-ok">{CHECK}</span></div>')


STACK_F = (mini("t-m0", "FOL-2026-0015", "Logística Río Claro", "$ 546.250", "f0")
           + mini("t-m1", "FOL-2026-0016", "Imprenta Senda", "$ 886.550", "f1")
           + mini("t-m2", "FOL-2026-0017", "Clínica Sonríe", "$ 2.397.750", "f2"))
TEAM = f'''<div class="g2-l" id="T">
  <div class="g2-grupo" id="t-gr"><span class="g2-gl" id="t-gl">{ico('<circle cx="24" cy="15" r="6"/><path d="M13 39c1-7 5.5-11 11-11s10 4 11 11"/><circle cx="10" cy="19" r="4.5"/><path d="M3 36c.6-5 3.2-8 7-8.5"/><circle cx="38" cy="19" r="4.5"/><path d="M45 36c-.6-5-3.2-8-7-8.5"/>', 40)}Sistema de facturación</span></div>
  <div class="g2-slot" id="t-cls" style="left:1330px;top:404px;width:500px;height:200px"></div>
  <div class="g2-card g2-mem" id="t-a">
    <div class="g2-mh"><span class="g2-mcw" id="t-acw">{clawd("ta", 11)}</span>
      <div class="g2-mid" id="t-aid"><span class="g2-tag">SKILL</span><b class="g2-mono">facturar</b></div></div>
    <i class="g2-ph" id="t-aph0" style="left:183px;top:44px;width:200px;height:72px"></i>
    <i class="g2-ph" id="t-aph1" style="left:36px;top:158px;width:380px;height:52px"></i>
    <div class="g2-slot in" id="t-aph2" style="left:24px;right:24px;bottom:34px;height:132px"></div>
    <div class="g2-big" id="t-abig">Genera <em>facturas</em></div>
    <div class="g2-fan" id="t-fan">{STACK_F}</div>
  </div>
  <span class="g2-fl" id="t-fl">{I_FLECHA}</span>
  <div class="g2-card g2-mem" id="t-b">
    <div class="g2-mh"><span class="g2-mcw" id="t-bcw">{clawd("tb", 11)}<span class="g2-lupa">{I_LUPA_B}</span></span>
      <div class="g2-mid" id="t-bid"><span class="g2-tag">AGENTE</span><b class="g2-mono">auditor</b></div></div>
    <i class="g2-ph" id="t-bph0" style="left:197px;top:44px;width:200px;height:72px"></i>
    <i class="g2-ph" id="t-bph1" style="left:36px;top:158px;width:300px;height:52px"></i>
    <div class="g2-big" id="t-bbig">Revisa <em>todo</em></div>
    <div class="g2-rev" id="t-rev"><i class="g2-scan" id="t-scan"></i></div>
    <div class="g2-chk" id="t-chk"><span class="g2-ok xs on">{CHECK}</span>Correcta</div>
  </div>
  <div class="g2-card g2-cli" id="t-cli">{tile(I_MAIL, 52)}<div><b>Clínica Sonríe</b><span class="g2-env" id="t-env">{CHECK}Enviada</span></div></div>
</div>'''

# ================================================================ 4 · cualquier proceso · véndelo
PROC = [("Facturación", I_DOC), ("Ventas", I_SALES), ("Cotizaciones", I_TAG), ("Reportes", I_CHART), ("Atención al cliente", I_HEAD), ("Inventario", I_BOX)]
XS, YS = [96, 686, 1276], [290, 500]
procs = ""
for k, (n, p) in enumerate(PROC):
    x, y = XS[k % 3], YS[k // 3]
    extra = f'<span class="g2-ok sm g2-pok" id="p-ok">{CHECK}</span>' if k == 0 else ""
    procs += f'<div class="g2-card g2-pc{" hecho" if k == 0 else ""}" id="p-c{k}" style="left:{x}px;top:{y}px">{tile(p, 50, "v" if k == 0 else "")}<b>{n}</b>{extra}</div>'
SHOPS = "".join(f'<span class="g2-shop" id="p-sh{k}">{ico(I_SHOP, 46)}</span>' for k in range(3))
pslots = "".join(f'<div class="g2-slot" id="p-sl{k}" style="left:{XS[k % 3]}px;top:{YS[k // 3]}px;width:560px;height:182px"></div>' for k in range(1, 6))
PROCESOS = f'''<div class="g2-l" id="P">
  {pslots}{procs}
  <div class="g2-card g2-ven" id="p-ven"><span class="g2-shops">{SHOPS}</span><span>Véndelo a <em>otros negocios</em></span></div>
</div>'''

# ================================================================ encabezado compartido (2–4)
HEAD = '''<div class="g2-head" id="hd">
  <div class="g2-kw"><span class="g2-k" id="k-ayer">AYER · DÍA 2</span><span class="g2-k" id="k-hoy">HOY · DÍA 3</span></div>
  <div class="g2-tw">
    <div class="g2-t" id="t-ayer">IA <em>conectada</em></div>
    <div class="g2-t" id="t-paso">Un paso <em>más</em></div>
    <div class="g2-t" id="t-eq">Un <em>equipo</em> de IA</div>
    <div class="g2-t" id="t-pr">Cualquier <em>proceso</em></div>
  </div>
</div>'''

CSS = r'''
.g2-l { position: absolute; inset: 0; }
.g2-mono { font-family: var(--mono); }
.g2-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 32px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 26px 50px -22px rgba(62, 44, 140, .24); }
.g2-ic { width: 90px; height: 90px; flex: none; border-radius: 26px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.g2-ic svg { display: block; }
.g2-ic.v { background: #e3f1ea; color: #3f8f6b; }
.g2-ok { position: absolute; width: 70px; height: 70px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 0 0 6px #fff, 0 10px 20px -6px rgba(63, 143, 107, .55); opacity: 0; }
.g2-ok svg { display: block; }
.g2-ok.sm { width: 60px; height: 60px; }
.g2-ok.xs { width: 46px; height: 46px; box-shadow: 0 0 0 4px #fff, 0 6px 14px -6px rgba(63, 143, 107, .55); }
.g2-ok.xs svg { width: 26px; height: 26px; }
.g2-ok.on { position: relative; opacity: 1; box-shadow: none; }
.g2-lupa { position: absolute; right: -20px; bottom: -8px; width: 50px; height: 50px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 0 0 4px #fff; }
.g2-lupa svg { display: block; }
/* ---------- 1 · hero ---------- */
.g2-hcw { position: absolute; left: 0; right: 0; top: 118px; display: flex; justify-content: center; }
.g2-hcw .clawd { display: block; }
.g2-hk { position: absolute; left: 0; right: 0; margin: 0 auto; top: 282px; width: max-content; padding: 12px 28px; border-radius: 999px; background: #ece8ff; color: #5b3fd9;
  font: 800 28px var(--font); letter-spacing: .16em; }
.g2-hd { position: absolute; left: 0; right: 0; top: 330px; text-align: center; font: 800 230px/1 var(--font); letter-spacing: -.05em; color: var(--ink); }
.g2-hd span { display: inline-block; }
.g2-n { color: #5b3fd9; }
.g2-hs { position: absolute; left: 0; right: 0; top: 572px; text-align: center; font: 800 96px/1 var(--font); letter-spacing: -.04em; color: var(--ink); }
.g2-hs em { font-style: normal; color: #5b3fd9; }
.g2-stack { position: absolute; left: 0; right: 0; margin: 0 auto; top: 728px; width: max-content; display: flex; align-items: center; gap: 34px;
  padding: 22px 40px 22px 36px; border-radius: 999px; background: #fff; border: 2px solid #ebe5da; box-shadow: 0 22px 44px -22px rgba(62, 44, 140, .24); opacity: 0; }
.g2-stl { font: 800 40px var(--font); letter-spacing: -.03em; color: #6b7078; margin-right: 6px; }
.g2-app { position: relative; display: flex; align-items: center; gap: 14px; }
.g2-app .appico { width: 84px !important; height: 84px !important; border-radius: 22px; box-shadow: 0 8px 18px -8px rgba(30, 34, 41, .35); }
.g2-app small { font: 700 32px var(--font); letter-spacing: -.02em; color: var(--ink); }
.g2-stack .g2-ok.sm { position: relative; width: 56px; height: 56px; margin-left: 4px; }
/* ---------- encabezado ---------- */
.g2-head { position: absolute; left: 96px; top: 54px; }
.g2-kw { position: relative; height: 56px; }
.g2-k { position: absolute; left: 0; top: 0; display: inline-flex; align-items: center; padding: 12px 26px; border-radius: 999px; background: #ece8ff; color: #5b3fd9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; opacity: 0; }
#k-hoy { background: #5b3fd9; color: #fff; }
.g2-tw { position: relative; margin-top: 18px; height: 110px; }
.g2-t { position: absolute; left: 0; top: 0; font: 800 104px/1 var(--font); letter-spacing: -.04em; color: var(--ink); white-space: nowrap; opacity: 0; }
.g2-t em { font-style: normal; color: #5b3fd9; }
/* ---------- 2 · ayer ---------- */
.g2-lines { position: absolute; left: 0; top: 0; }
.g2-lines path { fill: none; stroke: #b9a9f2; stroke-width: 5; stroke-linecap: round; stroke-dasharray: 1; stroke-dashoffset: 1; }
.g2-hub { position: absolute; left: 640px; top: 470px; width: 236px; height: 236px; border-radius: 60px; background: #d97757; display: flex; flex-direction: column;
  align-items: center; justify-content: center; gap: 4px; box-shadow: 0 0 0 12px rgba(217, 119, 87, .14), 0 30px 50px -20px rgba(217, 119, 87, .6); opacity: 0; }
.g2-hub svg { display: block; }
.g2-hub b { display: none; }
.g2-sat { width: 360px; height: 168px; display: flex; align-items: center; gap: 26px; padding: 0 36px; opacity: 0; }
.g2-sat .mk { display: block; }
.g2-sat b { font: 800 44px var(--font); letter-spacing: -.03em; }
/* ---------- 3 · equipo ---------- */
.g2-grupo { position: absolute; left: 96px; top: 290px; width: 1180px; height: 610px; border-radius: 44px; border: 3px dashed #b9a9f2; background: rgba(236, 232, 255, .45); opacity: 0; }
.g2-gl { position: absolute; left: 40px; top: -30px; display: inline-flex; align-items: center; gap: 12px; padding: 10px 24px 10px 16px; border-radius: 999px;
  background: #5b3fd9; color: #fff; font: 800 30px var(--font); box-shadow: 0 0 0 6px var(--ground); }
.g2-gl svg { display: block; }
.g2-mem { top: 348px; width: 500px; height: 512px; padding: 34px 36px; opacity: 0; overflow: visible; }
#t-a { left: 136px; } #t-b { left: 736px; }
.g2-mh { display: flex; align-items: center; gap: 26px; height: 100px; }
#t-b .g2-mh { gap: 40px; }
.g2-ph { position: absolute; border-radius: 16px; background: #f3f0e8; }
.g2-slot.in { opacity: 1; border-radius: 20px; }
.g2-slot { position: absolute; border: 3px dashed #dcd4c5; border-radius: 32px; opacity: 0; }
.g2-mcw { position: relative; display: block; width: 121px; height: 88px; flex: none; }
.g2-mcw .clawd { display: block; }
.g2-mid { opacity: 0; }
.g2-mid b { display: block; margin-top: 6px; font-size: 40px; font-weight: 700; color: var(--ink); }
.g2-tag { display: inline-block; padding: 5px 13px; border-radius: 8px; background: #5b3fd9; color: #fff; font: 800 18px var(--font); letter-spacing: .14em; }
.g2-big { margin-top: 22px; font: 800 54px var(--font); letter-spacing: -.035em; white-space: nowrap; opacity: 0; }
.g2-big em { font-style: normal; color: #5b3fd9; }
.g2-fan { position: absolute; left: 24px; right: 24px; bottom: 34px; height: 210px; }
.g2-mf { position: absolute; left: 0; right: 0; height: 132px; display: flex; flex-direction: column; justify-content: center; gap: 8px; padding: 0 24px; border-radius: 20px;
  background: #fff; border: 2px solid #e8e3f6; border-top: 7px solid #5b3fd9; box-shadow: 0 14px 28px -16px rgba(62, 44, 140, .35); opacity: 0; }
.g2-mfl { display: flex; justify-content: space-between; align-items: baseline; white-space: nowrap; }
.g2-mf span.g2-mono { font-size: 22px; font-weight: 700; color: #4a33c4; }
.g2-mfc { display: block; font: 800 34px var(--font); letter-spacing: -.025em; color: var(--ink); white-space: nowrap; }
.g2-mt { font-size: 26px; font-weight: 700; color: var(--ink); }
.g2-mf.f0 { top: 0; transform: scale(.9); } .g2-mf.f1 { top: 36px; transform: scale(.95); } .g2-mf.f2 { top: 78px; }
.g2-mf .g2-ok { right: -18px; top: -24px; }
.g2-mf.f0 > *, .g2-mf.f1 > * { opacity: 0; }
.g2-mf.f1 > .g2-ok { opacity: 0; }
.g2-fl { position: absolute; left: 652px; top: 573px; width: 68px; height: 68px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 0 0 7px #f1eefb, 0 10px 20px -8px rgba(91, 63, 217, .6); opacity: 0; z-index: 3; }
.g2-fl svg { display: block; }
.g2-rev { position: absolute; left: 24px; right: 24px; bottom: 112px; height: 132px; border-radius: 20px; border: 3px dashed #dcd4c5; overflow: hidden; }
.g2-scan { position: absolute; left: 0; top: 0; bottom: 0; width: 90px; background: linear-gradient(to right, rgba(91, 63, 217, 0), rgba(91, 63, 217, .22));
  border-right: 4px solid #5b3fd9; opacity: 0; z-index: 2; }
.g2-chk { position: absolute; left: 36px; bottom: 30px; display: flex; align-items: center; gap: 16px; font: 800 40px var(--font); letter-spacing: -.03em; color: #2d6b50; opacity: 0; }
.g2-cli { left: 1330px; top: 404px; width: 500px; height: 200px; display: flex; align-items: center; gap: 26px; padding: 0 34px; opacity: 0; }
.g2-cli b { display: block; font: 800 44px var(--font); letter-spacing: -.03em; white-space: nowrap; }
.g2-env { display: inline-flex; align-items: center; gap: 8px; margin-top: 10px; padding: 6px 16px 6px 8px; border-radius: 999px; background: #e3f1ea; color: #2d6b50;
  font: 800 28px var(--font); opacity: 0; }
.g2-env svg { width: 30px; height: 30px; background: #3f8f6b; border-radius: 50%; padding: 4px; }
/* ---------- 4 · procesos ---------- */
.g2-pc { width: 560px; height: 182px; display: flex; align-items: center; gap: 28px; padding: 0 36px; opacity: 0; }
.g2-pc b { font: 800 46px var(--font); letter-spacing: -.035em; white-space: nowrap; }
.g2-pc.hecho { border-color: #bfe0cf; }
.g2-pok { right: 28px; top: 61px; }
.g2-ven { left: 96px; top: 738px; width: 1280px; height: 158px; display: flex; align-items: center; gap: 34px; padding: 0 44px 0 30px; border-radius: 999px;
  font: 800 62px var(--font); letter-spacing: -.04em; white-space: nowrap; opacity: 0; }
.g2-ven em { font-style: normal; color: #5b3fd9; }
.g2-shops { display: flex; gap: 10px; }
.g2-shop { width: 96px; height: 96px; border-radius: 50%; background: #5b3fd9; color: #fff; display: grid; place-items: center; opacity: 0; }
.g2-shop svg { display: block; }
'''

CUERPO = HERO + HEAD + AYER + TEAM + PROCESOS
escribir("v2_02_bienvenida", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + CSS)
