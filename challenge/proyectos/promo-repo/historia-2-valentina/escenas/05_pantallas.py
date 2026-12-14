# 05 · Sus palabras se vuelven pantallas: «instala el proyecto» → terminal, «abre la página» → navegador,
#      «llena el registro» → formulario. Todo en el segundo exacto en que lo dijo.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("05_pantallas")
B = Beats(palabras=E.w("palabras"), pantallas=E.w("pantallas"),
          q1=E.w("«instala"), q1f=E.w("proyecto»,", fin=True), n1=E.w("terminal"), esc1=E.w("escribió"), com1=E.w("comando."),
          q2=E.w("«abre"), q2f=E.w("página»,", fin=True), n2=E.w("navegador"), abrio=E.w("abrió."),
          q3=E.w("«llena"), q3f=E.w("registro»,", fin=True), n3=E.w("formulario"), lleno=E.w("llenó"), solo=E.w("solo."),
          todo=E.w("Todo,"), segundo=E.w("segundo"), exacto=E.w("exacto"), dijo=E.w("dijo."))
# línea de voz: de 90 a 890 px entre t=2.6 y t=15.6
WX0, WX1, WT0, WT1 = 92, 888, 2.6, 15.6
wx = lambda t: WX0 + (WX1 - WX0) * (t - WT0) / (WT1 - WT0)
B.update(m1=wx(B.q1), m2=wx(B.q2), m3=wx(B.q3), WX0=WX0, WX1=WX1, WT0=WT0, WT1=WT1)
SLOTS = [(215, 548), (540, 548), (865, 548)]   # centros de las ventanas pequeñas al final
B.update(slots=SLOTS)

LW, LH, K = 640, 362, 1.4375    # ventana lógica y su escala (920x520 px)
def ventana_v(vid, contenido):
    return (f'<div class="vw" id="{vid}"><div class="vw-in" style="width:{LW}px;height:{LH}px;transform:scale({K});">{contenido}</div></div>')

TERM = terminal("vt", usuario="valen", host="MacBook-Air", carpeta="~/mi-curso", fs=17, ultimo_acceso="Last login: Tue Nov 10 03:21:44 on ttys001")
PAG2 = (f'<div id="vn-p2" class="h" style="position:absolute;inset:0;background:#fffaf3;font-family:var(--ui)">'
        f'<div style="height:44px;display:flex;align-items:center;gap:10px;padding:0 22px;background:#fff;border-bottom:1px solid #f0e6da">'
        f'{favicon_letra("M", "#e0663f")}<b style="font-size:15px;color:#2a1f33">Mi Curso</b>'
        f'<span style="margin-left:auto;display:flex;gap:18px;font-size:12.5px;color:#6b5f66"><span>Clases</span><span>Tareas</span><span>Comunidad</span></span></div>'
        f'<div style="display:flex;gap:22px;padding:22px 26px">'
        f'<div style="flex:1"><div style="font-size:11.5px;font-weight:700;letter-spacing:.08em;color:#e0663f">CLASE 8</div>'
        f'<div style="font-size:24px;font-weight:700;color:#2a1f33;line-height:1.15;margin:6px 0 10px">Tu primera app,<br>paso a paso</div>'
        f'<div style="font-size:12.5px;color:#6b5f66;line-height:1.5">Instala el proyecto, ábrelo en el navegador y crea tu registro de alumnos.</div>'
        f'<div style="margin-top:14px;display:inline-block;padding:8px 16px;border-radius:9px;background:#2f8f8a;color:#fff;font-size:12.5px;font-weight:600">Empezar clase</div></div>'
        f'<div style="width:230px;height:150px;border-radius:12px;background:linear-gradient(135deg,#f2b544,#e0663f);position:relative;box-shadow:0 10px 24px rgba(224,102,63,.25)">'
        f'<div style="position:absolute;left:50%;top:50%;width:46px;height:46px;margin:-23px;border-radius:50%;background:rgba(255,255,255,.92);display:grid;place-items:center">'
        f'<svg width="16" height="18" viewBox="0 0 16 18"><path d="M2 1l13 8-13 8z" fill="#e0663f"/></svg></div></div></div></div>')
NAV = navegador("vn", "", navegador_inicio("vn-p1") + PAG2, pestanas=[("Nueva pestaña", None)], perfil="V", color_perfil="#2f8f8a")
FORM = formulario_web("rg", "Registro de alumnos", [("nombre", "Nombre", "Tu nombre", "Sofía Ramírez"), ("correo", "Correo", "tucorreo@ejemplo.com", "sofia@ejemplo.com")],
                      "Registrarme", exito=("¡Registro listo!", "Sofía ya está en la clase 8."), acento="47, 143, 138")
FPAG = f'<div style="position:absolute;inset:0;background:#f3f7f6;display:flex;justify-content:center;padding-top:14px">{FORM}</div>'
NAVF = navegador("vf", "mi-curso.app/registro", FPAG, pestanas=[("Registro · Mi Curso", favicon_letra("M", "#e0663f"))], perfil="V", color_perfil="#2f8f8a")

def burbuja(bid, l1, l2):
    return (f'<div class="bb" id="{bid}"><span class="bb-q">{l1}<br>{l2}</span><i></i></div>')

particulas = "".join(f'<i class="pt" id="pt{k}" style="left:{(k * 137) % 1080}px;top:{240 + (k * 251) % 1500}px;width:{4 + k % 4 * 2}px;height:{4 + k % 4 * 2}px;opacity:{0.25 + (k % 5) * 0.1}"></i>' for k in range(34))
barras = "".join(f'<i style="height:{max(4, 40 * abs(math.sin(k * 0.53) * math.sin(k * 0.17 + 1.3))):.0f}px"></i>' for k in range(100))
marcas = "".join(f'<div class="mk" id="mk{k}" style="left:{x:.0f}px"><b>{t}</b><i></i></div>' for k, (x, t) in enumerate([(B.m1, "instala"), (B.m2, "abre"), (B.m3, "llena")]))
lineas = "".join(f'<path id="ln{k}" d="M{m:.0f} 828 C{m:.0f} 760 {sx} 700 {sx} {sy + 78}" />' for k, (m, (sx, sy)) in enumerate(zip([B.m1, B.m2, B.m3], SLOTS)))
fantasmas = "".join(f'<div class="fx" id="fx{k}" style="left:{x}px;top:{y}px"><i></i><i></i><i></i></div>' for k, (x, y) in enumerate([(140, 430), (420, 330), (700, 450)]))
CAMFRAME = (f'<div id="cf" class="cf"><div class="cf-bg"></div><div id="cf-v" style="position:absolute;left:24px;top:18px;width:330px">{valentina("pv", 330, boca="sonrisa")}</div>'
            f'<div class="cf-rec"><i></i>REC</div></div>')
cuerpo = f'''<div id="fondo5" class="fondo5"><div class="gl g1"></div><div class="gl g2"></div><div class="gl g3"></div>{particulas}</div>
<div id="esc5" style="position:absolute;inset:0">
 {fantasmas}
 <svg class="lns" viewBox="0 0 1080 1920" width="1080" height="1920">{lineas}</svg>
 {ventana_v("w1", TERM)}{ventana_v("w2", NAV)}{ventana_v("w3", NAVF)}
 <div id="voz" class="voz"><div class="voz-b" id="voz-b">{barras}</div><div class="voz-pl" id="voz-pl"></div>{marcas}<span class="voz-t">tu voz</span></div>
 {CAMFRAME}
 {burbuja("bb1", "«instala", "el proyecto»")}{burbuja("bb2", "«abre", "la página»")}{burbuja("bb3", "«llena", "el registro»")}
</div>'''
CSS = f"""
.fondo5 {{ position:absolute; inset:0; background:linear-gradient(180deg,#1d1736 0%,#2c2150 45%,#3a2a5c 100%); overflow:hidden; }}
.gl {{ position:absolute; border-radius:50%; filter:blur(40px); }}
.g1 {{ left:-200px; top:300px; width:700px; height:700px; background:rgba(47,143,138,.35); }}
.g2 {{ left:520px; top:700px; width:760px; height:760px; background:rgba(224,102,63,.30); }}
.g3 {{ left:200px; top:1200px; width:600px; height:500px; background:rgba(242,181,68,.22); }}
.pt {{ position:absolute; border-radius:50%; background:#ffe3b0; box-shadow:0 0 10px #ffd28a; }}
.vw {{ position:absolute; left:80px; top:262px; width:920px; height:520px; border-radius:16px; overflow:hidden; background:#fff; transform-origin:50% 50%;
  box-shadow:0 0 0 1px rgba(255,255,255,.12), 0 30px 80px rgba(5,0,20,.55), 0 0 60px rgba(255,210,150,.18); opacity:0; }}
.vw-in {{ position:absolute; left:0; top:0; transform-origin:0 0; overflow:hidden; font-family:var(--ui); color:#1d1d1f; }}
.vw-in .mterm, .vw-in .navegador {{ position:absolute; inset:0; }}
.vw-in .wf {{ width:400px; padding:20px 26px 22px; }}
.vw-in .wf h3 {{ font-size:19px; }}
.vw-in .wf-l {{ margin:9px 0 5px; }}
.vw-in .wf-in {{ height:36px; }}
.vw-in .wf-btn {{ margin-top:16px; height:38px; }}
.voz {{ position:absolute; left:{WX0 - 20}px; top:832px; width:{WX1 - WX0 + 40}px; height:66px; border-radius:18px; background:rgba(255,246,232,.10);
  box-shadow:inset 0 0 0 1.5px rgba(255,246,232,.18); opacity:0; }}
.voz-b {{ position:absolute; left:20px; right:20px; top:0; bottom:0; display:flex; align-items:center; gap:3px; clip-path:inset(0 100% 0 0); }}
.voz-b i {{ flex:1; background:#ffe3b0; border-radius:2px; opacity:.75; }}
.voz-pl {{ position:absolute; left:20px; top:-6px; bottom:-6px; width:3px; border-radius:2px; background:#fff; box-shadow:0 0 12px #fff; }}
.voz-t {{ position:absolute; right:16px; top:-30px; font:800 20px Jakarta; color:rgba(255,246,232,.6); letter-spacing:.06em; text-transform:uppercase; }}
.mk {{ position:absolute; top:-4px; bottom:-4px; width:0; opacity:0; }}
.mk i {{ position:absolute; left:-2px; top:0; bottom:0; width:4px; border-radius:2px; background:#f2b544; box-shadow:0 0 14px #f2b544; }}
.mk b {{ position:absolute; left:50%; top:-34px; transform:translateX(-50%); font:800 21px Jakarta; color:#2a1f33; background:#f2b544; padding:2px 10px; border-radius:9px; white-space:nowrap; }}
.lns {{ position:absolute; left:0; top:0; fill:none; stroke:#f2b544; stroke-width:4; stroke-linecap:round; stroke-dasharray:420; stroke-dashoffset:420; opacity:.9; }}
.cf {{ position:absolute; left:350px; top:916px; width:380px; height:330px; border-radius:26px; overflow:hidden;
  box-shadow:0 0 0 5px #fff6e8, 0 24px 60px rgba(5,0,20,.5); }}
.cf-bg {{ position:absolute; inset:0; background:radial-gradient(90% 80% at 30% 30%, #6a5488, #3a2d50); }}
.cf-rec {{ position:absolute; left:16px; top:14px; display:flex; align-items:center; gap:8px; font:800 20px Jakarta; color:#fff; background:rgba(0,0,0,.35); padding:4px 12px; border-radius:10px; }}
.cf-rec i {{ width:12px; height:12px; border-radius:50%; background:#ff3b30; }}
.bb {{ position:absolute; left:76px; top:962px; padding:16px 22px; border-radius:24px; background:#fff6e8; box-shadow:0 14px 34px rgba(5,0,20,.4);
  font:800 34px/1.12 Jakarta; color:#2a1f33; opacity:0; transform-origin:100% 50%; }}
.bb i {{ position:absolute; right:-14px; top:44px; width:0; height:0; border-left:18px solid #fff6e8; border-top:12px solid transparent; border-bottom:12px solid transparent; }}
.bb-q {{ color:#c4502c; }}
.fx {{ position:absolute; width:240px; height:150px; border-radius:14px; border:3px solid rgba(255,227,176,.85); opacity:0; box-shadow:0 0 24px rgba(255,210,150,.5); }}
.fx i {{ display:block; height:10px; margin:16px 18px 0; border-radius:5px; background:rgba(255,227,176,.6); }}
.fx i:nth-child(2) {{ width:60%; }} .fx i:nth-child(3) {{ width:40%; }}
"""

js = r"""
Escena((M) => {
  const T = M.terminal("vt-tm");
  // ---------- fondo vivo ----------
  M.tl.fromTo("#esc5", { scale: 1.04 }, { scale: 1, transformOrigin: "540px 900px", duration: DUR, ease: "sine.inOut" }, 0);
  document.querySelectorAll(".pt").forEach((p, k) => {
    M.tl.fromTo(p, { y: 0 }, { y: -160 - (k % 5) * 40, x: ((k % 3) - 1) * 30, duration: DUR, ease: "none" }, 0);
  });
  M.tl.fromTo(".gl", { scale: 1 }, { scale: 1.15, duration: 4, yoyo: true, repeat: 4, ease: "sine.inOut", stagger: 1.1 }, 0);
  // ---------- su grabación ----------
  M.tl.fromTo("#cf", { opacity: 0, scale: 0.85, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.5, ease: "back.out(1.5)" }, 0.0);
  H_.respira(M, "pv", DUR);
  H_.parpadeos(M, "pv", 1.0, DUR);
  // «sus palabras se volvieron pantallas»: tres siluetas de ventana nacen de ella
  [0, 1, 2].forEach((k) => {
    const t = B.palabras + k * 0.22;
    M.tl.fromTo(`#fx${k}`, { opacity: 0, scale: 0.3, y: 520 - k * 60, x: 400 - [140, 420, 700][k] }, { opacity: 1, scale: 1, y: 0, x: 0, duration: 0.7, ease: "power3.out" }, t);
    M.tl.to(`#fx${k}`, { opacity: 0, scale: 1.15, duration: 0.35, ease: "power2.in" }, B.pantallas + 0.6 + k * 0.08);
  });
  H_.habla(M, "pv", B.palabras - 0.1, B.pantallas + 0.4, "sonrisa");
  // la línea de voz
  M.tl.fromTo("#voz", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, B.WT0 - 0.35);
  const sp = (t) => (t - B.WT0) / (B.WT1 - B.WT0);
  M.tl.fromTo("#voz-b", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: B.WT1 - B.WT0, ease: "none" }, B.WT0);
  M.tl.fromTo("#voz-pl", { x: 0 }, { x: B.WX1 - B.WX0, duration: B.WT1 - B.WT0, ease: "none" }, B.WT0);
  M.tl.to("#voz-pl", { opacity: 0, duration: 0.3 }, B.WT1);

  // ---------- un beat por frase citada ----------
  const beat = (k, q, qf, n, bb, win) => {
    // ella lo dice: burbuja y boca
    M.tl.fromTo(bb, { opacity: 0, scale: 0.6, x: 40 }, { opacity: 1, scale: 1, x: 0, duration: 0.35, ease: "back.out(2)" }, q - 0.08);
    H_.habla(M, "pv", q - 0.05, qf + 0.05, "sonrisa");
    M.tl.fromTo(`#mk${k}`, { opacity: 0, scaleY: 0.2 }, { opacity: 1, scaleY: 1, transformOrigin: "50% 100%", duration: 0.3, ease: "back.out(2)" }, q);
    // la burbuja vuela y se vuelve la ventana, en la palabra que la nombra
    M.tl.to(bb, { opacity: 0, scale: 0.5, y: -380, x: 260, duration: 0.32, ease: "power2.in" }, n - 0.32);
    M.tl.fromTo(win, { opacity: 0, scale: 0.18, x: -300, y: 420, rotation: -8 }, { opacity: 1, scale: 1, x: 0, y: 0, rotation: 0, duration: 0.55, ease: "back.out(1.3)" }, n - 0.1);
  };
  const aSlot = (win, k, t) => {
    const [sx, sy] = B.slots[k];
    M.tl.to(win, { scale: 0.28, x: sx - 540, y: sy - 522, rotation: [-3, 2, -2][k], duration: 0.55, ease: "power3.inOut" }, t);
  };
  // 1 · terminal
  beat(0, B.q1, B.q1f, B.n1, "#bb1", "#w1");
  const r1 = T.ejecutar("npm install", [
    "", { texto: "added 214 packages, and audited 215 packages in 3s", pausa: 0.08 }, "",
    "38 packages are looking for funding", "  run `npm fund` for details", "",
    { texto: "found 0 vulnerabilities", cls: "ok b", pausa: 0.15 }], B.esc1 - 0.1, { velocidad: 0.045, gap: 0.05, espera: 0.12 });
  aSlot("#w1", 0, B.q2 - 0.35);
  // 2 · navegador
  beat(1, B.q2, B.q2f, B.n2, "#bb2", "#w2");
  const r2 = M.navegar("vn", B.abrio - 0.62, "mi-curso.app/clase-8", { sale: "#vn-p1", entra: "#vn-p2", titulo: "Clase 8 · Mi Curso",
    favicon: '<span style="width:16px;height:16px;border-radius:50%;background:#e0663f;color:#fff;font:700 10px var(--ui);display:grid;place-items:center">M</span>',
    espera: 0.14, pegar: true, pausa: 0.12, carga: 0.5, cambio: 0.6, cursor: false });
  aSlot("#w2", 1, B.q3 - 0.35);
  // 3 · formulario
  beat(2, B.q3, B.q3f, B.n3, "#bb3", "#w3");
  const f1 = M.campo("#rg-nombre", B.lleno - 0.25, { espera: 0.05, paso: 0.025, cursor: false });
  const f2 = M.campo("#rg-correo", f1 + 0.08, { espera: 0.05, paso: 0.02, cursor: false });
  M.desenfocar(f2 + 0.1);
  const ok = M.enviar("rg", f2 + 0.12, { espera: 0.35 });
  aSlot("#w3", 2, B.todo + 0.1);
  // ---------- «Todo, en el segundo exacto en que lo dijo» ----------
  M.tl.to("#esc5", { y: 40, duration: 1.2, ease: "power2.inOut" }, B.todo);
  [0, 1, 2].forEach((k) => {
    const t = B.segundo - 0.1 + k * 0.32;
    M.tl.to(`#ln${k}`, { strokeDashoffset: 0, duration: 0.45, ease: "power2.out" }, t);
    M.tl.fromTo(`#mk${k} i`, { scaleY: 1 }, { scaleY: 1.5, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }, t + 0.35);
    M.tl.to(`#w${k + 1}`, { boxShadow: "0 0 0 4px #f2b544, 0 20px 60px rgba(5,0,20,.55), 0 0 60px rgba(242,181,68,.6)", duration: 0.2 }, t + 0.38);
  });
  H_.boca(M, "pv", "feliz", B.todo);
  window.__B = { r1: r1.enter, nav: r2, ok };
});
"""
# sonido
E.s(B.palabras, "bank:swell_1", -28)
for k in range(3):
    E.s(B.pantallas + 0.6 + k * 0.08, "bank:pop_soft_%d" % (k + 1), -27)
for q, n in [(B.q1, B.n1), (B.q2, B.n2), (B.q3, B.n3)]:
    E.s(q - 0.05, "ui:soft/mention", -24)
    E.s(n - 0.12, "bank:swoosh_up_1", -25)
    E.s(n + 0.35, "bank:reveal_2", -26)
E.s(B.esc1 - 0.05, "cc0:typing_bed", -27, dur=0.75)
E.s(B.esc1 + 0.75, "cc0:key_3", -22)
E.s(B.abrio - 0.48, "cc0:key_2", -24)
E.s(B.abrio - 0.3, "cc0:key_3", -22)
E.s(B.lleno - 0.2, "cc0:typing_bed", -28, dur=0.75, desde=4.0)
E.s(B.solo + 0.25, "ui:soft/success", -20)
for k in range(3):
    E.s(B.segundo + 0.25 + k * 0.32, "bank:chime_%d" % (k + 1), -27)
generar(E, cuerpo, js, CSS, beats=B)
