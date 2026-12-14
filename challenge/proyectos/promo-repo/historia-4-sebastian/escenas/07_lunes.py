# 07 · «El lunes, de esas notas salió el tutorial completo.» Tres planos:
#   A · la oficina el lunes temprano: Sebastián con su café (todo en la misma capa).
#   B · CORTE a su laptop: abre la carpeta «Tutorial Órbita» con sus tres notas de voz.
#   C · CORTE: las tres notas se vuelven tres pantallas GRANDES, una tras otra (800 px de ancho), y el tutorial queda completo.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa
from orbita import *  # noqa

E = Escena("07_lunes")
B = Beats(lunes=E.w("lunes,"), lunesf=E.w("lunes,", fin=True), de=E.w("de esas"), notas=E.w("notas"), salio=E.w("salió"),
          el=E.w("el tutorial"), tutorial=E.w("tutorial"), completo=E.w("completo."))
fr = lambda t: round(t * FPS) / FPS
B.update(c1=fr(min(B.lunesf, B.de - 0.15) * 0.5 + (B.de - 0.1) * 0.5), c2=fr(B.salio - 0.08))

# ---- A · oficina el lunes, con su café
CHIP = (f'<div class="chip" id="dia" style="left:240px;top:266px"><span class="d-cal"><b>LUN</b>16</span>Lunes · 8:00 a.&nbsp;m.</div>')
A = f'<div id="shA" style="position:absolute;inset:0">{escena_oficina("of", "manana", seb_boca="sonrisa", brazo="taza")}{CHIP}</div>'
# ---- B · la carpeta en su laptop
NOTAS = [("1", "Entrar", "0:41"), ("2", "Pedido", "0:38"), ("3", "Tablero", "0:52")]
filas = "".join(f'<div class="fd-r" id="fr{k}"><span class="fd-ic"><svg width="26" height="30" viewBox="0 0 26 30"><path d="M2 2h15l7 7v19H2z" fill="#fff" stroke="#c9ccd2" stroke-width="1.5"/>'
                f'<rect x="6" y="15" width="2.4" height="7" rx="1" fill="#0f978f"/><rect x="10" y="12" width="2.4" height="13" rx="1" fill="#0f978f"/><rect x="14" y="16" width="2.4" height="5" rx="1" fill="#0f978f"/><rect x="18" y="13" width="2.4" height="11" rx="1" fill="#0f978f"/></svg></span>'
                f'<b>Nota {n} · {t}.m4a</b><i>{d}</i></div>' for k, (n, t, d) in enumerate(NOTAS))
FINDER = (f'<div class="fd" id="fd"><div class="fd-tb">{LIGHTS}<span class="fd-t"><svg width="20" height="16" viewBox="0 0 44 36"><path d="M2 6a4 4 0 014-4h11l5 5h16a4 4 0 014 4v19a4 4 0 01-4 4H6a4 4 0 01-4-4z" fill="#3aa7e8"/></svg>Tutorial Órbita</span></div>'
          f'<div class="fd-h"><span>Nombre</span><span>Duración</span></div>{filas}<div class="fd-ft">3 notas de voz</div></div>')
PANT = FONDO_MAC + barra_mac("Finder", ("Archivo", "Edición", "Visualización", "Ir", "Ventana"), hora="8:01", fecha="lun 16 nov") + FINDER
Bp = f'<div id="shB" style="position:absolute;inset:0;opacity:0">{laptop_frente("lp", PANT, 680, fondo="manana")}</div>'
# ---- C · tres pantallas grandes, una tras otra
CW, LW = 800, 680
k = CW / LW
LH = round(CW * 10 / 16 / k)
PAGS = [("Nota 1 · Entrar", login("c0-login")), ("Nota 2 · Pedido", app("c1a", "pedidos")), ("Nota 3 · Tablero", app("c2a", "tablero"))]
cartas = "".join(f'<div class="cs" id="cs{i}" style="top:{300 + i * 74}px"><div class="cs-in" style="width:{LW}px;height:{LH}px;transform:scale({k:.5f})">{pagina_orbita(f"c{i}nv", h)}</div>'
                 f'<span class="cs-tag"><svg width="24" height="24" viewBox="0 0 24 24"><rect x="8" y="2" width="8" height="13" rx="4" fill="#fff"/><path d="M5 11a7 7 0 0014 0M12 18v4" stroke="#fff" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg>{t}</span></div>'
                 for i, (t, h) in enumerate(PAGS))
Cp = (f'<div id="shC" style="position:absolute;inset:0;opacity:0"><div class="bg7"></div>{cartas}'
      f'<div class="mk7" id="mk7"><span class="mk7-pl"><svg width="34" height="38" viewBox="0 0 16 18"><path d="M2 1l13 8-13 8z" fill="#fff"/></svg></span>Tutorial completo</div></div>')
cuerpo = A + Bp + Cp
CSS = CSS_ORBITA + f"""
#dia {{ opacity:0; }}
.d-cal {{ width:62px; height:62px; border-radius:12px; background:#fff; box-shadow:0 0 0 2px #e6e0d4; display:flex; flex-direction:column; align-items:center; justify-content:center; font:800 26px/1 Jakarta; overflow:hidden; }}
.d-cal b {{ width:100%; text-align:center; background:{C["coral"]}; color:#fff; font:800 14px/20px Jakarta; margin-bottom:4px; }}
.fd {{ position:absolute; left:70px; top:44px; width:520px; height:330px; border-radius:14px; background:#fff; overflow:hidden; opacity:0;
  box-shadow:0 0 0 .5px rgba(0,0,0,.25), 0 22px 50px rgba(0,0,0,.35); font-family:var(--ui); color:#1d1d1f; transform-origin:50% 50%; }}
.fd-tb {{ height:46px; display:flex; align-items:center; padding:0 14px; background:#f3f3f5; border-bottom:1px solid #e1e1e5; position:relative; }}
.fd-t {{ position:absolute; left:0; right:0; display:flex; align-items:center; justify-content:center; gap:8px; font:700 19px var(--ui); }}
.fd-h {{ display:flex; justify-content:space-between; padding:8px 22px; font:600 13px var(--ui); color:#8a8a8e; border-bottom:1px solid #eee; }}
.fd-r {{ display:flex; align-items:center; gap:14px; height:62px; padding:0 18px; margin:4px 8px 0; border-radius:10px; }}
.fd-r b {{ font:600 21px var(--ui); flex:1; }} .fd-r i {{ font:500 18px var(--mono); font-style:normal; color:#6e6e73; }}
.fd-ft {{ position:absolute; left:0; right:0; bottom:0; height:34px; display:grid; place-items:center; font:500 13px var(--ui); color:#8a8a8e; border-top:1px solid #eee; }}
.bg7 {{ position:absolute; inset:0; background:radial-gradient(90% 60% at 60% 30%, #e3f4f1 0%, #f6f3ec 65%); }}
.cs {{ position:absolute; left:76px; width:{CW}px; height:{CW * 10 // 16}px; border-radius:18px; overflow:hidden; background:#fff; opacity:0;
  box-shadow:0 0 0 6px #13293d, 0 26px 60px rgba(19,41,61,.35); }}
.cs-in {{ position:absolute; left:0; top:0; transform-origin:0 0; overflow:hidden; font-family:var(--ui); }}
.cs-tag {{ position:absolute; right:16px; bottom:16px; display:flex; align-items:center; gap:8px; padding:8px 16px 8px 10px; border-radius:24px;
  background:#0f978f; color:#fff; font:800 26px Jakarta; box-shadow:0 8px 20px rgba(15,151,143,.4); }}
.mk7 {{ position:absolute; left:216px; top:1000px; display:flex; align-items:center; gap:16px; padding:14px 30px 14px 16px; border-radius:46px; background:#13293d; color:#fff;
  font:800 42px Jakarta; opacity:0; box-shadow:0 16px 36px rgba(19,41,61,.35); }}
.mk7-pl {{ width:66px; height:66px; border-radius:50%; background:{C["coral"]}; display:grid; place-items:center; padding-left:5px; box-sizing:border-box; }}
"""

js = r"""
Escena((M) => {
  M.tl.set("#shA", { opacity: 0 }, B.c1); M.tl.set("#shB", { opacity: 1 }, B.c1);
  M.tl.set("#shB", { opacity: 0 }, B.c2); M.tl.set("#shC", { opacity: 1 }, B.c2);
  // ---------- A · el lunes temprano, su café ----------
  H_.camSet(M, "of", 1.0, 0, 0);
  H_.cam(M, "of", 0, B.c1, 1.03, -8, 16, "sine.inOut");
  H_.relojFijo(M, "of-rj", 8.0);
  [0, 1, 2].forEach((k) => M.tl.set(`#of-cal-h${k}`, { opacity: 0 }, 0));
  M.tl.set("#of-taza", { opacity: 0 }, 0);   // en este plano el café lo tiene en la mano
  H_.respira(M, "of-seb", DUR);
  M.tl.set("#of-seb-glow", { opacity: 0.45 }, 0);
  M.tl.set("#of-lap-glow", { opacity: 0.45 }, 0);
  M.tl.fromTo("#of-seb-tzv path", { y: 4, opacity: 0.3 }, { y: -8, opacity: 0.8, duration: 0.6, stagger: 0.25, yoyo: true, repeat: 2, ease: "sine.inOut" }, 0);
  M.tl.fromTo("#of-seb-brazo", { y: 30 }, { y: 0, duration: 0.55, ease: "power2.out" }, 0);   // sube el café
  H_.boca(M, "of-seb", "feliz", B.lunes);
  M.tl.to("#of-seb-par .lid", { scaleY: 0.45, transformOrigin: "50% 0%", duration: 0.15 }, B.lunes + 0.1);
  M.tl.fromTo("#dia", { opacity: 0, y: 20, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }, Math.max(0, B.lunes - 0.2));
  // ---------- B · abre la carpeta ----------
  M.tl.fromTo("#fd", { scale: 0.9, opacity: 1 }, { scale: 1, opacity: 1, duration: 0.22, ease: "power3.out", immediateRender: false }, B.c1);
  [0, 1, 2].forEach((k) => M.tl.set(`#fr${k}`, { backgroundColor: "#d6ecff" }, B.notas - 0.05 + k * 0.08));
  [0, 1, 2].forEach((k) => M.tl.set(`#fr${k}`, { backgroundColor: "#0a7aff", color: "#fff" }, B.notas + 0.18 + k * 0.03));
  // ---------- C · tres pantallas grandes, una tras otra ----------
  const ts = [B.c2, B.el - 0.05, B.tutorial + 0.18];
  ts.forEach((t, i) => {
    M.tl.fromTo(`#cs${i}`, { opacity: i ? 0 : 1, y: i ? 90 : 30, scale: i ? 0.92 : 0.97 }, { opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "power3.out", transformOrigin: "50% 0%", immediateRender: false }, t);
    if (i < 2) M.tl.to(`#cs${i}`, { scale: 0.97, duration: 0.25, ease: "power2.out", transformOrigin: "50% 0%" }, ts[i + 1]);
  });
  M.tl.fromTo("#mk7", { opacity: 0, y: 30, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }, B.completo - 0.08);
  M.tl.to("#mk7 .mk7-pl", { scale: 1.12, duration: 0.2, yoyo: true, repeat: 1, ease: "sine.inOut" }, B.completo + 0.35);
});
"""
E.s(max(0, B.lunes - 0.2), "ui:minimal/notification", -26)
E.s(B.c1, "ui:minimal/open", -25)
E.s(B.notas + 0.18, "ui:minimal/select", -27)
for i, t in enumerate([B.c2, B.el - 0.05, B.tutorial + 0.18]):
    E.s(t, "bank:card_%d" % (i + 1), -25)
E.s(B.completo - 0.08, "ui:minimal/success", -23)
generar(E, cuerpo, js, CSS, beats=B)
