import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_04 · El proyecto: facturación para una agencia de marketing (2:14.6–2:46.1 del montaje, 31.53 s). Gráfica.
#  0     tarjetas vacías del proyecto · 2.3 "sistema de facturación" (título)
#  3.7   "una agencia… de marketing": tarjeta de la agencia (sin nombre)
# 12.9   "tiene clientes": los cinco clientes · 14.06 "mensualmente": pagos que llegan a la agencia + "Cada mes"
# 15.2   "diferentes servicios": mantenimiento web (16.55) · redes sociales (18.05) · soporte técnico (19.43) · hosting y dominios (20.65)
# 22.0   "el problema… cada mes": cuatro pasos a mano: buscar al cliente (23.57) · ver la tarifa (25.52) ·
#        calcular el impuesto (27.02) · preparar la factura (27.88)
# 28.86  "montón de tiempo": el reloj corre y suma horas
# 30.0   "automatizar": barra que recorre los pasos y los resuelve
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 31.53

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=54, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


FAM = '''
.fm-head { position: absolute; left: 96px; top: 44px; z-index: 20; }
.fm-k { display: inline-flex; align-items: center; gap: 10px; padding: 12px 26px; border-radius: 999px; background: #ece8ff; color: #5b3fd9;
  font: 800 26px var(--font); letter-spacing: .14em; white-space: nowrap; }
.fm-t { margin-top: 16px; font: 800 100px var(--font); letter-spacing: -.035em; line-height: 1.02; color: var(--ink); white-space: nowrap; }
.fm-t em { font-style: normal; color: #5b3fd9; }
.fm-card { position: absolute; background: #fff; border: 2px solid #ebe5da; border-radius: 30px;
  box-shadow: 0 2px 0 rgba(30, 34, 41, .03), 0 24px 46px -20px rgba(62, 44, 140, .22); }
.fm-ic { width: 96px; height: 96px; flex: none; border-radius: 26px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.fm-ic svg { display: block; }
.fm-slot { position: absolute; border: 3px dashed #dcd4c5; border-radius: 30px; }
.fm-mono { font-family: var(--mono); }
'''

CHECK = ('<svg width="28" height="28" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
FLECHA = ('<svg width="26" height="26" viewBox="0 0 24 24"><path d="M5 12h13M13 6l6 6-6 6" fill="none" stroke="#fff" stroke-width="3" '
          'stroke-linecap="round" stroke-linejoin="round"/></svg>')

# ------------------------------------------------------------------ íconos
I_MEGA = ico('<path d="M7 20v9h7l15 8V11l-15 9z"/><path d="M14 29l3 10h5l-2.5-9"/><path d="M35 18a8 8 0 0 1 0 12"/><path d="M39 14a14 14 0 0 1 0 20"/>', 84)
I_CAL = ico('<rect x="7" y="10" width="34" height="31" rx="5"/><path d="M7 19h34M16 6v8M32 6v8"/>'
            '<path d="M30 27.5a6.5 6.5 0 1 1-2-4.6"/><path d="M29.5 21.5v3.6h-3.6"/>', 100, 3)
I_WEB = ico('<rect x="5" y="8" width="38" height="30" rx="4"/><path d="M5 16h38"/><path d="M10 12h.1M14 12h.1M18 12h.1"/>'
            '<path d="M20 31l-4-4 4-4M28 23l4 4-4 4"/>', 60)
I_REDES = ico('<path d="M7 10h34v22H23l-9 7v-7H7z"/><path d="M24 27.5s-6.5-3.8-6.5-8a3.4 3.4 0 0 1 6.5-1.4 3.4 3.4 0 0 1 6.5 1.4c0 4.2-6.5 8-6.5 8z"/>', 60)
I_SOPORTE = ico('<path d="M10 29v-5a14 14 0 0 1 28 0v5"/><rect x="6" y="26" width="8" height="12" rx="3"/><rect x="34" y="26" width="8" height="12" rx="3"/>'
                '<path d="M38 38c0 3.5-4 5-10 5"/>', 60)
I_HOST = ico('<circle cx="24" cy="24" r="17"/><path d="M7 24h34M24 7c5 5 7.5 11 7.5 17S29 36 24 41c-5-5-7.5-11-7.5-17S19 12 24 7z"/>', 60)
I_BUSCAR = ico('<ellipse cx="20" cy="11" rx="12" ry="5"/><path d="M8 11v18c0 2.8 5.4 5 12 5M32 11v8"/><path d="M8 20c0 2.8 5.4 5 12 5"/>'
               '<circle cx="33" cy="31" r="7"/><path d="M38 36l5 5"/>', 60)
I_TARIFA = ico('<path d="M7 7h17l17 17-17 17L7 24z"/><circle cx="16" cy="16" r="3.2"/>', 60)
I_IMP = ico('<rect x="9" y="5" width="30" height="38" rx="5"/><path d="M15 12h18v7H15z"/><path d="M17 36l14-10"/><circle cx="17" cy="27" r="2.4"/><circle cx="31" cy="35" r="2.4"/>', 60)
I_FACT = ico('<path d="M12 5h17l8 8v30H12z"/><path d="M29 5v8h8"/><path d="M18 22h13M18 28h13M18 34h8"/>', 60)
I_RAYO = ico('<path d="M27 4L9 27h13l-2 17 19-24H26z"/>', 70, 3.4)

RELOJ = ('<svg class="a-clock" width="220" height="220" viewBox="0 0 220 220">'
         '<circle cx="110" cy="110" r="100" fill="#fff" stroke="#1e2229" stroke-width="10"/>'
         + "".join(f'<rect x="106" y="22" width="8" height="{20 if k % 3 == 0 else 12}" rx="3" fill="{"#1e2229" if k % 3 == 0 else "#c9c1b2"}" '
                   f'transform="rotate({k * 30} 110 110)"/>' for k in range(12))
         +          '<rect id="a-hh" x="105" y="58" width="10" height="56" rx="5" fill="#1e2229"/>'
         '<rect id="a-mh" x="107" y="30" width="6" height="84" rx="3" fill="#d6336c"/>'
         '<circle cx="110" cy="110" r="11" fill="#1e2229"/></svg>')
HORAS = list(range(1, 17))
horas = "".join(f'<b class="a-h" id="a-h{k}">+{k} h</b>' for k in HORAS)

# ------------------------------------------------------------------ fase 1: la agencia, sus clientes y servicios
AGENCIA = (f'<div class="fm-card a-ag" id="a-ag"><span class="fm-ic a-agi">{I_MEGA}</span>'
           '<b class="a-agt">Agencia de<br/><em>marketing</em></b><span class="a-agk">digital</span></div>')
CLIENTES = [("CS", "Clínica Sonríe", "#5b3fd9", (0, 1)), ("CA", "Café Alto Bonito", "#d77757", (3,)), ("EL", "Estudio Lumen", "#3f8f6b", (0,)),
            ("IS", "Imprenta Senda", "#e2a535", (2, 3)), ("LR", "Logística Río Claro", "#2c3553", (1, 2))]
MINI = [I_WEB, I_REDES, I_SOPORTE, I_HOST]
clientes = "".join(f'<div class="a-cl" id="a-cl{k}"><span class="a-av" style="background:{c}">{i}</span><b>{n}</b>'
                   f'<span class="a-svs">' + "".join(f'<i class="a-mini s{j}">{MINI[j]}</i>' for j in sv) + '</span>'
                   f'<span class="a-coin" id="a-co{k}">$</span></div>' for k, (i, n, c, sv) in enumerate(CLIENTES))
CLI = (f'<div class="fm-card a-cli" id="a-cli"><div class="a-k">CLIENTES</div>{clientes}</div>')
CADA = (f'<div class="fm-card a-mes" id="a-mes"><span class="fm-ic a-mesi">{I_CAL}</span><b class="a-mest">Cada<br/><em>mes</em></b></div>')
SERV = [("Mantenimiento web", I_WEB), ("Redes sociales", I_REDES), ("Soporte técnico", I_SOPORTE), ("Hosting y dominios", I_HOST)]
SX = [96 + k * 326 for k in range(4)]
servicios = "".join(f'<div class="fm-slot a-ssl" id="a-ssl{k}" style="left:{SX[k]}px"></div>'
                    f'<div class="fm-card a-sv" id="a-sv{k}" style="left:{SX[k]}px"><span class="fm-ic">{ic}</span><b>{n}</b></div>'
                    for k, (n, ic) in enumerate(SERV))
slots1 = ('<div class="fm-slot a-sl" id="a-sl0" style="left:96px;width:480px"></div>'
          '<div class="fm-slot a-sl" id="a-sl1" style="left:690px;width:690px"></div>'
          '<div class="fm-slot a-sl" id="a-sl2" style="left:1440px;width:420px"></div>')

# ------------------------------------------------------------------ fase 2: el problema de cada mes
PASOS = [("Buscar al cliente", I_BUSCAR, "Clínica Sonríe"), ("Ver la tarifa", I_TARIFA, "$ 1.800.000"),
         ("Calcular el impuesto", I_IMP, "IVA 19 %"), ("Preparar la factura", I_FACT, "FOL-2026-0017")]
pasos = "".join(f'<div class="fm-card a-ps" id="a-ps{k}" style="left:{SX[k]}px"><div class="a-pst"><span class="a-num">{k + 1}</span>'
                f'<span class="fm-ic">{ic}</span></div><b>{n}</b><span class="a-det fm-mono">{d}</span>'
                f'<span class="a-pok" id="a-pok{k}">{CHECK}</span></div>' for k, (n, ic, d) in enumerate(PASOS))
flechas = "".join(f'<span class="a-fl" id="a-fl{k}" style="left:{SX[k + 1] - 33}px">{FLECHA}</span>' for k in range(3))
MESES = ["oct", "nov", "dic", "ene", "feb", "mar"]
I_LOOP = ico('<path d="M38 20a15 15 0 0 0-27-5M10 28a15 15 0 0 0 27 5"/><path d="M38 9v11H27M10 39V28h11"/>', 30, 3.6)
meses = "".join(f'<div class="a-m{" on" if k == 0 else ""}" id="a-m{k}" style="left:{96 + k * 218}px"><span class="a-mi">{I_LOOP}</span>'
                f'<b>{m}</b><span class="a-mh fm-mono" id="a-mh{k}">+16 h</span></div>' for k, m in enumerate(MESES))
RELOJC = (f'<div class="fm-card a-rl" id="a-rl"><div class="a-rlw" id="a-rlw">{RELOJ}</div><div class="a-hs">{horas}</div></div>')

TITULOS = [("a-t0", 'Un sistema de <em>facturación</em>'), ("a-t1", 'El problema de <em>cada mes</em>')]
titulos = "".join(f'<div class="fm-t a-tt" id="{i}">{h}</div>' for i, h in TITULOS)

CUERPO = f'''
  <div class="fm-head"><div class="fm-k">EL PROYECTO</div><div class="a-tw">{titulos}</div></div>
  {slots1}
  {AGENCIA}
  {CLI}
  {CADA}
  {servicios}
  {pasos}
  {flechas}
  {meses}
  <div class="a-bar" id="a-bar"><i id="a-barf"></i></div>
  {RELOJC}
  <div class="a-autow"><div class="a-auto" id="a-auto"><span class="a-ri">{I_RAYO}</span>Automatizar</div></div>
'''

CSS = '''
.a-tw { position: relative; height: 102px; }
.a-tt { position: absolute; left: 0; top: 0; opacity: 0; }
.a-sl { top: 262px; height: 428px; }
/* agencia */
.a-ag { left: 96px; top: 262px; width: 480px; height: 428px; padding: 40px; display: flex; flex-direction: column; align-items: flex-start; opacity: 0; }
.a-agi { width: 140px; height: 140px; border-radius: 38px; }
.a-agt { margin-top: 30px; font: 800 64px var(--font); letter-spacing: -.04em; line-height: 1.02; }
.a-agt em { font-style: normal; color: #5b3fd9; }
.a-agk { margin-top: 14px; padding: 8px 18px; border-radius: 12px; background: #f4f1ff; color: #5b3fd9; font: 800 30px var(--font); }
/* clientes */
.a-cli { left: 690px; top: 262px; width: 690px; height: 428px; padding: 28px 36px; opacity: 0; }
.a-k { font: 800 24px var(--font); letter-spacing: .14em; color: #8a8396; margin-bottom: 8px; }
.a-cl { position: relative; display: flex; align-items: center; gap: 18px; height: 68px; opacity: 0; }
.a-cl b { font: 800 38px var(--font); letter-spacing: -.025em; white-space: nowrap; }
.a-svs { margin-left: auto; display: flex; gap: 10px; }
.a-mini { width: 50px; height: 50px; border-radius: 15px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; opacity: 0; }
.a-mini svg { display: block; width: 32px; height: 32px; }
.a-av { width: 54px; height: 54px; flex: none; border-radius: 50%; color: #fff; display: grid; place-items: center; font: 800 21px var(--font); letter-spacing: .02em; }
.a-coin { position: absolute; left: -20px; top: 13px; width: 42px; height: 42px; border-radius: 50%; background: #3f8f6b; color: #fff;
  display: grid; place-items: center; font: 800 24px var(--font); opacity: 0; box-shadow: 0 0 0 4px #fff; }
/* cada mes */
.a-mes { left: 1440px; top: 262px; width: 420px; height: 428px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 30px; opacity: 0; }
.a-mesi { width: 170px; height: 170px; border-radius: 44px; }
.a-mest { font: 800 76px var(--font); letter-spacing: -.04em; line-height: 1; text-align: center; }
.a-mest em { font-style: normal; color: #5b3fd9; }
/* servicios */
.a-ssl { top: 730px; width: 306px; height: 290px; opacity: 0; }
.a-sv { top: 730px; width: 306px; height: 290px; padding: 30px 26px; display: flex; flex-direction: column; justify-content: space-between; opacity: 0; }
.a-sv b { font: 800 37px var(--font); letter-spacing: -.035em; line-height: 1.06; }
/* pasos */
.a-ps { top: 262px; width: 306px; height: 480px; padding: 32px 28px; display: flex; flex-direction: column; opacity: 0; }
.a-pst { display: flex; justify-content: space-between; align-items: flex-start; }
.a-num { width: 66px; height: 66px; border-radius: 50%; background: #1e2229; color: #fff; display: grid; place-items: center; font: 800 34px var(--font); }
.a-ps b { margin-top: 40px; font: 800 46px var(--font); letter-spacing: -.035em; line-height: 1.06; }
.a-det { margin-top: auto; align-self: flex-start; padding: 10px 16px; border-radius: 14px; background: #f6f3ec; color: #4b4560; font-size: 25px; font-weight: 700; white-space: nowrap; }
.a-pok { position: absolute; right: -16px; top: -16px; width: 62px; height: 62px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  opacity: 0; box-shadow: 0 0 0 5px #f6f3ec; }
.a-pok svg { display: block; }
.a-fl { position: absolute; top: 479px; width: 46px; height: 46px; border-radius: 50%; background: #1e2229; display: grid; place-items: center; z-index: 4;
  opacity: 0; box-shadow: 0 0 0 5px #f6f3ec; }
.a-fl svg { display: block; }
.a-bar { position: absolute; left: 96px; top: 778px; width: 1284px; height: 14px; border-radius: 7px; background: #e9e3d7; opacity: 0; overflow: hidden; }
.a-bar i { position: absolute; inset: 0; background: linear-gradient(90deg, #5b3fd9, #8b6cff); transform-origin: 0 50%; transform: scaleX(0); }
/* meses */
.a-m { position: absolute; top: 800px; width: 196px; height: 150px; border-radius: 26px; background: #fff; border: 2px solid #ebe5da;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; opacity: 0;
  box-shadow: 0 18px 36px -22px rgba(62, 44, 140, .25); }
.a-m b { font: 800 46px var(--font); letter-spacing: -.03em; line-height: 1; color: #1e2229; }
.a-m.on { border-color: #5b3fd9; background: #f4f1ff; }
.a-m.on b { color: #5b3fd9; }
.a-mi { position: absolute; left: 14px; top: 12px; color: #b9b0d6; }
.a-mi svg { display: block; }
.a-mh { font-size: 32px; font-weight: 700; color: #d6336c; opacity: 0; height: 0; overflow: visible; }
/* reloj */
.a-rl { left: 1440px; top: 262px; width: 420px; height: 428px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 22px; opacity: 0; }
.a-rlw .a-clock { display: block; }
.a-hs { position: relative; width: 100%; height: 90px; }
.a-h { position: absolute; left: 0; right: 0; top: 0; text-align: center; font: 700 76px var(--mono); letter-spacing: -.03em; color: #d6336c; opacity: 0; }
/* automatizar */
.a-autow { position: absolute; left: 96px; width: 1284px; top: 830px; display: flex; justify-content: center; }
.a-auto { display: flex; align-items: center; gap: 26px; padding: 22px 56px 22px 24px; border-radius: 999px; background: #5b3fd9; color: #fff;
  font: 800 76px var(--font); letter-spacing: -.035em; opacity: 0; box-shadow: 0 26px 50px -18px rgba(91, 63, 217, .6); }
.a-ri { width: 112px; height: 112px; border-radius: 50%; background: rgba(255, 255, 255, .16); display: grid; place-items: center; color: #fff; }
.a-ri svg { display: block; }
'''

escribir("v2_04_agencia", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + FAM + CSS)
