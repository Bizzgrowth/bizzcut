# 02 · «Viernes, seis de la tarde. Su jefa se asoma a su escritorio.» + el pedido de la jefa.
# Tres planos con cortes limpios: A general (ella entra) → B plano medio de la jefa (habla) → C inserto de su nota a todo el
# ancho (entrar, pedido, tablero, 40 personas) → A general otra vez (la cara de Sebastián).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("02_jefa")
B = Beats(viernes=E.w("Viernes,"), seis=E.w("seis"), tarde=E.w("tarde."), jefa=E.w("Su jefa"), asoma=E.w("asoma"), escf=E.w("escritorio.", fin=True),
          j0=E.w("Sebastián,"), lunes=E.w("lunes"), video=E.w("video"), nuevof=E.w("nuevo.", fin=True), como=E.w("Cómo entrar,"),
          entrar=E.w("entrar,"), pedido=E.w("pedido"), tablero=E.w("tablero."), tablerof=E.w("tablero.", fin=True),
          lo=E.w("Lo van"), cuarenta=E.w("cuarenta"), personas=E.w("personas"), nuevas=E.w("nuevas."), nuevasf=E.w("nuevas.", fin=True))
fr = lambda t: round(t * FPS) / FPS
B.update(c1=fr((B.escf + B.j0) / 2), c2=fr((B.nuevof + B.como) / 2), c3=fr(B.personas - 0.02))

# ---- A · plano general
JEFA_A = f'<div id="jw" style="position:absolute;left:600px;top:172px;width:520px">{jefa("of-jefa", 520, boca="sonrisa")}</div>'
CHIP = (f'<div class="chip" id="hora" style="left:250px;top:268px"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{C["coral"]}" stroke-width="2.6" stroke-linecap="round">'
        f'<circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3 2"/></svg>Viernes · 6:00 p.&nbsp;m.</div>')
A = f'<div id="shA" style="position:absolute;inset:0">{escena_oficina("of", "tarde", seb_boca="sonrisa", jefa_html=JEFA_A)}{CHIP}</div>'
# ---- B · plano medio de la jefa
JEFA_B = f'<div id="jbw" style="position:absolute;left:170px;top:270px;width:760px">{jefa("pj-jefa", 760, boca="sonrisa")}</div>'
Bp = f'<div id="shB" style="position:absolute;inset:0;opacity:0">{plano_jefa("pj", JEFA_B)}</div>'
# ---- C · inserto de la nota, a todo el ancho seguro
gente = "".join(f'<i class="pp" id="pp{k}"><b></b><s></s></i>' for k in range(40))
ITEMS = [("1", "Entrar"), ("2", "Cargar un pedido"), ("3", "Ver el tablero")]
NOTA = (f'<div class="nota" id="nota"><div class="nt-h">Para el lunes: <b>un video</b></div>'
        + "".join(f'<div class="nt-i" id="ni{k}"><span class="nt-n">{n}</span>{t}</div>' for k, (n, t) in enumerate(ITEMS))
        + f'<div class="nt-g" id="ng"><div class="nt-pp">{gente}</div><div class="nt-40" id="n40"><b>40</b><span>personas<br>nuevas</span></div></div></div>')
manchas = "".join(f'<i style="left:{x}px;top:{y}px;width:{r}px;height:{r}px;background:{c}"></i>' for x, y, r, c in
                  [(-120, 180, 520, "#ffc58c"), (640, 120, 560, "#7fb1d6"), (80, 1150, 600, "#13a39b"), (700, 1250, 500, "#f2674b")])
Cp = f'<div id="shC" style="position:absolute;inset:0;opacity:0"><div class="bgC">{manchas}</div>{NOTA}</div>'
cuerpo = A + Bp + Cp
CSS = f"""
#hora {{ opacity:0; }}
.bgC {{ position:absolute; inset:0; background:linear-gradient(180deg,#cfe2df 0%,#b7d1d2 100%); overflow:hidden; }}
.bgC i {{ position:absolute; border-radius:50%; filter:blur(70px); opacity:.45; }}
.nota {{ position:absolute; left:72px; top:300px; width:828px; padding:40px 44px 44px; box-sizing:border-box; border-radius:40px; background:#fff7ec;
  box-shadow:0 30px 70px rgba(10,26,38,.30); font-family:Jakarta; color:#13293d; }}
.nt-h {{ font:800 56px Jakarta; letter-spacing:-.02em; margin-bottom:18px; }} .nt-h b {{ color:{C["coral"]}; }}
.nt-i {{ display:flex; align-items:center; gap:26px; font:800 56px/1 Jakarta; height:112px; opacity:0; letter-spacing:-.015em; }}
.nt-n {{ width:76px; height:76px; border-radius:50%; background:{C["navy"]}; color:#fff; display:grid; place-items:center; font:800 40px Jakarta; flex:none; }}
.nt-g {{ display:flex; align-items:center; gap:30px; margin-top:26px; padding-top:30px; border-top:4px dashed #e6dccb; }}
.nt-pp {{ display:grid; grid-template-columns:repeat(10, 38px); gap:8px 4px; }}
.pp {{ position:relative; width:34px; height:50px; opacity:0; }}
.pp b {{ position:absolute; left:8px; top:0; width:18px; height:18px; border-radius:50%; background:{C["turq"]}; }}
.pp s {{ position:absolute; left:0; top:21px; width:34px; height:28px; border-radius:17px 17px 5px 5px; background:{C["turq"]}; }}
.nt-40 {{ display:flex; align-items:center; gap:14px; opacity:0; }}
.nt-40 b {{ font:800 130px/0.9 Jakarta; color:{C["coral"]}; letter-spacing:-.04em; }}
.nt-40 span {{ font:800 36px/1.1 Jakarta; color:#13293d; }}
"""

js = r"""
Escena((M) => {
  // ---------- cortes ----------
  M.tl.set("#shA", { opacity: 0 }, B.c1); M.tl.set("#shB", { opacity: 1 }, B.c1);
  M.tl.set("#shB", { opacity: 0 }, B.c2); M.tl.set("#shC", { opacity: 1 }, B.c2);
  M.tl.set("#shC", { opacity: 0 }, B.c3); M.tl.set("#shA", { opacity: 1 }, B.c3);

  // ---------- A · general ----------
  H_.camSet(M, "of", 1.0, 0, 0);
  H_.cam(M, "of", 0, B.c1, 1.03, -10, 14, "sine.inOut");
  H_.cam(M, "of", B.c3, DUR - B.c3, 1.05, -20, 24, "sine.out");
  H_.vapor(M, "of-taza", DUR);
  H_.respira(M, "of-seb", DUR);
  H_.respira(M, "of-jefa", DUR, 0.008);
  H_.parpadeos(M, "of-seb", 0.6, DUR, [B.cuarenta + 0.6]);
  H_.parpadeos(M, "of-jefa", B.asoma + 0.9, B.c1);
  M.tl.set("#of-seb-glow", { opacity: 0.55 }, 0);
  M.tl.set("#of-lap-glow", { opacity: 0.6 }, 0);
  H_.relojFijo(M, "of-rj", 5 + 59 / 60);
  H_.reloj(M, "of-rj", B.seis - 0.12, 0.22, 5 + 59 / 60, 6, "back.out(3)");
  M.tl.fromTo("#hora", { opacity: 0, y: 24, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }, B.viernes - 0.05);
  M.tl.to("#hora", { opacity: 0, y: -14, duration: 0.25, ease: "power2.in" }, B.asoma - 0.1);
  M.tl.set("#jw", { x: 560 }, 0);
  M.tl.to("#jw", { x: 0, duration: 1.0, ease: "power2.out" }, B.jefa - 0.15);
  M.tl.fromTo("#of-jefa-todo", { y: 0 }, { y: -10, duration: 0.17, yoyo: true, repeat: 5, ease: "sine.inOut", immediateRender: false }, B.jefa - 0.15);
  M.tl.to("#jw", { rotation: -3.5, transformOrigin: "50% 100%", duration: 0.5, ease: "power2.out" }, B.asoma + 0.6);
  M.tl.to(["#of-seb-ojos", "#of-seb-par"], { x: 8, duration: 0.25, ease: "power2.out" }, B.asoma);
  M.tl.to("#of-seb-cabp", { rotation: 4, svgOrigin: "200 300", duration: 0.4, ease: "power2.out" }, B.asoma);
  M.tl.set(["#of-jefa-ojos", "#of-jefa-par"], { x: -7 }, 0);
  H_.boca(M, "of-jefa", "o", B.c3);
  H_.cejas(M, "of-jefa", "arriba", B.c3);
  // la reacción de Sebastián al volver al general
  H_.boca(M, "of-seb", "o", B.c3);
  H_.cejas(M, "of-seb", "arriba", B.c3);
  H_.sudor(M, "of-seb", B.nuevas, 1.2);
  H_.boca(M, "of-seb", "mueca", B.nuevasf);
  H_.cejas(M, "of-seb", "preocupadas", B.nuevasf);

  // ---------- B · plano medio de la jefa ----------
  M.tl.fromTo("#pj-mundo", { scale: 1.0 }, { scale: 1.04, duration: B.c2 - B.c1, ease: "sine.inOut", immediateRender: false }, B.c1);
  M.tl.set(["#pj-jefa-ojos", "#pj-jefa-par"], { x: -8 }, 0);
  H_.respira(M, "pj-jefa", DUR, 0.008);
  H_.parpadeos(M, "pj-jefa", B.c1 + 0.5, B.c2);
  H_.habla(M, "pj-jefa", B.j0 - 0.03, B.nuevof, "sonrisa");
  H_.cejas(M, "pj-jefa", "arriba", B.video - 0.05);
  H_.cejas(M, "pj-jefa", "normal", B.nuevof);
  M.tl.fromTo("#jbw", { rotation: 0 }, { rotation: -1.5, transformOrigin: "50% 100%", duration: B.c2 - B.c1, ease: "sine.inOut", immediateRender: false }, B.c1);

  // ---------- C · la nota ----------
  const alto = (sel) => { const e = document.querySelector(sel); return e.offsetTop + e.offsetHeight + 40; };
  const hs = [alto(".nt-h"), alto("#ni0"), alto("#ni1"), alto("#ni2"), alto("#ng")];
  M.tl.set("#nota", { height: hs[0], overflow: "hidden" }, 0);
  [B.entrar, B.pedido, B.tablero, B.cuarenta].forEach((t, k) => M.tl.to("#nota", { height: hs[k + 1], duration: 0.22, ease: "power2.out" }, t - 0.08));
  M.tl.fromTo("#nota", { y: 20, scale: 0.97 }, { y: 0, scale: 1, duration: 0.35, ease: "power3.out", immediateRender: false }, B.c2);
  [B.entrar, B.pedido, B.tablero].forEach((t, k) => M.tl.fromTo(`#ni${k}`, { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, t - 0.06));
  for (let k = 0; k < 40; k++) M.tl.fromTo(`#pp${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.16, ease: "back.out(2)", immediateRender: false }, B.cuarenta - 0.05 + k * 0.009);
  M.tl.fromTo("#n40", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.2)", transformOrigin: "30% 50%", immediateRender: false }, B.cuarenta + 0.05);
});
"""
E.s(B.seis - 0.1, "bank:tick_3", -22)
E.s(B.viernes - 0.05, "ui:minimal/notification", -26)
E.s(B.jefa - 0.1, "bank:whoosh_2", -30)
E.s(B.c2, "bank:paper_2", -26)
for k, t in enumerate([B.entrar, B.pedido, B.tablero]):
    E.s(t - 0.06, "ui:minimal/check", -24)
E.s(B.cuarenta - 0.05, "bank:bubble_2", -27)
E.s(B.cuarenta + 0.05, "ui:minimal/badge", -24)
E.s(B.nuevas + 0.05, "bank:drip_1", -26)
generar(E, cuerpo, js, CSS, beats=B)
