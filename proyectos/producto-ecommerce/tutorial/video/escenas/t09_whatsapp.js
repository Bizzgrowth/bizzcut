const VOZ0 = 0, DUR = 14.5667;
const PAL = [[0.053, 0.413, "Cuando"], [0.413, 0.753, "todo"], [0.753, 0.913, "está"], [0.913, 1.133, "como"], [1.133, 1.393, "lo"], [1.393, 1.613, "quieres,"], [1.933, 2.073, "el"], [2.073, 2.373, "último"], [2.373, 2.713, "paso:"], [2.913, 3.153, "le"], [3.153, 3.353, "pides"], [3.353, 3.553, "a"], [3.553, 3.753, "Claude"], [3.753, 4.033, "que"], [4.033, 4.313, "conecte"], [4.313, 4.473, "tu"], [4.473, 4.793, "número"], [4.793, 4.973, "de"], [4.973, 5.493, "WhatsApp,"], [5.493, 5.753, "por"], [5.753, 6.113, "código"], [6.113, 6.513, "QR"], [6.513, 6.813, "o"], [6.813, 7.053, "con"], [7.053, 7.293, "la"], [7.293, 7.573, "API"], [7.573, 7.973, "oficial"], [7.973, 8.193, "de"], [8.193, 8.433, "Meta,"], [8.433, 8.733, "y"], [8.733, 9.073, "que"], [9.073, 9.153, "active"], [9.153, 9.353, "el"], [9.353, 9.613, "modelo"], [9.613, 9.913, "de"], [9.913, 10.133, "IA"], [10.133, 10.353, "con"], [10.353, 10.553, "tu"], [10.553, 10.893, "clave."], [11.053, 11.333, "Eso"], [11.333, 11.513, "sí,"], [11.653, 11.833, "en"], [11.833, 12.033, "una"], [12.033, 12.293, "base"], [12.293, 12.813, "limpia,"], [12.873, 13.013, "sin"], [13.013, 13.273, "los"], [13.273, 13.433, "datos"], [13.433, 13.613, "de"], [13.613, 13.753, "la"], [13.753, 13.953, "tienda"], [13.953, 14.173, "de"], [14.173, 14.433, "ejemplo."]];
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
  // Cuando todo está como lo quieres, el último paso: le pides a Claude que conecte tu número de WhatsApp, por código QR
  // o con la API oficial de Meta, y que active el modelo de IA con tu clave. Eso sí, en una base limpia, sin los datos
  // de la tienda de ejemplo.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // como acabó la 08: la respuesta de Lina en Probar (misma página, ya desplazada)
  tl.set("#c9-s", { y: -DY }, 0);
  tl.set("#hl-resp", { opacity: 1 }, 0); tl.to("#hl-resp", { opacity: 0, duration: 0.3 }, w("todo"));
  // lo de la 07 y la 08 ya hecho en el panel de Claude Code
  ["#u1", "#w2", "#w2-r", "#b2", "#b2-r", "#x2"].forEach((s) => M.on(s, 0));
  M.clase("#w2-d", 0, "dot ok"); M.clase("#b2-d", 0, "dot ok");
  // «el último paso: le pides a Claude…»
  const tV = w("le") - 0.15;
  M.cambiarApp(tV, { app: "#sf-app", menubar: "#mb-s" }, { app: "#a-vs", menubar: "#mb-v" }, 0.3);
  W.rotulo("#rot", tV + 0.3, w("sin") - 0.3);
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = w("pides") - 0.05;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const f1 = M.type("#tw-p", t0, (wf("clave") - 0.05 - t0) / largo);
  const e1 = f1 + 0.1;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u3", "#t-spin"], e1); M.spin("sp", e1, w("si") + 0.05);
  const paso = (id, tt, d = 0.2) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  paso("e1", e1 + 0.12);
  paso("b1", w("Eso") - 0.05, 0.25);
  M.off("#t-spin", w("si") + 0.05);
  M.respuesta("#x1", w("si") + 0.05); M.exito(w("si") + 0.05);
  // «en una base limpia, sin los datos de la tienda de ejemplo»: Chatwoot de Calzado Rivera, vacío, con el QR real
  const tQ = w("sin") - 0.1;
  AY(M).volverApp(tQ, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.25);
  tl.set("#q0", { opacity: 1 }, tQ); tl.set("#c9", { opacity: 0 }, tQ);
  tl.set(["#fvA", "#dA"], { display: "none" }, tQ); tl.set(["#fvD", "#dD"], { display: "" }, tQ);
  W.resalte("#hl-qr", tQ + 0.45);
});
