# 04 · El montaje (42,4–56,8 s). Cada frase = una pantalla, alineada a su palabra exacta → el editor se arma solo:
# la cara pasa a la esquina, los silencios se cortan (ripple) y al reproducir cada pantalla entra a tiempo.
# Las miniaturas son fotogramas reales de nuestras propias escenas (capturas_promo/*.jpg).
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

CAPS = [("term", "abre la terminal"), ("code", "crea una página"), ("form", "pruébala"), ("web", "publícalo")]
# tarjetas del beat 1 (2x2)
cards = ""
for i, (k, lab) in enumerate(CAPS):
    x = 72 + (i % 2) * 438
    y = 330 + (i // 2) * 330
    cards += (f'<div class="m4-card" id="m4c{i}" style="left:{x}px;top:{y}px"><div class="m4-lab"><i></i>{lab}</div>'
              f'<div class="m4-img"><img src="capturas_promo/{k}.jpg"></div></div>')

# columnas de la línea de tiempo: habla (con su clip de pantalla) y silencios (se cortan)
COLS = [("s", 160, 0), ("g", 40, None), ("s", 160, 1), ("g", 36, None), ("s", 145, 2), ("g", 44, None), ("s", 147, 3)]
def barras(w, desde):
    out = []
    for j in range(0, w - 4, 6):
        v = ENV[min(len(ENV) - 1, int((desde + j / 6 * 0.066) * 30))]
        h = 6 + v * 58
        out.append(f'<i style="left:{j}px;height:{h:.0f}px;margin-top:{-h / 2:.0f}px"></i>')
    return "".join(out)

cols, t_voz = "", 23.0
for n, (tipo, w, cap) in enumerate(COLS):
    if tipo == "s":
        clip = (f'<div class="m4-clip" id="m4k{cap}"><img src="capturas_promo/{CAPS[cap][0]}.jpg"></div>'
                f'<div class="m4-mk" id="m4m{cap}"><b></b></div>')
        cols += (f'<div class="m4-col" id="m4col{n}" style="width:{w}px"><div class="m4-v2">{clip}</div>'
                 f'<div class="m4-v1"><div class="m4-v1c"></div></div><div class="m4-a1"><div class="m4-wave">{barras(w, t_voz)}</div></div></div>')
        t_voz += w / 6 * 0.066 + 0.4
    else:
        cols += (f'<div class="m4-col m4-gap" id="m4col{n}" style="width:{w}px"><div class="m4-v2"></div>'
                 f'<div class="m4-v1"><div class="m4-v1c"></div></div><div class="m4-a1"><div class="m4-sil"></div></div><i class="m4-cut l"></i><i class="m4-cut r"></i></div>')

ICO = {
    "v2": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#c9d3ff" stroke-width="1.6"><rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M9 20h6M12 16.5V20"/></svg>',
    "v1": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#c9d3ff" stroke-width="1.6" stroke-linejoin="round"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="M15.5 10.5l5-3v9l-5-3z"/></svg>',
    "a1": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#ffc08a" stroke-width="1.6" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0013 0M12 17.5V21"/></svg>',
}
regla = "".join(f'<i style="left:{x}px" class="{"lg" if x % 122 == 0 else ""}"></i>' for x in range(0, 740, 61))
TL = (f'<div class="m4-tl" id="m4-tl">'
      f'<div class="m4-ico" style="top:40px">{ICO["v2"]}</div><div class="m4-ico" style="top:130px">{ICO["v1"]}</div><div class="m4-ico" style="top:220px">{ICO["a1"]}</div>'
      f'<div class="m4-area"><div class="m4-regla" id="m4-regla">{regla}</div><div class="m4-row" id="m4-row">{cols}</div>'
      f'<div class="m4-ph" id="m4-ph"><b></b></div></div></div>')
PV = (f'<div class="m4-pv" id="m4-pv">'
      + "".join(f'<img class="m4-scr" id="m4s{i}" src="capturas_promo/{k}.jpg">' for i, (k, _) in enumerate(CAPS))
      + f'<div class="m4-cam" id="m4-cam"><div class="m4-camin">{avatar("av4", 300)}</div></div>'
      + '<div class="m4-flash" id="m4-flash"></div></div>')
cuerpo = PV + TL + cards
CSS4 = """
.m4-card { position: absolute; width: 390px; opacity: 0; z-index: 40; }
.m4-lab { display: inline-flex; align-items: center; gap: 10px; height: 44px; padding: 0 18px; border-radius: 22px; margin-bottom: 12px;
  font: 600 24px var(--mono); color: #fff3e6; border: 1.5px solid rgba(255,190,140,.7); background: rgba(255,150,90,.14); box-shadow: 0 0 18px rgba(255,140,80,.35); }
.m4-lab i { width: 10px; height: 10px; border-radius: 50%; background: #ffb070; box-shadow: 0 0 10px #ffb070; }
.m4-img { width: 390px; height: 219px; border-radius: 14px; overflow: hidden; box-shadow: 0 0 0 1px rgba(255,255,255,.14), 0 24px 50px rgba(0,0,0,.5); }
.m4-img img, .m4-clip img { width: 100%; height: 100%; object-fit: cover; object-position: 0 0; display: block; }
/* línea de tiempo */
.m4-tl { position: absolute; left: 72px; top: 560px; width: 828px; height: 310px; }
.m4-ico { position: absolute; left: 14px; width: 60px; height: 60px; border-radius: 16px; display: grid; place-items: center; opacity: 0;
  background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.08); }
.m4-area { position: absolute; left: 96px; top: 0; width: 732px; height: 310px; overflow: hidden; }
.m4-regla { position: absolute; left: 0; top: 0; right: 0; height: 26px; border-bottom: 1px solid rgba(255,255,255,.12); opacity: 0; }
.m4-regla i { position: absolute; bottom: 0; width: 1px; height: 8px; background: rgba(255,255,255,.3); }
.m4-regla i.lg { height: 16px; background: rgba(255,255,255,.5); }
.m4-row { position: absolute; left: 0; top: 34px; display: flex; height: 270px; }
.m4-col { position: relative; flex: none; height: 270px; }
.m4-v2 { position: absolute; left: 0; right: 0; top: 0; height: 80px; }
.m4-v1 { position: absolute; left: 0; right: 0; top: 90px; height: 80px; opacity: 0; }
.m4-a1 { position: absolute; left: 0; right: 0; top: 180px; height: 80px; opacity: 0; }
.m4-v1c { position: absolute; inset: 4px 1px; border-radius: 8px; background: linear-gradient(180deg, #3a4790, #2a3369);
  box-shadow: inset 0 0 0 1px rgba(160,180,255,.35); background-image: repeating-linear-gradient(90deg, rgba(255,255,255,.07) 0 2px, transparent 2px 46px), linear-gradient(180deg, #3a4790, #2a3369); }
.m4-gap .m4-v1c { opacity: .55; }
.m4-wave { position: absolute; inset: 4px 1px; border-radius: 8px; background: rgba(255,150,90,.10); box-shadow: inset 0 0 0 1px rgba(255,170,110,.35); overflow: hidden; }
.m4-wave i { position: absolute; top: 50%; width: 3px; border-radius: 2px; background: linear-gradient(#ffd29a, #ff8a5c); }
.m4-sil { position: absolute; inset: 4px 1px; border-radius: 8px; background: repeating-linear-gradient(90deg, rgba(255,170,110,.5) 0 3px, transparent 3px 8px) center / 100% 2px no-repeat; }
.m4-gap.rojo .m4-sil, .m4-gap.rojo .m4-v1c { background-color: rgba(255,80,80,.25); box-shadow: inset 0 0 0 1.5px rgba(255,95,95,.8); }
.m4-cut { position: absolute; top: -6px; bottom: 4px; width: 2px; background: #fff; box-shadow: 0 0 10px #fff; opacity: 0; }
.m4-cut.l { left: 0; } .m4-cut.r { right: 0; }
.m4-clip { position: absolute; left: 12px; right: 6px; top: 4px; bottom: 4px; border-radius: 8px; overflow: hidden; opacity: 0;
  box-shadow: 0 0 0 1.5px rgba(255,255,255,.55); }
.m4-clip.on { box-shadow: 0 0 0 3px #ffc46b, 0 0 18px rgba(255,180,90,.7); }
.m4-mk { position: absolute; left: 12px; top: 0; width: 2px; height: 262px; opacity: 0;
  background: repeating-linear-gradient(180deg, #ffc46b 0 6px, transparent 6px 11px); }
.m4-mk b { position: absolute; left: -7px; bottom: 58px; width: 16px; height: 16px; border-radius: 50% 50% 50% 0; transform: rotate(-45deg); background: #ffc46b; box-shadow: 0 0 12px #ffb070; }
.m4-ph { position: absolute; left: 0; top: 0; width: 3px; height: 310px; background: #ffc46b; box-shadow: 0 0 12px rgba(255,190,110,.9); opacity: 0; z-index: 5; }
.m4-ph b { position: absolute; left: -9px; top: 0; width: 21px; height: 18px; background: #ffc46b; clip-path: polygon(0 0, 100% 0, 100% 55%, 50% 100%, 0 55%); }
/* monitor de vista previa (16:9) */
.m4-pv { position: absolute; left: 72px; top: 300px; width: 828px; height: 466px; border-radius: 20px; overflow: hidden; opacity: 0; background: #0e1220;
  box-shadow: 0 0 0 1px rgba(255,255,255,.12), 0 30px 70px rgba(0,0,0,.55); }
.m4-scr { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 0 0; opacity: 0; }
.m4-cam { position: absolute; inset: 0; transform-origin: 100% 100%; background: radial-gradient(90% 80% at 50% 30%, #2a3454, #141a2b 70%); overflow: hidden; }
.m4-camin { position: absolute; left: 50%; bottom: -6px; transform: translateX(-50%); }
.m4-flash { position: absolute; inset: 0; background: #fff; opacity: 0; pointer-events: none; }
"""
escribir_v("04_montaje", cuerpo, CSS4)
