# 04 · «Y su grabador de pantalla… se traba.» CORTE a plano inserto: la pantalla de su laptop, el grabador se congela.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("04_grabador")
B = Beats(grabador=E.w("grabador"), pantalla=E.w("pantalla…"), se=E.w("se traba."), traba=E.w("traba."))

LW = 680
GRAB = (f'<div class="gr" id="gr"><div class="gr-tb">{LIGHTS}<span class="gr-tt" id="gr-tt">Grabador de pantalla</span>'
        f'<span class="gr-tt gr-nr" id="gr-nr">Grabador de pantalla (No responde)</span></div>'
        f'<div class="gr-body"><div class="gr-opts"><span class="gr-op on">Pantalla completa</span><span class="gr-op">Ventana</span></div>'
        f'<div class="gr-row"><div class="gr-rec" id="gr-rec"><i></i></div><div class="gr-time" id="gr-time">00:00</div></div>'
        f'<div class="gr-mic">Micrófono: integrado</div></div><div class="gr-veil" id="gr-veil"></div></div>')
ALERTA = (f'<div class="al" id="al"><div class="al-ic"><svg width="44" height="44" viewBox="0 0 24 24"><path d="M12 2L1 21h22z" fill="#ffcc00"/>'
          f'<path d="M12 9v5" stroke="#1d1d1f" stroke-width="2.4" stroke-linecap="round"/><circle cx="12" cy="17.5" r="1.4" fill="#1d1d1f"/></svg></div>'
          f'<b>«Grabador» no responde</b><span>¿Quieres esperar o forzar la salida?</span>'
          f'<div class="al-bt"><i>Esperar</i><i class="pri">Forzar salida</i></div></div>')
PANT = (FONDO_MAC + barra_mac("Grabador", ("Archivo", "Edición", "Ventana", "Ayuda"), hora="6:07")
        + GRAB + ALERTA
        + f'<div id="curw" style="position:absolute;left:0;top:0;z-index:80">{CURSOR("cu")}<div class="bball" id="bball">{BEACHBALL}</div></div>')
cuerpo = laptop_frente("lp", PANT, LW, fondo="oficina")
CSS = """
.gr { position:absolute; left:110px; top:62px; width:420px; height:264px; border-radius:12px; background:#f6f6f7; overflow:hidden;
  box-shadow:0 0 0 .5px rgba(0,0,0,.25), 0 20px 50px rgba(0,0,0,.35); }
.gr-tb { height:34px; display:flex; align-items:center; position:relative; padding:0 12px; background:#ececee; border-bottom:1px solid #dcdce0; }
.gr-tt { position:absolute; left:0; right:0; text-align:center; font:600 14px var(--ui); color:#3a3a3c; }
.gr-nr { opacity:0; background:#ececee; }
.gr-body { padding:16px 22px; }
.gr-opts { display:flex; gap:8px; }
.gr-op { padding:7px 14px; border-radius:8px; background:#e4e4e8; font:600 14px var(--ui); color:#3a3a3c; }
.gr-op.on { background:#0a7aff; color:#fff; }
.gr-row { display:flex; align-items:center; gap:22px; margin:22px 0 14px; }
.gr-rec { width:86px; height:86px; border-radius:50%; background:#fff; box-shadow:0 0 0 3px #d4d4d8, 0 4px 10px rgba(0,0,0,.12); display:grid; place-items:center; }
.gr-rec i { width:60px; height:60px; border-radius:50%; background:#ff3b30; display:block; }
.gr-time { font:600 46px var(--mono); color:#1d1d1f; letter-spacing:.02em; }
.gr-mic { font:500 14px var(--ui); color:#6e6e73; }
.gr-veil { position:absolute; inset:34px 0 0 0; background:rgba(255,255,255,.55); opacity:0; }
.bball { position:absolute; left:-4px; top:-4px; opacity:0; }
.al { position:absolute; left:170px; top:150px; width:330px; padding:20px 22px 16px; border-radius:16px; background:rgba(246,246,248,.98);
  box-shadow:0 0 0 .5px rgba(0,0,0,.25), 0 24px 60px rgba(0,0,0,.4); display:flex; flex-direction:column; align-items:center; gap:6px; text-align:center; opacity:0; z-index:60; font-family:var(--ui); }
.al b { font:700 21px var(--ui); color:#1d1d1f; }
.al span { font:500 14px var(--ui); color:#3a3a3c; }
.al-bt { display:flex; gap:10px; width:100%; margin-top:10px; }
.al-bt i { flex:1; font-style:normal; padding:9px 0; border-radius:9px; background:#e4e4e8; font:600 15px var(--ui); color:#1d1d1f; }
.al-bt i.pri { background:#0a7aff; color:#fff; }
"""

js = r"""
Escena((M) => {
  const S = "#lp-scr";
  const rec = H_.LP("#gr-rec", S);
  M.tl.set("#curw", { x: 560, y: 330 }, 0);
  M.tl.to("#curw", { x: rec.x, y: rec.y, duration: 0.6, ease: "power2.inOut" }, 0.05);
  // clic en grabar «grabador»: el botón se hunde... y nada
  M.tl.to("#cu", { scale: 0.86, transformOrigin: "0 0", duration: 0.07, yoyo: true, repeat: 1 }, B.grabador + 0.15);
  M.tl.to("#gr-rec i", { scale: 0.86, borderRadius: "14px", duration: 0.12, ease: "power2.out" }, B.grabador + 0.2);
  // la flecha se vuelve la pelota de colores girando
  const tb = B.pantalla + 0.35;
  M.tl.set("#cu", { opacity: 0 }, tb);
  M.tl.set("#bball", { opacity: 1 }, tb);
  M.tl.fromTo("#bball svg", { rotation: 0 }, { rotation: 360 * Math.ceil((DUR - tb) / 0.6), duration: DUR - tb, ease: "none", immediateRender: false }, tb);
  M.tl.to("#curw", { x: rec.x + 18, y: rec.y - 8, duration: 0.5, ease: "sine.inOut" }, tb + 0.1);
  // «se traba»: ventana congelada y aviso
  M.tl.to("#gr-veil", { opacity: 1, duration: 0.3 }, B.se - 0.1);
  M.tl.set("#gr-nr", { opacity: 1 }, B.se - 0.1);
  M.tl.fromTo("#al", { opacity: 0, y: -14, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "power3.out", immediateRender: false }, B.traba);
});
"""
E.s(B.grabador + 0.15, "ui:minimal/press", -22)
E.s(B.se - 0.1, "bank:glitch_2", -30)
E.s(B.traba, "ui:minimal/warning", -24)
generar(E, cuerpo, js, CSS, beats=B)
