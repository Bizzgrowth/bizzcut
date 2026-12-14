import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_05 · Los cuatro archivos de la skill (2:46.1–3:13.3 del montaje, 27.17 s). Gráfica.
#  0     lugares vacíos · 1.6 "cuatro archivos" (título)
#  2.9   empresa.md (datos de la empresa) · 4.9 clientes.csv (base de clientes) · 7.4 tarifas.md (tarifas;
#        10.16 "reglas de negocio" se marcan las reglas) · 12.9 facturas/registro.csv (registro histórico)
#        Cada archivo entra a la lista de la derecha y se abre grande con su contenido real (folio-datos/).
# 15.6   "esto es importante": la vista se recoge y cae Clawd · 17.9 "contexto": los cuatro archivos fluyen hacia
#        Claude + la palabra Contexto · 24.1 "darle acceso": otra pasada · 25.6 Clawd salta con su ✓
import csv
import io

from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 27.17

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
.fm-slot { position: absolute; border: 3px dashed #dcd4c5; border-radius: 30px; }
.fm-mono { font-family: var(--mono); }
'''
CHECK = ('<svg width="34" height="34" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.2" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')

I_MD = '<path d="M12 5h17l8 8v30H12z"/><path d="M29 5v8h8"/><path d="M18 22h13M18 28h13M18 34h8"/>'
I_CSV = '<rect x="6" y="8" width="36" height="32" rx="5"/><path d="M6 18h36M6 29h36M18 8v32M30 8v32"/>'

# ------------------------------------------------------------------ contenido real (folio-datos/)
CLI = list(csv.DictReader(io.StringIO(leer("clientes.csv"))))
REG = list(csv.DictReader(io.StringIO(leer("facturas/registro.csv"))))


def miles(n):
    return "$ " + f"{int(n):,}".replace(",", ".")


# 1 · empresa.md
EMP = [("Razón social", "Taller Norte S.A.S."), ("Actividad", "agencia de marketing digital"), ("NIT", "901.458.372-1"),
       ("Dirección", "Carrera 43A # 7-50, of. 802, Medellín"), ("Resolución DIAN", "18764072345891"),
       ("Rango autorizado", "FOL-2026-0001 a FOL-2026-0500")]
emp = ('<div class="v-h1 fm-mono"># Taller Norte S.A.S. · Datos de facturación</div>'
       + "".join(f'<div class="v-kv" id="v-e{k}"><span>{a}</span><b>{b}</b></div>' for k, (a, b) in enumerate(EMP)))

# 2 · clientes.csv
cli = ('<div class="v-tr v-th cli fm-mono"><span>razon_social</span><span>ciudad</span><span>plazo_dias</span><span>retencion</span></div>'
       + "".join(f'<div class="v-tr cli" id="v-c{k}"><b>{r["razon_social"]}</b><span>{r["ciudad"]}</span>'
                 f'<span class="fm-mono">{r["plazo_dias"]}</span><span class="v-sn {r["retencion"]}">{r["retencion"]}</span></div>'
                 for k, r in enumerate(CLI)))

# 3 · tarifas.md
TAR = [("Mantenimiento mensual del sitio web", "$1.200.000 por mes"), ("Gestión de redes sociales", "$1.800.000 por mes"),
       ("Soporte técnico", "$95.000 por hora"), ("Hosting y dominio", "$650.000 por año"), ("Diseño de landing page", "$2.500.000 por proyecto")]
REGLAS = ["IVA 19 %", "Retención 4 %", "Numeración consecutiva"]
tar = ('<div class="v-tr v-th tar fm-mono"><span>Servicio</span><span>Precio antes de IVA</span></div>'
       + "".join(f'<div class="v-tr tar" id="v-t{k}"><b>{a}</b><span class="fm-mono">{b}</span></div>' for k, (a, b) in enumerate(TAR))
       + '<div class="v-reglas" id="v-reglas"><div class="v-rk">REGLAS</div><div class="v-rch">'
       + "".join(f'<span class="v-rc" id="v-r{k}">{r}</span>' for k, r in enumerate(REGLAS)) + '</div></div>')

# 4 · facturas/registro.csv (las últimas cinco)
reg = ('<div class="v-tr v-th reg fm-mono"><span>numero</span><span>fecha</span><span>cliente</span><span class="r">total_a_pagar</span><span>estado</span></div>'
       + "".join(f'<div class="v-tr reg" id="v-g{k}"><span class="fm-mono n">{r["numero"]}</span><span class="fm-mono">{r["fecha"]}</span>'
                 f'<b>{r["cliente"].replace(" S.A.S.", "")}</b><span class="fm-mono r">{miles(r["total_a_pagar"])}</span>'
                 f'<span class="v-st {r["estado"]}">{r["estado"]}</span></div>' for k, r in enumerate(REG[-5:])))

ARCH = [("empresa.md", "", "Datos de la empresa", I_MD, emp),
        ("clientes.csv", "", "Base de clientes", I_CSV, cli),
        ("tarifas.md", "", "Tarifas y reglas de negocio", I_MD, tar),
        ("registro.csv", "facturas/", "Registro histórico de facturas", I_CSV, reg)]

vistas = "".join(f'<div class="fm-card v-vw" id="v-vw{k}"><div class="v-hd"><span class="v-ic">{ico(ic, 62)}<i>{k + 1}</i></span>'
                 f'<div><b class="fm-mono"><small>{pre}</small>{n}</b><span>{d}</span></div></div><div class="v-bd">{body}</div></div>'
                 for k, (n, pre, d, ic, body) in enumerate(ARCH))
CY = [262 + k * 108 for k in range(4)]
chips = "".join(f'<div class="fm-slot v-csl" style="top:{CY[k]}px"></div>'
                f'<div class="fm-card v-ch" id="v-ch{k}" style="top:{CY[k]}px"><span class="v-ic s">{ico(ic, 40)}<i>{k + 1}</i></span>'
                f'<div><b class="fm-mono">{n}</b><span>{d if k != 3 else "Registro histórico"}</span></div>'
                f'<span class="v-ok" id="v-ok{k}">{CHECK}</span></div>'
                for k, (n, pre, d, ic, body) in enumerate(ARCH))

# líneas de los archivos hacia Claude (se miden en el JS)
lineas = "".join(f'<line id="v-ln{k}" x1="0" y1="0" x2="0" y2="0"/>' for k in range(4))
puntos = "".join(f'<i class="v-dot" id="v-dt{k}{j}"></i>' for k in range(4) for j in range(3))

CUERPO = f'''
  <div class="fm-head"><div class="fm-k">LA SKILL · CONTEXTO</div><div class="v-tw"><div class="fm-t v-tt" id="v-t0">Cuatro <em>archivos</em></div></div></div>
  <div class="fm-slot v-vsl" id="v-vsl"></div>
  {vistas}
  <svg class="v-lines" width="1920" height="1080">{lineas}</svg>
  {puntos}
  <div class="v-cl" id="v-cl"><i class="v-disc" id="v-disc"></i><div class="v-clw" id="v-clw">{clawd("v-ck", 24)}</div>
    <span class="v-cok" id="v-cok">{CHECK}</span></div>
  <div class="v-ctx" id="v-ctx">Contexto</div>
  {chips}
'''

CSS = '''
.v-tw { position: relative; height: 102px; }
.v-tt { position: absolute; left: 0; top: 0; opacity: 0; }
/* vista grande */
.v-vsl { left: 96px; top: 262px; width: 1284px; height: 760px; }
.v-vw { left: 96px; top: 262px; width: 1284px; height: 760px; padding: 40px 48px; opacity: 0; }
.v-hd { display: flex; align-items: center; gap: 28px; padding-bottom: 26px; border-bottom: 2px solid #f0ebe1; }
.v-hd b { display: block; font-size: 54px; font-weight: 700; color: #5b3fd9; letter-spacing: -.01em; }
.v-hd b small { font-size: 54px; color: #a79ce0; }
.v-hd div span { display: block; margin-top: 4px; font: 700 36px var(--font); color: #6b6480; letter-spacing: -.015em; }
.v-ic { position: relative; width: 104px; height: 104px; flex: none; border-radius: 28px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.v-ic svg { display: block; }
.v-ic i { position: absolute; right: -10px; top: -10px; width: 44px; height: 44px; border-radius: 50%; background: #1e2229; color: #fff;
  font: 800 24px var(--font); font-style: normal; display: grid; place-items: center; box-shadow: 0 0 0 4px #fff; }
.v-ic.s { width: 66px; height: 66px; border-radius: 18px; }
.v-ic.s i { width: 32px; height: 32px; font-size: 18px; right: -8px; top: -8px; }
.v-bd { padding-top: 22px; }
.v-h1 { font-size: 30px; font-weight: 700; color: #4a33c4; margin-bottom: 14px; }
.v-kv { display: grid; grid-template-columns: 330px 1fr; align-items: center; height: 80px; border-bottom: 1px solid #f3efe7; }
.v-kv span { font: 700 32px var(--font); color: #8a8396; }
.v-kv b { font: 800 34px var(--font); color: #1e2229; letter-spacing: -.015em; }
.v-tr { display: grid; align-items: center; height: 70px; border-bottom: 1px solid #f3efe7; font: 600 31px var(--font); color: #2a2640; }
.v-tr b { font-weight: 800; letter-spacing: -.015em; color: #1e2229; white-space: nowrap; }
.v-th { height: 52px; font-size: 22px; font-weight: 700; color: #8a8396; background: #faf9fe; border-radius: 12px; border-bottom: 0; padding: 0 14px; }
.v-tr.cli { grid-template-columns: 1fr 230px 190px 170px; padding: 0 14px; height: 74px; }
.v-sn { justify-self: start; padding: 4px 16px; border-radius: 10px; font-size: 26px; font-weight: 800; }
.v-sn.si { background: #e8f3ec; color: #2d6b50; } .v-sn.no { background: #f3f0ea; color: #8a8396; }
.v-tr.tar { grid-template-columns: 1fr 440px; padding: 0 14px; height: 58px; }
.v-tr.tar span.fm-mono { font-size: 29px; color: #4a33c4; font-weight: 700; }
.v-reglas { margin-top: 18px; padding: 16px 18px 18px; border-radius: 20px; border: 2px dashed #ddd5f5; }
.v-rk { font: 800 22px var(--font); letter-spacing: .14em; color: #5b3fd9; margin-bottom: 12px; }
.v-rch { display: flex; flex-wrap: wrap; gap: 12px; }
.v-rc { padding: 10px 20px; border-radius: 14px; background: #f4f1ff; color: #3a2a99; font: 800 29px var(--font); letter-spacing: -.01em; white-space: nowrap; }
.v-tr.reg { grid-template-columns: 262px 212px 1fr 262px 150px; padding: 0 14px; height: 86px; font-size: 30px; }
.v-tr.reg .n { color: #4a33c4; font-weight: 700; font-size: 28px; }
.v-tr.reg span.fm-mono { font-size: 27px; }
.v-tr .r { text-align: right; padding-right: 26px; }
.v-st { justify-self: start; padding: 4px 14px; border-radius: 10px; font-size: 25px; font-weight: 800; }
.v-st.pagada { background: #ede8fb; color: #6b5bb5; } .v-st.enviada { background: #ebe7ff; color: #4a33c4; }
/* lista de archivos (columna derecha) */
.v-csl { left: 1440px; width: 420px; height: 96px; border-radius: 24px; }
.v-ch { left: 1440px; width: 420px; height: 96px; border-radius: 24px; padding: 0 18px; display: flex; align-items: center; gap: 18px; opacity: 0; z-index: 6; }
.v-ch b { display: block; font-size: 29px; font-weight: 700; color: #1e2229; white-space: nowrap; }
.v-ch div span { display: block; font: 700 22px var(--font); color: #8a8396; white-space: nowrap; }
.v-ch.on { border-color: #5b3fd9; box-shadow: 0 0 0 4px #ece8ff, 0 24px 46px -20px rgba(62, 44, 140, .3); }
.v-ok { position: absolute; right: -14px; top: -14px; width: 46px; height: 46px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  opacity: 0; box-shadow: 0 0 0 4px #f6f3ec; }
.v-ok svg { display: block; width: 26px; height: 26px; }
/* Claude con su contexto */
.v-lines { position: absolute; left: 0; top: 0; pointer-events: none; z-index: 2; }
.v-lines line { stroke: #cfc5f4; stroke-width: 5; stroke-dasharray: 2 14; stroke-linecap: round; opacity: 0; }
.v-dot { position: absolute; left: -9px; top: -9px; width: 18px; height: 18px; border-radius: 50%; background: #5b3fd9; opacity: 0; z-index: 3;
  box-shadow: 0 0 0 5px rgba(91, 63, 217, .18); }
.v-cl { position: absolute; left: 498px; top: 262px; width: 480px; height: 420px; display: grid; place-items: center; z-index: 4; }
.v-disc { position: absolute; left: 30px; top: 0; width: 420px; height: 420px; border-radius: 50%; background: #fff; border: 2px solid #ebe5da;
  box-shadow: 0 30px 60px -26px rgba(62, 44, 140, .35); opacity: 0; }
.v-clw { position: relative; opacity: 0; }
.v-clw .clawd { display: block; }
.v-cok { position: absolute; right: 50px; top: 40px; width: 84px; height: 84px; border-radius: 50%; background: #3f8f6b; display: grid; place-items: center;
  opacity: 0; box-shadow: 0 0 0 6px #f6f3ec; }
.v-cok svg { display: block; width: 46px; height: 46px; }
.v-ctx { position: absolute; left: 96px; width: 1284px; top: 730px; text-align: center; font: 800 150px var(--font); letter-spacing: -.045em; color: #5b3fd9; opacity: 0; }
'''

escribir("v2_05_archivos", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + FAM + CSS)
