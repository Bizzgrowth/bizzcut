const VOZ0 = 0, DUR = 8.4333;
const PAL = [[0.1, 0.38, "Falta"], [0.38, 0.8, "enseñarle"], [0.8, 1.07, "al"], [1.07, 1.34, "agente"], [1.34, 1.66, "cómo"], [1.66, 1.8, "es"], [1.8, 1.94, "tu"], [1.94, 2.28, "tienda."], [2.5, 2.68, "Le"], [2.68, 3.0, "pedimos"], [3.0, 3.2, "a"], [3.2, 3.4, "Claude"], [3.4, 3.58, "que"], [3.58, 3.8, "le"], [3.8, 3.98, "escriba"], [3.98, 4.26, "las"], [4.26, 4.62, "políticas"], [4.62, 4.88, "de"], [4.88, 5.22, "cambio,"], [5.52, 5.66, "los"], [5.66, 5.94, "tiempos"], [5.94, 6.08, "de"], [6.08, 6.3, "envío"], [6.3, 6.52, "por"], [6.52, 6.82, "ciudad"], [6.82, 7.12, "y"], [7.12, 7.44, "cómo"], [7.44, 7.92, "recomendar"], [7.92, 8.2, "la"], [8.2, 8.42, "talla."]];
const t = (i) => PAL[i][0], tf = (i) => PAL[i][1];
const _n = (s) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9ñ]/g, '');
const wi = (x, k = 1) => { let c = 0; for (let i = 0; i < PAL.length; i++) if (_n(PAL[i][2]) === _n(x) && ++c === k) return i; throw new Error('palabra ' + x + ' #' + k); };
const w = (x, k = 1) => PAL[wi(x, k)][0], wf = (x, k = 1) => PAL[wi(x, k)][1];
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
  // volver a una app que ya se vio al principio: como M.cambiarApp, pero sin fijar su opacidad en 0 desde el segundo 0
  // (un fromTo de GSAP pinta su «desde» de inmediato y escondería la app que abre la escena)
  const volverApp = (t, sale, entra, d = 0.3) => {
    M.sonido(t + d * 0.5, "cambiar_app");
    if (sale.menubar) tl.set(sale.menubar, { opacity: 0 }, t);
    if (entra.menubar) tl.set(entra.menubar, { opacity: 1 }, t);
    if (sale.app) tl.to(sale.app, { opacity: 0, duration: d }, t);
    tl.fromTo(entra.app, { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: d, ease: "power2.out", immediateRender: false }, t);
  };
  return { pagina, capa, caja, titulo, volverApp };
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
  // Falta enseñarle al agente cómo es tu tienda. Le pedimos a Claude que le escriba las políticas de cambio, los tiempos
  // de envío por ciudad y cómo recomendar la talla.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // el calzado ya cargado (Tallas y colores): los pares de cada talla
  W.resalte("#hl-existencias", 0.2, w("Le") - 0.2);
  const tV = w("Le") - 0.15;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", tV + 0.3, DUR - 0.3);
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = w("escriba") - 0.2;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  M.type("#tw-p", t0, (wf("talla") - 0.1 - t0) / largo);
});
