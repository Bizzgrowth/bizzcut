# 08 · «Y esa noche suena el teléfono. «¡Abuelo, saliste en mi feed!» Arturo sonríe. Nunca tuvo que apretar ese botón.»
# El celular vibra sobre la mesa (plano cenital) → videollamada: Sofi le muestra el tutorial en su feed; él, en el recuadro
# de la esquina → la sala de noche: Arturo sonríe.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("08_sofi")
B = Beats(noche=E.w("noche"), suena=E.w("suena"), telefono=E.w("teléfono."), abuelo=E.w("«¡Abuelo,"), saliste=E.w("saliste"), feed=E.w("feed!»"),
          arturo=E.w("Arturo"), sonrie=E.w("sonríe."), nunca=E.w("Nunca"), apretar=E.w("apretar"), boton=E.w("botón."))
B["c1"] = round(round((B.abuelo - 0.15) * FPS) / FPS, 3)
B["c2"] = round(round((B.arturo - 0.15) * FPS) / FPS, 3)
LLAMADA = (f'<div class="ll"><div class="ll-av"><div style="position:absolute;left:-14px;top:6px;width:200px">{persona("lls", "sofi", 200, boca="feliz")}</div></div>'
           f'<b class="ll-n">Sofi</b><div class="ll-s">Videollamada…</div>'
           f'<div class="ll-bs"><span class="ll-b ll-no"><svg width="44" height="44" viewBox="0 0 44 44"><path d="M6 24c10-9 22-9 32 0l-4 6-6-3v-5c-4-1-8-1-12 0v5l-6 3z" fill="#fff"/></svg></span>'
           f'<span class="ll-b ll-si" id="ll-si"><svg width="44" height="44" viewBox="0 0 44 44"><rect x="5" y="13" width="24" height="18" rx="4" fill="#fff"/><path d="M31 19l9-5v16l-9-5z" fill="#fff"/></svg></span></div></div>')
MESA = f'''<div class="mundo" id="ms-m"><div class="set" id="ms">
 <div class="capa"><svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{DEFS_COMUNES}
  <defs><radialGradient id="ms-l" cx=".3" cy=".25" r=".9"><stop offset="0" stop-color="#ffd59a" stop-opacity=".5"/><stop offset="1" stop-color="#2a1408" stop-opacity=".55"/></radialGradient></defs>
  {''.join(f'<rect x="{k * 180 - 40}" y="0" width="178" height="1920" fill="{["#9a6238", "#a46a3e", "#94603a"][k % 3]}"/>' for k in range(8))}
  {''.join(f'<path d="M{k * 180 + 60} 0 C{k * 180 + 40} 600 {k * 180 + 90} 1200 {k * 180 + 60} 1920" stroke="#7d4e2c" stroke-width="3" fill="none" opacity=".5"/>' for k in range(7))}
  <g transform="translate(-120 120) rotate(-8)">{sombra(330, 470, 360, 30, .35)}<rect x="0" y="0" width="640" height="440" rx="26" fill="url(#g-alu)"/><rect x="0" y="420" width="640" height="20" rx="8" fill="#8f96a1"/></g>
  <g transform="translate(900 1420)">{sombra(10, 20, 110, 30, .35)}<circle r="100" fill="#2bb3a3"/><circle r="80" fill="#4a2a18"/><circle r="80" fill="none" stroke="#fff" stroke-width="7"/><path d="M96 -20 C150 -20 150 40 96 40" stroke="#2bb3a3" stroke-width="22" fill="none"/></g>
  <g transform="translate(180 1520) rotate(20)" fill="none" stroke="#5a3a24" stroke-width="9"><rect x="-120" y="-36" width="104" height="70" rx="26"/><rect x="16" y="-36" width="104" height="70" rx="26"/><path d="M-16 -8 Q0 -20 16 -8"/></g>
  <rect width="1080" height="1920" fill="url(#ms-l)"/>
  {''.join(f'<rect class="onda" x="{540 - 230 - 30}" y="{960 - 476 - 30}" width="{460 + 60}" height="{952 + 60}" rx="90" fill="none" stroke="#fff6d8" stroke-width="4" opacity="0" data-k="{k}"/>' for k in range(3))}
  {sombra(560, 1460, 250, 26, .45)}
 </svg></div>
 <div class="capa"><div id="ms-cel" style="position:absolute;left:310px;top:484px">{celular_frente("cl8", 460, LLAMADA, marco="#202026")}</div></div>
</div></div>'''
# videollamada: Sofi (en su cuarto, de noche) y Arturo en el recuadro
luces = "".join(f'<circle cx="{40 + k * 72}" cy="{300 + 34 * math.sin(k * 0.8)}" r="11" fill="{["#ffd27a", "#ff9fb2", "#9fe7da"][k % 3]}"/><circle cx="{40 + k * 72}" cy="{300 + 34 * math.sin(k * 0.8)}" r="30" fill="{["#ffd27a", "#ff9fb2", "#9fe7da"][k % 3]}" opacity=".22"/>' for k in range(15))
pdet, pdel = mano_sostiene("ms8", 600, 1000, 300, piel="#d79a70", piel_sh="#b87b52", manga="#3fb0a0")
FEED = (f'<div class="fd"><div class="fd-top"><b>Para ti</b><span>Siguiendo</span></div>{tutorial_mini("tm8", 120)}'
        f'<div class="fd-lado"><i class="fd-co"></i><i class="fd-ic"></i><i class="fd-ic"></i></div></div>')
VIDEO = f'''<div class="mundo" id="vl-m"><div class="set" id="vl">
 <div class="capa"><svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
  <defs><linearGradient id="vl-w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4c3f7a"/><stop offset="1" stop-color="#2f2858"/></linearGradient></defs>
  <rect width="1080" height="1920" fill="url(#vl-w)"/>
  <path d="M0 290 Q540 380 1080 290" stroke="#2a2340" stroke-width="3" fill="none"/>{luces}
  <g transform="translate(760 560) rotate(4)"><rect x="0" y="0" width="230" height="300" rx="8" fill="#f7b538"/><circle cx="115" cy="120" r="60" fill="#e8613c"/><rect x="30" y="220" width="170" height="20" rx="6" fill="#3b2a22" opacity=".6"/></g>
  <rect x="0" y="1300" width="1080" height="620" fill="#3a2f63"/>
 </svg></div>
 <div class="capa"><div style="position:absolute;left:40px;top:360px;width:860px">{persona("so", "sofi", 860, boca="risa")}</div></div>
 <div class="capa"><svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{pdet}</svg></div>
 <div class="capa"><div id="vl-cel" style="position:absolute;left:600px;top:1000px">{celular_frente("cs8", 300, FEED, marco="#202026")}</div></div>
 <div class="capa"><svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">{pdel}</svg></div>
</div>
 <div class="vc-top"><b>Sofi</b><span id="vc-t">00:00</span></div>
 <div class="vc-pip" id="vc-pip"><div style="position:absolute;left:-30px;top:20px;width:290px">{persona("pp8", "arturo", 290, boca="sonrisa")}</div></div>
 <div class="vc-bot"><span class="vc-b"></span><span class="vc-b"></span><span class="vc-b vc-rojo"></span></div>
</div>'''
SALA = sala("n", persona("na", "arturo", 520, boca="risa", cel=True, cel_caso="#2bb3a3"), hora="noche")
cuerpo = (f'<div class="vista" id="v-mesa">{MESA}</div><div class="vista" id="v-vid" style="opacity:0">{VIDEO}</div>'
          f'<div class="vista" id="v-sala" style="opacity:0">{SALA}</div>')
CSS = """
.ll { position:absolute; inset:0; background:linear-gradient(180deg,#3b3463,#1d1a33); font-family:var(--ui); color:#fff; text-align:center; }
.ll-av { position:relative; width:170px; height:170px; margin:150px auto 0; border-radius:50%; overflow:hidden; background:#5b4a8a; box-shadow:0 0 0 6px rgba(255,255,255,.2); }
.ll-n { display:block; font-size:54px; font-weight:700; margin-top:30px; }
.ll-s { font-size:24px; opacity:.75; margin-top:8px; }
.ll-bs { position:absolute; left:0; right:0; bottom:110px; display:flex; justify-content:space-around; }
.ll-b { width:110px; height:110px; border-radius:50%; display:grid; place-items:center; }
.ll-no { background:#ff3b30; } .ll-si { background:#34c759; }
.vc-top { position:absolute; left:0; right:0; top:0; height:230px; background:linear-gradient(180deg,rgba(0,0,0,.5),rgba(0,0,0,0)); display:flex; flex-direction:column; align-items:center; padding-top:70px; font-family:var(--ui); color:#fff; z-index:20; }
.vc-top b { font-size:44px; } .vc-top span { font-size:26px; opacity:.8; font-variant-numeric:tabular-nums; }
.vc-pip { position:absolute; left:676px; top:250px; width:220px; height:300px; border-radius:26px; overflow:hidden; background:linear-gradient(180deg,#d9a57a,#c48a63); box-shadow:0 0 0 5px rgba(255,255,255,.85), 0 16px 34px rgba(0,0,0,.35); z-index:21; }
.vc-bot { position:absolute; left:0; right:0; bottom:0; height:250px; display:flex; justify-content:center; gap:60px; align-items:center; background:linear-gradient(0deg,rgba(0,0,0,.55),rgba(0,0,0,0)); z-index:20; }
.vc-b { width:110px; height:110px; border-radius:50%; background:rgba(255,255,255,.22); } .vc-rojo { background:#ff3b30; }
.fd { position:absolute; inset:0; background:#000; }
.fd .tm { top:0; }
.fd-top { position:absolute; left:0; right:0; top:22px; display:flex; justify-content:center; gap:26px; font:700 20px var(--ui); color:#3b2a22; z-index:5; }
.fd-top span { opacity:.5; }
.fd-lado { position:absolute; right:12px; bottom:300px; display:flex; flex-direction:column; gap:22px; z-index:5; }
.fd-lado i { display:block; width:46px; height:46px; border-radius:50%; background:rgba(59,42,34,.25); }
.fd-lado .fd-co { background:#e8613c; clip-path:path('M23 42 C10 32 2 24 2 14 A10 10 0 0 1 23 10 A10 10 0 0 1 44 14 C44 24 36 32 23 42Z'); border-radius:0; }
"""
E.s(B.suena - 0.02, "bank:ring_2", -24)
E.s(B.suena + 0.55, "bank:ring_3", -26)
E.s(B.c1 - 0.05, "ui:organic/connect", -23)
E.s(B.saliste, "ui:organic/reaction", -27)
E.s(B.c2, "bank:whoosh_2", -31)
E.s(B.sonrie + 0.05, "bank:chime_4", -28)
generar(E, cuerpo, CSS, beats=B)
