# 07 · «Valentina volvió a dormir.» Mañana, en la cama, sonriendo.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("07_dormir")
B = Beats(val=E.w("Valentina"), volvio=E.w("volvió"), dormir=E.w("dormir."))
puntos = "".join(f'<circle cx="{60 + (k * 97) % 1000}" cy="{1000 + (k * 61) % 600}" r="9" fill="#f2b544" opacity=".55"/>' for k in range(26))
FONDO = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<defs><linearGradient id="dw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbe6cf"/><stop offset="1" stop-color="#f2c9a5"/></linearGradient>
<linearGradient id="dsk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a6d8f0"/><stop offset="1" stop-color="#ffe0b0"/></linearGradient>
<radialGradient id="dsol" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff3c4" stop-opacity=".9"/><stop offset="1" stop-color="#ffe39a" stop-opacity="0"/></radialGradient></defs>
<rect width="1080" height="1920" fill="url(#dw)"/>
<rect x="640" y="250" width="330" height="380" rx="18" fill="#9a6b52"/><rect x="658" y="268" width="294" height="344" rx="8" fill="url(#dsk)"/>
<circle cx="760" cy="420" r="110" fill="url(#dsol)"/><circle cx="760" cy="420" r="42" fill="#ffd66b"/>
<g fill="#fff" opacity=".9"><ellipse cx="880" cy="330" rx="44" ry="14"/><ellipse cx="906" cy="322" rx="26" ry="14"/></g>
<rect x="800" y="268" width="10" height="344" fill="#9a6b52"/><rect x="658" y="440" width="294" height="10" fill="#9a6b52"/>
<path d="M600 230 C650 226 680 230 700 236 C690 380 684 520 690 660 C664 666 630 664 600 660 Z" fill="#e88a5e"/>
<g id="drayos">{"".join(f'<path d="M{660 + k * 70} 300 L{180 + k * 150} 1500 L{250 + k * 150} 1500 L{700 + k * 70} 300Z" fill="#fff4cf" opacity=".16"/>' for k in range(4))}</g>
<g transform="translate(110 600)"><rect x="0" y="120" width="150" height="190" rx="12" fill="#b9784e"/><rect x="12" y="170" width="126" height="10" rx="5" fill="#8a5236"/>
<path d="M40 120 L60 40 L90 40 L110 120Z" fill="#2f8f8a"/><rect x="72" y="0" width="6" height="44" fill="#2a7c78"/>
<rect x="30" y="98" width="46" height="22" rx="5" fill="#3a2232"/><text x="53" y="114" text-anchor="middle" font-family="JBMono" font-size="13" fill="#f2b544">8:05</text></g>
<path d="M200 620 Q540 520 880 620 L900 1000 L180 1000Z" fill="#8a5236"/><path d="M230 640 Q540 556 850 640" stroke="#a96a48" stroke-width="12" fill="none" stroke-linecap="round"/>
<ellipse cx="540" cy="900" rx="300" ry="110" fill="#fff8ee"/><ellipse cx="540" cy="910" rx="300" ry="100" fill="none" stroke="#ead9c4" stroke-width="6"/>
</svg>'''
MANTA = f'''<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0">
<path d="M120 1010 C300 960 780 960 960 1010 L1040 1920 L40 1920 Z" fill="#2f8f8a"/>
<path d="M120 1010 C300 960 780 960 960 1010 L966 1060 C780 1016 300 1016 114 1060 Z" fill="#fff6e8"/>
<clipPath id="mc"><path d="M114 1060 C300 1016 780 1016 966 1060 L1040 1920 L40 1920 Z"/></clipPath>
<g clip-path="url(#mc)">{puntos}<path d="M300 1100 C340 1300 320 1500 360 1900 M760 1100 C730 1300 760 1500 720 1900" stroke="#277a76" stroke-width="10" fill="none" opacity=".6"/></g>
</svg>'''
ZZ = "".join(f'<div class="zz" id="zz{k}" style="font-size:{56 + k * 22}px">z</div>' for k in range(3))
cuerpo = f'''<div id="dorm" style="position:absolute;inset:0">{FONDO}
<div id="dv" style="position:absolute;left:330px;top:640px;width:420px">{valentina("sv", 420, boca="sonrisa", ojos="cerrados", gafas=False)}</div>
<div id="manta" style="position:absolute;inset:0">{MANTA}</div>
<svg viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0"><g transform="translate(690 868) rotate(-18)"><circle cx="0" cy="0" r="26" fill="none" stroke="#3a2232" stroke-width="4.5"/><circle cx="64" cy="0" r="26" fill="none" stroke="#3a2232" stroke-width="4.5"/><path d="M26 -2 Q32 -8 38 -2" stroke="#3a2232" stroke-width="4.5" fill="none"/></g></svg>
{ZZ}</div>'''
CSS = """
.zz { position:absolute; left:640px; top:700px; font-family:Jakarta; font-weight:800; color:#2a1f33; opacity:0; }
"""
js = r"""
Escena((M) => {
  M.tl.fromTo("#dorm", { scale: 1.0 }, { scale: 1.07, transformOrigin: "540px 860px", duration: DUR, ease: "sine.inOut" }, 0);
  M.tl.set("#sv-cabp", { rotation: -14, svgOrigin: "200 300" }, 0);
  M.tl.fromTo("#sv-cab", { y: 0 }, { y: 4, svgOrigin: "200 300", duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: 3 }, 0);
  M.tl.fromTo("#manta", { y: 0 }, { y: -6, duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: 3 }, 0);
  M.tl.fromTo("#drayos", { opacity: 0.6 }, { opacity: 1, duration: 1.2, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0);
  [0, 1, 2].forEach((k) => {
    const t = B.volvio - 0.2 + k * 0.38;
    M.tl.fromTo(`#zz${k}`, { opacity: 0, x: 0, y: 0, rotation: -10 }, { opacity: 0.85, x: 40 + k * 46, y: -90 - k * 70, rotation: 8, duration: 0.7, ease: "power2.out" }, t);
    M.tl.to(`#zz${k}`, { opacity: 0, y: -150 - k * 70, duration: 0.5, ease: "power1.in" }, Math.min(DUR - 0.5, t + 0.9));
  });
});
"""
E.s(B.volvio - 0.2, "ui:soft/sleep", -22)
generar(E, cuerpo, js, CSS, beats=B)
