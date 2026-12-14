# 02 · El dolor: editar a mano. Zoom aquí, zoom allá, tapar la contraseña, cortar la notificación, buscar el cursor.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("02_dolor")
B = Beats(zoom1=E.w("Zoom aquí"), zoom2=E.w("Zoom allá"), tapar=E.w("Tapar"), clave=E.w("contraseña"), pantalla=E.w("pantalla"),
          cortar=E.w("Cortar"), notif=E.w("notificación"), arruino=E.w("arruinó"), toma=E.w("toma"), buscar=E.w("Buscar"),
          cursor=E.w("cursor"), otra=E.w("otra vez"))

# ---- lo que grabó Valentina (pantalla de 768x432, dentro de la vista previa)
FORM = formulario_web("lg", "Ingresa a tu panel", [("usuario", "Usuario", "", "profe.valen"), ("clave", "Contraseña", "", "Gatito2019!")],
                      "Entrar", subtitulo="Escuela Luna · plataforma de clases", acento="224, 102, 63")
PAG = (f'<div style="position:absolute;inset:0;background:#f7f2ec;display:flex;justify-content:center;padding-top:34px">{FORM}</div>')
NOTIF = ('<div id="ed-notif" style="position:absolute;right:12px;top:46px;width:300px;padding:11px 13px;border-radius:14px;'
         'background:rgba(250,248,246,.97);box-shadow:0 8px 24px rgba(0,0,0,.22),0 0 0 .5px rgba(0,0,0,.15);display:flex;gap:10px;'
         'font-family:var(--ui);z-index:30;opacity:0">'
         '<span style="width:34px;height:34px;border-radius:9px;background:linear-gradient(#5ee36f,#2bbf48);flex:none;display:grid;place-items:center">'
         '<svg width="20" height="18" viewBox="0 0 20 18"><path d="M10 1C5 1 1 4.3 1 8.4c0 2.3 1.3 4.4 3.3 5.8L3.6 17l3.6-1.9c.9.2 1.8.3 2.8.3 5 0 9-3.3 9-7.4S15 1 10 1z" fill="#fff"/></svg></span>'
         '<span style="display:flex;flex-direction:column;gap:2px;min-width:0"><b style="font-size:12.5px;color:#1d1d1f">Mamá</b>'
         '<span style="font-size:12px;color:#3a3a3c;line-height:1.3">¿Ya comiste, mija? Te guardé arepas</span></span>'
         '<span style="margin-left:auto;font-size:10.5px;color:#8a8a8e">ahora</span></div>')
MOSAICO = "".join(f'<i style="background:hsl(20,{8 + (k * 7) % 12}%,{62 + (k * 37) % 30}%)"></i>' for k in range(13 * 3))
REC = (f'<div class="estatico" id="ed-rec" style="position:absolute;left:0;top:0;width:768px;height:432px;transform:scale(.78125);transform-origin:0 0;overflow:hidden;background:#fff">'
       f'<div id="ed-zw" style="position:absolute;left:0;top:0;width:768px;height:432px;transform-origin:0 0">'
       f'{navegador("rv", "escuela-luna.app/ingresar", PAG, pestanas=[("Ingresar · Escuela Luna", favicon_letra("E", "#e0663f"))], perfil="V", color_perfil="#2f8f8a")}'
       f'<div id="ed-blur" style="position:absolute;left:0;top:0;width:0;height:0;overflow:hidden;border-radius:4px;opacity:0"><div class="mos">{MOSAICO}</div></div>'
       f'<div id="ed-sel" style="position:absolute;left:0;top:0;width:0;height:0;border:1.5px dashed #4f8cff;background:rgba(79,140,255,.10);opacity:0"></div>'
       f'<div id="rc-wrap" style="position:absolute;left:0;top:0">{CURSOR("rc")}</div>'
       f'</div>{NOTIF}</div>')

# ---- el editor (pantalla lógica 960x540)
def ola(n, sem, alto=26):
    return "".join(f'<i style="height:{max(2, alto * abs(math.sin(k * 0.71 + sem) * math.sin(k * 0.23 + sem * 2))):.0f}px"></i>' for k in range(n))

SEGS = [("A", 60, 250, "#6d5bd0", 1.0), ("B1", 250, 410, "#2f8f8a", 2.0), ("Bx", 410, 500, "#2f8f8a", 3.0), ("B2", 500, 700, "#2f8f8a", 4.0), ("C", 700, 900, "#c46a3c", 5.0)]
segs = "".join(f'<div class="seg" id="ed-{n}" style="left:{a}px;width:{b - a - 2}px"><div class="sv" style="background:{c}">'
               f'<span>{"clase-07.mov" if n in ("A", "B1", "C") else ""}</span></div><div class="sa">{ola(int((b - a) / 4), s)}</div></div>'
               for n, a, b, c, s in SEGS)
ED = f'''{FONDO_MAC}{barra_mac("Editor", ("Archivo", "Edición", "Marcador", "Clip", "Ver", "Ventana", "Ayuda"), hora="1:47", oscuro=True)}
<div class="ed" id="ed">
 <div class="ed-tb">{LIGHTS}<span class="ed-tt">clase-07 — Editor</span><span class="ed-exp">Exportar</span></div>
 <div class="ed-prev" id="ed-prev">{REC}</div>
 <div class="ed-insp">
  <div class="ed-h">Transformar</div>
  <div class="ed-row"><span>Escala</span><b id="ed-esc"><span id="ed-e1">100 %</span><span id="ed-e2" class="h">180 %</span><span id="ed-e3" class="h">220 %</span></b><i class="kf" id="ed-kf"></i></div>
  <div class="ed-row"><span>Posición X</span><b><span id="ed-x1">0</span><span id="ed-x2" class="h">-212</span></b><i class="kf"></i></div>
  <div class="ed-row"><span>Posición Y</span><b><span id="ed-y1">0</span><span id="ed-y2" class="h">96</span></b><i class="kf"></i></div>
  <div class="ed-h">Desenfoque</div>
  <div class="ed-row"><span>Tapar zona</span><b class="tg" id="ed-tg"><i></i></b></div>
  <div class="ed-h">Cursor</div>
  <div class="ed-row"><span>Resaltar</span><b class="tg"><i></i></b></div>
  <div class="ed-row"><span>Tamaño</span><b>1×</b></div>
 </div>
 <div class="ed-tl" id="ed-tl">
  <div class="ed-tools"><span class="tool on" id="ed-tsel"><svg width="12" height="14" viewBox="0 0 17 25"><path d="M1.5 1.5v19.2l4.6-4.4 3 6.8 3.1-1.3-3-6.7h6.3z" fill="#d8d6de"/></svg></span>
   <span class="tool" id="ed-tblade"><svg width="14" height="14" viewBox="0 0 14 14"><path d="M2 12L12 2M9 2h3v3" stroke="#d8d6de" stroke-width="1.6" fill="none"/></svg></span>
   <span class="tc">00:03:12:08</span><span class="tc2">clase-07 · 1080p · 30 fps</span></div>
  <div class="ed-ruler">{"".join(f'<span style="left:{60 + k * 80}px">{k // 2}:{"30" if k % 2 else "00"}</span>' for k in range(11))}</div>
  <div class="ed-kfrow" id="ed-kfrow">{"".join(f'<i class="kd" id="ed-kd{k}" style="left:{x}px"></i>' for k, x in enumerate([150, 196, 268, 330, 352]))}</div>
  <div class="ed-tracks">{segs}</div>
  <div class="ed-ph" id="ed-ph"><i></i></div>
 </div>
 <div id="cur-wrap" style="position:absolute;left:0;top:0">{CURSOR("ec")}</div>
</div>'''
CSS = CSS_EDITOR
lap = laptop_frente("d", ED)
cuerpo = lap + f'<div style="position:absolute;inset:0">{taza("d-t2", 170, 1180, C["teal"])}{taza("d-t1", 300, 1196, "#fff1d8", .9)}</div>'

js = r"""
Escena((M) => {
  const S = "#d-scr";
  // ---------- medir antes de animar ----------
  const P = {
    kf: H_.LP("#ed-kf", S), clave: H_.LP("#lg-clave", "#ed-rec"), url: H_.LP("#rv-addr", "#ed-rec", 0.25), form: H_.LP("#lg", "#ed-rec"),
    clipBx: H_.LP("#ed-Bx", S, 0, 0.25), clipB2: H_.LP("#ed-B2", S, 0, 0.25), tblade: H_.LP("#ed-tblade", S),
    prev: H_.LP("#ed-prev", S, 0, 0), tl: H_.LP("#ed-tl", S, 0.42, 0.5), tg: H_.LP("#ed-tg", S),
  };
  const claveTx = H_.LP("#lg-clave-tx", "#ed-rec", 0, 0), claveTx2 = H_.LP("#lg-clave-tx", "#ed-rec", 1, 1);
  const KP = 0.78125;   // escala de la grabación dentro de la vista previa
  // estado de zoom de la grabación (para convertir puntos de la grabación a la pantalla del editor)
  const Z = { s: 1, x: 0, y: 0 };
  const zoomRec = (t, d, s, px, py) => {
    let x = 384 - px * s, y = 216 - py * s;
    x = Math.min(0, Math.max(768 - 768 * s, x)); y = Math.min(0, Math.max(432 - 432 * s, y));
    M.tl.to("#ed-zw", { scale: s, x, y, duration: d, ease: "power2.inOut" }, t);
    Object.assign(Z, { s, x, y });
  };
  const aEditor = (p) => ({ x: P.prev.x + (p.x * Z.s + Z.x) * KP, y: P.prev.y + (p.y * Z.s + Z.y) * KP });

  // ---------- cámara general: la laptop, y dentro de la pantalla los zooms ----------
  M.tl.fromTo("#d", { scale: 1.0 }, { scale: 1.035, transformOrigin: "540px 600px", duration: DUR, ease: "sine.inOut" }, 0);
  H_.zoomPantalla(M, "d", 0.05, 0.55, 1.42, 330, 228);
  M.tl.set("#ed-ph", { x: 140 }, 0);
  M.tl.to("#ed-ph", { x: 470, duration: 5.0, ease: "none" }, 0);
  H_.vapor(M, "d-t2", DUR); H_.vapor(M, "d-t1", DUR);

  // cursor del editor
  M.curIn("ec", 0, { x: 700, y: 300 });
  // 1) Zoom aquí: clic en el rombo, la grabación hace zoom al formulario
  M.curTo("ec", 0.0, P.kf, 0.32);
  M.clic("ec", B.zoom1 - 0.05);
  M.tl.set("#ed-kf", { className: "kf on" }, B.zoom1);
  M.tl.set("#ed-e1", { display: "none" }, B.zoom1); M.tl.set("#ed-e2", { display: "inline" }, B.zoom1);
  M.tl.fromTo("#ed-kd0", { opacity: 0, scale: 0.2 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, B.zoom1);
  zoomRec(B.zoom1 - 0.05, 0.5, 1.8, P.form.x, P.form.y - 30);
  // 2) Zoom allá: a la barra de direcciones
  M.clic("ec", B.zoom2 - 0.05);
  M.tl.set("#ed-x1", { display: "none" }, B.zoom2); M.tl.set("#ed-x2", { display: "inline" }, B.zoom2);
  M.tl.set("#ed-y1", { display: "none" }, B.zoom2); M.tl.set("#ed-y2", { display: "inline" }, B.zoom2);
  M.tl.fromTo("#ed-kd1", { opacity: 0, scale: 0.2 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, B.zoom2);
  zoomRec(B.zoom2 - 0.05, 0.5, 1.8, P.url.x + 60, P.url.y + 40);
  // 3) Tapar la contraseña: zoom al campo y se dibuja un recuadro de desenfoque
  zoomRec(B.tapar - 0.15, 0.55, 2.2, claveTx.x + 120, P.clave.y - 10);
  M.tl.set("#ed-e2", { display: "none" }, B.tapar); M.tl.set("#ed-e3", { display: "inline" }, B.tapar);
  M.tl.fromTo("#ed-kd2", { opacity: 0, scale: 0.2 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, B.tapar);
  const a0 = { x: claveTx.x - 6, y: claveTx.y - 6 }, a1 = { x: claveTx2.x + 8, y: claveTx2.y + 6 };
  const e0 = aEditor(a0), e1 = aEditor(a1);
  M.curTo("ec", B.tapar + 0.05, e0, 0.45);
  M.tl.set("#ed-sel", { left: a0.x, top: a0.y, width: 0, height: 0, opacity: 1 }, B.clave - 0.05);
  M.tl.to("#ed-sel", { width: a1.x - a0.x, height: a1.y - a0.y, duration: 0.7, ease: "power2.inOut" }, B.clave - 0.05);
  M.curTo("ec", B.clave - 0.05, e1, 0.7);
  M.sonido(B.clave - 0.05, "arrastre", { dur: 0.7 });
  M.tl.set("#ed-blur", { left: a0.x, top: a0.y, width: a1.x - a0.x, height: a1.y - a0.y }, B.clave + 0.7);
  M.tl.fromTo("#ed-blur", { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, B.clave + 0.7);
  M.tl.to("#ed-sel", { opacity: 0, duration: 0.2 }, B.pantalla);
  M.tl.set("#ed-tg", { backgroundColor: "#4f8cff" }, B.clave + 0.7); M.tl.set("#ed-tg i", { x: 14 }, B.clave + 0.7);
  // 4) La notificación arruina la toma → se corta en la línea de tiempo
  zoomRec(B.pantalla + 0.3, 0.6, 1.9, 600, 90);
  M.tl.fromTo("#ed-notif", { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, B.cortar - 0.3);
  M.tl.fromTo("#ed-Bx .sv", { boxShadow: "inset 0 0 0 1px rgba(255,255,255,.18)" }, { boxShadow: "inset 0 0 0 3px #ff4d4d", duration: 0.15, immediateRender: false }, B.cortar - 0.3);
  H_.zoomPantalla(M, "d", B.cortar - 0.1, 0.7, 1.75, P.tl.x, P.tl.y + 10);
  M.curTo("ec", B.cortar, P.tblade, 0.45);
  M.clic("ec", B.cortar + 0.45);
  M.tl.set("#ed-tsel", { className: "tool" }, B.cortar + 0.47); M.tl.set("#ed-tblade", { className: "tool on" }, B.cortar + 0.47);
  M.curTo("ec", B.cortar + 0.55, { x: P.clipBx.x, y: P.clipBx.y }, 0.4);
  M.clic("ec", B.notif + 0.25);
  M.curTo("ec", B.notif + 0.35, { x: P.clipB2.x, y: P.clipB2.y }, 0.35);
  M.clic("ec", B.arruino);
  M.tl.to("#ed-Bx", { opacity: 0.35, duration: 0.12 }, B.arruino + 0.05);
  M.tl.to("#ed-Bx", { opacity: 0, scaleY: 0.6, duration: 0.25, ease: "power2.in" }, B.toma - 0.2);
  M.tl.to(["#ed-B2", "#ed-C"], { x: -90, duration: 0.4, ease: "power3.inOut" }, B.toma);
  M.tl.to("#ed-notif", { opacity: 0, duration: 0.2 }, B.toma);
  M.tl.set("#ed-tg", {}, 0);
  // 5) Buscar el cursor… otra vez: el cursor de la grabación es diminuto y se pierde
  H_.zoomPantalla(M, "d", B.toma + 0.5, 0.7, 1.42, 330, 228);
  zoomRec(B.toma + 0.4, 0.6, 1, 384, 216);
  M.tl.set("#ed-blur", { opacity: 0 }, B.toma + 0.6);
  M.curTo("ec", B.toma + 0.5, { x: 880, y: 300 }, 0.6);
  M.tl.set("#rc", { scale: 0.75 }, 0);
  M.tl.set("#rc-wrap", { x: 640, y: 352 }, 0);
  const lupa = "#ed-lupa";
  const ruta = [[150, 120], [520, 110], [300, 260], [610, 230], [200, 360], [655, 360]];
  M.tl.set(lupa, { x: ruta[0][0], y: ruta[0][1], opacity: 0 }, 0);
  M.tl.to(lupa, { opacity: 1, duration: 0.2 }, B.buscar);
  let tt = B.buscar;
  ruta.slice(1).forEach(([x, y], k) => { const d = k === ruta.length - 2 ? 0.45 : 0.32; M.tl.to(lupa, { x, y, duration: d, ease: "power2.inOut" }, tt); tt += d + 0.04; });
  M.tl.fromTo(lupa, { scale: 1 }, { scale: 0.7, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.otra);
});
"""
cuerpo = cuerpo.replace('</div>{NOTIF}', '')
cuerpo = cuerpo.replace('<div id="rc-wrap"', '<div id="ed-lupa" style="position:absolute;left:-30px;top:-30px;width:60px;height:60px;border-radius:50%;border:3px solid #f2b544;box-shadow:0 0 0 4px rgba(242,181,68,.25),0 0 18px rgba(242,181,68,.6);opacity:0;z-index:40"></div><div id="rc-wrap"', 1)
E.s(B.zoom1 - 0.05, "ui:soft/press", -22); E.s(B.zoom1 + 0.05, "bank:whip_1", -28)
E.s(B.zoom2 - 0.05, "ui:soft/press", -22); E.s(B.zoom2 + 0.05, "bank:whip_2", -28)
E.s(B.clave - 0.05, "ui:soft/drag-start", -24); E.s(B.clave + 0.7, "ui:soft/drop", -24)
E.s(B.cortar - 0.3, "ui:soft/notification", -19)
E.s(B.cortar + 0.45, "ui:soft/select", -24)
E.s(B.notif + 0.25, "bank:cut_hit_1", -24); E.s(B.arruino, "bank:cut_hit_2", -24)
E.s(B.toma - 0.2, "ui:soft/delete", -22); E.s(B.toma, "bank:swish_2", -28)
E.s(B.buscar, "bank:scan_1", -30)
E.s(B.otra, "ui:soft/error", -24)
generar(E, cuerpo, js, CSS, beats=B)
