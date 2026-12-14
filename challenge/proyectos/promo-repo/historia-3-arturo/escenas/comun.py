# Piezas compartidas de «El profe Arturo» (vertical 1080x1920, 30 fps).
# Tiempos: la voz (voz/palabras.json, tiempos de los WordBoundary de edge-tts, verificados con whisper) entra a LEAD s.
# Cada escena es un tramo [t0, t1) del tiempo global; dentro de la escena el tiempo empieza en 0.
# REGLA DE CÁMARA: todo lo que se toca (persona, mesa, laptop, celular, taza, frutero) vive en UNA capa (.set) y se mueve
# junto. Solo el cielo de la ventana tiene un parallax mínimo. Ningún mueble se anima solo.
import os, sys, json, math, re, html as H
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "..", "..", "kit", "componentes"))
from componentes import *  # noqa: E402,F401,F403
from componentes import pagina  # noqa: E402
from figuras import *  # noqa: E402,F401,F403
from pantallas import *  # noqa: E402,F401,F403

ANCHO, ALTO, FPS = 1080, 1920, 30
LEAD = 0.25
PROY = os.path.dirname(AQUI)
PAL = [dict(p) for p in json.load(open(os.path.join(PROY, "voz", "palabras.json"), encoding="utf-8"))]
for p in PAL:
    p["g0"], p["g1"] = p["t0"] + LEAD, p["t1"] + LEAD
FIN_VOZ = PAL[-1]["g1"]
TOTAL = round((FIN_VOZ + 2.4) * FPS) / FPS


def _n(s):
    return re.sub(r"[^\wáéíóúñü]", "", s.lower())


def idx(frase, desde=0):
    """Índice de la primera palabra de `frase` en el guion (a partir de `desde`)."""
    f = [_n(x) for x in frase.split()]
    for i in range(desde, len(PAL)):
        if [_n(PAL[i + k]["w"]) for k in range(len(f)) if i + k < len(PAL)] == f:
            return i
    raise ValueError("no está: " + frase)


def _corte(i):   # mitad de la pausa antes de la palabra i, en fotogramas exactos
    return round((PAL[i - 1]["g1"] + PAL[i]["g0"]) / 2 * FPS) / FPS


INICIOS = [("01_gancho", 0), ("02_barrio", "Fue contador"), ("03_dolor", "Pero aprieta"), ("04_celular", "Una tarde"),
           ("05_explica", "«Aquí anotas"), ("06_tutorial", "Y esa explicación"), ("07_vecinos", "Esa semana"),
           ("08_sofi", "Y esa noche"), ("09_tarjeta", "¿Sabes explicar")]
PLAN = {}
_b = [0 if f == 0 else _corte(idx(f)) for _, f in INICIOS] + [TOTAL]
for k, (nom, _) in enumerate(INICIOS):
    PLAN[nom] = (_b[k], _b[k + 1])


class Beats(dict):
    """dict con acceso por atributo (B.miedo)."""
    __getattr__ = dict.__getitem__


class Escena:
    """Tramo de una escena: tiempos locales de las palabras y colector de efectos de sonido."""
    def __init__(self, nombre):
        self.nombre = nombre
        self.t0, self.t1 = PLAN[nombre]
        self.dur = round((self.t1 - self.t0) * FPS) / FPS
        self.sfx = []

    def w(self, frase, desde_global=0.0, fin=False):
        """Tiempo LOCAL en que empieza (o termina, fin=True) la frase dicha."""
        i0 = next(i for i, p in enumerate(PAL) if p["g0"] >= max(desde_global, self.t0 - 0.05))
        i = idx(frase, i0)
        n = len(frase.split())
        return round((PAL[i + n - 1]["g1"] if fin else PAL[i]["g0"]) - self.t0, 3)

    def palabras(self):
        return [dict(w=p["w"], t0=round(p["g0"] - self.t0, 3), t1=round(p["g1"] - self.t0, 3))
                for p in PAL if self.t0 - 0.01 <= p["g0"] < self.t1]

    def s(self, t, fuente, db=-20.0, **kw):
        """Efecto de sonido en tiempo local. fuente: 'ui:<familia>/<nombre>' (cc0ui), 'bank:<nombre>' o 'cc0:<nombre>'."""
        self.sfx.append(dict(t=round(t, 3), f=fuente, db=db, **kw))


# ================================================================ subtítulos (mismo estilo que gustó en Valentina)
def trozos(palabras, max_chars=19, max_pal=4):
    """Agrupa palabras en trozos cortos (cortes en la puntuación)."""
    out, cur = [], []
    for p in palabras:
        txt = " ".join(x["w"] for x in cur + [p])
        if cur and (len(txt) > max_chars or len(cur) >= max_pal):
            out.append(cur); cur = []
        cur.append(p)
        if p["w"][-1] in ",.?!…»:":
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    return out


def subtitulos(esc, max_chars=19):
    """HTML de los subtítulos de la escena y su JSON (tiempos locales). Abajo (borde inferior en y 1400), dentro de x 72–900."""
    ts = trozos(esc.palabras(), max_chars)
    datos, html_ = [], ""
    for k, tr in enumerate(ts):
        t_in = max(0, tr[0]["t0"] - 0.08)
        sig = ts[k + 1][0]["t0"] - 0.08 if k + 1 < len(ts) else esc.dur
        t_out = min(sig, tr[-1]["t1"] + 0.45, esc.dur)
        spans = "".join(f'<span class="sw" id="sb{k}-{j}">{H.escape(p["w"])}</span> ' for j, p in enumerate(tr))
        html_ += f'<div class="sbt" id="sb{k}"><div class="sbp">{spans.strip()}</div></div>'
        datos.append(dict(i=t_in, o=t_out, w=[[p["t0"], p["t1"]] for p in tr], pegado=sig - t_out < 0.02))
    return f'<div class="subs">{html_}</div>', datos


CSS_COMUN = """
html, body { background: #f3d9b1; }
.mundo { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: hidden; }
.set { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 540px 900px; }
.capa { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
.vista { position: absolute; inset: 0; overflow: hidden; }
.subs { position: absolute; left: 72px; top: 1150px; width: 828px; height: 250px; z-index: 200; pointer-events: none; }
.sbt { position: absolute; left: 0; right: 0; bottom: 0; display: flex; justify-content: center; opacity: 0; }
.sbp { max-width: 800px; padding: 12px 26px 16px; border-radius: 28px; background: rgba(255, 248, 236, .96);
  box-shadow: 0 10px 30px rgba(60, 30, 10, .28), 0 0 0 2px rgba(59, 42, 34, .06);
  font: 800 58px/1.16 Jakarta, sans-serif; color: #3b2a22; text-align: center; letter-spacing: -.01em; }
.sw { display: inline-block; padding: 0 8px; margin: 0 -4px; border-radius: 14px; }
.txt { font-family: Jakarta, sans-serif; }
"""

PRELUDIO = r"""
// ---------- ayudas de la historia (tiempos locales) ----------
function Escena(fn, op = {}) {
  Motor.iniciar("escena", (M) => { fn(M); H_.init(M); H_.subs(M, SUBS); }, Object.assign({ sonido: false }, op));
}
const H_ = {
  // punto local (px sin escalar) de un elemento dentro de un contenedor escalado
  LP(sel, cont, ax = 0.5, ay = 0.5) {
    const c = document.querySelector(cont), e = document.querySelector(sel);
    if (!c || !e) throw new Error("LP: falta " + (c ? sel : cont));
    const rc = c.getBoundingClientRect(), re = e.getBoundingClientRect(), k = rc.width / c.offsetWidth;
    return { x: (re.left - rc.left + re.width * ax) / k, y: (re.top - rc.top + re.height * ay) / k };
  },
  respira(M, id, dur, amp = 1) {
    const n = Math.max(1, Math.floor(dur / 1.8));
    M.tl.fromTo(`#${id}-torso`, { scaleY: 1 }, { scaleY: 1 + 0.012 * amp, transformOrigin: "50% 100%", duration: 1.8, ease: "sine.inOut", yoyo: true, repeat: n }, 0);
    M.tl.fromTo(`#${id}-cab`, { rotation: -1.0 * amp, y: 0 }, { rotation: 1.2 * amp, y: 2.5 * amp, svgOrigin: "200 300", duration: 2.4, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor(dur / 2.4)) }, 0);
  },
  init(M) {   // párpados: escala desde su borde de arriba, con el nivel inicial de cada personaje
    document.querySelectorAll(".lid").forEach((l) => M.tl.set(l, { scaleY: +l.dataset.l || 0, transformOrigin: "50% 0%" }, 0));
  },
  parpadea(M, id, t, queda = null) {
    const l = document.querySelector(`#${id}-par .lid`); if (!l) return;
    const q = queda ?? (+l.dataset.l || 0);
    M.tl.to(`#${id}-par .lid`, { scaleY: 1, transformOrigin: "50% 0%", duration: 0.07, ease: "power1.in" }, t);
    M.tl.to(`#${id}-par .lid`, { scaleY: q, transformOrigin: "50% 0%", duration: 0.09, ease: "power1.out" }, t + 0.1);
  },
  parpadeos(M, id, t0, t1, extra = []) {
    for (let t = t0, k = 0; t < t1; k++, t += 2.3 + 1.3 * Math.abs(Math.sin(k * 1.9 + 0.7))) H_.parpadea(M, id, t);
    extra.forEach((t) => H_.parpadea(M, id, t));
  },
  parpados(M, id, nivel, t, d = 0.25) {   // ojos entrecerrados (0 abiertos … 1 cerrados)
    document.querySelectorAll(`#${id}-par .lid`).forEach((l) => { l.dataset.l = nivel; });
    M.tl.to(`#${id}-par .lid`, { scaleY: nivel, transformOrigin: "50% 0%", duration: d, ease: "power2.inOut" }, t);
  },
  boca(M, id, nombre, t) {
    BOCAS.forEach((b) => M.tl.set(`#${id}-m-${b}`, { opacity: b === nombre ? 1 : 0 }, t));
  },
  // habla: alterna bocas con ritmo determinista entre t0 y t1 y termina en `queda`
  habla(M, id, t0, t1, queda = "sonrisa") {
    const seq = ["abierta", "neutra", "o", "abierta", "sonrisa", "abierta", "o", "neutra"];
    let t = t0, k = 0;
    while (t < t1 - 0.06) { H_.boca(M, id, seq[k % seq.length], t); t += 0.09 + 0.07 * Math.abs(Math.sin(k * 2.3 + 1.1)); k++; }
    H_.boca(M, id, queda, t1);
  },
  // habla siguiendo las palabras reales: boca abierta en cada palabra, cerrada en las pausas
  hablaPal(M, id, pals, t0, t1, queda = "sonrisa") {
    pals.filter((p) => p.t0 >= t0 - 0.01 && p.t0 < t1).forEach((p) => {
      H_.habla(M, id, p.t0, Math.max(p.t0 + 0.1, p.t1 - 0.02), "neutra");
    });
    H_.boca(M, id, queda, t1);
  },
  cejas(M, id, t, { y = 0, rL = 0, rR = 0 } = {}, d = 0.25) {
    M.tl.to(`#${id}-cejaL`, { y, rotation: rL, svgOrigin: "164 168", duration: d, ease: "back.out(1.8)" }, t);
    M.tl.to(`#${id}-cejaR`, { y, rotation: rR, svgOrigin: "236 168", duration: d, ease: "back.out(1.8)" }, t);
  },
  cabeza(M, id, t, { r = 0, x = 0, y = 0 } = {}, d = 0.5, ease = "power2.inOut") {
    M.tl.to(`#${id}-cabp`, { rotation: r, x, y, svgOrigin: "200 310", duration: d, ease }, t);
  },
  asiente(M, id, t, n = 2, amp = 7) {
    for (let k = 0; k < n; k++) {
      M.tl.to(`#${id}-cabp`, { rotation: 0, y: amp, svgOrigin: "200 310", duration: 0.16, ease: "power2.out" }, t + k * 0.36);
      M.tl.to(`#${id}-cabp`, { y: 0, duration: 0.2, ease: "power2.inOut" }, t + k * 0.36 + 0.16);
    }
  },
  // cámara: mueve el .set completo (todo junto) y el cielo de la ventana apenas (parallax del fondo lejano)
  cam(M, rid, t, d, { s = 1, x = 0, y = 0 } = {}, ease = "power2.inOut") {
    M.tl.to(`#${rid}`, { scale: s, x, y, duration: d, ease }, t);
    const lej = document.querySelectorAll(`#${rid} .lejos`);
    if (lej.length) M.tl.to(lej, { x: -x * 0.06, y: -y * 0.06, duration: d, ease }, t);
  },
  setCam(M, rid, { s = 1, x = 0, y = 0 } = {}) {
    M.tl.set(`#${rid}`, { scale: s, x, y }, 0);
    const lej = document.querySelectorAll(`#${rid} .lejos`);
    if (lej.length) M.tl.set(lej, { x: -x * 0.06, y: -y * 0.06 }, 0);
  },
  // zoom de la UI dentro de una pantalla_v (punto fx, fy en px LÓGICOS), sin salirse nunca de la pantalla
  zoomPV(M, vid, t, d, s, fx, fy, ease = "power2.inOut", foco = null) {
    const el = document.getElementById(vid), W = el.offsetWidth, Hh = el.offsetHeight, k = 1.6875;
    const fxp = foco ? foco.x : W / 2, fyp = foco ? foco.y : Hh / 2;
    let x = fxp - fx * k * s, y = fyp - fy * k * s;
    x = Math.min(0, Math.max(W - W * s, x)); y = Math.min(0, Math.max(Hh - Hh * s, y));
    M.tl.to(`#${vid}-cam`, { scale: s, x, y, duration: d, ease }, t);
  },
  // hoja de cálculo: caja (en px de #hid-grid) de un rango "B2" o "B2:B7"
  caja(hid, rango) {
    const [a, b] = rango.split(":"), e1 = document.getElementById(`${hid}-${a}`), e2 = document.getElementById(`${hid}-${b || a}`);
    return { left: e1.offsetLeft - 1, top: e1.offsetTop - 1, width: e2.offsetLeft + e2.offsetWidth - e1.offsetLeft + 1, height: e2.offsetTop + e2.offsetHeight - e1.offsetTop + 1 };
  },
  sel(M, hid, rango, t, d = 0) {
    const c = H_.caja(hid, rango);
    if (d) M.tl.to(`#${hid}-sel`, { ...c, opacity: 1, duration: d, ease: "power2.out" }, t);
    else M.tl.set(`#${hid}-sel`, { ...c, opacity: 1 }, t);
    M.tl.set(`#${hid}-nb`, { innerHTML: rango.split(":")[0] }, t);
  },
  // centro de una celda en px LÓGICOS de la pantalla (para el cursor)
  pCelda(hid, celda, cont, ax = 0.5, ay = 0.5) { return H_.LP(`#${hid}-${celda}`, cont, ax, ay); },
  // corte limpio entre vistas (sin fundido) en el tiempo t
  corte(M, sale, entra, t) {
    M.tl.set(sale, { opacity: 0 }, t);
    M.tl.set(entra, { opacity: 1 }, t);
  },
  vapor(M, sel, dur) {
    M.tl.fromTo(`${sel} path`, { y: 4, opacity: 0.15 }, { y: -10, opacity: 0.6, duration: 1.5, stagger: 0.55, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor(dur / 1.5)) }, 0);
  },
  hojas(M, sel, dur) {   // la planta se mece un poco (se mueve de verdad)
    document.querySelectorAll(sel).forEach((h, k) => {
      M.tl.fromTo(h, { rotation: -1.5 }, { rotation: 1.8, svgOrigin: h.dataset.o || "0 0", duration: 2.2 + (k % 3) * 0.4, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.floor(dur / 2.2)) }, (k % 4) * 0.3);
    });
  },
  nubes(M, sel, dur) {
    M.tl.fromTo(sel, { x: 0 }, { x: 26, duration: dur, ease: "sine.inOut" }, 0);
  },
  // subtítulos: el trozo entra al decirse su primera palabra; la palabra actual se resalta
  subs(M, datos) {
    datos.forEach((d, k) => {
      const el = `#sb${k}`;
      M.tl.fromTo(el, { opacity: 0, y: 16, scale: 0.97 }, { opacity: 1, y: 0, scale: 1, duration: 0.16, ease: "power3.out", immediateRender: false }, d.i);
      if (d.pegado) M.tl.set(el, { opacity: 0 }, d.o);
      else M.tl.to(el, { opacity: 0, duration: 0.14, ease: "power1.in" }, d.o - 0.14);
      d.w.forEach(([a, b], j) => {
        const w = `#sb${k}-${j}`;
        const fin = j + 1 < d.w.length ? d.w[j + 1][0] : d.o;
        M.tl.set(w, { backgroundColor: "#e8613c", color: "#fff8ee" }, Math.max(d.i, a - 0.02));
        if (j + 1 < d.w.length) M.tl.set(w, { backgroundColor: "rgba(232,97,60,0)", color: "#3b2a22" }, fin - 0.02);
      });
    });
  },
};
"""


def generar(esc, cuerpo, css="", beats=None, subs=True, max_chars=19, extra_js=""):
    """Escribe <proyecto>/<nombre>.html (coreografía: escenas/<nombre>.js) y escenas/<nombre>.sfx.json."""
    sub_html, sub_datos = subtitulos(esc, max_chars) if subs else ("", [])
    js = open(os.path.join(AQUI, esc.nombre + ".js"), encoding="utf-8").read()
    pre = (PRELUDIO + f"\nconst BOCAS = {json.dumps(BOCAS)};\nconst B = {json.dumps(beats or {})};\nconst SUBS = {json.dumps(sub_datos)};\n"
           f"const DUR = {esc.dur};\nconst PALS = {json.dumps(esc.palabras(), ensure_ascii=False)};\n{extra_js}\n")
    html_ = f'<section id="s" class="clip scene" data-start="0" data-duration="{esc.dur}" data-track-index="0">{cuerpo}{sub_html}</section>'
    doc = pagina("escena", esc.dur, html_, pre + js, CSS_COMUN + CSS_PANTALLAS + css, ANCHO, ALTO)
    open(os.path.join(PROY, esc.nombre + ".html"), "w", encoding="utf-8").write(doc)
    json.dump(dict(t0=esc.t0, dur=esc.dur, sfx=esc.sfx), open(os.path.join(AQUI, esc.nombre + ".sfx.json"), "w"), indent=1)
    print(f"{esc.nombre}.html listo ({esc.dur} s · global {esc.t0:.2f}–{esc.t1:.2f})")


if __name__ == "__main__":
    for k, v in PLAN.items():
        print(k, v, round(v[1] - v[0], 2))
    print("TOTAL", TOTAL)
