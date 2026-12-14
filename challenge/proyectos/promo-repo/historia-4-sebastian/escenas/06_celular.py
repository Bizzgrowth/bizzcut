# 06 · CORTE a plano inserto del celular: su nota de voz («Bueno, imagínate que hoy es tu primer día.») se graba con su onda real;
#      «Una nota por paso. Las deja en una carpeta, y se va a dormir.» → lista de notas, carpeta, pantalla apagada.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("06_celular")
B = Beats(s0=E.w("Bueno,"), s1=E.w("día.", fin=True), una=E.w("Una"), nota=E.w("nota"), paso=E.w("paso."), las=E.w("Las"), deja=E.w("deja"),
          enuna=E.w("en una"), carpeta=E.w("carpeta,"), y=E.w("y se"), va=E.w("va"), dormir=E.w("dormir."))
# onda real de su voz durante la nota (15 barras por segundo)
NIV = E.env(B.s0 - 0.05, B.s1 + 0.05, 1 / 15)
NB = len(NIV)
B.update(nb=NB)

NOTAS = [("Intro", "0:03", 0.4), ("Paso 1 · Entrar", "0:41", 1.2), ("Paso 2 · Pedido", "0:38", 2.4), ("Paso 3 · Tablero", "0:52", 3.1)]
items = "".join(
    f'<div class="it" id="it{k}"><span class="it-ck" id="ck{k}"><svg width="18" height="18" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#fff" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>'
    f'<span class="it-pl"><svg width="16" height="18" viewBox="0 0 16 18"><path d="M2 1l13 8-13 8z" fill="#fff"/></svg></span>'
    f'<span class="it-tx"><b>{t}</b><i>{d}</i></span><span class="it-w">{onda(14, s, 26, color="#9fc9c4", ancho_barra=3, gap=2)}</span></div>'
    for k, (t, d, s) in enumerate(NOTAS))
barras = "".join(f'<i style="height:{max(4, 70 * v):.0f}px"></i>' for v in NIV)
PANT = f'''<div class="ph" id="ph">
 <div class="ph-st"><b>7:12</b><span>{WIFI}{BATT}</span></div>
 <div class="ph-h">Notas de voz</div>
 <div class="ph-sub" id="ph-sub">Hoy</div>
 <div class="ph-list" id="ph-list">{items}</div>
 <div class="rec" id="rec"><div class="rec-h"><i class="rec-dot" id="rec-dot"></i>Grabando…</div>
  <div class="rec-t"><span id="rt0">0:00</span><span id="rt1" class="h">0:01</span><span id="rt2" class="h">0:02</span><span id="rt3" class="h">0:03</span></div>
  <div class="rec-w" id="rec-w">{barras}</div>
  <div class="rec-stop" id="rec-stop"><i></i></div></div>
 <div class="mv" id="mv"><div class="mv-h">Mover a</div>
  <div class="mv-f" id="mv-f"><span class="mv-ic"><svg width="44" height="36" viewBox="0 0 44 36"><path d="M2 6a4 4 0 014-4h11l5 5h16a4 4 0 014 4v19a4 4 0 01-4 4H6a4 4 0 01-4-4z" fill="#3aa7e8"/><path d="M2 12h40v18a4 4 0 01-4 4H6a4 4 0 01-4-4z" fill="#5cbcf2"/></svg></span>
  <span class="mv-tx"><b>Tutorial Órbita</b><i id="mv-n0">Carpeta vacía</i><i id="mv-n1" class="h">4 notas</i></span></div></div>
 <div class="ph-off" id="ph-off"></div>
</div>'''
fondo = "".join(f'<i class="bk" id="bk{k}" style="left:{(k * 211) % 1180 - 50}px;top:{180 + (k * 337) % 1500}px;width:{90 + (k % 4) * 50}px;height:{90 + (k % 4) * 50}px;'
                f'background:{["#ffcf7a", "#ff9a6b", "#7fb1d6", "#ffd9a0"][k % 4]};opacity:{0.18 + (k % 3) * 0.08}"></i>' for k in range(16))
cuerpo = (f'<div class="bg6" id="bg6">{fondo}</div>'
          f'<div id="mano" style="position:absolute;left:0;top:0;width:1080px;height:1920px">{celular("cel", PANT, x=486, y=200, w=500)}</div>')
CSS = """
.bg6 { position:absolute; inset:0; background:linear-gradient(180deg,#1b3d55 0%,#21506a 50%,#163548 100%); overflow:hidden; }
.bk { position:absolute; border-radius:50%; filter:blur(18px); }
.ph { position:absolute; inset:0; background:#f7f5f0; font-family:var(--ui); color:#13293d; }
.ph-st { height:52px; display:flex; align-items:center; justify-content:space-between; padding:6px 30px 0 34px; font-size:16px; }
.ph-st span { display:flex; gap:6px; align-items:center; }
.ph-h { font:800 34px Jakarta; padding:10px 22px 0; letter-spacing:-.01em; }
.ph-sub { font:700 15px var(--ui); color:#7a8791; padding:14px 22px 8px; text-transform:uppercase; letter-spacing:.08em; }
.ph-list { padding:0 14px; }
.it { display:flex; align-items:center; gap:12px; height:76px; padding:0 10px; margin-bottom:8px; border-radius:18px; background:#fff;
  box-shadow:0 2px 8px rgba(19,41,61,.06); opacity:0; }
.it-ck { width:0; height:26px; border-radius:50%; background:#0f978f; display:grid; place-items:center; overflow:hidden; flex:none; opacity:0; }
.it-pl { width:46px; height:46px; border-radius:50%; background:#0f978f; display:grid; place-items:center; padding-left:3px; box-sizing:border-box; flex:none; }
.it-tx { display:flex; flex-direction:column; gap:2px; min-width:0; flex:1; }
.it-tx b { font:700 22px var(--ui); white-space:nowrap; }
.it-tx i { font:500 16px var(--ui); font-style:normal; color:#7a8791; }
.it-w { display:flex; align-items:center; height:30px; flex:none; }
.rec { position:absolute; left:0; right:0; bottom:0; height:330px; border-radius:30px 30px 0 0; background:#fff; box-shadow:0 -10px 30px rgba(19,41,61,.12);
  display:flex; flex-direction:column; align-items:center; padding-top:24px; }
.rec-h { display:flex; align-items:center; gap:10px; font:700 20px var(--ui); color:#e5483b; }
.rec-dot { width:14px; height:14px; border-radius:50%; background:#e5483b; display:block; }
.rec-t { font:600 54px var(--mono); margin:8px 0 6px; }
.rec-t .h { display:none; }
.rec-w { width:310px; height:80px; display:flex; align-items:center; gap:2px; clip-path:inset(0 100% 0 0); }
.rec-w i { flex:1; background:#e5483b; border-radius:2px; min-width:2px; }
.rec-stop { width:76px; height:76px; border-radius:50%; box-shadow:0 0 0 4px #e3e0da; display:grid; place-items:center; margin-top:16px; }
.rec-stop i { width:30px; height:30px; border-radius:7px; background:#e5483b; display:block; }
.mv { position:absolute; left:0; right:0; bottom:0; height:220px; border-radius:30px 30px 0 0; background:#fff; box-shadow:0 -10px 30px rgba(19,41,61,.14);
  padding:22px 18px; transform:translateY(240px); }
.mv-h { font:700 16px var(--ui); color:#7a8791; text-transform:uppercase; letter-spacing:.08em; margin:0 6px 12px; }
.mv-f { display:flex; align-items:center; gap:16px; padding:16px; border-radius:20px; background:#eef7f6; box-shadow:inset 0 0 0 2px #0f978f; }
.mv-tx { display:flex; flex-direction:column; gap:2px; }
.mv-tx b { font:800 24px Jakarta; }
.mv-tx i { font:600 17px var(--ui); font-style:normal; color:#0f978f; }
.mv-tx .h { display:none; }
.ph-off { position:absolute; inset:0; background:#050608; opacity:0; z-index:20; }
"""

js = r"""
Escena((M) => {
  // fondo: luces de la calle pasando (desenfocadas), el celular se mece con la mano y el bus
  document.querySelectorAll(".bk").forEach((b, k) => M.tl.fromTo(b, { x: 0 }, { x: -260 - (k % 4) * 90, duration: DUR, ease: "none" }, 0));
  const mece = [];
  for (let t = 0, k = 0; t < DUR; k++) { const d = 0.6 + 0.3 * Math.abs(Math.sin(k * 1.3)); mece.push({ y: (k % 2 ? -1 : 1) * (3 + 2 * Math.abs(Math.sin(k * 2.1))), rotation: (k % 2 ? 1 : -1) * 0.5, duration: d, ease: "sine.inOut" }); t += d; }
  M.tl.to("#cel", { keyframes: mece }, 0);
  M.tl.fromTo("#mano", { scale: 1.0 }, { scale: 1.04, transformOrigin: "486px 900px", duration: DUR, ease: "sine.inOut" }, 0);
  // grabando: la onda sale de su voz real, el contador avanza
  M.tl.fromTo("#rec-w", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: B.s1 - B.s0 + 0.1, ease: "none", immediateRender: false }, B.s0 - 0.05);
  for (let k = 0; k < 6; k++) M.tl.to("#rec-dot", { opacity: k % 2 ? 1 : 0.25, duration: 0.25 }, 0.1 + k * 0.5);
  [1, 2, 3].forEach((s) => { if (B.s0 + s - 0.2 < B.s1 + 0.2) { M.tl.set(`#rt${s - 1}`, { display: "none" }, B.s0 + s - 0.2); M.tl.set(`#rt${s}`, { display: "inline" }, B.s0 + s - 0.2); } });
  // la detiene → aparece «Intro» en la lista
  const st = B.s1 + 0.12;
  M.tl.to("#rec-stop", { scale: 0.88, duration: 0.08, yoyo: true, repeat: 1 }, st);
  M.tl.to("#rec", { y: 360, duration: 0.4, ease: "power3.in" }, st + 0.15);
  M.tl.fromTo("#it0", { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, st + 0.25);
  // «Una nota por paso»
  [B.una, B.nota + 0.15, B.paso].forEach((t, k) => M.tl.fromTo(`#it${k + 1}`, { opacity: 0, y: 30, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.6)", immediateRender: false }, t - 0.05));
  // «Las deja en una carpeta»: se seleccionan, sale «Mover a» y se van a la carpeta
  for (let k = 0; k < 4; k++) {
    M.tl.to(`#ck${k}`, { width: 26, opacity: 1, duration: 0.22, ease: "power2.out" }, B.las + k * 0.06);
    M.tl.to(`#it${k} .it-w`, { opacity: 0, width: 0, duration: 0.2, ease: "power2.out" }, B.las + k * 0.06);
  }
  M.tl.to("#mv", { y: 0, duration: 0.4, ease: "power3.out" }, B.deja + 0.05);
  const fl = H_.LP("#mv-f", "#cel-scr", 0.2, 0.5);
  for (let k = 0; k < 4; k++) {
    const p = H_.LP(`#it${k}`, "#cel-scr", 0.2, 0.5);
    M.tl.to(`#it${k}`, { x: fl.x - p.x, y: fl.y - p.y, scale: 0.2, opacity: 0, duration: 0.45, ease: "power2.in" }, B.carpeta - 0.1 + k * 0.07);
  }
  M.tl.set("#mv-n0", { display: "none" }, B.carpeta + 0.45);
  M.tl.set("#mv-n1", { display: "inline" }, B.carpeta + 0.45);
  M.tl.fromTo("#mv-f", { scale: 1 }, { scale: 1.06, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.carpeta + 0.45);
  M.tl.set("#ph-sub", { opacity: 0 }, B.carpeta + 0.3);
  // «y se va a dormir»: la pantalla se apaga
  M.tl.to("#ph-off", { opacity: 0.55, duration: 0.3, ease: "power1.in" }, B.y);
  M.tl.to("#ph-off", { opacity: 1, duration: 0.35, ease: "power2.in" }, B.dormir - 0.1);
  M.tl.to(".bk", { opacity: 0.08, duration: 0.8, ease: "sine.inOut" }, B.y);
});
"""
E.s(0.0, "ui:minimal/start", -26)
E.s(B.s1 + 0.12, "ui:minimal/stop", -24)
for k, t in enumerate([B.una, B.nota + 0.15, B.paso]):
    E.s(t - 0.05, "bank:pop_soft_%d" % (k + 1), -25)
E.s(B.las, "ui:minimal/select", -27)
E.s(B.deja + 0.05, "ui:minimal/expand", -27)
E.s(B.carpeta + 0.1, "bank:swoosh_down_3", -28)
E.s(B.carpeta + 0.45, "ui:minimal/drop", -24)
E.s(B.dormir - 0.1, "ui:minimal/sleep", -26)
generar(E, cuerpo, js, CSS, beats=B)
