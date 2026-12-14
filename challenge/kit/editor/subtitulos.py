#!/usr/bin/env python3
"""Capa de subtítulos animados para reels (HTML+GSAP → render.js --alfa → ProRes 4444 con alfa → se monta en mlt.Edicion).

Estilo (de referencias/edicion-profesional/investigacion.md; se ajusta con el análisis del reel de referencia):
- bloques de 1–3 palabras, pastilla clara con tinta oscura y sombra suave (nada de texto blanco con borde negro);
- la palabra que se está diciendo va en el color de acento (karaoke);
- entrada pop de 6 fotogramas (80 % → 112 % → 100 %, back.out), salida de 3 fotogramas;
- dentro de la zona segura común de TikTok/Reels/Shorts (ancho máx. 696 px centrado).

Uso:
    from subtitulos import capa
    capa("sub_prueba", palabras=[(0.30, 0.62, "Autoriza"), (0.62, 0.80, "en"), (0.80, 1.30, "Google")], dur=4, y=960)
    → kit/editor/capas/sub_prueba.html ; luego: node kit/herramientas/render.js kit/editor/capas sub_prueba.html sub_prueba.mov --alfa
"""
import html, json, os, sys
sys.path.insert(0, "/home/dikay/Documentos/bizzcut/challenge/kit/componentes")
from componentes import pagina  # noqa: E402

CAPAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "capas")
CORTE = {".", ",", "?", "!", ":", ";", "…"}


def bloques(palabras, max_pal=3, max_car=18, pausa=0.35):
    """Agrupa (t0, t1, palabra) en bloques legibles: corta por puntuación, por pausa larga o por largo."""
    out, cur = [], []
    for i, (t0, t1, w) in enumerate(palabras):
        if cur and (len(cur) >= max_pal or sum(len(x[2]) + 1 for x in cur) + len(w) > max_car or t0 - cur[-1][1] > pausa):
            out.append(cur); cur = []
        cur.append((t0, t1, w))
        if w and w[-1] in CORTE:
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def capa(nombre, palabras, dur, y=960, tam=78, acento="#d9653b", tinta="#1f1e1d", pastilla="#f6f3ec", ancho=1080, alto=1920):
    bl = bloques(palabras)
    cuerpo = "".join(
        f'<div class="sb" id="b{i}"><span class="sb-p">' + " ".join(f'<span class="sw" id="w{i}_{j}">{html.escape(w)}</span>' for j, (_, _, w) in enumerate(b))
        + '</span></div>' for i, b in enumerate(bl))
    datos = [[[round(t0, 3), round(t1, 3)] for t0, t1, _ in b] for b in bl]
    css = f"""
.sb {{ position: absolute; left: 0; right: 0; top: {y}px; display: flex; justify-content: center; transform: translateY(-50%); opacity: 0; }}
.sb-p {{ max-width: 696px; padding: 14px 30px 18px; border-radius: 26px; background: {pastilla}; color: {tinta};
  font-family: "Jakarta"; font-weight: 800; font-size: {tam}px; line-height: 1.08; letter-spacing: -0.02em; text-align: center;
  box-shadow: 0 10px 30px rgba(20, 15, 10, .28), 0 2px 6px rgba(20, 15, 10, .18); transform-origin: 50% 60%; }}
.sw {{ display: inline-block; }}
.sw.on {{ color: {acento}; }}
"""
    js = f"""Motor.iniciar("escena", (M) => {{
  const {{ tl }} = M;
  const B = {json.dumps(datos)};
  B.forEach((b, i) => {{
    const t0 = b[0][0], fin = (i + 1 < B.length) ? Math.min(B[i + 1][0][0], b[b.length - 1][1] + 0.6) : b[b.length - 1][1] + 0.6;
    tl.set("#b" + i, {{ opacity: 1 }}, t0);
    tl.fromTo("#b" + i + " .sb-p", {{ scale: 0.8 }}, {{ keyframes: [{{ scale: 1.12, duration: 0.1, ease: "power2.out" }}, {{ scale: 1, duration: 0.1, ease: "back.out(2)" }}] }}, t0);
    b.forEach((w, j) => {{
      tl.set("#w" + i + "_" + j, {{ attr: {{ class: "sw on" }} }}, w[0]);
      if (j + 1 < b.length) tl.set("#w" + i + "_" + j, {{ attr: {{ class: "sw" }} }}, b[j + 1][0]);
    }});
    tl.to("#b" + i, {{ opacity: 0, duration: 0.1 }}, fin - 0.1);
  }});
}}, {{ sonido: false }});
"""
    os.makedirs(CAPAS, exist_ok=True)
    ruta = os.path.join(CAPAS, nombre + ".html")
    open(ruta, "w").write(pagina("escena", dur, cuerpo, js, css, ancho, alto, alfa=True))
    return ruta


# ---------------------------------------------------------------- estilo "palabra clave" (medido en el reel de referencia)
def capa_clave(nombre, grupos, dur, y=1190, ancho_max=860, tam_clave=128, pildora=(), ancho=1080, alto=1920, adelanto=2 / 30):
    """Subtítulos de dos niveles, como el reel de referencia (referencias/edicion-pieza-2/analisis.md §1.4):
    - todo lo dicho sale en pantalla, en grupos de 1–4 palabras que se reemplazan enteros;
    - una PALABRA CLAVE grande, amarilla en degradado (#FED174→#EFB31B), Montserrat 800, sombra suave, sin contorno;
    - el resto en blanco, ~48 % del tamaño, apilado encima (antes de la clave) o debajo (después);
    - entra con pop + desenfoque en 3 fotogramas, `adelanto` antes de oírse la primera palabra; sale por corte al entrar el siguiente.
    grupos: [{"t0": s, "t1": s, "antes": "texto", "clave": "texto", "despues": "texto"}] (tiempos ya en la línea editada).
    pildora: [(t0, t1)] tramos con fondo cargado → pastilla oscura translúcida detrás del grupo."""
    def linea(txt, cls):
        return f'<div class="{cls}">{html.escape(txt)}</div>' if txt else ""
    # cada grupo puede traer su propia altura (g["y"], px del centro) según dónde está la persona en ese plano
    cuerpo = "".join(f'<div class="kg" id="g{i}" style="top:{round(g.get("y", y))}px"><div class="kg-in">{linea(g.get("antes"), "kg-s")}'
                     f'{linea(g["clave"], "kg-k")}{linea(g.get("despues"), "kg-s")}</div></div>' for i, g in enumerate(grupos))
    tiempos = []
    for i, g in enumerate(grupos):
        fin = grupos[i + 1]["t0"] - adelanto if i + 1 < len(grupos) else g["t1"] + 0.5
        fin = min(fin, g["t1"] + 0.6)
        con_pildora = g.get("pild", any(a <= g["t0"] < b for a, b in pildora))
        tiempos.append([round(g["t0"] - adelanto, 3), round(fin, 3), con_pildora])
    css = f"""
@font-face {{ font-family: "Montserrat"; src: url("fonts/montserrat-var.ttf"); font-weight: 100 900; }}
.kg {{ position: absolute; left: 0; right: 0; top: {y}px; display: flex; justify-content: center; transform: translateY(-50%); opacity: 0; }}
.kg-in {{ display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 10px 26px 14px; border-radius: 28px; max-width: {ancho_max + 60}px; }}
.kg-in.pild {{ background: rgba(12, 12, 14, .55); }}
.kg-k {{ font-family: "Montserrat"; font-weight: 800; font-size: {tam_clave}px; line-height: 1.0; letter-spacing: -0.025em; white-space: nowrap;
  background: linear-gradient(180deg, #FED174 0%, #F6C03C 55%, #EFB31B 100%); -webkit-background-clip: text; background-clip: text; color: transparent;
  filter: drop-shadow(0 3px 7px rgba(0, 0, 0, .55)); }}
.kg-s {{ font-family: "Montserrat"; font-weight: 600; font-size: {round(tam_clave * 0.48)}px; line-height: 1.05; color: #fff; white-space: nowrap;
  text-shadow: 0 2px 7px rgba(0, 0, 0, .6); }}
"""
    js = f"""Motor.iniciar("escena", (M) => {{
  const {{ tl }} = M;
  const T = {json.dumps(tiempos)};
  // la clave nunca pasa del ancho seguro: se reduce hasta caber
  document.querySelectorAll(".kg-k").forEach((k) => {{
    const w = k.getBoundingClientRect().width;
    if (w > {ancho_max}) k.style.fontSize = (parseFloat(getComputedStyle(k).fontSize) * {ancho_max} / w) + "px";
  }});
  T.forEach(([t0, t1, pild], i) => {{
    const g = "#g" + i, inner = g + " .kg-in";
    if (pild) document.querySelector(inner).classList.add("pild");
    tl.set(g, {{ opacity: 1 }}, t0);
    tl.fromTo(inner, {{ scale: 0.86, opacity: 0, filter: "blur(10px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.1, ease: "power3.out" }}, t0);
    tl.fromTo(g + " .kg-k", {{ scale: 0.92 }}, {{ keyframes: [{{ scale: 1.06, duration: 0.07, ease: "power2.out" }}, {{ scale: 1, duration: 0.09, ease: "back.out(2)" }}] }}, t0);
    tl.set(g, {{ opacity: 0 }}, t1);
  }});
}}, {{ sonido: false }});
"""
    os.makedirs(CAPAS, exist_ok=True)
    ruta = os.path.join(CAPAS, nombre + ".html")
    open(ruta, "w").write(pagina("escena", dur, cuerpo, js, css, ancho, alto, alfa=True))
    return ruta


# ---------------------------------------------------------------- palabra clave con posición por grupo (colocacion.py)
def capa_clave_libre(nombre, grupos, dur, ancho=1080, alto=1920, adelanto=2 / 30):
    """Como capa_clave, pero cada grupo trae su sitio, calculado con colocacion.colocar() según dónde está la persona:
    grupos: [{"t0", "t1", "antes", "clave", "despues", "x" (centro px), "y_clave" (borde sup. de la clave px),
              "alin" ("izq"|"der"|"centro": borde al que se pegan las palabras pequeñas), "tam_clave", "tam_peq",
              "h_peq", "ancho", "pildora" (bool)}]."""
    def linea(txt, cls, tam, lh):
        return f'<div class="{cls}" style="font-size:{tam}px;line-height:{lh}px">{html.escape(txt)}</div>' if txt else ""
    cuerpo, tiempos = "", []
    for i, g in enumerate(grupos):
        lh_k, lh_p = round(g["tam_clave"] * 1.0), round(g["h_peq"])
        top = g["y_clave"] - (lh_p if g.get("antes") else 0)
        al = {"izq": "flex-start", "der": "flex-end", "centro": "center"}[g["alin"]]
        ta = {"izq": "left", "der": "right", "centro": "center"}[g["alin"]]
        w = round(g["ancho"]) + 4
        cuerpo += (f'<div class="kg" id="g{i}" style="left:{g["x"] - w / 2:.0f}px;top:{top}px;width:{w}px">'
                   f'<div class="kg-in{" pild" if g.get("pildora") else ""}{" halo" if g.get("halo") else ""}" style="align-items:{al};text-align:{ta};transform-origin:50% 60%">'
                   f'{linea(g.get("antes"), "kg-s", g["tam_peq"], lh_p)}{linea(g["clave"], "kg-k", g["tam_clave"], lh_k)}'
                   f'{linea(g.get("despues"), "kg-s", g["tam_peq"], lh_p)}</div></div>')
        fin = grupos[i + 1]["t0"] - adelanto if i + 1 < len(grupos) else g["t1"] + 0.5
        fin = min(fin, g["t1"] + 0.6)
        tiempos.append([round(g["t0"] - adelanto, 3), round(fin, 3)])
    css = """
@font-face { font-family: "Montserrat"; src: url("fonts/montserrat-var.ttf"); font-weight: 100 900; }
.kg { position: absolute; opacity: 0; }
.kg-in { display: flex; flex-direction: column; gap: 0; }
.kg-in.pild { background: rgba(12, 12, 14, .58); border-radius: 28px; padding: 10px 26px 14px; margin: -10px -26px -14px; }
.kg-k { font-family: "Montserrat"; font-weight: 800; letter-spacing: -0.025em; white-space: nowrap;
  background: linear-gradient(180deg, #FED174 0%, #F6C03C 55%, #EFB31B 100%); -webkit-background-clip: text; background-clip: text; color: transparent;
  filter: drop-shadow(0 2px 2px rgba(0, 0, 0, .55)) drop-shadow(0 4px 12px rgba(0, 0, 0, .55)); padding: 0 4px; }
.kg-s { font-family: "Montserrat"; font-weight: 600; color: #fff; white-space: nowrap; text-shadow: 0 1px 2px rgba(0, 0, 0, .6), 0 2px 10px rgba(0, 0, 0, .6); padding: 0 4px; }
.kg-in.halo .kg-k { filter: drop-shadow(0 2px 2px rgba(0, 0, 0, .65)) drop-shadow(0 0 14px rgba(0, 0, 0, .8)) drop-shadow(0 0 28px rgba(0, 0, 0, .55)); }
.kg-in.halo .kg-s { text-shadow: 0 1px 2px rgba(0, 0, 0, .7), 0 0 12px rgba(0, 0, 0, .85), 0 0 24px rgba(0, 0, 0, .6); }
"""
    js = f"""Motor.iniciar("escena", (M) => {{
  const {{ tl }} = M;
  const T = {json.dumps(tiempos)};
  T.forEach(([t0, t1], i) => {{
    const g = "#g" + i, inner = g + " .kg-in";
    tl.set(g, {{ opacity: 1 }}, t0);
    tl.fromTo(inner, {{ scale: 0.86, opacity: 0, filter: "blur(10px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.1, ease: "power3.out" }}, t0);
    tl.fromTo(g + " .kg-k", {{ scale: 0.92 }}, {{ keyframes: [{{ scale: 1.06, duration: 0.07, ease: "power2.out" }}, {{ scale: 1, duration: 0.09, ease: "back.out(2)" }}] }}, t0);
    tl.set(g, {{ opacity: 0 }}, t1);
  }});
}}, {{ sonido: false }});
"""
    os.makedirs(CAPAS, exist_ok=True)
    ruta = os.path.join(CAPAS, nombre + ".html")
    open(ruta, "w").write(pagina("escena", dur, cuerpo, js, css, ancho, alto, alfa=True))
    return ruta
