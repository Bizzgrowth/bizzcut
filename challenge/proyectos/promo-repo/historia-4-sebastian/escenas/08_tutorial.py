# 08 · El tutorial terminado: sus notas de voz suenan y la pantalla de Órbita hace lo que dice, en la palabra exacta.
#   Nota 1 «Entras con tu correo y tu clave.»      → se escribe el correo en «correo», la clave en «clave», entra.
#   Nota 2 «Le das a nuevo pedido y escribes el cliente.» → clic en «nuevo», el campo cliente se llena en «cliente».
#   Nota 3 «Y en el tablero ves cómo va la semana.» → clic en Tablero en «tablero», las barras crecen en «semana».
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa
from orbita import *  # noqa

E = Escena("08_tutorial")
B = Beats(n1=E.w("Entras"), correo=E.w("correo"), clave=E.w("clave."), n1f=E.w("clave.", fin=True),
          n2=E.w("Le das"), nuevo=E.w("nuevo"), escribes=E.w("escribes"), cliente=E.w("cliente."), n2f=E.w("cliente.", fin=True),
          n3=E.w("Y en el tablero"), tablero=E.w("tablero"), semana=E.w("semana."), n3f=E.w("semana.", fin=True))

LW = 680
PAGINAS = (login("pg-login")
           + f'<div id="pg-ped" style="position:absolute;inset:0;opacity:0">{app("ap1", "pedidos", form_pedido("np"))}</div>'
           + f'<div id="pg-tab" style="position:absolute;inset:0;opacity:0">{app("ap2", "tablero")}</div>')
PANT = pagina_orbita("tv", PAGINAS) + f'<div id="curw" style="position:absolute;left:0;top:0;z-index:90">{CURSOR("cu")}</div>'

# la tira de la nota de voz que suena (onda real de cada frase; marcas en las palabras que disparan la pantalla)
NOTAS = [("1", "Entrar", B.n1, B.n1f, [("correo", B.correo), ("clave", B.clave)]),
         ("2", "Pedido", B.n2, B.n2f, [("nuevo pedido", B.nuevo), ("cliente", B.cliente)]),
         ("3", "Tablero", B.n3, B.n3f, [("tablero", B.tablero), ("semana", B.semana)])]
WX0, WW = 232, 560
tiras = ""
for k, (n, nom, a, b, marcas) in enumerate(NOTAS):
    a0, b0 = a - 0.08, b + 0.08
    niv = E.env(a0, b0, (b0 - a0) / 80)
    barras = "".join(f'<i style="height:{max(5, 56 * v):.0f}px"></i>' for v in niv)
    mk = "".join(f'<div class="mk" id="mk{k}-{j}" style="left:{WX0 + WW * (t - a0) / (b0 - a0):.0f}px"><b>{txt}</b><i></i></div>' for j, (txt, t) in enumerate(marcas))
    tiras += (f'<div class="nt" id="nt{k}"><div class="nt-b"><span class="nt-mic"><svg width="30" height="30" viewBox="0 0 24 24"><rect x="8" y="2" width="8" height="13" rx="4" fill="#fff"/>'
              f'<path d="M5 11a7 7 0 0014 0M12 18v4" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg></span>'
              f'<span class="nt-l"><b>Nota {n}</b><i>{nom}</i></span></div>'
              f'<div class="nt-w" style="left:{WX0}px;width:{WW}px">{barras}</div><div class="nt-wp" id="ntw{k}" style="left:{WX0}px;width:{WW}px">{barras}</div>'
              f'<div class="nt-ph" id="ntp{k}" style="left:{WX0}px"></div>{mk}</div>')
    B[f"a{k}"], B[f"b{k}"] = a0, b0
B.update(WX0=WX0, WW=WW)
cuerpo = laptop_frente("lp", PANT, LW, fondo="manana") + f'<div class="tira">{tiras}</div>'
CSS = CSS_ORBITA + """
.tira { position:absolute; left:72px; top:1104px; width:828px; height:124px; }
.nt { position:absolute; inset:0; border-radius:28px; background:#fff7ec; box-shadow:0 14px 36px rgba(10,26,38,.28); opacity:0; }
.nt-b { position:absolute; left:18px; top:0; bottom:0; display:flex; align-items:center; gap:12px; }
.nt-mic { width:58px; height:58px; border-radius:50%; background:#0f978f; display:grid; place-items:center; }
.nt-l { display:flex; flex-direction:column; } .nt-l b { font:800 30px/1.05 Jakarta; color:#13293d; } .nt-l i { font:700 22px Jakarta; font-style:normal; color:#0f978f; }
.nt-w, .nt-wp { position:absolute; top:46px; height:64px; display:flex; align-items:center; gap:2px; }
.nt-w i, .nt-wp i { flex:1; border-radius:2px; background:#c9d6d8; }
.nt-wp i { background:#0f978f; }
.nt-wp { clip-path:inset(0 100% 0 0); }
.nt-ph { position:absolute; top:40px; width:4px; height:76px; margin-left:-2px; border-radius:2px; background:#13293d; }
.mk { position:absolute; top:6px; width:0; height:110px; opacity:0; }
.mk b { position:absolute; left:50%; top:0; transform:translateX(-50%); font:800 22px Jakarta; color:#fff; background:#f2674b; padding:2px 10px 3px; border-radius:10px; white-space:nowrap; }
.mk i { position:absolute; left:-2px; top:32px; width:4px; height:78px; border-radius:2px; background:#f2674b; }
"""

js = r"""
Escena((M) => {
  const S = "#lp-scr";
  const P = (sel, ax = 0.5, ay = 0.5, mostrar = null) => {
    if (mostrar) document.querySelector(mostrar).style.opacity = 1;
    const p = H_.LP(sel, S, ax, ay);
    if (mostrar) document.querySelector(mostrar).style.opacity = 0;
    return p;
  };
  const pCorreo = P("#lg-correo", 0.3), pClave = P("#lg-clave", 0.3), pEntrar = P("#lg-btn");
  const pNuevo = P("#ap1-nuevo", 0.5, 0.5, "#pg-ped");
  document.querySelector("#np").style.transform = "none";
  const pCliente = P("#np-cliente", 0.35, 0.5, "#pg-ped");
  document.querySelector("#np").style.transform = "";
  const pTab = P("#ap1-n-tablero", 0.4, 0.5, "#pg-ped");
  const cur = (t, p, d = 0.45) => M.tl.to("#curw", { x: p.x, y: p.y, duration: d, ease: "power2.inOut" }, t);
  const clic = (t) => M.tl.to("#cu", { scale: 0.86, transformOrigin: "0 0", duration: 0.07, yoyo: true, repeat: 1 }, t);

  // ---------- la tira de cada nota: onda que se llena con un cabezal, marcas en sus palabras ----------
  for (let k = 0; k < 3; k++) {
    const a = B["a" + k], b = B["b" + k], t0 = k === 0 ? 0 : a - 0.25;
    M.tl.fromTo(`#nt${k}`, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.22, ease: "power3.out", immediateRender: false }, t0);
    if (k < 2) M.tl.set(`#nt${k}`, { opacity: 0 }, B["a" + (k + 1)] - 0.25);
    M.tl.fromTo(`#ntw${k}`, { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: b - a, ease: "none", immediateRender: false }, a);
    M.tl.fromTo(`#ntp${k}`, { x: 0 }, { x: B.WW, duration: b - a, ease: "none", immediateRender: false }, a);
  }
  [["mk0-0", B.correo], ["mk0-1", B.clave], ["mk1-0", B.nuevo], ["mk1-1", B.cliente], ["mk2-0", B.tablero], ["mk2-1", B.semana]].forEach(([id, t]) =>
    M.tl.fromTo(`#${id}`, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2.4)", transformOrigin: "50% 100%", immediateRender: false }, t - 0.04));

  // ---------- Nota 1: entrar ----------
  M.tl.set("#curw", { x: pCorreo.x + 60, y: pCorreo.y + 50 }, 0);
  cur(0.05, pCorreo, 0.4);
  clic(B.correo - 0.3);
  M.campo("#lg-correo", B.correo - 0.3, { espera: 0.3, paso: 0.026, cursor: false });
  cur(B.correo + 0.2, { x: pClave.x + 10, y: pClave.y }, 0.3);
  clic(B.clave - 0.18);
  const fc = M.campo("#lg-clave", B.clave - 0.18, { espera: 0.18, paso: 0.03, cursor: false });
  M.desenfocar(fc + 0.08);
  cur(fc + 0.02, pEntrar, 0.28);
  const te = Math.min(fc + 0.32, B.n2 - 0.5);
  clic(te);
  const ok = M.enviar("lg", te, { espera: 0.25 });
  const t1 = Math.min(ok + 0.12, B.n2 - 0.1);
  M.tl.set("#pg-login", { opacity: 0 }, t1);
  M.tl.set("#pg-ped", { opacity: 1 }, t1);
  M.tl.fromTo("#tv-load", { opacity: 1, scaleX: 0 }, { scaleX: 1, duration: 0.25, ease: "power2.out", immediateRender: false }, ok - 0.1);
  M.tl.set("#tv-load", { opacity: 0 }, t1);

  // ---------- Nota 2: nuevo pedido + cliente ----------
  cur(t1 + 0.05, pNuevo, Math.max(0.3, B.nuevo - t1 - 0.2));
  clic(B.nuevo);
  M.tl.fromTo("#np", { x: 420 }, { x: 0, duration: 0.35, ease: "power3.out", immediateRender: false }, B.nuevo + 0.04);
  cur(B.nuevo + 0.35, pCliente, Math.max(0.25, B.escribes - B.nuevo - 0.4));
  clic(B.escribes - 0.02);
  const fcl = M.campo("#np-cliente", B.escribes, { espera: B.cliente - B.escribes, paso: 0.03, cursor: false });
  M.tl.fromTo("#np-sug", { opacity: 0, y: -6 }, { opacity: 1, y: 0, duration: 0.2, ease: "power2.out", immediateRender: false }, B.cliente + 0.25);

  // ---------- Nota 3: tablero + semana ----------
  cur(Math.max(fcl + 0.05, B.n3 - 0.45), pTab, 0.4);
  clic(B.tablero);
  M.desenfocar(B.tablero);
  M.tl.set("#pg-ped", { opacity: 0 }, B.tablero + 0.05);
  M.tl.set("#pg-tab", { opacity: 1 }, B.tablero + 0.05);
  for (let k = 0; k < 5; k++) {
    M.tl.set(`#ap2-b${k}`, { scaleY: 0.02 }, 0);
    M.tl.set(`#ap2-b${k} span`, { opacity: 0 }, 0);
    M.tl.to(`#ap2-b${k}`, { scaleY: 1, duration: 0.5, ease: "power3.out" }, B.semana - 0.04 + k * 0.07);
    M.tl.to(`#ap2-b${k} span`, { opacity: 1, duration: 0.2 }, B.semana + 0.25 + k * 0.07);
  }
  M.tl.to("#curw", { x: "+=230", y: "+=60", duration: 0.5, ease: "power2.inOut" }, B.tablero + 0.3);
});
"""
E.s(B.correo - 0.3, "ui:minimal/press", -24)
E.s(B.correo, "cc0:typing_bed", -28, dur=0.6)
E.s(B.clave - 0.18, "ui:minimal/press", -25)
E.s(B.clave, "cc0:typing_bed", -29, dur=0.3, desde=2.0)
E.s(B.n2 - 0.5, "ui:minimal/press", -24)
E.s(B.n2 - 0.2, "ui:minimal/success", -25)
E.s(B.nuevo, "ui:minimal/press", -23)
E.s(B.nuevo + 0.05, "ui:minimal/open", -27)
E.s(B.escribes - 0.02, "ui:minimal/press", -25)
E.s(B.cliente, "cc0:typing_bed", -28, dur=0.55, desde=4.0)
E.s(B.cliente + 0.25, "ui:minimal/select", -27)
E.s(B.tablero, "ui:minimal/press", -23)
E.s(B.semana, "bank:riser_1", -32, dur=0.6)
E.s(B.semana + 0.4, "ui:minimal/complete", -26)
generar(E, cuerpo, js, CSS, beats=B)
