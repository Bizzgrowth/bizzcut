# 10 · Reto del Día 4 (tu pedido de siempre → las 5 piezas → CLAUDE.md, #Día4) → mañana: Día 5 · Orquestación de agentes
# en paralelo, con cuatro Clawd trabajando a la vez, cada uno en lo suyo. Mismo estilo que la 09 del Día 3.
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa

DUR = 12.0
FLECHA = ('<svg width="64" height="34" viewBox="0 0 70 36"><path d="M4 18H58M46 6l14 12-14 12" fill="none" stroke="#d9653b" '
          'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
# globo de chat (trazo plano, como los codicons)
PEDIDO = ('<svg width="60" height="60" viewBox="0 0 48 48"><path d="M8 10h32a3 3 0 0 1 3 3v18a3 3 0 0 1-3 3H22l-9 7v-7H8a3 3 0 0 1-3-3V13a3 3 0 0 1 3-3z" '
          'fill="#fff" stroke="#e2a535" stroke-width="3.2" stroke-linejoin="round"/>'
          '<path d="M14 19h20M14 25h12" stroke="#e2a535" stroke-width="3" stroke-linecap="round"/></svg>')
# las 5 piezas: cinco barras con los colores de las escenas 03/05 (Rol, Contexto, Tarea, Formato, Límites)
COLORES = ["#d9653b", "#3f8f6b", "#7a5aa6", "#2b7a8c", "#5a6270"]
PIEZAS = ('<svg width="60" height="60" viewBox="0 0 48 48"><rect x="5" y="4" width="38" height="40" rx="5" fill="#fff" stroke="#ddd5c6" stroke-width="2.4"/>'
          + "".join(f'<rect x="11" y="{10 + k * 6.4:.1f}" width="{w}" height="3.6" rx="1.8" fill="{c}"/>'
                    for k, (c, w) in enumerate(zip(COLORES, [24, 20, 26, 18, 22])))
          + '</svg>')


def tile(i, icono, txt, sub, mono=False):
    cls = " mono" if mono else ""
    return (f'<div class="r4-t" id="r4-t{i}"><span class="r4-ic">{icono}</span>'
            f'<div class="r4-tx"><b class="{cls.strip()}">{txt}</b><span class="r4-sub">{sub}</span></div></div>')


# ---- adelanto del Día 5: cuatro Clawd, cada uno en su tarjeta con su barra de avance
ICONOS_AG = ["search", "file-code", "files", "terminal"]
CHECK = ('<svg width="42" height="42" viewBox="0 0 34 34"><circle cx="17" cy="17" r="16" fill="#3f8f6b"/>'
         '<path d="M10 17.5l4.6 4.6L24.5 12" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
agentes = "".join(
    f'<div class="r4-ag" id="r4-ag{k}"><div class="r4-acl" id="r4-acl{k}">{clawd(f"ca{k}", 11)}</div>'
    f'<div class="r4-ac" id="r4-ac{k}"><span class="r4-aic">{ci(ic)}</span>'
    f'<div class="r4-bar"><i id="r4-bf{k}"></i></div><span class="r4-ok" id="r4-ok{k}">{CHECK}</span></div></div>'
    for k, ic in enumerate(ICONOS_AG))

cuerpo = escena("s10", 0, DUR, f'''
  <div class="layer" id="s10-a" style="gap:64px">
    <div class="kicker" id="s10-k">RETO DEL DÍA 4</div>
    <div class="r4-fila">
      {tile(0, PEDIDO, "Tu pedido", "lo que pides seguido")}
      <div class="r4-sg" id="r4-s0">{FLECHA}</div>
      {tile(1, PIEZAS, "5 piezas", "pedido completo")}
      <div class="r4-sg" id="r4-s1">{FLECHA}</div>
      {tile(2, f'<span style="color:#3f8f6b">{ci("file-code")}</span>', "CLAUDE.md", "tu contexto", mono=True)}
    </div>
    <div class="r4-hash"><div class="big accent" id="s10-h">#Día4</div><div class="r4-cl" id="s10-cw">{clawd("ck10", 11)}</div></div>
  </div>
  <div class="layer" id="s10-b" style="gap:26px">
    <div class="kicker ghostk" id="s10-bk">MAÑANA</div>
    <div class="big" id="s10-l1" style="font-size:150px;line-height:1">Día 5</div>
    <div class="sub r4-l2" id="s10-l2">Orquestación de <span class="accent">agentes en paralelo</span></div>
    <div class="r4-equipo">{agentes}</div>
  </div>''', grafica=True)

CSS = """
.r4-fila { display: flex; align-items: center; gap: 28px; position: relative; z-index: 2; }   /* Clawd cae por detrás de las tarjetas */
.r4-t { display: flex; align-items: center; gap: 22px; padding: 30px 42px; border-radius: 28px; background: #fff; border: 2px solid var(--line);
  box-shadow: 0 10px 30px rgba(60, 45, 30, .06); }
.r4-tx { display: flex; flex-direction: column; gap: 6px; }
.r4-tx b { font-size: 50px; font-weight: 800; letter-spacing: -.02em; line-height: 1.05; white-space: nowrap; }
.r4-tx b.mono { font-family: "DejaVu Sans Mono", Menlo, monospace; font-size: 44px; letter-spacing: -.01em; }
.r4-sub { font-size: 24px; font-weight: 600; color: #7a7468; white-space: nowrap; }
.r4-ic { display: grid; place-items: center; }
.r4-ic .ci { font-size: 58px; }
.r4-ic svg { display: block; }
.r4-sg { display: grid; place-items: center; }
.r4-hash { position: relative; z-index: 1; display: flex; align-items: flex-end; gap: 40px; margin-left: 161px; }   /* compensa a Clawd: "#Día4" queda centrado */
.r4-hash .big { font-size: 130px; line-height: 1; }
.r4-cl { margin-bottom: 8px; }
.r4-l2 { font-size: 60px; font-weight: 800; letter-spacing: -.02em; }
.r4-equipo { display: flex; gap: 40px; margin-top: 64px; }
.r4-ag { display: flex; flex-direction: column; align-items: center; }
.r4-acl .clawd { display: block; }
.r4-ac { position: relative; display: flex; align-items: center; gap: 18px; width: 360px; padding: 30px 32px; border-radius: 24px; background: #fff;
  border: 2px solid var(--line); box-shadow: 0 10px 30px rgba(60, 45, 30, .06); }
.r4-aic { display: grid; place-items: center; color: #d9653b; }
.r4-aic .ci { font-size: 48px; }
.r4-bar { flex: 1; height: 20px; border-radius: 10px; background: #efe9de; overflow: hidden; }
.r4-bar i { display: block; width: 100%; height: 100%; border-radius: 10px; background: #d9653b; transform-origin: 0 50%; transform: scaleX(0); }
.r4-ok { position: absolute; right: -16px; top: -16px; display: grid; place-items: center; border-radius: 50%; box-shadow: 0 0 0 4px #f6f3ec; }
.r4-ok svg { display: block; }
"""
escribir("10_reto_dia5", DUR, cuerpo, css_extra=CSS)
