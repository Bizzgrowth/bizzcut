# 11 · Tarjeta final (escena propia, fácil de cambiar): «¿Quieres tutoriales así, con solo tu voz? Escríbenos por DM.»
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("11_tarjeta")
B = Beats(quieres=E.w("¿Quieres"), tut=E.w("tutoriales"), asi=E.w("así,"), con=E.w("con solo"), voz=E.w("voz?"), esc=E.w("Escríbenos"), dm=E.w("DM."))

PANT = (f'<svg viewBox="0 0 260 170" width="260" height="170"><rect x="4" y="4" width="252" height="162" rx="16" fill="#fff" stroke="#13293d" stroke-width="7"/>'
        f'<rect x="4" y="4" width="252" height="30" rx="14" fill="#e9eef2"/><circle cx="24" cy="19" r="5" fill="#ff5f57"/><circle cx="40" cy="19" r="5" fill="#febc2e"/><circle cx="56" cy="19" r="5" fill="#28c840"/>'
        f'<rect x="22" y="50" width="60" height="100" rx="8" fill="#e3f4f2"/><rect x="96" y="52" width="90" height="12" rx="6" fill="#13293d"/>'
        f'<rect x="96" y="120" width="22" height="30" rx="4" fill="#0f978f"/><rect x="126" y="100" width="22" height="50" rx="4" fill="#0f978f"/>'
        f'<rect x="156" y="110" width="22" height="40" rx="4" fill="#0f978f"/><rect x="186" y="84" width="22" height="66" rx="4" fill="#f2674b"/></svg>')
cuerpo = f'''<div class="bg11"></div>
<div class="ic11" id="ic11">
 <div class="vb" id="vb"><span class="vb-pl"><svg width="34" height="34" viewBox="0 0 24 24"><rect x="8" y="2" width="8" height="13" rx="4" fill="#fff"/>
 <path d="M5 11a7 7 0 0014 0M12 18v4" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg></span>
 <span style="display:flex;align-items:center">{onda(16, 1.7, 44, color="#0f978f", ancho_barra=5, gap=3)}</span></div>
 <svg class="ar" id="ar" width="90" height="50" viewBox="0 0 90 50"><path d="M6 25 H74 M58 9 L78 25 L58 41" stroke="#f2674b" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div class="ps" id="ps">{PANT}</div>
</div>
<div class="t11" id="t11"><span class="w" id="w0">¿Quieres</span> <span class="w" id="w1">tutoriales</span> <span class="w" id="w2">así,</span><br>
<span class="w" id="w3">con</span> <span class="w" id="w4">solo</span> <span class="w hl" id="w5">tu voz?</span></div>
<div class="btn11" id="btn11"><svg width="46" height="46" viewBox="0 0 24 24"><path d="M3 11.5L21 3l-7.5 18-2.5-7.5z" fill="#fff"/><path d="M11 13.5L21 3" stroke="{C["coral"]}" stroke-width="1.6"/></svg>
Escríbenos por <b>DM</b></div>'''
CSS = f"""
.bg11 {{ position:absolute; inset:0; background:radial-gradient(90% 55% at 50% 30%, #dff3ef 0%, #f6f3ec 70%); }}
.ic11 {{ position:absolute; left:72px; top:360px; width:828px; display:flex; align-items:center; justify-content:center; gap:22px; }}
.vb {{ display:flex; align-items:center; gap:12px; padding:14px 22px 14px 14px; border-radius:50px; background:#fff; box-shadow:0 14px 34px rgba(19,41,61,.18); opacity:0; }}
.vb-pl {{ width:64px; height:64px; border-radius:50%; background:#0f978f; display:grid; place-items:center; }}
.ar {{ opacity:0; }}
.ps {{ opacity:0; filter:drop-shadow(0 16px 30px rgba(19,41,61,.22)); }}
.t11 {{ position:absolute; left:40px; top:640px; width:892px; text-align:center; font:800 68px/1.14 Jakarta; color:#13293d; letter-spacing:-.025em; }}
.t11 .w {{ display:inline-block; opacity:0; }}
.t11 .hl {{ color:{C["turq2"]}; }}
.btn11 {{ position:absolute; left:126px; top:1000px; width:720px; height:130px; border-radius:65px; background:{C["coral"]}; color:#fff;
  display:flex; align-items:center; justify-content:center; gap:20px; font:800 52px Jakarta; box-shadow:0 20px 44px rgba(242,103,75,.4); opacity:0; }}
.btn11 b {{ background:#fff; color:{C["coral"]}; padding:2px 16px 6px; border-radius:18px; }}
"""

js = r"""
Escena((M) => {
  M.tl.fromTo("#vb", { opacity: 0, x: -40, scale: 0.9 }, { opacity: 1, x: 0, scale: 1, duration: 0.4, ease: "back.out(1.7)", immediateRender: false }, 0.05);
  M.tl.fromTo("#ar", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, B.tut - 0.1);
  M.tl.fromTo("#ps", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)", immediateRender: false }, B.tut + 0.05);
  const ws = [B.quieres, B.tut, B.asi, B.con, B.con + 0.23, B.voz - 0.12];
  ws.forEach((t, k) => M.tl.fromTo(`#w${k}`, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.28, ease: "power3.out", immediateRender: false }, t - 0.06));
  M.tl.fromTo("#btn11", { opacity: 0, y: 40, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.7)", immediateRender: false }, B.esc - 0.1);
  M.tl.to("#btn11", { scale: 1.04, duration: 0.45, yoyo: true, repeat: 3, ease: "sine.inOut" }, B.dm + 0.4);
  M.tl.to("#vb .ob", { scaleY: 0.6, duration: 0.3, yoyo: true, repeat: Math.floor(DUR / 0.3) - 1, ease: "sine.inOut", stagger: 0.04, transformOrigin: "50% 50%" }, 0.3);
});
"""
E.s(0.05, "ui:minimal/start", -26)
E.s(B.tut + 0.05, "bank:pop_soft_4", -25)
E.s(B.esc - 0.1, "ui:minimal/send", -22)
E.s(B.dm + 0.4, "bank:chime_2", -28)
generar(E, cuerpo, js, CSS, beats=B, subs=False)
