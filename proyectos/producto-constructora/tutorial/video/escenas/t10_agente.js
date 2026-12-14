const DUR = 6.3667;
const PAL = [[0.1, 0.3, "atiende"], [0.3, 0.44, "a"], [0.44, 0.64, "los"], [0.64, 1.02, "clientes,"], [1.1, 1.26, "le"], [1.26, 1.52, "pedimos"], [1.52, 1.74, "a"], [1.74, 1.94, "Claude"], [1.94, 2.1, "que"], [2.1, 2.32, "le"], [2.32, 2.6, "escriba"], [2.6, 2.86, "qué"], [2.86, 3.14, "datos"], [3.14, 3.52, "pedir,"], [3.84, 3.96, "en"], [3.96, 4.08, "qué"], [4.08, 4.36, "zonas"], [4.36, 4.9, "trabajas"], [4.9, 5.1, "y"], [5.1, 5.4, "cómo"], [5.4, 5.7, "agendar"], [5.7, 5.94, "la"], [5.94, 6.28, "visita."]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
// Ayudas comunes (se anteponen a cada escena dentro de Motor.iniciar).
const AY = (M) => {
  const { tl } = M;
  // punto de una captura (coordenadas lógicas de la captura) → coordenadas lógicas de la pantalla
  const pagina = (sid) => M.medir({ p: [`#${sid}-page`, 0, 0] }).p;
  const capa = (a, t, de = null, d = 0) => {
    if (d) { tl.to(a, { opacity: 1, duration: d }, t); if (de) tl.to(de, { opacity: 0, duration: d }, t); }
    else { tl.set(a, { opacity: 1 }, t); if (de) tl.set(de, { opacity: 0 }, t); }
  };
  const caja = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, scale: 1.06 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.25 }, t1);
  };
  // título de sección: aparece desde 0, se va en t1
  const titulo = (id, t1) => {
    tl.fromTo(`#${id}-k`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.05);
    tl.fromTo(`#${id}-t`, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, 0.15);
    tl.to(`#${id}`, { opacity: 0, duration: 0.35, ease: "power1.in" }, t1);
    tl.set(`#${id}`, { display: "none" }, t1 + 0.36);
    M.sonido(0.1, "whoosh", { db: -10 });
  };
  return { pagina, capa, caja, titulo };
};

// v3 · ayudas: resaltado sutil, rótulo discreto, scroll suave de una captura (como la rueda del trackpad)
const V3 = (M) => {
  const { tl } = M;
  const resalte = (id, t0, t1) => {
    tl.fromTo(id, { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "power1.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.45, ease: "power1.in" }, t1);
  };
  const rotulo = (id, t0, t1 = null) => {
    tl.fromTo(id, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: 0.5, ease: "power2.out" }, t0);
    if (t1 != null) tl.to(id, { opacity: 0, duration: 0.4 }, t1);
  };
  // scroll de la página: y lógico (positivo hacia abajo), con suavizado de inercia
  const scroll = (sel, t0, y, d) => tl.to(sel, { y: -y, duration: d, ease: "sine.inOut" }, t0);
  // zoom moderado y lento, centrado en un punto lógico de la pantalla (máx. ×1,5)
  const zoom = (t0, s, p, d = 1.4) => M.cam("cam", t0, Math.min(1.5, s), p, d);
  const plano = (t0, d = 1.4) => M.camReset("cam", t0, d);
  return { resalte, rotulo, scroll, zoom, plano };
};

const _n = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]/g, "");
/** Inicio (s de la escena) de la k-ésima palabra que empieza como `q` (k desde 1). fin=true → su final. */
function w(q, k = 1, fin = false) {
  const qq = _n(q); let c = 0;
  const exacta = PAL.some((p) => _n(p[2]) === qq);   // si la palabra existe tal cual, solo cuenta esa (no «si» → «simulador»)
  for (const p of PAL) { const n = _n(p[2]); if (exacta ? n === qq : n.startsWith(qq)) { c++; if (c === k) return fin ? p[1] : p[0]; } }
  throw new Error("palabra no encontrada: " + q + " #" + k);
}
const wf = (q, k = 1) => w(q, k, true);
Motor.iniciar("escena", (M) => {
  // «Para el agente que atiende a los clientes, le pedimos a Claude que le escriba qué datos pedir, en qué zonas
  //  trabajas y cómo agendar la visita.»
  const A = AY(M), W = V3(M), { tl } = M;
  
// lo ya hecho de la sesión: visible, con sus puntos en verde (el error del transcriptor queda en rojo)
document.querySelectorAll(".prev .h").forEach((e) => e.classList.remove("h"));
document.querySelectorAll(".prev .dot.run").forEach((e) => (e.className = "dot ok"));
{ const e = document.querySelector(".prev #i-b2-d"); if (e) e.className = "dot err"; }

  tl.set("#v-panel", { height: "330px" }, 0);
  M.ocultar("#cur", 0);
  // del PDF (escena anterior) a VS Code, con la caja de Claude lista
  // estado inicial explícito: los fromTo posteriores sobre las mismas ventanas se pintan al construirse
  tl.set("#sf-app", { opacity: 1, scale: 1 }, 0); tl.set("#a-vs", { opacity: 0 }, 0);
  // continúa el encuadre con que termina la escena anterior (PDF ampliado en el logo, con su resalte) y se abre al cambiar de app
  const pg = A.pagina("sf"), S0 = 1.3;
  const x0 = Math.min(0, Math.max(1920 - 1920 * S0, 960 - (pg.x + 600) * 1.25 * S0));
  const y0 = Math.min(0, Math.max(1080 - 1080 * S0, 540 - (pg.y + 260) * 1.25 * S0));
  tl.set("#cam", { scale: S0, x: x0, y: y0 }, 0);
  tl.to("#cam", { scale: 1, x: 0, y: 0, duration: 0.45, ease: "power2.inOut" }, 0.05);
  tl.set("#hpdf", { opacity: 1 }, 0);
  M.cambiarApp(0.05, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", 0.3, 4.0);
  M.off("#in-vacio", 0.3); M.on("#in-tx", 0.3);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", 0.35, (w("escriba") - 0.45 - 0.35) / largo);
  const tE = fp + 0.1;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u-agente", tE);
  const paso = (id, tt, d = 0.3) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  M.spin("sp", tE + 0.05, tE + 0.6);
  paso("a-e1", tE + 0.1, 0.2);
  paso("a-b1", tE + 0.35, 0.2);
  M.respuesta("#a-x1", tE + 0.6);
  // Safari: Inteligencia artificial › Comportamiento, ya publicado
  const tS = w("datos") - 0.35;
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  A.capa("#c1", tS, "#pdf");
  tl.set("#c1-s", { y: -680 }, 0);
  // «qué datos pedir»
  W.resalte("#ha1", w("datos") - 0.1, w("zonas") - 0.45);
  // «en qué zonas trabajas»
  W.scroll("#c1-s", w("en", 1) - 0.25, 1450, 0.7);
  W.resalte("#ha2", w("zonas") - 0.05, w("agendar") - 0.25);
  // «y cómo agendar la visita»
  W.resalte("#ha3", w("agendar") - 0.15, null);
});
