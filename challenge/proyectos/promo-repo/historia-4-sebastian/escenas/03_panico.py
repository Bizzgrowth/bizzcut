# 03 · «Sebastián odia la cámara. Nunca ha editado un video.» Se esconde tras la laptop; dos globos de pensamiento.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import *  # noqa

E = Escena("03_panico")
B = Beats(odia=E.w("odia"), camara=E.w("cámara."), nunca=E.w("Nunca"), editado=E.w("editado"), video=E.w("video."), videof=E.w("video.", fin=True))

CAM = (f'<svg viewBox="0 0 200 160" width="200" height="160"><rect x="20" y="40" width="120" height="86" rx="18" fill="{C["navy"]}"/>'
       f'<path d="M140 70 L184 46 L184 120 L140 96Z" fill="{C["navy"]}"/><circle cx="80" cy="83" r="26" fill="#fff"/><circle cx="80" cy="83" r="15" fill="{C["turq"]}"/>'
       f'<rect x="36" y="28" width="34" height="16" rx="5" fill="{C["navy"]}"/><circle cx="118" cy="58" r="6" fill="{C["coral"]}"/>'
       f'<circle cx="100" cy="82" r="72" fill="none" stroke="{C["coral"]}" stroke-width="14"/><path d="M50 32 L150 132" stroke="{C["coral"]}" stroke-width="14" stroke-linecap="round"/></svg>')
EDIT = (f'<svg viewBox="0 0 220 160" width="220" height="160"><rect x="10" y="30" width="170" height="100" rx="12" fill="#24384a"/>'
        f'<rect x="22" y="44" width="62" height="30" rx="6" fill="{C["turq"]}"/><rect x="90" y="44" width="78" height="30" rx="6" fill="#7b5cd6"/>'
        f'<rect x="22" y="84" width="100" height="30" rx="6" fill="{C["ambar"]}"/><rect x="128" y="84" width="40" height="30" rx="6" fill="{C["coral"]}"/>'
        f'<rect x="104" y="26" width="5" height="108" fill="#ff4d4d"/>'
        f'<circle cx="182" cy="40" r="34" fill="{C["coral"]}"/><text x="182" y="56" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="48" fill="#fff">?</text></svg>')


def globo(gid, x, y, contenido, cola_x, cola_y):
    return (f'<div class="globo" id="{gid}" style="left:{x}px;top:{y}px">{contenido}'
            f'<i class="gc1" style="left:{cola_x}px;top:{cola_y}px"></i><i class="gc2" style="left:{cola_x + 26}px;top:{cola_y + 34}px"></i></div>')


cuerpo = (escena_oficina("of", "tarde", seb_boca="mueca")
          + globo("g1", 96, 300, CAM, 230, 220) + globo("g2", 80, 300, EDIT, 250, 220))
CSS = """
.globo { position:absolute; padding:26px 30px; border-radius:60px; background:#fff7ec; box-shadow:0 18px 44px rgba(10,26,38,.28); opacity:0; }
.globo i { position:absolute; border-radius:50%; background:#fff7ec; box-shadow:0 8px 20px rgba(10,26,38,.2); }
.gc1 { width:34px; height:34px; } .gc2 { width:20px; height:20px; }
"""

js = r"""
Escena((M) => {
  H_.camSet(M, "of", 1.03, -10, 20);
  H_.cam(M, "of", 0, DUR, 1.055, -10, 34, "sine.inOut");
  H_.relojFijo(M, "of-rj", 6.05);
  H_.vapor(M, "of-taza", DUR);
  H_.respira(M, "of-seb", DUR);
  M.tl.set("#of-seb-glow", { opacity: 0.55 }, 0);
  M.tl.set("#of-lap-glow", { opacity: 0.6 }, 0);
  H_.cejas(M, "of-seb", "preocupadas", 0);
  // «odia la cámara»: se hunde en la silla hasta asomar solo los ojos (la silla y la laptop no se mueven)
  M.tl.to("#of-sebw", { y: 175, duration: 0.45, ease: "power2.inOut" }, B.odia);
  M.tl.fromTo("#g1", { opacity: 0, scale: 0.6, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.8)", transformOrigin: "80% 100%", immediateRender: false }, B.camara - 0.1);
  M.tl.to(["#of-seb-ojos", "#of-seb-par"], { x: -8, duration: 0.2 }, B.camara);
  // «Nunca ha editado un video»: vuelve a subir, confundido
  M.tl.to("#g1", { opacity: 0, scale: 0.8, duration: 0.25, ease: "power2.in" }, B.nunca - 0.05);
  M.tl.to("#of-sebw", { y: 0, duration: 0.45, ease: "back.out(1.4)" }, B.nunca - 0.05);
  M.tl.to(["#of-seb-ojos", "#of-seb-par"], { x: 8, duration: 0.2 }, B.editado);
  H_.boca(M, "of-seb", "preocupada", B.nunca);
  H_.cejas(M, "of-seb", "arriba", B.editado);
  M.tl.fromTo("#g2", { opacity: 0, scale: 0.6, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.8)", transformOrigin: "80% 100%", immediateRender: false }, B.editado - 0.1);
  M.tl.to("#of-seb-cabp", { rotation: 8, svgOrigin: "200 300", duration: 0.35, ease: "power2.out" }, B.editado);
  H_.boca(M, "of-seb", "o", B.video);
  H_.parpadeos(M, "of-seb", 0.4, DUR);
});
"""
E.s(B.odia, "bank:swoosh_down_2", -28)
E.s(B.camara - 0.1, "bank:pop_soft_2", -24)
E.s(B.nunca - 0.05, "bank:swoosh_up_2", -29)
E.s(B.editado - 0.1, "bank:pop_soft_3", -24)
generar(E, cuerpo, js, CSS, beats=B)
