# Escena 03 · Tres palabras (gráfica, Clawd chef). Bloque del guion: 3 · Tres palabras en 1 minuto
# Tres partes recortables de ~6 s:  0–6 API (ventanilla) · 6–12 MCP (enchufe universal) · 12–18 Conectores (toggles)
import sys; sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
from componentes import *  # noqa: E402,F403

DUR = 18

# ------------------------------------------------------------------ íconos planos propios de la escena
def ic_correo(s=64):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 64 64"><rect x="6" y="14" width="52" height="38" rx="6" fill="#f8e3d8" stroke="#d9653b" stroke-width="4"/>'
            '<path d="M9 18l23 18 23-18" fill="none" stroke="#d9653b" stroke-width="4" stroke-linejoin="round"/></svg>')


def ic_banco(s=64):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 64 64"><path d="M32 6L6 20h52z" fill="#3f8f6b"/><rect x="6" y="20" width="52" height="5" fill="#3f8f6b"/>'
            '<rect x="12" y="28" width="7" height="20" rx="1.5" fill="#3f8f6b"/><rect x="28.5" y="28" width="7" height="20" rx="1.5" fill="#3f8f6b"/>'
            '<rect x="45" y="28" width="7" height="20" rx="1.5" fill="#3f8f6b"/><rect x="4" y="51" width="56" height="7" rx="2" fill="#3f8f6b"/></svg>')


def ic_tienda(s=64):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 64 64"><path d="M22 22v-4a10 10 0 0120 0v4" fill="none" stroke="#b7811c" stroke-width="4" stroke-linecap="round"/>'
            '<path d="M10 22h44l-3 34H13z" fill="#e2a535"/><circle cx="23" cy="30" r="2.6" fill="#fff"/><circle cx="41" cy="30" r="2.6" fill="#fff"/></svg>')


TICKET = ('<svg width="54" height="68" viewBox="0 0 54 68"><path d="M3 3h48v58l-6-4-6 4-6-4-6 4-6-4-6 4-6-4-6 4z" fill="#fff" stroke="#d8d0c2" stroke-width="2.5" stroke-linejoin="round"/>'
          '<rect x="11" y="12" width="32" height="6" rx="3" fill="#d9653b"/><rect x="11" y="25" width="32" height="4" rx="2" fill="#c9c1b3"/>'
          '<rect x="11" y="34" width="24" height="4" rx="2" fill="#c9c1b3"/><rect x="11" y="43" width="28" height="4" rx="2" fill="#c9c1b3"/></svg>')
SOBRE = ('<svg width="64" height="48" viewBox="0 0 64 48"><rect x="2" y="2" width="60" height="44" rx="6" fill="#fff" stroke="#d9653b" stroke-width="3.5"/>'
         '<path d="M5 6l27 21 27-21" fill="none" stroke="#d9653b" stroke-width="3.5" stroke-linejoin="round"/></svg>')
MONEDA = ('<svg width="56" height="56" viewBox="0 0 56 56"><circle cx="28" cy="28" r="25" fill="#e2a535" stroke="#b7811c" stroke-width="3"/>'
          '<circle cx="28" cy="28" r="17" fill="none" stroke="#fff" stroke-width="2.5" opacity=".7"/>'
          '<text x="28" y="37" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="24" fill="#fff">$</text></svg>')
CAJA = ('<svg width="60" height="56" viewBox="0 0 60 56"><path d="M4 16l26-12 26 12v28L30 54 4 44z" fill="#e9c37a" stroke="#b7811c" stroke-width="3" stroke-linejoin="round"/>'
        '<path d="M4 16l26 11 26-11M30 27v27" fill="none" stroke="#b7811c" stroke-width="3" stroke-linejoin="round"/></svg>')

# ventanilla de pedidos: toldo a rayas, marco, abertura, repisa y campanita
rayas = "".join(f'<rect x="{10 + k * 48}" y="0" width="48" height="46" fill="{"#d9653b" if k % 2 == 0 else "#fff"}"/>' for k in range(6))
festones = "".join(f'<path d="M{10 + k * 48} 46a24 14 0 0048 0z" fill="{"#d9653b" if k % 2 == 0 else "#fff"}" stroke="#e7d9c6" stroke-width="1.5"/>' for k in range(6))
VENTANILLA = (f'<svg width="320" height="400" viewBox="0 0 320 400" style="overflow:visible">'
              f'<rect x="22" y="40" width="276" height="360" rx="10" fill="#efe7da" stroke="#e0d5c3" stroke-width="3"/>'
              f'<rect x="58" y="96" width="204" height="166" rx="8" fill="#fbf8f2" stroke="#d6cab6" stroke-width="5"/>'
              f'<rect x="40" y="262" width="240" height="20" rx="6" fill="#cdb894"/>'
              f'<path d="M222 262a15 15 0 0130 0z" fill="#e2a535"/><rect x="235" y="242" width="4" height="6" rx="2" fill="#b7811c"/>'
              f'<rect x="58" y="304" width="204" height="70" rx="8" fill="none" stroke="#e0d5c3" stroke-width="3"/>'
              f'<g stroke="#e7d9c6" stroke-width="1.5">{rayas}</g>{festones}<rect x="4" y="-2" width="312" height="10" rx="5" fill="#b9512c"/></svg>')

SERVICIOS = [("tp-sv0", ic_correo(), "Correo"), ("tp-sv1", ic_banco(), "Banco"), ("tp-sv2", ic_tienda(), "Tienda")]
servicios = "".join(f'<div class="tp-sv" id="{i}" style="top:{400 + k * 150}px"><span class="tp-svi">{ic}</span><b>{n}</b></div>'
                    for k, (i, ic, n) in enumerate(SERVICIOS))

# ------------------------------------------------------------------ MCP: hub + cinco herramientas con enchufe
ROW_Y = [340, 450, 560, 670, 780]
TOOLS = [("gmail", "Gmail", "#ea4335"), ("gcal", "Calendar", "#4285f4"), ("gdrive", "Drive", "#e2a535"),
         ("notion", "Notion", "#1f1f1f"), ("slack", "Slack", "#611f69")]


def enchufe_unico():
    """El mismo enchufe para todos (MCP)."""
    return ('<svg width="76" height="46" viewBox="0 0 76 46"><rect x="0" y="11" width="24" height="7" rx="2" fill="#8b9096"/>'
            '<rect x="0" y="28" width="24" height="7" rx="2" fill="#8b9096"/><rect x="20" y="2" width="56" height="42" rx="11" fill="#3f8f6b"/>'
            '<rect x="30" y="12" width="4" height="22" rx="2" fill="#fff" opacity=".45"/></svg>')


def enchufe_distinto(k, col):
    """Cada herramienta con su propio conector (antes de MCP)."""
    cabezas = [
        f'<circle cx="50" cy="23" r="21" fill="{col}"/>',
        f'<rect x="26" y="3" width="44" height="40" rx="2" fill="{col}"/>',
        f'<path d="M24 23L66 1v44z" fill="{col}"/>',
        f'<path d="M36 2h26l12 21-12 21H36L24 23z" fill="{col}"/>',
        f'<rect x="30" y="0" width="34" height="46" rx="17" fill="{col}"/>',
    ]
    patas = [
        '<circle cx="12" cy="15" r="5" fill="#8b9096"/><circle cx="12" cy="31" r="5" fill="#8b9096"/>',
        '<rect x="0" y="18" width="28" height="10" rx="2" fill="#8b9096"/>',
        '<circle cx="9" cy="23" r="4.5" fill="#8b9096"/><circle cx="20" cy="13" r="4.5" fill="#8b9096"/><circle cx="20" cy="33" r="4.5" fill="#8b9096"/>',
        '<rect x="0" y="8" width="26" height="5" rx="2" fill="#8b9096"/><rect x="0" y="33" width="26" height="5" rx="2" fill="#8b9096"/>',
        '<path d="M4 23l14-10v20z" fill="#8b9096"/>',
    ]
    return f'<svg width="76" height="46" viewBox="0 0 76 46">{patas[k]}{cabezas[k]}</svg>'


filas = ""
for k, ((m, nombre, col), y) in enumerate(zip(TOOLS, ROW_Y)):
    filas += (f'<div class="tp-row" id="tp-r{k}">'
              f'<svg class="tp-cab" width="1920" height="1080"><path id="tp-c{k}" d="M1400 {y} L1060 {y}" stroke="#c9c0b1" stroke-width="6" fill="none" stroke-linecap="round"/>'
              f'<path id="tp-p{k}" d="M1400 {y} L1060 {y}" stroke="#3f8f6b" stroke-width="6" fill="none" stroke-linecap="round" opacity="0"/></svg>'
              f'<div class="tp-plug" style="top:{y - 23}px"><span class="tp-pa" id="tp-pa{k}">{enchufe_distinto(k, col)}</span>'
              f'<span class="tp-pb" id="tp-pb{k}">{enchufe_unico()}</span></div>'
              f'<div class="tp-tool" style="top:{y - 48}px">{marca(m, 58)}</div><b class="tp-tn" style="top:{y - 20}px">{nombre}</b></div>')

puertos = "".join(f'<span class="tp-port" style="top:{y - 284 - 24}px"></span><i class="tp-led" id="tp-led{k}" style="top:{y - 284 - 7}px"></i>'
                  for k, y in enumerate(ROW_Y))
CABLE_CLAWD = "M480 690 C 660 690, 690 560, 872 560"

# ------------------------------------------------------------------ Conectores: tarjetas con toggle
CONECTORES = [("gmail", "Gmail"), ("gcal", "Google Calendar"), ("gdrive", "Google Drive")]
conectores = "".join(f'<div class="tp-cr" id="tp-cr{k}"><span class="tp-ci">{marca(m, 64)}</span><b>{n}</b>'
                     f'<span class="tp-tg" id="tp-tg{k}"><i id="tp-kn{k}"></i></span></div>' for k, (m, n) in enumerate(CONECTORES))
vision = "".join(f'<span class="tp-vi" id="tp-vi{k}" style="left:{-86 + k * 86}px">{marca(m, 54)}</span>' for k, (m, _) in enumerate(CONECTORES))

CUERPO = f'''
  <!-- 1 · API -->
  <div class="tp-kw" id="tp-k1">API</div>
  <div class="tp-win" id="tp-win">{VENTANILLA}<div class="tp-open" id="tp-open"></div></div>
  {servicios}

  <!-- 2 · MCP -->
  <div class="tp-kw" id="tp-k2">MCP</div>
  <svg class="tp-cab" id="tp-ccw" width="1920" height="1080"><path id="tp-cc" d="{CABLE_CLAWD}" stroke="#1e2229" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path id="tp-ccp" d="{CABLE_CLAWD}" stroke="#3f8f6b" stroke-width="7" fill="none" stroke-linecap="round" opacity="0"/></svg>
  <div id="tp-rows">{filas}</div>
  <div class="tp-hub" id="tp-hub">{puertos}</div>

  <!-- 3 · Conectores -->
  <div class="tp-kw" id="tp-k3">Conectores</div>
  <div class="tp-panel" id="tp-panel">{conectores}</div>

  <!-- Clawd chef (presente en las tres partes) -->
  <div class="tp-cw" id="tp-cw"><div class="tp-vis">{vision}</div>{clawd("tp-ck", 16, hat=True)}</div>
  <div class="tp-fly" id="tp-t0">{TICKET}</div><div class="tp-fly" id="tp-t1">{TICKET}</div><div class="tp-fly" id="tp-t2">{TICKET}</div>
  <div class="tp-fly" id="tp-i0">{SOBRE}</div><div class="tp-fly" id="tp-i1">{MONEDA}</div><div class="tp-fly" id="tp-i2">{CAJA}</div>
  {CURSOR("tp-cur")}
'''

CSS = '''
.tp-kw { position: absolute; left: 0; right: 0; top: 118px; text-align: center; font: 800 104px var(--font); letter-spacing: -.035em; color: var(--accent); opacity: 0; }
.tp-cw { position: absolute; left: 300px; top: 552px; }
.tp-cw .clawd { display: block; }
.tp-vis { position: absolute; left: 61px; top: -96px; width: 54px; height: 54px; }
.tp-vi { position: absolute; top: 0; width: 54px; height: 54px; opacity: 0; }
.tp-fly { position: absolute; left: 0; top: 0; opacity: 0; z-index: 20; filter: drop-shadow(0 4px 6px rgba(60, 40, 20, .12)); }
.tp-fly svg { display: block; }
/* API */
.tp-win { position: absolute; left: 800px; top: 360px; width: 320px; height: 400px; opacity: 0; }
.tp-win svg { display: block; }
.tp-open { position: absolute; left: 58px; top: 96px; width: 204px; height: 166px; }
.tp-sv { position: absolute; left: 1360px; width: 340px; height: 118px; border-radius: 26px; background: #fff; border: 3px solid var(--line);
  display: flex; align-items: center; gap: 24px; padding: 0 30px; opacity: 0; }
.tp-sv b { font: 800 40px var(--font); letter-spacing: -.02em; }
.tp-svi { width: 64px; height: 64px; }
.tp-svi svg { display: block; }
/* MCP */
.tp-cab { position: absolute; left: 0; top: 0; overflow: visible; }
#tp-ccw { opacity: 0; }
.tp-row { position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; opacity: 0; }
.tp-plug { position: absolute; left: 990px; width: 76px; height: 46px; }
.tp-plug > span { position: absolute; inset: 0; }
.tp-plug svg { display: block; }
.tp-pb { opacity: 0; }
.tp-tool { position: absolute; left: 1400px; width: 96px; height: 96px; border-radius: 24px; background: #fff; border: 3px solid var(--line); display: grid; place-items: center; }
.tp-tn { position: absolute; left: 1522px; font: 800 34px var(--font); letter-spacing: -.02em; line-height: 40px; }
.tp-hub { position: absolute; left: 872px; top: 280px; width: 140px; height: 560px; border-radius: 30px; background: #fff; border: 4px solid #1e2229; opacity: 0; }
.tp-port { position: absolute; right: -4px; width: 30px; height: 48px; border-radius: 10px 0 0 10px; background: #efe9de; border: 3px solid #d8cfbf; border-right: 0; }
.tp-led { position: absolute; left: 34px; width: 14px; height: 14px; border-radius: 50%; background: #d8d0c2; }
/* Conectores */
.tp-panel { position: absolute; left: 720px; top: 372px; width: 800px; padding: 14px 0; border-radius: 30px; background: #fff; border: 3px solid var(--line); opacity: 0; }
.tp-cr { display: flex; align-items: center; gap: 28px; height: 128px; padding: 0 40px; }
.tp-cr + .tp-cr { border-top: 2px solid #efe9de; }
.tp-cr b { flex: 1; font: 800 42px var(--font); letter-spacing: -.02em; }
.tp-ci { width: 64px; height: 64px; }
.tp-ci svg { display: block; }
.tp-tg { position: relative; width: 104px; height: 58px; border-radius: 29px; background: #d9d3c7; flex: none; }
.tp-tg i { position: absolute; left: 5px; top: 5px; width: 48px; height: 48px; border-radius: 50%; background: #fff; box-shadow: 0 2px 4px rgba(0, 0, 0, .18); }
#tp-cur, #tp-cur .c-arrow { width: 26px; height: 38px; }
#tp-cur { opacity: 0; }
'''

escribir("03_tres_palabras", DUR, escena("s", 0, DUR, CUERPO, grafica=True), css_extra=CSS)
