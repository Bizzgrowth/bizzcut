const VOZ0 = 0, DUR = 10.5333;
const PAL = [[0.107, 0.267, "Y"], [0.267, 0.567, "ya"], [0.567, 0.747, "está."], [0.947, 1.127, "Tu"], [1.127, 1.507, "tienda"], [1.507, 1.747, "con"], [1.747, 1.887, "tu"], [1.887, 2.227, "marca,"], [2.467, 2.587, "tu"], [2.587, 3.027, "catálogo"], [3.027, 3.287, "y"], [3.287, 3.497, "un"], [3.497, 3.707, "agente"], [3.707, 3.907, "que"], [3.907, 4.127, "vende"], [4.127, 4.387, "por"], [4.387, 4.587, "chat"], [4.587, 4.987, "a"], [4.987, 5.267, "cualquier"], [5.267, 5.487, "hora."], [5.707, 5.827, "Y"], [5.827, 5.987, "si"], [5.987, 6.287, "mañana"], [6.287, 6.847, "necesitas"], [6.847, 7.087, "algo"], [7.087, 7.447, "más,"], [7.687, 7.767, "se"], [7.767, 7.947, "lo"], [7.947, 8.167, "pides"], [8.167, 8.407, "a"], [8.407, 8.627, "Claude"], [8.627, 8.787, "y"], [8.787, 9.007, "lo"], [9.007, 9.347, "agrega."]];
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
  // Y ya está. Tu tienda con tu marca, tu catálogo y un agente que vende por chat a cualquier hora.
  // Y si mañana necesitas algo más, se lo pides a Claude y lo agrega.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  const F = (id, t, d = 0.35) => tl.to(id, { opacity: 1, duration: d, ease: "sine.inOut" }, t);
  // «Tu tienda con tu marca»: el mismo inicio pasa de la tienda de ejemplo a Calzado Rivera (fundido lento)
  tl.fromTo("#rA", { opacity: 0 }, { opacity: 1, duration: 0.35 }, 0.05);
  const tD = w("marca") - 0.45;
  F("#d0", tD, 0.8);
  tl.set("#fvA", { display: "none" }, tD + 0.4); tl.set("#fvD", { display: "" }, tD + 0.4);
  tl.to("#rA", { opacity: 0, duration: 0.25 }, tD); tl.to("#rD", { opacity: 1, duration: 0.35 }, tD + 0.3);
  // «tu catálogo»: los tenis con sus fotos, talla por talla
  F("#k1", w("catalogo") - 0.2);
  W.scroll("#k1-s", w("catalogo") + 0.1, 380 * 1.25, 1.1);
  // «y un agente que vende por chat a cualquier hora»: Lina respondiendo con el stock real
  tl.set("#p2-s", { y: -300 }, 0);
  F("#p2", w("agente") - 0.2);
  W.resalte("#hl-resp", w("vende") - 0.1);
  // «Y si mañana necesitas algo más»: otra vez el catálogo, ahora las baletas
  F("#k3", w("si") - 0.2);
  W.scroll("#k3-s", w("si") + 0.05, 380 * 1.25, 1.3);
  // «se lo pides a Claude y lo agrega»: cierra en el Inicio de Calzado Rivera, con las tareas y los pedidos del día
  const tF = w("se") - 0.2;
  F("#d4", tF, 0.5);
  tl.to("#rD", { opacity: 0, duration: 0.4 }, tF);
  // acercamiento lento a lo del día; el plano empieza justo después del menú lateral (nunca lo corta a media etiqueta)
  const sF = 1.32;
  M.camL("cam", tF + 0.3, sF, 373 + 36 / (1.25 * sF), 620, DUR - tF - 0.5);
});
