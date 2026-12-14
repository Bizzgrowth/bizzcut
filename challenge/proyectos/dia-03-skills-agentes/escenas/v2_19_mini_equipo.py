import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_19 · Un mini equipo de trabajo (16:20.6–16:37.2 del montaje, 16.63 s). Gráfica.
#  0     "lo que acabamos de construir": título y tres huecos
#  3.0   "una skill que sabe hacer el trabajo": tarjeta Skill · facturar → sale la factura FOL-2026-0017 abajo (4.75)
#  5.3   "un agente especializado… revisar ese resultado": tarjeta Agente · auditor → la factura se revisa y ✓ Revisada (7.95)
#  9.2   "esto ya no es… hablando con ella": un chat genérico que se tacha (11.1)
# 12.1   "estás construyendo… una plataforma" (14.4): Folio se arma en el hueco del chat
# 15.2   "un mini equipo de trabajo": los tres quedan agrupados; la factura cede su lugar a la banda "Mini equipo de trabajo"
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 16.63

# ------------------------------------------------------------------ estilo de la familia v2 (13 · 15 · 17 · 19)
S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=54):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S}>{paths}</g></svg>'


CHECK = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
FAM = '''
.fm-head { position: absolute; left: 96px; top: 44px; }
.fm-k { display: inline-flex; align-items: center; gap: 10px; padding: 12px 26px; border-radius: 999px; background: #ece8ff; color: #5b3fd9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.fm-t { margin-top: 16px; font: 800 100px var(--font); letter-spacing: -.035em; line-height: 1.02; color: var(--ink); white-space: nowrap; }
.fm-t em { font-style: normal; color: #5b3fd9; }
.fm-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 30px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 24px 46px -20px rgba(62, 44, 140, .22); }
.fm-ic { width: 92px; height: 92px; flex: none; border-radius: 26px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.fm-ic svg { display: block; }
.fm-slot { position: absolute; border: 3px dashed #dcd4c5; border-radius: 30px; }
.fm-ok { position: absolute; width: 66px; height: 66px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  box-shadow: 0 0 0 5px #fff, 0 8px 18px -6px rgba(63, 143, 107, .55); }
.fm-ok svg { display: block; }
.fm-mono { font-family: var(--mono); }
'''

# ------------------------------------------------------------------ íconos
I_DOC = ico('<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>')
I_LUPA_B = ('<svg width="44" height="44" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/><path d="M14.5 20.5l4 4 7-8"/></g></svg>')
I_FLECHA = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M5 15h18M16 7l8 8-8 8" fill="none" stroke="#fff" stroke-width="3.6" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>')
I_EQUIPO = ('<svg width="56" height="56" viewBox="0 0 48 48"><g fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="24" cy="15" r="6"/><path d="M13 39c1-7 5.5-11 11-11s10 4 11 11"/><circle cx="10" cy="19" r="4.5"/>'
            '<path d="M3 36c.6-5 3.2-8 7-8.5"/><circle cx="38" cy="19" r="4.5"/><path d="M45 36c-.6-5-3.2-8-7-8.5"/></g></svg>')
I_WEB = ico('<rect x="5" y="9" width="38" height="30" rx="5"/><path d="M5 17h38"/><path d="M10 13h.01M15 13h.01" stroke-width="4"/>', 30)
I_X = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M9 9l12 12M21 9L9 21" fill="none" stroke="#fff" stroke-width="4.4" stroke-linecap="round"/></svg>')

YC, HC = 248, 372
XF, WF = 96, 660            # plataforma (chat → Folio)
XS, WS = 784, 506           # skill
XA, WA = 1318, 506          # agente


def mini_factura(fid, ok=False):
    sello = (f'<span class="m-ap" id="{fid}-ap"><i>{CHECK}</i>Lista</span>' if ok else "")
    return (f'<div class="m-fx" id="{fid}"><div class="m-fxl"><span class="fm-mono">FOL-2026-0017</span><b>Clínica Sonríe</b></div>'
            f'<div class="m-fxr"><b class="fm-mono">$ 2.397.750</b>{sello}</div></div>')


ESC = 1536 / WF
FOLIO = (f'<div class="m-fo" id="m-fo"><div class="m-foin" style="transform:scale({WF / 1536:.5f})">'
         f'{chrome("mch", "localhost:3020", folio("mfo", "dash", folio_dashboard("mfo")))}</div>'
         f'<span class="m-lab" id="m-lab">{I_WEB}Plataforma</span></div>')

CHAT = ('<div class="fm-card m-chat" id="m-chat"><div class="m-bu u" id="m-b0"><i style="width:280px"></i></div>'
        '<div class="m-bu a" id="m-b1"><span class="m-aa">Aa</span><div><i style="width:380px"></i><i style="width:300px"></i></div></div>'
        '<div class="m-bu u" id="m-b2"><i style="width:210px"></i></div>'
        f'<svg class="m-tacha" width="{WF}" height="{HC}" viewBox="0 0 {WF} {HC}"><path id="m-tl" d="M70 {HC - 70} L{WF - 70} 70" fill="none" stroke="#d6336c" '
        'stroke-width="12" stroke-linecap="round"/></svg>'
        f'<span class="m-xb" id="m-xb">{I_X}</span></div>')

SKILL = (f'<div class="fm-card m-c" id="m-sk" style="left:{XS}px;width:{WS}px"><div class="m-ch"><span class="fm-ic">{I_DOC}</span>'
         f'<div><span class="m-tag">SKILL</span><b class="fm-mono">facturar</b></div></div>'
         f'<div class="m-big">Hace el<br/><em>trabajo</em></div></div>')
AGENTE = (f'<div class="fm-card m-c" id="m-ag" style="left:{XA}px;width:{WA}px"><div class="m-ch"><span class="m-cl" id="m-cl">{clawd("mau", 11)}'
          f'<span class="m-lupa" id="m-lupa">{I_LUPA_B}</span></span>'
          f'<div><span class="m-tag">AGENTE</span><b class="fm-mono">auditor</b></div></div>'
          f'<div class="m-big">Revisa el<br/><em>resultado</em></div></div>')

slots = (f'<div class="fm-slot m-sl" id="m-sl0" style="left:{XF}px;width:{WF}px"></div>'
         f'<div class="fm-slot m-sl" id="m-sl1" style="left:{XS}px;width:{WS}px"></div>'
         f'<div class="fm-slot m-sl" id="m-sl2" style="left:{XA}px;width:{WA}px"></div>'
         '<div class="fm-slot m-sl3" id="m-sl3"></div>')

# la factura que hace la skill y revisa el agente (debajo, a la izquierda de la esquina de Dayanne)
FACTURA = (f'<div class="fm-card m-fac" id="m-fac"><span class="m-fi">F</span>'
           '<div class="m-fd"><span class="fm-mono">FOL-2026-0017</span><b>Clínica Sonríe S.A.S.</b>'
           '<small>Redes sociales · octubre  +  Soporte técnico 3 h</small></div>'
           '<div class="m-ft"><small>Total a pagar</small><b class="fm-mono">$ 2.397.750</b></div>'
           f'<span class="m-ap" id="m-ap"><i>{CHECK}</i>Revisada</span><i class="m-scan" id="m-scan"></i></div>'
           f'<span class="m-dn" id="m-dn">{I_FLECHA}</span>')

CUERPO = f'''
  <div class="fm-head"><div class="fm-k">DÍA 3</div><div class="fm-t">Lo que <em>construimos</em></div></div>
  <div class="m-grupo" id="m-grupo"></div>
  {slots}
  {CHAT}
  {FOLIO}
  {SKILL}
  {AGENTE}
  {FACTURA}
  <span class="m-fl" id="m-fl">{I_FLECHA}</span>
  <div class="fm-card m-ban" id="m-ban"><span class="m-eq">{I_EQUIPO}</span><span>Mini <em>equipo</em> de trabajo</span></div>
'''

CSS = '''
.m-sl { top: YCpx; height: HCpx; }
#m-sl0 { opacity: .9; }
.m-grupo { position: absolute; left: 74px; top: 228px; width: 1772px; height: 412px; border-radius: 44px; border: 3px dashed #b9a9f2;
  background: rgba(236, 232, 255, .45); opacity: 0; }
/* tarjetas skill · agente */
.m-c { top: YCpx; height: HCpx; padding: 34px 36px; display: flex; flex-direction: column; justify-content: center; opacity: 0; }
.m-ch { display: flex; align-items: center; gap: 22px; }
.m-ch .fm-ic { width: 98px; height: 98px; border-radius: 28px; }
.m-ch .fm-ic svg { width: 64px; height: 64px; }
.m-ch b { display: block; margin-top: 6px; font-size: 44px; font-weight: 700; color: var(--ink); }
.m-tag { display: inline-block; padding: 6px 14px; border-radius: 9px; background: #5b3fd9; color: #fff; font: 800 22px var(--font); letter-spacing: .14em; }
.m-big { margin-top: 26px; font: 800 58px var(--font); letter-spacing: -.035em; line-height: .98; white-space: nowrap; }
.m-big em { font-style: normal; color: #5b3fd9; }
.m-cl { position: relative; width: 122px; height: 98px; flex: none; margin-right: 30px; display: grid; place-items: center; }
.m-cl .clawd { display: block; }
.m-lupa { position: absolute; right: -40px; bottom: -10px; width: 64px; height: 64px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 0 0 4px #fff; }
.m-lupa svg { display: block; width: 38px; height: 38px; }
.m-fx { position: absolute; left: 36px; right: 36px; bottom: 30px; display: flex; justify-content: space-between; align-items: center;
  height: 112px; padding: 0 22px; border-radius: 18px; background: #faf9fe; border: 2px solid #e8e3f6; border-top: 6px solid #5b3fd9; opacity: 0; }
.m-fxl span { display: block; font-size: 23px; font-weight: 700; color: #5b3fd9; }
.m-fxl b { display: block; margin-top: 4px; font: 800 29px var(--font); color: var(--ink); }
.m-fxr { display: flex; flex-direction: column; align-items: flex-end; gap: 6px; }
.m-fxr b { font-size: 28px; font-weight: 700; color: var(--ink); }
.m-ap { position: absolute; right: -22px; top: -30px; display: inline-flex; align-items: center; gap: 12px; padding: 8px 24px 8px 8px; border-radius: 999px;
  background: #3f8f6b; color: #fff; font: 800 32px var(--font); opacity: 0; box-shadow: 0 0 0 6px var(--ground), 0 12px 24px -10px rgba(63, 143, 107, .7); }
.m-ap i { width: 46px; height: 46px; background: rgba(255, 255, 255, .22) !important; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center; }
.m-ap svg { display: block; width: 26px; height: 26px; }
.m-sl3 { left: 96px; top: 690px; width: 1270px; height: 190px; opacity: .9; }
.m-fac { left: 96px; top: 690px; width: 1270px; height: 190px; padding: 0 44px 0 34px; display: flex; align-items: center; gap: 30px;
  border-top: 8px solid #5b3fd9; overflow: visible; opacity: 0; }
.m-fi { width: 104px; height: 104px; flex: none; border-radius: 28px; background: #5b3fd9; color: #fff; display: grid; place-items: center;
  font: 500 58px "Serif", serif; }
.m-fd { flex: 1; display: flex; flex-direction: column; gap: 4px; }
.m-fd span { font-size: 28px; font-weight: 700; color: #5b3fd9; }
.m-fd b { font: 800 44px var(--font); letter-spacing: -.03em; }
.m-fd small { font: 600 25px var(--font); color: #6b6480; white-space: pre; }
.m-ft { display: flex; flex-direction: column; align-items: flex-end; gap: 4px; }
.m-ft small { font: 800 22px var(--font); letter-spacing: .12em; text-transform: uppercase; color: #8a8396; }
.m-ft b { font-size: 54px; font-weight: 700; color: var(--ink); }
.m-scan { position: absolute; top: 0; bottom: 0; left: 0; width: 160px; border-radius: 20px; opacity: 0;
  background: linear-gradient(90deg, rgba(91, 63, 217, 0), rgba(91, 63, 217, .16), rgba(91, 63, 217, 0)); }
.m-dn { position: absolute; left: 1001px; top: 626px; width: 72px; height: 72px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 0 0 6px var(--ground), 0 10px 20px -8px rgba(91, 63, 217, .6); opacity: 0; z-index: 3; transform: rotate(90deg); }
.m-dn svg { display: block; width: 36px; height: 36px; }
.m-fl { position: absolute; left: 1265px; top: 398px; width: 72px; height: 72px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 0 0 6px var(--ground), 0 10px 20px -8px rgba(91, 63, 217, .6); opacity: 0; z-index: 3; }
.m-fl svg { display: block; width: 36px; height: 36px; }
/* chat genérico (tachado) */
.m-chat { left: XFpx; top: YCpx; width: WFpx; height: HCpx; padding: 44px 48px; display: flex; flex-direction: column; gap: 24px; opacity: 0; overflow: hidden; }
.m-bu { display: flex; gap: 14px; opacity: 0; }
.m-bu i { display: block; height: 24px; border-radius: 12px; }
.m-bu.u { align-self: flex-end; padding: 22px 24px; border-radius: 26px 26px 8px 26px; background: #ece8ff; }
.m-bu.u i { background: #c9bdf5; }
.m-bu.a { align-self: flex-start; align-items: flex-start; }
.m-bu.a > div { padding: 22px 24px; border-radius: 26px 26px 26px 8px; background: #f3f0e8; display: flex; flex-direction: column; gap: 14px; }
.m-bu.a i { background: #ddd6c8; }
.m-aa { width: 66px; height: 66px; flex: none; border-radius: 18px; background: #bdb6a8; color: #fff; display: grid; place-items: center; font: 800 28px var(--font); }
.m-tacha { position: absolute; left: 0; top: 0; }
#m-tl { stroke-dasharray: 700; stroke-dashoffset: 700; }
.m-xb { position: absolute; right: 26px; top: 26px; width: 70px; height: 70px; border-radius: 50%; background: #d6336c; display: grid; place-items: center; opacity: 0; }
.m-xb svg { display: block; }
/* Folio en miniatura */
.m-fo { position: absolute; left: XFpx; top: YCpx; width: WFpx; height: HCpx; border-radius: 22px; overflow: visible; opacity: 0;
  box-shadow: 0 0 0 5px #fff, 0 0 0 7px #ebe5da, 0 30px 56px -22px rgba(62, 44, 140, .38); }
.m-foin { position: absolute; left: 0; top: 0; width: 1536px; height: FHpx; transform-origin: 0 0; border-radius: 53px; overflow: hidden; }
.m-lab { position: absolute; left: 26px; bottom: -26px; display: inline-flex; align-items: center; gap: 12px; padding: 12px 24px 12px 16px; border-radius: 999px;
  background: #5b3fd9; color: #fff; font: 800 36px var(--font); box-shadow: 0 0 0 6px var(--ground); opacity: 0; }
.m-lab svg { display: block; width: 36px; height: 36px; }
/* banda final */
.m-ban { left: 96px; top: 704px; height: 170px; padding: 0 60px 0 24px; display: flex; align-items: center; gap: 30px; border-radius: 999px;
  font: 800 78px var(--font); letter-spacing: -.035em; white-space: nowrap; opacity: 0; }
.m-ban em { font-style: normal; color: #5b3fd9; }
.m-eq { width: 116px; height: 116px; border-radius: 50%; background: #5b3fd9; color: #fff; display: grid; place-items: center; }
.m-eq svg { display: block; width: 72px; height: 72px; }
'''
CSS = (CSS.replace("YCpx", f"{YC}px").replace("HCpx", f"{HC}px").replace("XFpx", f"{XF}px").replace("WFpx", f"{WF}px")
       .replace("FHpx", f"{round(HC * ESC)}px"))

escribir("v2_19_mini_equipo", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + FAM + CSS)
