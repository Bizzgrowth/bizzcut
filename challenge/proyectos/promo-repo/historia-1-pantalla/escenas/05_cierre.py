# 05 · Cierre (56,8–67,2 s): sin grabar pantalla, sin horas de edición, sin programas nuevos (se tachan) →
# «Tú solo hablas.» (la persona) → «Lo demás se arma solo.» (las pantallas se arman alrededor y la cara queda en la esquina).
# El lema va en tipografía grande en lugar de subtítulos (palabras 140–147).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

ICOS = [
    '<svg width="120" height="120" viewBox="0 0 48 48" fill="none" stroke="#cfd8ff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="8" width="38" height="26" rx="3.5"/><path d="M17 41h14M24 34v7"/><circle cx="34.5" cy="15.5" r="3.2" fill="#ff5b5b" stroke="none"/></svg>',
    '<svg width="120" height="120" viewBox="0 0 48 48" fill="none" stroke="#cfd8ff" stroke-width="2" stroke-linecap="round"><circle cx="24" cy="25" r="17"/><path d="M20 4h8M24 4v4"/><g id="c5-aguja"><path d="M24 25V13"/></g><path d="M24 25l7 5" opacity=".7"/></svg>',
    '<svg width="120" height="120" viewBox="0 0 48 48" fill="none" stroke="#cfd8ff" stroke-width="2" stroke-linecap="round"><rect x="5" y="7" width="38" height="34" rx="3.5"/><path d="M5 15h38M15 15v26"/><path d="M21 22h16M21 28h10M21 34h13"/><circle cx="10" cy="21" r="1.4" fill="#cfd8ff"/><circle cx="10" cy="27" r="1.4" fill="#cfd8ff"/><circle cx="10" cy="33" r="1.4" fill="#cfd8ff"/></svg>',
]
LABS = ["Grabar la pantalla", "Horas de edición", "Programas nuevos"]
cards = "".join(f'<div class="c5-card glass" id="c5c{i}" style="top:{340 + i * 250}px"><div class="c5-ico">{ICOS[i]}</div>'
                f'<div class="c5-lab"><span>{LABS[i]}</span><i class="c5-tacha" id="c5t{i}"></i></div></div>' for i in range(3))
PANT = "".join(f'<div class="c5-scr" id="c5s{i}"><img src="capturas_promo/{k}.jpg"></div>' for i, k in enumerate(["term", "code", "form", "web"]))
CAM = (f'<div class="c5-cam" id="c5-cam"><div class="cam-card" style="inset:0">{avatar("av5", 340)}</div></div>')
LEMA = ('<div class="c5-lema" id="c5-lema"><div class="c5-l1"><span class="lw" data-k="140">Tú</span> <span class="lw" data-k="141">solo</span> '
        '<span class="lw ac" data-k="142">hablas.</span></div><div class="c5-l2"><span class="lw" data-k="143">Lo</span> <span class="lw" data-k="144">demás</span> '
        '<span class="lw" data-k="145">se</span> <span class="lw" data-k="146">arma</span> <span class="lw ac" data-k="147">solo.</span></div></div>')
cuerpo = cards + f'<div class="c5-comp" id="c5-comp">{PANT}{CAM}<div class="c5-luz" id="c5-luz"></div></div>' + LEMA
CSS5 = """
.c5-card { position: absolute; left: 72px; width: 828px; height: 210px; border-radius: 30px; display: flex; align-items: center; gap: 34px; padding: 0 40px; opacity: 0; box-sizing: border-box; }
.c5-ico { width: 130px; height: 130px; flex: none; display: grid; place-items: center; border-radius: 26px; background: rgba(140,160,255,.08); }
.c5-lab { position: relative; font: 700 52px/1.1 var(--font); color: #f2f4fb; letter-spacing: -.01em; }
.c5-tacha { position: absolute; left: -8px; right: -8px; top: 52%; height: 6px; border-radius: 3px; background: #ff8a5c; box-shadow: 0 0 14px rgba(255,138,92,.8); transform-origin: 0 50%; transform: scaleX(0); }
.c5-comp { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
.c5-scr { position: absolute; left: 92px; top: 420px; width: 788px; height: 443px; border-radius: 20px; overflow: hidden; opacity: 0;
  box-shadow: 0 0 0 1px rgba(255,255,255,.16), 0 30px 70px rgba(0,0,0,.6); }
.c5-scr img { width: 100%; height: 100%; object-fit: cover; object-position: 0 0; display: block; }
.c5-cam { position: absolute; left: 316px; top: 360px; width: 340px; height: 410px; opacity: 0; transform-origin: 50% 50%; }
.c5-cam .cam-card { border-radius: 30px; }
.c5-luz { position: absolute; left: 92px; top: 420px; width: 788px; height: 443px; border-radius: 20px; overflow: hidden; opacity: 0; pointer-events: none;
  background: linear-gradient(105deg, transparent 30%, rgba(255,255,255,.45) 48%, transparent 66%); background-size: 260% 100%; mix-blend-mode: screen; }
.c5-lema { position: absolute; left: 72px; width: 828px; top: 1130px; text-align: center; font: 800 80px/1.08 var(--font); color: #fff; letter-spacing: -.02em;
  text-shadow: 0 4px 24px rgba(0,0,0,.6); }
.c5-l2 { margin-top: 14px; }
.lw { display: inline-block; opacity: 0; }
.lw.ac { color: #ffc46b; text-shadow: 0 0 30px rgba(255,170,90,.5), 0 4px 24px rgba(0,0,0,.6); }
"""
escribir_v("05_cierre", cuerpo, CSS5, excluir=set(range(140, 148)))
