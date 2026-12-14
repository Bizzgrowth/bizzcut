import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_17 · Las tres características del agente (15:06.0–15:32.7 del montaje, 26.67 s). Gráfica.
#  0     "este agente": Clawd auditor al centro con su lupa y su archivo auditor.md
#  3.1   "tres características": Clawd sube a la columna derecha y aparecen tres columnas numeradas
#  4.3   1 · Una función (revisar facturas: numeración, cliente, precios, duplicados)
#  6.6   2 · Sus propias instrucciones y contexto (auditor.md + clientes.csv, tarifas.md, registro.csv)
# 10.0   3 · Permisos limitados: candado · 12.9 Leer ✓ · 14.0 Modificar ✗ · 15.2 "fundamental"
# 15.9   "varios agentes": tres agentes, cada uno con su tarea · 19.0 "no todos… el mismo acceso": sus permisos
# 20.3   "Cada uno, su acceso" · 24.6 "a qué agente le delego qué función": se enciende la tarea de cada uno
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 26.67

# ------------------------------------------------------------------ estilo de la familia v2 (13 · 15 · 17 · 19)
S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=54, sw=3.2):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S.replace("3.2", str(sw))}>{paths}</g></svg>'


CHECK = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
CROSS = ('<svg width="24" height="24" viewBox="0 0 30 30"><path d="M9 9l12 12M21 9L9 21" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round"/></svg>')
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
I_LUPA = ico('<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/><path d="M14.5 20.5l4 4 7-8"/>', 50)
I_LUPA_B = ('<svg width="70" height="70" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/><path d="M14.5 20.5l4 4 7-8"/></g></svg>')
I_DOC = ico('<path d="M13 6h16l8 8v28H13z"/><path d="M29 6v8h8"/><path d="M19 23h12M19 29h12M19 35h7"/>', 30)
I_CANDADO = ('<svg width="96" height="96" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">'
             '<path id="r-arco" d="M15 21v-6a9 9 0 0 1 18 0v6"/><rect x="10" y="21" width="28" height="21" rx="5"/><path d="M24 29v5"/></g></svg>')
I_OJO = ico('<path d="M4 24s7-12 20-12 20 12 20 12-7 12-20 12S4 24 4 24z"/><circle cx="24" cy="24" r="5.5"/>', 34)
I_LAPIZ = ico('<path d="M30 9l9 9-21 21H9v-9z"/><path d="M26 13l9 9"/>', 34)
I_ENVIAR = ico('<path d="M42 6L20 28"/><path d="M42 6L28 42l-8-14-14-8z"/>', 34)
I_LLAVE = ('<svg width="40" height="40" viewBox="0 0 48 48"><g fill="none" stroke="currentColor" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">'
           '<circle cx="15" cy="24" r="8"/><path d="M23 24h19M35 24v7M41 24v5"/></g></svg>')

# tres columnas altas a la izquierda (x ≤ 1376) y una columna derecha encima de la esquina de Dayanne (y ≤ 690)
X0, W, G, Y0, H = 96, 404, 34, 246, 756
RX, RW, RY, RH = 1418, 406, 246, 444


def col(k):
    return X0 + k * (W + G)


def num(k):
    return f'<span class="r-num">{k}</span>'


# ---- fase 1: las tres características
CHIPS = ["Numeración", "Cliente", "Precios e IVA", "Duplicados"]
C1 = (f'<div class="fm-card r-c" id="r-c0" style="left:{col(0)}px">{num(1)}<b class="r-ti">Una función</b>'
      f'<div class="r-task" id="r-task"><span class="fm-ic r-ic">{I_LUPA}</span><span>Revisar facturas</span></div>'
      f'<div class="r-chips">' + "".join(f'<span class="r-chip" id="r-ch{k}">{c}</span>' for k, c in enumerate(CHIPS)) + '</div></div>')
CTX = ["clientes.csv", "tarifas.md", "registro.csv"]
C2 = (f'<div class="fm-card r-c" id="r-c1" style="left:{col(1)}px">{num(2)}<b class="r-ti">Instrucciones y contexto</b>'
      f'<div class="r-md" id="r-md"><div class="r-mdh">{I_DOC}<span class="fm-mono">auditor.md</span></div>'
      '<i style="width:88%"></i><i style="width:70%"></i><i style="width:80%"></i></div>'
      f'<div class="r-ctx">' + "".join(f'<span class="r-file fm-mono" id="r-f{k}">{c}</span>' for k, c in enumerate(CTX)) + '</div></div>')
C3 = (f'<div class="fm-card r-c" id="r-c2" style="left:{col(2)}px">{num(3)}<b class="r-ti">Permisos limitados</b>'
      f'<span class="r-lock" id="r-lock">{I_CANDADO}</span><div class="r-rows">'
      f'<div class="r-row ok" id="r-leer"><span class="r-ri">{I_OJO}</span><b>Leer</b><span class="r-b ok">{CHECK}</span></div>'
      f'<div class="r-row no" id="r-mod"><span class="r-ri">{I_LAPIZ}</span><b>Modificar</b><span class="r-b no">{CROSS}</span></div>'
      '</div><div class="r-solo" id="r-solo">Solo lee: no crea, edita ni borra</div></div>')
slots = "".join(f'<div class="fm-slot r-sl" id="r-sl{k}" style="left:{col(k)}px"><span>{k + 1}</span></div>' for k in range(3))

# ---- fase 2: varios agentes, cada uno con su tarea y su acceso
AGENTES = [("Auditor", "Revisa facturas", "#5b3fd9", (1, 0, 0)),
           ("Facturador", "Arma facturas", "#3f8f6b", (1, 1, 0)),
           ("Cobranza", "Recuerda pagos", "#d77757", (1, 0, 1))]
PERMS = [("Leer", I_OJO), ("Editar", I_LAPIZ), ("Enviar", I_ENVIAR)]
agentes = ""
for k, (n, tarea, color, ps) in enumerate(AGENTES):
    filas = "".join(f'<div class="r-ar {"ok" if p else "no"}" id="r-a{k}p{j}"><span class="r-ri">{ic}</span><b>{pn}</b>'
                    f'<span class="r-b {"ok" if p else "no"}">{CHECK if p else CROSS}</span></div>' for j, ((pn, ic), p) in enumerate(zip(PERMS, ps)))
    agentes += (f'<div class="fm-card r-ag" id="r-ag{k}" style="left:{col(k)}px">'
                f'<div class="r-agh"><div class="r-agc" id="r-agc{k}">{clawd(f"ag{k}", 15)}</div>'
                f'<span class="r-key" style="color:{color}">{I_LLAVE}</span></div>'
                f'<b class="r-an">{n}</b><span class="r-tk" id="r-tk{k}">{tarea}</span>'
                f'<div class="r-afs">{filas}</div></div>')

CUERPO = f'''
  <div class="fm-head"><div class="fm-k">AGENTES</div>
    <div class="r-tw"><div class="fm-t r-t" id="r-t0">Un agente <em>auditor</em></div><div class="fm-t r-t" id="r-t1">Tres <em>características</em></div>
    <div class="fm-t r-t" id="r-t2">Varios <em>agentes</em></div></div></div>
  {slots}
  {C1}{C2}{C3}
  {agentes}
  <div class="r-cw" id="r-cw"><div class="r-cl" id="r-cl">{clawd("au", 18)}<span class="r-lupa" id="r-lupa">{I_LUPA_B}</span></div>
    <span class="r-fn fm-mono" id="r-fn"><small>.claude/agents/</small><b>auditor.md</b></span></div>
  <div class="fm-card r-pill" id="r-pill"><span class="r-pk">{I_LLAVE}</span><span>Cada uno,<br/>su <em>acceso</em></span></div>
'''

CSS = '''
.r-tw { position: relative; height: 102px; }
.r-t { position: absolute; left: 0; top: 0; }
#r-t1, #r-t2 { opacity: 0; }
.r-sl { top: Y0px; width: Wpx; height: Hpx; opacity: 0; display: grid; place-items: center; }
.r-sl span { font: 800 200px var(--font); color: #e6dfd1; }
.r-c { top: Y0px; width: Wpx; height: Hpx; padding: 38px 36px; display: flex; flex-direction: column; align-items: flex-start; opacity: 0; }
.r-num { width: 78px; height: 78px; flex: none; border-radius: 50%; background: #5b3fd9; color: #fff; display: grid; place-items: center;
  font: 800 42px var(--font); box-shadow: 0 10px 20px -8px rgba(91, 63, 217, .6); }
.r-ti { margin-top: 22px; min-height: 100px; font: 800 46px var(--font); letter-spacing: -.035em; line-height: 1.06; }
/* 1 · función */
.r-task { margin-top: 26px; width: 100%; display: flex; align-items: center; gap: 18px; padding: 18px; border-radius: 26px; background: #f6f4ff;
  font: 800 38px var(--font); letter-spacing: -.03em; line-height: 1.05; color: #3a2a99; opacity: 0; }
.r-ic { width: 92px; height: 92px; border-radius: 26px; background: #5b3fd9; color: #fff; }
.r-ic svg { width: 58px; height: 58px; }
.r-chips { margin-top: 26px; display: flex; flex-wrap: wrap; gap: 12px; }
.r-chip { padding: 11px 20px; border-radius: 999px; border: 2px solid #e5def5; font: 700 28px var(--font); color: #4b4560; opacity: 0; white-space: nowrap; }
/* 2 · instrucciones y contexto */
.r-md { margin-top: 26px; width: 100%; padding: 22px 24px 24px; border-radius: 22px; background: #faf9fe; border: 2px solid #e8e3f6; opacity: 0; }
.r-mdh { display: flex; align-items: center; gap: 10px; color: #5b3fd9; font-size: 30px; font-weight: 700; margin-bottom: 18px; }
.r-mdh svg { display: block; width: 36px; height: 36px; }
.r-md i { display: block; height: 16px; border-radius: 8px; background: #e5e0f5; margin-top: 14px; }
.r-ctx { margin-top: 24px; display: flex; flex-direction: column; align-items: flex-start; gap: 12px; }
.r-file { padding: 11px 18px; border-radius: 14px; background: #eef6f1; color: #2d6b50; font-size: 28px; font-weight: 700; opacity: 0; }
/* 3 · permisos */
.r-lock { margin-top: 24px; width: 100%; height: 124px; flex: none; border-radius: 28px; background: #5b3fd9; display: grid; place-items: center; opacity: 0;
  box-shadow: 0 18px 30px -12px rgba(91, 63, 217, .6); }
.r-lock svg { display: block; overflow: visible; width: 88px; height: 88px; }
.r-rows { margin-top: 20px; width: 100%; display: flex; flex-direction: column; gap: 14px; }
.r-row, .r-ar { display: flex; align-items: center; gap: 16px; padding: 0 18px; height: 80px; border-radius: 20px; opacity: 0; }
.r-row b, .r-ar b { flex: 1; font: 800 38px var(--font); letter-spacing: -.025em; }
.r-row.ok, .r-ar.ok { background: #eaf4ee; color: #2d6b50; }
.r-row.no, .r-ar.no { background: #fbe7ee; color: #b0284f; }
.r-ri { display: grid; place-items: center; }
.r-ri svg { display: block; width: 42px; height: 42px; }
.r-solo { margin-top: 22px; font: 700 28px var(--font); line-height: 1.25; color: #6b6480; opacity: 0; }
.r-b { width: 52px; height: 52px; flex: none; border-radius: 50%; display: grid; place-items: center; }
.r-b.ok { background: #3f8f6b; } .r-b.no { background: #d6336c; }
.r-b svg { display: block; width: 28px; height: 28px; }
/* fase 2 · agentes */
.r-ag { top: Y0px; width: Wpx; height: Hpx; padding: 40px 36px; display: flex; flex-direction: column; align-items: flex-start; opacity: 0; }
.r-agh { width: 100%; display: flex; justify-content: space-between; align-items: flex-end; }
.r-agc .clawd { display: block; }
.r-key { width: 80px; height: 80px; border-radius: 50%; background: #f6f3ec; display: grid; place-items: center; }
.r-key svg { display: block; width: 50px; height: 50px; }
.r-an { margin-top: 28px; font: 800 58px var(--font); letter-spacing: -.035em; }
.r-tk { margin-top: 10px; padding: 8px 18px; border-radius: 12px; background: #f4f1ff; color: #5b3fd9; font: 800 30px var(--font); white-space: nowrap; }
.r-afs { margin-top: auto; width: 100%; padding-top: 26px; border-top: 2px solid #f0ebe1; display: flex; flex-direction: column; gap: 14px; }
.r-ar { height: 86px; }
/* columna derecha: el auditor y después "cada uno, su acceso" */
.r-cw { position: absolute; left: RXpx; top: RYpx; width: RWpx; height: RHpx; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 46px; }
.r-cl { position: relative; }
.r-cl .clawd { display: block; }
.r-lupa { position: absolute; right: -70px; bottom: -22px; width: 108px; height: 108px; border-radius: 50%; background: #5b3fd9; display: grid; place-items: center;
  box-shadow: 0 0 0 7px var(--ground), 0 12px 22px -8px rgba(91, 63, 217, .6); }
.r-lupa svg { display: block; width: 64px; height: 64px; }
.r-fn { padding: 16px 28px; border-radius: 20px; background: #fff; border: 2px solid #ebe5da; text-align: center; white-space: nowrap;
  box-shadow: 0 18px 36px -20px rgba(62, 44, 140, .25); }
.r-fn small { display: block; font-size: 26px; color: #8a8396; }
.r-fn b { display: block; margin-top: 4px; font-size: 38px; color: #5b3fd9; }
.r-pill { left: RXpx; top: RYpx; width: RWpx; height: RHpx; padding: 0 40px; display: flex; flex-direction: column; justify-content: center; gap: 30px;
  font: 800 64px var(--font); letter-spacing: -.035em; line-height: 1.05; opacity: 0; }
.r-pill em { font-style: normal; color: #5b3fd9; }
.r-pk { width: 130px; height: 130px; border-radius: 36px; background: #ece8ff; color: #5b3fd9; display: grid; place-items: center; }
.r-pk svg { display: block; width: 82px; height: 82px; }
'''
for k_, v_ in {"RXpx": RX, "RYpx": RY, "RWpx": RW, "RHpx": RH, "Y0px": Y0, "Wpx": W, "Hpx": H}.items():   # las largas primero
    CSS = CSS.replace(k_, f"{v_}px")

escribir("v2_17_rasgos", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS3 + FAM + CSS)
