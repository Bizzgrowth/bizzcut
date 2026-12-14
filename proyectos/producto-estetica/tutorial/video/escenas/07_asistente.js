const VOZ0 = 0, DUR = 14.0333;
const PAL = [[0.187, 0.467, "Después"], [0.467, 0.667, "viene"], [0.667, 0.667, "la"], [0.907, 1.507, "asistente."], [1.547, 1.767, "Le"], [1.767, 2.067, "pedimos"], [2.067, 2.267, "a"], [2.267, 2.447, "Claude"], [2.447, 2.587, "que"], [2.587, 2.787, "le"], [2.787, 3.047, "enseñe"], [3.047, 3.347, "nuestra"], [3.347, 3.707, "forma"], [3.707, 3.907, "de"], [3.907, 4.167, "hablar,"], [4.327, 4.687, "cuánto"], [4.687, 5.007, "cobramos"], [5.007, 5.207, "de"], [5.207, 5.387, "seña"], [5.387, 5.627, "para"], [5.627, 6.107, "apartar,"], [6.267, 6.467, "los"], [6.467, 6.987, "cuidados"], [6.987, 7.347, "antes"], [7.347, 7.627, "y"], [7.627, 7.907, "después"], [7.907, 8.147, "de"], [8.147, 8.347, "cada"], [8.347, 8.827, "servicio…"], [8.827, 9.167, "y"], [9.167, 9.427, "una"], [9.427, 9.727, "regla"], [9.727, 10.067, "clara:"], [10.207, 10.387, "si"], [10.387, 10.707, "alguien"], [10.707, 11.087, "pregunta"], [11.087, 11.307, "algo"], [11.307, 11.707, "médico,"], [11.987, 12.107, "la"], [12.107, 12.707, "conversación"], [12.707, 13.027, "pasa"], [13.027, 13.327, "a"], [13.327, 13.487, "una"], [13.487, 13.947, "persona."]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
const _n = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');
function w(q, k = 1, fin = false) { const qq = _n(q); let c = 0; for (const p of PAL) { if (_n(p[2]).startsWith(qq) && ++c === k) return fin ? p[1] : p[0]; } throw new Error('palabra ' + q + ' #' + k); }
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

Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  // «Después viene la asistente»: VS Code con Claude Code
  M.cambiarApp(0.3, { menubar: "#mb-s", app: "#sf-app" }, { menubar: "#mb-v", app: "#a-vs" }, 0.3);
  W.rotulo("#rot", 0.6, w("cuidados") - 0.2);
  // «Le pedimos a Claude que le enseñe…»: el pedido se pega (⌘V) y se envía
  const tP = w("pedimos") - 0.05;
  M.off("#in-vacio", tP); M.on("#in-tx", tP);
  M.type("#tw-p", tP, 0.004); M.sonido(tP, "atajo");
  const tE = w("claude") + 0.15;
  M.enter(tE); M.off("#in-tx", tE); M.on("#in-vacio", tE); M.on("#u7", tE);
  M.on("#w7", tE + 0.1); M.clase("#w7-d", tE + 0.35, "dot ok"); M.on("#w7-r", tE + 0.35);
  M.on("#b7", tE + 0.45); M.clase("#b7-d", w("forma") - 0.2, "dot ok"); M.on("#b7-r", w("forma") - 0.2);
  M.respuesta("#x7", w("forma") - 0.05);
  // a Safari: lo que quedó en el panel, en cada palabra
  const tS = w("hablar") - 0.05;
  M.sonido(tS + 0.15, "cambiar_app");
  tl.set("#mb-v", { opacity: 0 }, tS); tl.set("#mb-s", { opacity: 1 }, tS);
  tl.to("#a-vs", { opacity: 0, duration: 0.3 }, tS);
  tl.to("#sf-app", { opacity: 1, scale: 1, duration: 0.3 }, tS);
  const ver = (id, t) => { M.cargar("sf", t - 0.25, 0.25); tl.set(id, { opacity: 1 }, t); };
  ver("#c1", tS); tl.set("#c0", { opacity: 0 }, tS + 0.05);
  W.resalte("#h-tono", tS + 0.3, w("seña") - 0.2);
  ver("#c2", w("seña") - 0.05); tl.set("#c1", { opacity: 0 }, w("seña"));
  tl.set("#c2-s", { y: -SCR.sena }, 0);
  W.resalte("#h-sena", w("seña") + 0.2, w("cuidados") - 0.2);
  ver("#c3", w("cuidados") - 0.05); tl.set("#c2", { opacity: 0 }, w("cuidados"));
  tl.set("#c3-s", { y: -SCR.cuid }, 0);
  W.resalte("#h-cuid", w("cuidados") + 0.2, w("regla") - 0.2);
  // «y una regla clara: si alguien pregunta algo médico, la conversación pasa a una persona»
  ver("#c4", w("regla") - 0.05); tl.set("#c3", { opacity: 0 }, w("regla"));
  tl.set("#c4-s", { y: -SCR.med0 }, 0);
  W.scroll("#c4-s", w("regla") + 0.3, SCR.med, 0.9);
  W.resalte("#h-med", w("medico") - 0.2, w("pasa") - 0.2);
  W.resalte("#h-per", w("pasa") - 0.15);
});
