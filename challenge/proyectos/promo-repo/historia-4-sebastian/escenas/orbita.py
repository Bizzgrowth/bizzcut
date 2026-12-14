# «Órbita»: el sistema interno (ficticio) de pedidos que Sebastián explica. Páginas para navegador() en una pantalla lógica
# de 680 px de ancho (x1.48 en el inserto): lo que hay que leer va a ≥19 px lógicos (≥28 px reales).
from comun import *  # noqa

AC = "15, 151, 143"   # acento de Órbita (turquesa)
LOGO = ('<span class="ob-logo"><svg width="30" height="30" viewBox="0 0 30 30"><circle cx="15" cy="15" r="6" fill="#0f978f"/>'
        '<ellipse cx="15" cy="15" rx="13" ry="6" fill="none" stroke="#0f978f" stroke-width="2.4" transform="rotate(-25 15 15)"/>'
        '<circle cx="26" cy="9.5" r="2.6" fill="#ff8a3d"/></svg><b>Órbita</b></span>')
FAV = favicon_letra("Ó", "#0f978f")


def login(pid="pg-login"):
    form = formulario_web("lg", "Inicia sesión", [("correo", "Correo", "tu@empresa.com", "sebastian@ejemplo.com"),
                                                  ("clave", "Clave", "••••••••", "••••••••••")],
                          "Entrar", exito=("¡Hola, Sebastián!", ""), acento=AC)
    return (f'<div class="ob-login" id="{pid}"><div class="ob-lhead">{LOGO}<span>Sistema de pedidos</span></div>{form}</div>')


def app(pid, vista, extra="", sel=None):
    """Órbita por dentro: barra lateral (Inicio, Pedidos, Tablero, Clientes) + vista."""
    sel = sel or vista
    items = [("pedidos", "Pedidos", '<path d="M4 6h16M4 12h16M4 18h10"/>'), ("tablero", "Tablero", '<path d="M5 19V11M12 19V5M19 19v-6"/>'),
             ("clientes", "Clientes", '<circle cx="12" cy="8" r="4"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6"/>')]
    nav = "".join(f'<div class="ob-ni{" on" if k == sel else ""}" id="{pid}-n-{k}"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round">{ic}</svg>{t}</div>'
                  for k, t, ic in items)
    return (f'<div class="ob-app" id="{pid}"><div class="ob-side">{LOGO}{nav}<div class="ob-user"><i>S</i>Sebastián</div></div>'
            f'<div class="ob-main">{vista_html(pid, vista)}{extra}</div></div>')


PEDIDOS = [("#1042", "Ferretería Andina", "En ruta", "#ff8a3d"), ("#1041", "Panadería La Espiga", "Entregado", "#1f9d55"),
           ("#1040", "Farmacia San Roque", "Entregado", "#1f9d55"), ("#1039", "Tienda Don Lucho", "Preparando", "#5b6ee1")]
SEMANA = [("Lun", 22), ("Mar", 31), ("Mié", 27), ("Jue", 38), ("Vie", 44)]


def vista_html(pid, vista):
    if vista == "pedidos":
        filas = "".join(f'<div class="ob-row"><b>{n}</b><span>{c}</span><i style="color:{col};background:{col}1f">{e}</i></div>' for n, c, e, col in PEDIDOS)
        return (f'<div class="ob-v"><div class="ob-hd"><h2>Pedidos</h2><span class="ob-btn" id="{pid}-nuevo">+ Nuevo pedido</span></div>'
                f'<div class="ob-tbl">{filas}</div></div>')
    if vista == "tablero":
        mx = 50
        barras = "".join(f'<div class="ob-bc"><div class="ob-bar" id="{pid}-b{k}" style="height:{v / mx * 100:.0f}px"><span>{v}</span></div><em>{d}</em></div>'
                         for k, (d, v) in enumerate(SEMANA))
        return (f'<div class="ob-v"><div class="ob-hd"><h2>Tablero</h2><span class="ob-pill">Esta semana</span></div>'
                f'<div class="ob-kpis"><div class="ob-k"><span>Pedidos</span><b>162</b></div><div class="ob-k"><span>En ruta</span><b>23</b></div>'
                f'<div class="ob-k"><span>Entregados</span><b>139</b></div></div>'
                f'<div class="ob-chart" id="{pid}-chart"><div class="ob-ct">Pedidos por día</div><div class="ob-bars">{barras}</div></div></div>')
    return ""


def form_pedido(fid="np"):
    """Panel «Nuevo pedido» (se desliza sobre la vista de pedidos). Campo cliente con sugerencia."""
    return (f'<div class="ob-np" id="{fid}"><div class="ob-nph"><h3>Nuevo pedido</h3><span class="ob-x">×</span></div>'
            f'<label class="wf-l">Cliente</label><div class="wf-in ob-in" id="{fid}-cliente"><span class="wf-ph">Busca un cliente…</span>'
            f'<span class="fld"><span class="fi"><span class="tw" id="{fid}-cliente-tx">Ferretería El Faro</span><span class="icaret"></span></span></span><i class="wf-ring"></i></div>'
            f'<div class="ob-sug" id="{fid}-sug"><b>Ferretería El Faro</b><span>Cliente · Calle 8 #12-40</span></div>'
            f'<label class="wf-l">Producto</label><div class="wf-in ob-in"><span class="wf-ph" style="display:block">Agrega productos</span></div>'
            f'<div class="ob-npb"><span>Cancelar</span><span class="pri">Guardar pedido</span></div></div>')


def pagina_orbita(sid, contenido, url="orbita.intranet"):
    return navegador(sid, url, contenido, pestanas=[("Órbita · Pedidos", FAV)], perfil="S", color_perfil="#0f978f")


CSS_ORBITA = """
.ob-logo { display:flex; align-items:center; gap:8px; } .ob-logo b { font:800 22px Jakarta; color:#13293d; letter-spacing:-.01em; }
.ob-login { position:absolute; inset:0; background:linear-gradient(160deg,#eaf6f4 0%,#f6f3ec 60%); display:flex; flex-direction:column; align-items:center; padding-top:16px; }
.ob-lhead { display:flex; align-items:center; gap:12px; margin-bottom:10px; } .ob-lhead > span { font:600 15px var(--ui); color:#5b6b7a; }
.ob-login .wf { width:380px; padding:16px 22px 18px; border-radius:16px; }
.ob-login .wf h3 { font-size:24px; }
.ob-login .wf-l { font-size:15px; margin:10px 0 4px; }
.ob-login .wf-in, .ob-in { height:42px; font-size:20px; border-radius:10px; }
.ob-login .wf-ph, .ob-in .wf-ph { line-height:42px; font-size:19px; }
.ob-login .icaret, .ob-np .icaret { height:22px; width:1.6px; }
.ob-login .wf-btn { height:42px; font-size:20px; margin-top:14px; }
.ob-login .wf-ok b { font-size:24px; }
.ob-app { position:absolute; inset:0; display:flex; background:#f6f7f8; font-family:var(--ui); color:#13293d; }
.ob-side { width:158px; flex:none; background:#fff; border-right:1px solid #e6e9ec; padding:14px 10px; display:flex; flex-direction:column; gap:4px; position:relative; }
.ob-side .ob-logo { margin:0 6px 12px; }
.ob-ni { display:flex; align-items:center; gap:9px; height:42px; padding:0 10px; border-radius:10px; font:600 19px var(--ui); color:#4d5b68; }
.ob-ni.on { background:#e3f4f2; color:#0b7a74; }
.ob-user { position:absolute; left:14px; bottom:14px; display:flex; align-items:center; gap:8px; font:600 14px var(--ui); color:#5b6b7a; }
.ob-user i { width:26px; height:26px; border-radius:50%; background:#0f978f; color:#fff; font-style:normal; display:grid; place-items:center; font-weight:700; }
.ob-main { flex:1; position:relative; overflow:hidden; }
.ob-v { position:absolute; inset:0; padding:16px 20px; }
.ob-hd { display:flex; align-items:center; gap:16px; margin-bottom:12px; }
.ob-hd h2 { font:800 26px Jakarta; letter-spacing:-.01em; }
.ob-btn { padding:9px 16px; border-radius:11px; background:#0f978f; color:#fff; font:700 19px var(--ui); box-shadow:0 4px 12px rgba(15,151,143,.3); }
.ob-pill { padding:6px 12px; border-radius:20px; background:#fff; box-shadow:inset 0 0 0 1px #dfe4e8; font:600 15px var(--ui); color:#4d5b68; }
.ob-tbl { background:#fff; border-radius:14px; box-shadow:0 0 0 1px #e6e9ec; overflow:hidden; }
.ob-row { display:flex; align-items:center; gap:12px; height:46px; padding:0 14px; border-bottom:1px solid #eef0f2; font-size:16px; }
.ob-row b { font:700 15px var(--mono); color:#5b6b7a; width:56px; } .ob-row span { flex:1; font-weight:600; }
.ob-row i { font-style:normal; font:700 13px var(--ui); padding:4px 10px; border-radius:12px; }
.ob-np { position:absolute; top:0; right:0; bottom:0; width:400px; background:#fff; box-shadow:-12px 0 30px rgba(19,41,61,.14); padding:16px 22px; transform:translateX(420px); }
.ob-nph { display:flex; align-items:center; justify-content:space-between; margin-bottom:4px; } .ob-nph h3 { font:800 24px Jakarta; }
.ob-x { font-size:26px; color:#8a97a3; }
.ob-np .wf-l { font-size:15px; margin:10px 0 4px; font-weight:600; color:#3d4a56; display:block; }
.ob-np .wf-in { --wf-ac: 15, 151, 143; }
.ob-sug { margin-top:6px; padding:9px 12px; border-radius:10px; background:#e3f4f2; box-shadow:inset 0 0 0 1.5px #0f978f; display:flex; flex-direction:column; gap:1px; opacity:0; }
.ob-sug b { font:700 19px var(--ui); color:#0b6b66; } .ob-sug span { font:500 14px var(--ui); color:#4d6b6a; }
.ob-npb { position:absolute; left:22px; right:22px; bottom:16px; display:flex; gap:10px; }
.ob-npb span { flex:1; text-align:center; padding:10px 0; border-radius:10px; background:#eef0f2; font:700 16px var(--ui); color:#4d5b68; }
.ob-npb span.pri { background:#0f978f; color:#fff; }
.ob-kpis { display:flex; gap:12px; margin-bottom:12px; }
.ob-k { flex:1; background:#fff; border-radius:14px; box-shadow:0 0 0 1px #e6e9ec; padding:10px 14px; display:flex; flex-direction:column; }
.ob-k span { font:600 14px var(--ui); color:#5b6b7a; } .ob-k b { font:800 26px Jakarta; }
.ob-chart { background:#fff; border-radius:14px; box-shadow:0 0 0 1px #e6e9ec; padding:10px 16px 8px; }
.ob-ct { font:700 17px var(--ui); color:#3d4a56; margin-bottom:4px; }
.ob-bars { display:flex; align-items:flex-end; gap:22px; height:128px; padding:0 8px; border-bottom:2px solid #e6e9ec; }
.ob-bc { flex:1; display:flex; flex-direction:column; align-items:center; justify-content:flex-end; height:100%; position:relative; }
.ob-bar { width:100%; border-radius:8px 8px 3px 3px; background:linear-gradient(180deg,#22b3a8,#0f978f); position:relative; transform-origin:50% 100%; }
.ob-bar span { position:absolute; left:0; right:0; top:-24px; text-align:center; font:800 19px Jakarta; color:#13293d; }
.ob-bc em { position:absolute; bottom:-26px; font:700 17px var(--ui); font-style:normal; color:#4d5b68; }
.ob-chart { padding-bottom:32px; }
"""
