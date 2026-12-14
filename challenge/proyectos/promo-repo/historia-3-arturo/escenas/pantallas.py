# Pantallas reales de «El profe Arturo»: hoja de cálculo web genérica (sin marcas) dentro de navegador() del kit,
# barra de grabación de pantalla, avisos, diálogo de borrar, cámara del celular, videollamada y publicación.
# Todo se diseña en px LÓGICOS y se escala: la hoja va en una pantalla lógica de 576 px → 972 px reales (K = 1.6875),
# así las celdas (17 px lógicos) se leen a 28.7 px en el celular.
import html as H
from componentes import *  # noqa
from componentes import APPLE, WIFI, BATT, LIGHTS, CURSOR, navegador, favicon_letra
from figuras import CSS_CEL, persona

LW = 576
K = 972 / LW

PRODUCTOS = [("Pan francés", 120, 104), ("Pan dulce", 60, 52), ("Cachitos", 40, 37), ("Empanadas", 48, 41), ("Galletas", 90, 66), ("Tortas", 12, 9)]
TOT_E = sum(p[1] for p in PRODUCTOS)
TOT_S = sum(p[2] for p in PRODUCTOS)
TOT_Q = TOT_E - TOT_S
COLS = [("A", 182), ("B", 96), ("C", 96), ("D", 104), ("E", 72)]
FILA_H = 31

ICO = {
    "undo": '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="#444" stroke-width="1.6" stroke-linecap="round"><path d="M5 4L2 7l3 3M2 7h8a4 4 0 010 8H8"/></svg>',
    "redo": '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="#444" stroke-width="1.6" stroke-linecap="round"><path d="M11 4l3 3-3 3M14 7H6a4 4 0 000 8h2"/></svg>',
    "print": '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="#444" stroke-width="1.4"><rect x="2" y="6" width="12" height="6" rx="1.5"/><path d="M4 6V2h8v4M4 10h8v4H4z"/></svg>',
    "fill": '<svg width="14" height="14" viewBox="0 0 16 16"><path d="M3 9l5-6 5 6-5 4z" fill="none" stroke="#444" stroke-width="1.4"/><rect x="2" y="14" width="12" height="2" fill="#f7c948"/></svg>',
    "borde": '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="#444" stroke-width="1.3"><rect x="2" y="2" width="12" height="12"/><path d="M8 2v12M2 8h12" stroke-dasharray="1.5 1.5"/></svg>',
    "alin": '<svg width="14" height="14" viewBox="0 0 16 16" stroke="#444" stroke-width="1.5"><path d="M2 3h12M2 7h8M2 11h12M2 15h8"/></svg>',
    "sigma": '<svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="#444" stroke-width="1.6" stroke-linejoin="round"><path d="M12 3H4l5 5-5 5h8"/></svg>',
}


def doc_icono(px=24):
    return (f'<svg width="{px}" height="{px * 1.3:.0f}" viewBox="0 0 20 26"><path d="M2 0h11l7 7v17a2 2 0 01-2 2H2a2 2 0 01-2-2V2a2 2 0 012-2z" fill="#1fa463"/>'
            f'<path d="M13 0l7 7h-5a2 2 0 01-2-2z" fill="#8ed1ae"/><rect x="4" y="11" width="12" height="10" rx="1" fill="#fff"/>'
            f'<path d="M4 14.4h12M4 17.6h12M8.6 11v10" stroke="#1fa463" stroke-width="1.2"/></svg>')


def hoja(hid, titulo="Inventario · Panadería La Espiga", vacias=("B", "C", "D"), total=True, filas_extra=3):
    """Hoja de cálculo web genérica. Celdas #hid-<Col><fila> con .v (valor) y .f (fórmula mientras se edita).
    Barra de fórmulas: cuadro de nombre #hid-nb, texto #hid-ft (.tw para escribir con M.type), caret #hid-fk.
    Selección #hid-sel (con agarrador #hid-asa) y referencias de colores #hid-rb (azul) y #hid-rc (rojo) dentro de #hid-grid."""
    head = "".join(f'<div class="hj-ch" style="width:{w}px">{c}</div>' for c, w in COLS)
    filas = [("Producto", "Entra", "Sale", "Queda")] + [(n, e, s, e - s) for n, e, s in PRODUCTOS]
    if total:
        filas.append(("Total", TOT_E, TOT_S, TOT_Q))
    rows = ""
    for r, vals in enumerate(filas, start=1):
        cls = " hj-hdr" if r == 1 else (" hj-tot" if total and r == len(filas) else "")
        celdas = ""
        for (c, w), v in zip(COLS, list(vals) + [""]):
            vac = c in vacias and r > 1
            f = ""
            if c == "D" and 1 < r < len(filas) + (0 if total else 1) and not (total and r == len(filas)):
                f = f"=B{r}-C{r}"
            elif total and r == len(filas) and c in "BCD":
                f = f"=SUMA({c}2:{c}{r - 1})"
            num = isinstance(v, int)
            celdas += (f'<div class="hj-c{" num" if num else ""}" id="{hid}-{c}{r}" style="width:{w}px">'
                       f'<span class="v" style="{"opacity:0" if vac else ""}">{v}</span>'
                       + (f'<span class="f">{f}</span>' if f else "") + '</div>')
        rows += f'<div class="hj-r{cls}"><div class="hj-rh">{r}</div>{celdas}</div>'
    for r in range(len(filas) + 1, len(filas) + 1 + filas_extra):
        rows += f'<div class="hj-r"><div class="hj-rh">{r}</div>' + "".join(f'<div class="hj-c" style="width:{w}px"></div>' for c, w in COLS) + '</div>'
    menus = "".join(f"<span>{m}</span>" for m in ("Archivo", "Editar", "Ver", "Insertar", "Formato", "Datos", "Herramientas"))
    tool = (f'{ICO["undo"]}{ICO["redo"]}{ICO["print"]}<i class="hj-sep"></i><span class="hj-tb">100 %</span><i class="hj-sep"></i>'
            f'<span class="hj-tb">$</span><span class="hj-tb">%</span><span class="hj-tb">.0</span><i class="hj-sep"></i><span class="hj-tb hj-font">Predeterminada</span>'
            f'<span class="hj-tb">11</span><i class="hj-sep"></i><b class="hj-tb">B</b><i class="hj-tb" style="font-style:italic">I</i><span class="hj-tb"><u>A</u></span>'
            f'{ICO["fill"]}{ICO["borde"]}{ICO["alin"]}{ICO["sigma"]}')
    return f'''<div class="hj" id="{hid}">
 <div class="hj-top">{doc_icono(22)}<div class="hj-tit"><b>{titulo}</b><div class="hj-menus">{menus}</div></div>
  <span class="hj-av">A</span><span class="hj-share">Compartir</span></div>
 <div class="hj-tool">{tool}</div>
 <div class="hj-fx"><span class="hj-nb" id="{hid}-nb">A1</span><i class="hj-sep"></i><i class="hj-fxi">fx</i>
  <span class="hj-ft"><span class="tw" id="{hid}-ft"></span><span class="hj-fk" id="{hid}-fk"></span></span></div>
 <div class="hj-grid" id="{hid}-grid">
  <div class="hj-r hj-head"><div class="hj-rh hj-corner"></div>{head}</div>
  {rows}
  <div class="hj-ref" id="{hid}-rb" style="--rc:#3b6fe0"></div><div class="hj-ref" id="{hid}-rc" style="--rc:#d9453b"></div>
  <div class="hj-sel" id="{hid}-sel"><i class="hj-asa" id="{hid}-asa"></i></div>
  <div class="hj-fillbox" id="{hid}-fb"></div>
 </div>
 <div class="hj-tabs"><span class="hj-tplus">+</span><span class="hj-tab on">Panadería</span><span class="hj-tab">Ferretería</span></div>
</div>'''


CSS_HOJA = f"""
.hj {{ position:absolute; inset:0; background:#fff; font-family:var(--ui); color:#1f1f1f; display:flex; flex-direction:column; }}
.hj-top {{ height:44px; flex:none; display:flex; align-items:center; gap:9px; padding:0 10px; }}
.hj-tit b {{ display:block; font-size:13.5px; font-weight:600; color:#1f1f1f; white-space:nowrap; }}
.hj-menus {{ display:flex; gap:9px; font-size:10.5px; color:#444; margin-top:2px; }}
.hj-av {{ margin-left:auto; width:22px; height:22px; border-radius:50%; background:#c68a5e; color:#fff; font-size:11px; font-weight:700; display:grid; place-items:center; }}
.hj-share {{ padding:5px 11px; border-radius:14px; background:#c2e7ff; color:#001d35; font-size:11px; font-weight:600; }}
.hj-tool {{ height:28px; flex:none; margin:0 8px; border-radius:14px; background:#eef2f9; display:flex; align-items:center; gap:7px; padding:0 10px; font-size:11px; color:#444; }}
.hj-tool svg {{ flex:none; }}
.hj-tb {{ font-size:11px; color:#444; font-style:normal; }}
.hj-font {{ padding:1px 5px; }}
.hj-sep {{ width:1px; height:16px; background:#c7cbd3; display:inline-block; }}
.hj-fx {{ height:34px; flex:none; display:flex; align-items:center; gap:8px; padding:0 8px; border-bottom:1px solid #e1e3e7; margin-top:4px; }}
.hj-nb {{ width:44px; font-size:13px; color:#444; text-align:center; }}
.hj-fxi {{ font-family:serif; font-size:15px; color:#888; }}
.hj-ft {{ position:relative; font-size:17px; color:#1f1f1f; white-space:nowrap; display:flex; align-items:center; height:26px; }}
.hj-ft .c {{ display:none; }}
.hj-fk {{ width:1.5px; height:20px; background:#1f1f1f; margin-left:1px; opacity:0; }}
.hj-grid {{ position:relative; flex:1; overflow:hidden; background:#fff; }}
.hj-r {{ display:flex; height:{FILA_H}px; }}
.hj-head {{ height:22px; }}
.hj-rh {{ width:30px; flex:none; background:#f8f9fa; border-right:1px solid #e1e3e7; border-bottom:1px solid #e1e3e7; font-size:11px; color:#5f6368; display:grid; place-items:center; }}
.hj-corner {{ background:#f1f3f4; }}
.hj-ch {{ flex:none; background:#f8f9fa; border-right:1px solid #e1e3e7; border-bottom:1px solid #e1e3e7; font-size:11px; color:#5f6368; display:grid; place-items:center; }}
.hj-c {{ position:relative; flex:none; border-right:1px solid #e9ebee; border-bottom:1px solid #e9ebee; font-size:17px; line-height:{FILA_H - 1}px; padding:0 7px; white-space:nowrap; overflow:hidden; }}
.hj-c.num {{ text-align:right; font-variant-numeric:tabular-nums; }}
.hj-c .f {{ position:absolute; left:7px; top:0; color:#1f1f1f; display:none; }}
.hj-hdr .hj-c {{ font-weight:700; background:#fdf2e3; color:#5b3a1e; }}
.hj-tot .hj-c {{ font-weight:700; border-top:2px solid #5b3a1e; }}
.hj-sel {{ position:absolute; left:0; top:0; width:0; height:0; box-shadow:inset 0 0 0 2px #1a73e8; pointer-events:none; opacity:0; z-index:5; }}
.hj-asa {{ position:absolute; right:-4px; bottom:-4px; width:7px; height:7px; background:#1a73e8; border:1.5px solid #fff; border-radius:1px; }}
.hj-ref {{ position:absolute; left:0; top:0; width:0; height:0; box-shadow:inset 0 0 0 2px var(--rc); background:color-mix(in srgb, var(--rc) 10%, transparent); opacity:0; z-index:4; }}
.hj-fillbox {{ position:absolute; left:0; top:0; width:0; height:0; border:1.5px dashed #5f6368; opacity:0; z-index:4; }}
.hj-tabs {{ height:28px; flex:none; display:flex; align-items:center; gap:4px; padding:0 8px; background:#f8f9fa; border-top:1px solid #e1e3e7; font-size:11.5px; color:#444; }}
.hj-tplus {{ width:22px; text-align:center; font-size:15px; }}
.hj-tab {{ padding:4px 12px; border-radius:6px; }}
.hj-tab.on {{ background:#e1efff; color:#0b57d0; font-weight:600; }}
"""


def barra_mac(app="Navegador", grabando=True, hora="5:12 p. m.", rid="rec"):
    """Barra de menús de macOS (24 px lógicos) con el indicador de grabación (#rid: punto y tiempo #rid-t)."""
    ms = "".join(f'<span>{m}</span>' for m in ("Archivo", "Editar", "Ver", "Historial", "Ventana", "Ayuda"))
    rec = (f'<span class="mb-rec" id="{rid}" style="opacity:{1 if grabando else 0}"><i id="{rid}-dot"></i><b id="{rid}-t">00:00</b></span>')
    return (f'<div class="mb">'
            f'<span style="display:flex">{APPLE}</span><b style="font-weight:700">{app}</b>{ms}'
            f'<span style="margin-left:auto;display:flex;gap:12px;align-items:center">{rec}{WIFI}{BATT}<span>{hora}</span></span></div>')


def barra_grabar(bid):
    """Barra flotante de grabación de pantalla (estilo macOS, genérica): opciones y botón Grabar (#bid-btn)."""
    pant = '<svg width="22" height="18" viewBox="0 0 22 18" fill="none" stroke="#fff" stroke-width="1.6"><rect x="1" y="1" width="20" height="13" rx="2"/><path d="M7 17h8"/><circle cx="11" cy="7.5" r="2.4" fill="#fff"/></svg>'
    vent = '<svg width="22" height="18" viewBox="0 0 22 18" fill="none" stroke="#fff" stroke-width="1.6"><rect x="1" y="1" width="20" height="13" rx="2"/><rect x="5" y="4" width="12" height="7" rx="1"/><circle cx="11" cy="7.5" r="1.6" fill="#fff"/></svg>'
    sel = '<svg width="22" height="18" viewBox="0 0 22 18" fill="none" stroke="#fff" stroke-width="1.6" stroke-dasharray="2.5 2"><rect x="1" y="1" width="20" height="13" rx="2"/><circle cx="11" cy="7.5" r="1.6" fill="#fff" stroke="none"/></svg>'
    x = '<svg width="16" height="16" viewBox="0 0 16 16"><circle cx="8" cy="8" r="7.5" fill="#8a8a90"/><path d="M5 5l6 6M11 5l-6 6" stroke="#2a2a2e" stroke-width="1.6" stroke-linecap="round"/></svg>'
    return (f'<div class="bg" id="{bid}">{x}<i class="bg-sep"></i>'
            f'<span class="bg-op on">{pant}</span><span class="bg-op">{vent}</span><span class="bg-op">{sel}</span><i class="bg-sep"></i>'
            f'<span class="bg-txt">Opciones ▾</span><span class="bg-btn" id="{bid}-btn"><i></i>Grabar</span></div>')


def aviso_chat(cid):
    """Ventana de chat que se cuela en la grabación (mensaje de un compadre, inventado)."""
    return (f'<div class="ch" id="{cid}"><div class="ch-tb">{LIGHTS}<b>Mensajes</b></div>'
            f'<div class="ch-head"><span class="ch-av">B</span><div><b>Compadre Beto</b><small>en línea</small></div></div>'
            f'<div class="ch-body"><div class="ch-b">¡Arturo! ¿Hoy hay dominó?</div>'
            f'<div class="ch-b">Lleva tu silla, que la mía se rompió</div><div class="ch-b ch-voz"><i></i>'
            + "".join(f'<u style="height:{4 + (k * 7) % 14}px"></u>' for k in range(22)) + '<em>0:42</em></div></div></div>')


def dialogo_borrar(did, archivo="tutorial-inventario.mov"):
    return (f'<div class="dl" id="{did}"><div class="dl-ico"><svg width="40" height="46" viewBox="0 0 40 46"><path d="M4 8h32l-3 34a3 3 0 01-3 3H10a3 3 0 01-3-3z" fill="#9aa3ad"/>'
            f'<rect x="1" y="4" width="38" height="6" rx="3" fill="#7b848e"/><rect x="14" y="0" width="12" height="6" rx="2" fill="#7b848e"/>'
            f'<path d="M14 16v22M20 16v22M26 16v22" stroke="#eef1f4" stroke-width="2.4" stroke-linecap="round"/></svg></div>'
            f'<b class="dl-t">¿Eliminar «{archivo}»?</b><div class="dl-s">Dura 40:12. Esta acción no se puede deshacer.</div>'
            f'<div class="dl-bs"><span class="dl-b">Cancelar</span><span class="dl-b dl-rojo" id="{did}-ok">Eliminar</span></div></div>')


CSS_PANT = """
.pv { position:absolute; overflow:hidden; border-radius:22px; background:#000;
  box-shadow:0 0 0 6px #fff8ee, 0 30px 70px rgba(70,35,10,.35); }
.pv-in { position:absolute; left:0; top:0; transform-origin:0 0; overflow:hidden; font-family:var(--ui); color:#1d1d1f; }
.pv-in .navegador { position:absolute; left:0; right:0; top:24px; bottom:0; }
.mb { position:absolute; left:0; right:0; top:0; height:24px; display:flex; align-items:center; gap:14px; padding:0 12px;
  background:rgba(246,240,236,.92); font:500 12.5px var(--ui); color:#1d1d1f; z-index:40; }
.mb-rec { display:flex; align-items:center; gap:6px; padding:2px 8px; border-radius:6px; background:#ff3b30; color:#fff; font:700 13px var(--ui); font-variant-numeric:tabular-nums; }
.mb-rec i { width:8px; height:8px; border-radius:2px; background:#fff; }
.bg { position:absolute; left:50%; bottom:22px; transform:translateX(-50%); display:flex; align-items:center; gap:9px; padding:8px 10px 8px 12px;
  border-radius:14px; background:rgba(40,40,44,.92); box-shadow:0 0 0 .5px rgba(255,255,255,.12), 0 14px 34px rgba(0,0,0,.35); z-index:30; white-space:nowrap; }
.bg-sep { width:1px; height:22px; background:rgba(255,255,255,.18); }
.bg-op { width:36px; height:30px; border-radius:7px; display:grid; place-items:center; }
.bg-op.on { background:rgba(255,255,255,.16); }
.bg-txt { font-size:13px; color:#f2f2f4; }
.bg-btn { display:flex; align-items:center; gap:7px; padding:6px 14px; border-radius:9px; background:#f2f2f4; color:#1d1d1f; font-size:17px; font-weight:600; }
.bg-btn i { width:12px; height:12px; border-radius:50%; background:#ff3b30; }
.ch { position:absolute; left:250px; top:120px; width:300px; height:250px; border-radius:12px; overflow:hidden; background:#fff;
  box-shadow:0 0 0 .5px rgba(0,0,0,.25), 0 24px 50px rgba(0,0,0,.35); z-index:35; opacity:0; }
.ch-tb { height:28px; display:flex; align-items:center; gap:10px; padding:0 10px; background:#ececef; font-size:12px; }
.ch-tb b { font-weight:600; color:#444; }
.ch-head { display:flex; align-items:center; gap:10px; padding:8px 12px; border-bottom:1px solid #eee; }
.ch-head b { display:block; font-size:14px; } .ch-head small { font-size:11px; color:#2a9d5c; }
.ch-av { width:34px; height:34px; border-radius:50%; background:#f7b538; color:#fff; font-weight:700; display:grid; place-items:center; font-size:15px; }
.ch-body { padding:10px 12px; display:flex; flex-direction:column; gap:7px; background:#f4efe6; height:200px; }
.ch-b { align-self:flex-start; max-width:250px; padding:7px 11px; border-radius:12px 12px 12px 4px; background:#fff; font-size:14px; line-height:1.3; box-shadow:0 1px 1px rgba(0,0,0,.08); }
.ch-voz { display:flex; align-items:center; gap:2px; }
.ch-voz i { width:0; height:0; border-left:9px solid #2a9d5c; border-top:6px solid transparent; border-bottom:6px solid transparent; margin-right:6px; }
.ch-voz u { width:3px; background:#9fb8a8; border-radius:1px; text-decoration:none; display:block; }
.ch-voz em { font-style:normal; font-size:11px; color:#888; margin-left:6px; }
.dl { position:absolute; left:50%; top:140px; width:290px; margin-left:-145px; padding:18px 18px 14px; border-radius:14px; background:rgba(246,246,248,.98);
  box-shadow:0 0 0 .5px rgba(0,0,0,.2), 0 24px 60px rgba(0,0,0,.35); text-align:center; z-index:36; opacity:0; }
.dl-ico { display:grid; place-items:center; margin-bottom:8px; }
.dl-t { display:block; font-size:15px; font-weight:700; line-height:1.3; }
.dl-s { font-size:12.5px; color:#555; margin:6px 0 14px; }
.dl-bs { display:flex; gap:8px; } .dl-b { flex:1; padding:7px 0; border-radius:8px; background:#e3e3e8; font-size:14px; font-weight:500; }
.dl-rojo { background:#ff3b30; color:#fff; font-weight:600; }
"""


def pantalla_v(vid, contenido, lh=560, x=54, y=270, cursor=True):
    """Pantalla de Mac (inserto) que ocupa el ancho seguro: pantalla lógica de 576 x lh, escalada K. #vid-in es el
    contenedor lógico (medir con H_.LP(sel, '#vid-in')); el cursor #vid-cur se mueve en esas coordenadas."""
    w, h = LW * K, lh * K
    cur = f'<div id="{vid}-curw" style="position:absolute;left:0;top:0;z-index:90">{CURSOR(vid + "-cur")}</div>' if cursor else ""
    return (f'<div class="pv" id="{vid}" style="left:{x}px;top:{y}px;width:{w:.0f}px;height:{h:.0f}px">'
            f'<div class="pv-cam" id="{vid}-cam" style="position:absolute;left:0;top:0;width:{w:.0f}px;height:{h:.0f}px;transform-origin:0 0">'
            f'<div class="pv-in" id="{vid}-in" style="width:{LW}px;height:{lh}px;transform:scale({K:.5f})">{contenido}{cur}</div></div>'
            f'<div style="position:absolute;inset:0;border-radius:22px;background:linear-gradient(125deg, rgba(255,255,255,.06) 0%, rgba(255,255,255,0) 40%);pointer-events:none"></div></div>')


def navegador_hoja(sid, hoja_html, url="planillas.app/d/inventario-la-espiga"):
    return navegador(sid, url, hoja_html, pestanas=[("Inventario · Panadería La Espiga", doc_icono(12))], perfil="A", color_perfil="#c68a5e")


# ---------------------------------------------------------------- celular: cámara grabando (vista del celular)
def ui_camara(cid):
    modos = "".join(f'<span class="{"on" if m == "VIDEO" else ""}">{m}</span>' for m in ("LENTO", "VIDEO", "FOTO", "RETRATO"))
    return (f'<div class="uc" id="{cid}">'
            f'<div class="uc-top"><span class="uc-flash"><svg width="30" height="40" viewBox="0 0 30 40"><path d="M18 2L4 22h9l-3 16 16-22h-9z" fill="#fff"/></svg></span><span class="uc-rec" id="{cid}-rec"><i id="{cid}-dot"></i><b id="{cid}-t">00:00</b></span><span class="uc-hd">HD · 30</span></div>'
            f'<div class="uc-esq"><i></i><i></i><i></i><i></i></div>'
            f'<div class="uc-bot"><div class="uc-modos">{modos}</div>'
            f'<div class="uc-fila"><span class="uc-mini"></span><span class="uc-btn"><i id="{cid}-btn"></i></span><span class="uc-flip"><svg width="44" height="44" viewBox="0 0 44 44" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round"><path d="M10 18a13 13 0 0122-6M34 26a13 13 0 01-22 6"/><path d="M32 4v8h-8M12 40v-8h8"/></svg></span></div></div></div>')


CSS_UC = """
.uc { position:absolute; inset:0; pointer-events:none; z-index:50; font-family:var(--ui); }
.uc-top { position:absolute; left:0; right:0; top:0; height:190px; background:linear-gradient(180deg, rgba(0,0,0,.55), rgba(0,0,0,0)); display:flex; align-items:center; justify-content:center; padding-top:40px; }
.uc-flash { position:absolute; left:70px; top:92px; color:#fff; font-size:34px; opacity:.9; }
.uc-hd { position:absolute; right:70px; top:96px; color:#fff; font:600 24px var(--ui); opacity:.85; }
.uc-rec { display:flex; align-items:center; gap:12px; padding:8px 20px; border-radius:14px; background:#ff3b30; color:#fff; font:700 34px var(--ui); font-variant-numeric:tabular-nums; }
.uc-rec i { width:14px; height:14px; border-radius:50%; background:#fff; }
.uc-esq i { position:absolute; width:70px; height:70px; border:4px solid rgba(255,255,255,.7); }
.uc-esq i:nth-child(1) { left:90px; top:280px; border-right:none; border-bottom:none; border-radius:14px 0 0 0; }
.uc-esq i:nth-child(2) { right:90px; top:280px; border-left:none; border-bottom:none; border-radius:0 14px 0 0; }
.uc-esq i:nth-child(3) { left:90px; bottom:330px; border-right:none; border-top:none; border-radius:0 0 0 14px; }
.uc-esq i:nth-child(4) { right:90px; bottom:330px; border-left:none; border-top:none; border-radius:0 0 14px 0; }
.uc-bot { position:absolute; left:0; right:0; bottom:0; height:300px; background:rgba(0,0,0,.72); }
.uc-modos { display:flex; justify-content:center; gap:44px; margin-top:26px; font:700 26px var(--ui); letter-spacing:.06em; color:#fff; opacity:.9; }
.uc-modos .on { color:#ffd60a; }
.uc-fila { display:flex; align-items:center; justify-content:space-between; padding:30px 110px 0; }
.uc-mini { width:84px; height:84px; border-radius:14px; background:linear-gradient(135deg,#f7d6a0,#c68a5e); box-shadow:0 0 0 3px rgba(255,255,255,.5); }
.uc-btn { width:136px; height:136px; border-radius:50%; box-shadow:0 0 0 7px #fff; display:grid; place-items:center; }
.uc-btn i { width:118px; height:118px; border-radius:50%; background:#ff3b30; display:block; }
.uc-flip { width:84px; height:84px; border-radius:50%; background:rgba(255,255,255,.18); color:#fff; font-size:44px; display:grid; place-items:center; }
"""


# ---------------------------------------------------------------- miniatura del tutorial (para celulares de los vecinos)
def tutorial_mini(tid, quien_px=120):
    """El tutorial terminado en pequeño (pantalla lógica de 390 de ancho, vertical): la hoja llena y Arturo en la esquina."""
    filas = "".join(f'<div class="tm-r"><span>{n}</span><span>{e}</span><span>{s}</span><span>{e - s}</span></div>' for n, e, s in PRODUCTOS)
    return (f'<div class="tm" id="{tid}"><div class="tm-app"><b>Tutorial · Inventario</b><small>Arturo · 1:48</small></div>'
            f'<div class="tm-hoja"><div class="tm-r tm-h"><span>Producto</span><span>Entra</span><span>Sale</span><span>Queda</span></div>{filas}'
            f'<div class="tm-r tm-t"><span>Total</span><span>{TOT_E}</span><span>{TOT_S}</span><span class="tm-v">{TOT_Q}</span></div></div>'
            f'<div class="tm-cam"><div style="position:absolute;left:-8px;top:6px;width:{quien_px + 16}px">{persona(tid + "-a", "arturo", quien_px + 16, boca="sonrisa")}</div></div>'
            f'<div class="tm-bar"><i></i></div></div>')


CSS_TM = """
.tm { position:absolute; inset:0; background:linear-gradient(180deg,#fdf6ea,#f7e6cb); font-family:var(--ui); }
.tm-app { padding:70px 24px 14px; } .tm-app b { display:block; font-size:24px; color:#3b2a22; } .tm-app small { font-size:16px; color:#8a6a55; }
.tm-hoja { margin:0 16px; background:#fff; border-radius:14px; box-shadow:0 6px 20px rgba(80,40,10,.12); overflow:hidden; }
.tm-r { display:grid; grid-template-columns:1.6fr 1fr 1fr 1fr; font-size:17px; height:42px; align-items:center; border-bottom:1px solid #eee; padding:0 10px; }
.tm-r span:not(:first-child) { text-align:right; }
.tm-h { background:#fdf2e3; font-weight:700; color:#5b3a1e; }
.tm-t { font-weight:700; border-top:2px solid #5b3a1e; }
.tm-v { background:#c8f0d2; color:#13703a; border-radius:6px; padding:2px 6px; }
.tm-cam { position:absolute; right:20px; bottom:110px; width:150px; height:150px; border-radius:22px; overflow:hidden; background:linear-gradient(180deg,#f7d6a0,#efc07f); box-shadow:0 0 0 4px #fff, 0 10px 24px rgba(0,0,0,.2); }
.tm-bar { position:absolute; left:24px; right:24px; bottom:60px; height:6px; border-radius:3px; background:rgba(59,42,34,.15); }
.tm-bar i { display:block; width:62%; height:100%; border-radius:3px; background:#e8613c; }
"""

CSS_PANTALLAS = CSS_CEL + CSS_HOJA + CSS_PANT + CSS_UC + CSS_TM
