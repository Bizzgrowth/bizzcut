# 08 · Tarjeta final (escena propia, fácil de cambiar): «¿Quieres editar tus clases así? Escríbenos por DM.»
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("08_tarjeta")
B = Beats(quieres=E.w("¿Quieres"), editar=E.w("editar"), clases=E.w("clases"), asi=E.w("así?"), escribenos=E.w("Escríbenos"), dm=E.w("DM."))
lineas_t = "".join(f'<div class="tl {c}" style="width:{w}%"></div>' for c, w in [("g", 72), ("", 54), ("", 80), ("g", 46), ("", 66), ("", 38)])
MINI = f'''<div class="mini" id="mini"><div class="mini-scr"><div class="mini-bar"><i></i><i></i><i></i><span>mi-curso — zsh</span></div>
<div class="mini-tm"><div class="mini-cmd">% npm run dev</div>{lineas_t}</div>
<div class="mini-rq" id="mini-rq"><div style="position:absolute;inset:0;background:radial-gradient(90% 80% at 30% 30%, #f6d3b0, #e9a77e)"></div>
<div style="position:absolute;left:12px;top:6px;width:150px">{valentina("tv", 150, boca="feliz")}</div></div></div><div class="mini-base"></div></div>'''
AVION = ('<svg width="64" height="64" viewBox="0 0 64 64"><path d="M6 30 L58 8 L46 56 L32 40 L54 14 L26 36 Z" fill="#fff6e8"/>'
         '<path d="M26 36 L32 40 L28 52 Z" fill="#f6d3b0"/></svg>')
cuerpo = f'''<div id="tj" class="tj"><div class="tj-gl g1"></div><div class="tj-gl g2"></div>
 {MINI}
 <div class="tj-h" id="tj-h"><span id="h0">¿Quieres</span> <span id="h1">editar</span> <span id="h2">tus</span> <span id="h3">clases</span> <span id="h4" class="acc">así?</span></div>
 <div class="tj-cta" id="tj-cta"><span class="tj-av" id="tj-av">{AVION}</span><span>Escríbenos por <b id="tj-dm">DM</b></span></div>
</div>'''
CSS = """
.tj { position:absolute; inset:0; background:linear-gradient(180deg,#fbe6cf 0%,#f6d2b0 60%,#f0bf98 100%); overflow:hidden; }
.tj-gl { position:absolute; border-radius:50%; filter:blur(50px); }
.tj-gl.g1 { left:-160px; top:200px; width:620px; height:620px; background:rgba(47,143,138,.20); }
.tj-gl.g2 { left:520px; top:900px; width:700px; height:700px; background:rgba(224,102,63,.22); }
.mini { position:absolute; left:156px; top:300px; width:660px; }
.mini-scr { position:relative; height:390px; border-radius:22px; background:#fff; border:16px solid #1d1b22; overflow:hidden; box-shadow:0 30px 60px rgba(90,40,20,.25); }
.mini-bar { height:38px; display:flex; align-items:center; gap:8px; padding:0 14px; background:#f2f1f1; border-bottom:1px solid #e0dede; font:600 16px var(--ui); color:#55555a; }
.mini-bar i { width:13px; height:13px; border-radius:50%; background:#ff5f57; } .mini-bar i:nth-child(2) { background:#febc2e; } .mini-bar i:nth-child(3) { background:#28c840; }
.mini-bar span { margin-left:auto; margin-right:auto; }
.mini-tm { padding:18px 22px; }
.mini-cmd { font:600 24px var(--mono); color:#1d1d1f; margin-bottom:14px; }
.tl { height:14px; border-radius:7px; background:#e3e1e6; margin:12px 0; } .tl.g { background:#bfe5cc; }
.mini-rq { position:absolute; right:16px; bottom:16px; width:176px; height:150px; border-radius:18px; overflow:hidden; box-shadow:0 0 0 4px #fff, 0 10px 24px rgba(0,0,0,.25); }
.mini-base { height:22px; margin:0 -40px; border-radius:0 0 26px 26px; background:linear-gradient(#d5d9e0,#aeb3be); }
.tj-h { position:absolute; left:72px; width:828px; top:840px; text-align:center; font:800 84px/1.08 Jakarta; color:#2a1f33; letter-spacing:-.02em; }
.tj-h span { display:inline-block; opacity:0; }
.tj-h .acc { color:#e0663f; }
.tj-cta { position:absolute; left:116px; width:740px; top:1110px; height:150px; border-radius:75px; background:#e0663f; display:flex; align-items:center; justify-content:center; gap:22px;
  font:800 60px Jakarta; color:#fff6e8; box-shadow:0 20px 40px rgba(224,102,63,.4), inset 0 -6px 0 rgba(0,0,0,.12); opacity:0; }
.tj-cta b { font-weight:800; background:#fff6e8; color:#e0663f; padding:0 16px; border-radius:20px; display:inline-block; }
.tj-av { display:grid; place-items:center; }
"""
js = r"""
Escena((M) => {
  M.tl.fromTo("#tj", { scale: 1.04 }, { scale: 1, transformOrigin: "486px 900px", duration: DUR, ease: "power2.out" }, 0);
  M.tl.fromTo("#mini", { opacity: 0, y: 50, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "back.out(1.4)" }, 0.0);
  M.tl.to("#mini", { y: -10, duration: 2.2, ease: "sine.inOut", yoyo: true, repeat: 2 }, 0.6);
  H_.respira(M, "tv", DUR); H_.parpadeos(M, "tv", 0.8, DUR);
  M.tl.fromTo("#mini-rq", { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, transformOrigin: "100% 100%", duration: 0.45, ease: "back.out(2)" }, 0.25);
  const ts = [B.quieres, B.editar, B.editar + 0.36, B.clases, B.asi];
  ts.forEach((t, k) => M.tl.fromTo(`#h${k}`, { opacity: 0, y: 34, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(2)" }, t - 0.06));
  M.tl.fromTo("#tj-cta", { opacity: 0, y: 40, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, B.escribenos - 0.08);
  M.tl.fromTo("#tj-dm", { scale: 1 }, { scale: 1.18, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, B.dm);
  M.tl.fromTo("#tj-av", { x: 0, y: 0, rotation: 0 }, { keyframes: [{ x: 14, y: -16, rotation: 10, duration: 0.25 }, { x: 0, y: 0, rotation: 0, duration: 0.35 }], ease: "power2.inOut", immediateRender: false }, B.dm + 0.45);
  M.tl.fromTo("#tj-cta", { scale: 1 }, { scale: 1.04, duration: 0.6, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }, B.dm + 0.9);
});
"""
E.s(0.05, "bank:reveal_1", -26)
E.s(B.escribenos - 0.08, "ui:soft/send", -20)
E.s(B.dm + 0.45, "bank:swish_1", -30)
generar(E, cuerpo, js, CSS, beats=B, subs=False)
