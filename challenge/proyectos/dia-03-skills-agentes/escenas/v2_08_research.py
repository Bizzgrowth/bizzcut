import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes")); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
# v2_08 · Que Claude haga un research y decida (8:31.5–9:12.4 del montaje, 40.9 s). Gráfica sobre su toma.
# A (0–25.5) el plan: Clawd investiga (leyes de Colombia, proyectos parecidos) → decide por ella → MVP ya desarrollado → mejoras.
# B (25.6–40.9) el prompt que le dicta, escrito a su ritmo; las fuentes se marcan como leídas cuando las nombra:
#    sus dudas abiertas (B1–B8) · sistemas de facturación que ya existen · leyes de Colombia (facturación electrónica, DIAN).
# Esquina de Dayanne: abajo izquierda (x ≤ 420, y ≥ 670 libre): Clawd va arriba a la izquierda y las tarjetas desde x 470.
from componentes import *  # noqa
from comun3 import *  # noqa

DUR = 40.9

S = 'fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"'


def ico(paths, px=60):
    return f'<svg width="{px}" height="{px}" viewBox="0 0 48 48"><g {S}>{paths}</g></svg>'


CHECK = ('<svg width="26" height="26" viewBox="0 0 30 30"><path d="M7 15.5l5.5 5.5L23.5 9" fill="none" stroke="#fff" stroke-width="4.4" '
         'stroke-linecap="round" stroke-linejoin="round"/></svg>')
FLECHA = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M8 15h13M16 9l6 6-6 6" fill="none" stroke="currentColor" stroke-width="3.4" '
          'stroke-linecap="round" stroke-linejoin="round"/></svg>')
I_LUPA = ico('<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/>')
I_LUPA_B = ('<svg width="60" height="60" viewBox="0 0 48 48"><g fill="none" stroke="#fff" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="20" cy="20" r="12"/><path d="M29 29l12 12"/></g></svg>')
I_DECIDE = ico('<path d="M24 42V26"/><path d="M24 26L12 12"/><path d="M24 26l12-14"/><path d="M12 12v6M12 12h6"/><path d="M36 12v6M36 12h-6"/>')
I_APP = ico('<rect x="5" y="9" width="38" height="30" rx="4"/><path d="M5 17h38"/><path d="M15 17v22"/><path d="M21 24h15M21 30h10"/>')
I_LOOP = ico('<path d="M38 20a15 15 0 0 0-27-5"/><path d="M10 9v7h7"/><path d="M10 28a15 15 0 0 0 27 5"/><path d="M38 39v-7h-7"/>')
I_RECIBO = ico('<path d="M12 6h24v36l-4-3-4 3-4-3-4 3-4-3-4 3z"/><path d="M18 15h12M18 21h12M18 27h7"/>')
I_LEY = ico('<path d="M24 8v32M15 40h18M9 14h30"/><path d="M9 14l-5 11h10z"/><path d="M39 14l-5 11h10z"/>')
I_DUDA = ico('<path d="M7 9h34v24H23l-9 7v-7H7z"/><path d="M20 17a4.5 4.5 0 0 1 8.6 1.6c0 3.2-4.6 3.2-4.6 6.4"/><path d="M24 29v.2"/>')

# ---------------- A · el plan en cuatro pasos (x 470–1830; Clawd arriba a la izquierda)
X0, W, G, Y0, H = 470, 310, 40, 252, 760


def colx(k, w=W, g=G):
    return X0 + k * (w + g)


def paso(k, ic, titulo, sub, cuerpo):
    return (f'<div class="fm-card p-c" id="pc{k}" style="left:{colx(k)}px"><span class="p-n">{k + 1}</span>'
            f'<span class="fm-ic">{ic}</span><b class="p-ti">{titulo}</b><span class="p-sub">{sub}</span>'
            f'<div class="p-bd">{cuerpo}</div></div>')


def fila(fid, texto, verde=True):
    return (f'<div class="p-row" id="{fid}"><span class="p-ok{"" if verde else " mo"}">{CHECK}</span>'
            f'<span>{texto}</span></div>')


MINI = ('<div class="p-mini" id="mini"><i class="ms"><em></em><em></em><em></em><em></em></i><div class="mm"><b></b>'
        '<div class="mk3"><i></i><i></i><i></i></div><div class="mbars"><i style="height:28%"></i><i style="height:55%"></i>'
        '<i style="height:40%"></i><i style="height:72%"></i><i style="height:60%"></i></div></div></div>')
PASOS = (paso(0, I_LUPA, "Investiga", "antes de construir",
              fila("r0a", "Leyes de Colombia") + fila("r0b", "Proyectos parecidos"))
         + paso(1, I_DECIDE, "Decide", "por mí",
                fila("r1a", "Estados") + fila("r1b", "Impuestos") + fila("r1c", "Pantallas"))
         + paso(2, I_APP, "Crea", "el proyecto", MINI + '<span class="p-mvp" id="mvp">MVP</span>')
         + paso(3, I_LOOP, "Mejora", "iteraciones",
                '<div class="p-vs">' + "".join(f'<span class="p-v" id="v{k}">v{k + 1}</span>' for k in range(3)) + '</div>'))
SLOTS = "".join(f'<div class="fm-slot p-sl" id="sl{k}" style="left:{colx(k)}px"><span>{k + 1}</span></div>' for k in range(4))
FLECHAS = "".join(f'<span class="p-ar" id="ar{k}" style="left:{colx(k + 1) - G / 2 - 26}px">{FLECHA}</span>' for k in range(3))

# ---------------- B · el prompt y las fuentes
SEG = ["Hazme un favor: con base en las preguntas que tú tienes, ",
       "haz un research de proyectos que ya existen de facturación ",
       "y de las leyes de Colombia sobre la facturación. ",
       "Necesito que te empapes de todo ese contexto y que tomes ",
       "las mejores decisiones para desarrollar este proyecto."]
PROMPT = (f'<div class="fm-card q-p" id="qp"><div class="q-h"><span class="q-cl">{clawd("qcl", 4)}</span><b>Claude Code</b>'
          f'<span class="q-bp">⏵⏵ bypass permissions on</span></div>'
          f'<div class="q-tx"><span class="q-g">❯</span> ' + "".join(f'<span class="tw" id="s{k}">{t}</span>' for k, t in enumerate(SEG))
          + '<span class="q-car" id="qcar"></span></div></div>')
FUENTES = [(I_DUDA, "Sus dudas", "B1 … B8, abiertas"),
           (I_RECIBO, "Sistemas que ya existen", "software de facturación"),
           (I_LEY, "Leyes de Colombia", "facturación<br/>electrónica · DIAN")]
FW, FG = 426, 41
fuentes = "".join(
    f'<div class="fm-card q-f" id="qf{k}" style="left:{X0 + k * (FW + FG)}px"><div class="q-fh"><span class="fm-ic">{ic}</span>'
    f'<span class="q-ok" id="qok{k}">{CHECK}</span></div><b class="q-ft">{t}</b><span class="q-fs">{s}</span>'
    f'<div class="q-bar"><i id="qb{k}"></i></div><span class="q-st" id="qst{k}"><em class="q-a">Leyendo…</em><em class="q-b">Leído</em></span></div>'
    for k, (ic, t, s) in enumerate(FUENTES))

CUERPO = f'''
  <div class="fm-head"><div class="fm-k">CLAUDE CODE</div>
    <div class="r-tw"><div class="fm-t r-t" id="t0">Tu <em>Claude</em></div><div class="fm-t r-t" id="t1">Un <em>research</em> primero</div>
    <div class="fm-t r-t" id="t2">El <em>prompt</em></div></div></div>
  {SLOTS}{PASOS}{FLECHAS}
  {PROMPT}{fuentes}
  <div class="c-w" id="cw"><div class="c-cl" id="ccl">{clawd("cl", 17)}<span class="c-lupa" id="lupa">{I_LUPA_B}</span></div>
    <div class="c-lb" id="clb"><b class="c-sp" id="csp">✻</b><span class="c-tw">
      <em id="l0">Investigando…</em><em id="l1">Decidiendo…</em><em id="l2">Desarrollando…</em><em id="l3">Mejorando…</em></span></div></div>
'''

CSS = r'''
.fm-head { position:absolute; left:96px; top:44px; }
.fm-k { display:inline-flex; align-items:center; padding:12px 26px; border-radius:999px; background:#ece8ff; color:#5b3fd9;
  font:800 26px var(--font); letter-spacing:.14em; white-space:nowrap; }
.r-tw { position:relative; height:104px; margin-top:16px; }
.r-t { position:absolute; left:0; top:0; }
.fm-t { font:800 100px var(--font); letter-spacing:-.035em; line-height:1.02; color:var(--ink); white-space:nowrap; }
.fm-t em { font-style:normal; color:#5b3fd9; }
#t1, #t2 { opacity:0; }
.fm-card { position:absolute; background:#fff; border:2px solid #ebe5da; border-radius:30px;
  box-shadow:0 2px 0 rgba(30,34,41,.03), 0 24px 46px -20px rgba(62,44,140,.22); }
.fm-ic { width:96px; height:96px; flex:none; border-radius:26px; background:#ece8ff; color:#5b3fd9; display:grid; place-items:center; }
.fm-ic svg { display:block; }
.fm-slot { position:absolute; border:3px dashed #dcd4c5; border-radius:30px; }
/* A · pasos */
.p-sl { top:Y0px; width:Wpx; height:Hpx; opacity:0; display:grid; place-items:center; }
.p-sl span { font:800 170px var(--font); color:#e6dfd1; }
.p-c { top:Y0px; width:Wpx; height:Hpx; padding:34px 28px; display:flex; flex-direction:column; align-items:flex-start; opacity:0; }
.p-n { position:absolute; right:26px; top:30px; width:58px; height:58px; border-radius:50%; background:#f3f0ff; color:#5b3fd9;
  display:grid; place-items:center; font:800 30px var(--font); }
.p-c .fm-ic { width:112px; height:112px; border-radius:30px; } .p-c .fm-ic svg { width:68px; height:68px; }
.p-ti { margin-top:28px; font:800 58px var(--font); letter-spacing:-.04em; line-height:1; }
.p-sub { margin-top:10px; font:700 30px var(--font); color:#6b6480; letter-spacing:-.01em; }
.p-bd { margin-top:auto; width:100%; display:flex; flex-direction:column; gap:14px; }
.p-row { display:flex; align-items:center; gap:14px; min-height:80px; padding:10px 14px; border-radius:20px;
  background:#f7f5fd; font:800 29px var(--font); letter-spacing:-.025em; line-height:1.08; color:#2c2545; opacity:0; }
.p-ok { width:42px; height:42px; flex:none; border-radius:50%; background:#3f8f6b; display:grid; place-items:center; }
.p-ok.mo { background:#5b3fd9; }
.p-ok svg { width:22px; height:22px; display:block; }
.p-mini { width:100%; height:170px; border-radius:16px; overflow:hidden; display:flex; border:2px solid #e8e3f6; opacity:0; }
.p-mini .ms { width:56px; background:linear-gradient(180deg,#2c3553,#28344a); display:flex; flex-direction:column; gap:9px; padding:14px 10px; }
.p-mini .ms em { display:block; height:8px; border-radius:4px; background:rgba(255,255,255,.22); }
.p-mini .ms em:first-child { width:20px; height:20px; border-radius:50%; background:#5b3fd9; }
.p-mini .mm { flex:1; background:#f6f4fe; padding:12px; display:flex; flex-direction:column; gap:10px; }
.p-mini .mm > b { display:block; width:60%; height:12px; border-radius:6px; background:#26213f; }
.mk3 { display:flex; gap:8px; } .mk3 i { flex:1; height:30px; border-radius:8px; background:#fff; border-top:3px solid #623fe5; }
.mbars { flex:1; display:flex; align-items:flex-end; gap:8px; padding:0 4px; }
.mbars i { flex:1; background:#5b3fd9; border-radius:4px 4px 0 0; opacity:.85; }
.p-mvp { align-self:center; margin-top:4px; padding:10px 34px; border-radius:18px; background:#5b3fd9; color:#fff; font:800 50px var(--font);
  letter-spacing:.02em; box-shadow:0 16px 28px -12px rgba(91,63,217,.6); opacity:0; }
.p-vs { display:flex; flex-direction:column; gap:14px; }
.p-v { height:74px; border-radius:20px; display:flex; align-items:center; padding-left:24px; font:800 38px var(--mono); color:#5b3fd9;
  background:#f3f0ff; opacity:0; }
.p-v:nth-child(2) { margin-left:22px; } .p-v:nth-child(3) { margin-left:44px; background:#5b3fd9; color:#fff; }
.p-ar { position:absolute; top:310px; width:52px; height:52px; border-radius:50%; background:#5b3fd9; color:#fff; display:grid; place-items:center;
  box-shadow:0 0 0 6px var(--ground); opacity:0; z-index:3; }
.p-ar svg { display:block; }
/* Clawd (columna izquierda, arriba: libre la esquina de Dayanne) */
.c-w { position:absolute; left:96px; top:300px; width:330px; display:flex; flex-direction:column; align-items:center; gap:40px; }
.c-cl { position:relative; } .c-cl .clawd { display:block; }
.c-lupa { position:absolute; right:-56px; bottom:-18px; width:96px; height:96px; border-radius:50%; background:#5b3fd9; display:grid; place-items:center;
  box-shadow:0 0 0 7px var(--ground), 0 12px 22px -8px rgba(91,63,217,.6); }
.c-lupa svg { display:block; }
.c-lb { display:flex; align-items:center; gap:12px; padding:12px 22px; border-radius:999px; background:#fff; border:2px solid #ebe5da;
  font:800 30px var(--font); color:#d77757; opacity:0; white-space:nowrap; box-shadow:0 14px 28px -18px rgba(62,44,140,.3); }
.c-sp { font:700 32px var(--mono); color:#d77757; display:inline-block; }
.c-tw { position:relative; display:inline-block; width:262px; height:40px; color:#3d3554; }
.c-tw em { position:absolute; left:0; top:0; font-style:normal; opacity:0; }
/* B · prompt + fuentes */
.q-p { left:X0px; top:244px; width:1360px; padding:26px 40px 34px; opacity:0; }
.q-h { display:flex; align-items:center; gap:14px; font:700 26px var(--ui); color:#3d3554; padding-bottom:16px; border-bottom:2px solid #f0ece4; }
.q-cl .clawd { display:block; }
.q-bp { margin-left:auto; font:600 22px var(--mono); color:#d6336c; }
.q-tx { margin-top:20px; font:500 35px var(--ui); line-height:1.42; color:#1e2229; min-height:200px; }
.q-g { color:#9a93a8; font-family:var(--mono); }
.q-car { display:inline-block; width:3px; height:38px; background:#5b3fd9; vertical-align:-7px; margin-left:2px; }
.q-f { top:620px; width:426px; height:388px; padding:30px 32px; display:flex; flex-direction:column; align-items:flex-start; opacity:0; }
.q-fh { width:100%; display:flex; justify-content:space-between; align-items:flex-start; }
.q-ok { width:58px; height:58px; border-radius:50%; background:#3f8f6b; display:grid; place-items:center; opacity:0;
  box-shadow:0 8px 18px -6px rgba(63,143,107,.55); }
.q-ok svg { width:30px; height:30px; display:block; }
.q-f .fm-ic { width:84px; height:84px; border-radius:24px; } .q-f .fm-ic svg { width:54px; height:54px; }
.q-ft { margin-top:20px; font:800 39px var(--font); letter-spacing:-.035em; line-height:1.05; }
.q-fs { margin-top:8px; font:700 27px var(--font); line-height:1.15; color:#6b6480; }
.q-bar { margin-top:auto; width:100%; height:12px; border-radius:6px; background:#efeaf9; overflow:hidden; }
.q-bar i { display:block; width:0%; height:100%; border-radius:6px; background:#5b3fd9; }
.q-st { position:relative; margin-top:14px; height:34px; width:100%; font:800 26px var(--font); }
.q-st em { position:absolute; left:0; top:0; font-style:normal; }
.q-a { color:#5b3fd9; } .q-b { color:#3f8f6b; opacity:0; }
'''
for k_, v_ in {"X0px": X0, "Y0px": Y0, "Wpx": W, "Hpx": H}.items():
    CSS = CSS.replace(k_, f"{v_}px")

escribir("v2_08_research", DUR, escena("s", 0, DUR, CUERPO + nota_desc("pdesc"), grafica=True), css_extra=CSS3 + CSS)
