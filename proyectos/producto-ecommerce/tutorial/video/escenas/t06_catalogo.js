const VOZ0 = 0, DUR = 9.0333;
const PAL = [[0.053, 0.153, "¿Y"], [0.153, 0.353, "el"], [0.353, 0.733, "catálogo?"], [0.973, 1.113, "Si"], [1.113, 1.293, "lo"], [1.293, 1.473, "tienes"], [1.473, 1.633, "en"], [1.633, 1.813, "un"], [1.813, 2.093, "Excel,"], [2.233, 2.333, "se"], [2.333, 2.493, "lo"], [2.493, 2.753, "pasas"], [2.753, 2.893, "a"], [2.893, 3.153, "Claude"], [3.153, 3.333, "y"], [3.333, 3.553, "le"], [3.553, 3.773, "pides"], [3.773, 4.053, "que"], [4.053, 4.193, "cree"], [4.193, 4.593, "cada"], [4.593, 5.093, "referencia"], [5.093, 5.293, "con"], [5.293, 5.493, "su"], [5.493, 5.793, "precio"], [5.793, 6.033, "y"], [6.033, 6.293, "sus"], [6.293, 6.813, "existencias"], [6.813, 7.073, "por"], [7.073, 7.413, "talla."], [7.533, 7.813, "Él"], [7.813, 8.113, "lo"], [8.113, 8.293, "carga"], [8.293, 8.453, "en"], [8.453, 8.613, "el"], [8.613, 8.913, "sistema."]];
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
  // ¿Y el catálogo? Si lo tienes en un Excel, se lo pasas a Claude y le pides que cree cada referencia con su precio
  // y sus existencias por talla. Él lo carga en el sistema.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // «¿Y el catálogo? Si lo tienes en un Excel»: VS Code, el Excel de la tienda en datos-rivera/
  W.rotulo("#rot", 0.3, w("cree"));
  const xl = M.medir({ p: ["#x-catalogo-calzado-rivera", 0.35, 0.5] }).p;
  M.curIn("cur", w("tienes"), { x: xl.x + 220, y: xl.y + 160 });
  M.curTo("cur", w("tienes") + 0.05, xl, 0.4);
  M.clic("cur", w("Excel"));
  M.clase("#x-catalogo-calzado-rivera", w("Excel") + 0.05, "ex-r f1 act");
  M.fout("#cur", w("Excel") + 0.4, 0.2);
  // «se lo pasas a Claude y le pides que cree cada referencia con su precio y sus existencias por talla»
  const largo = document.querySelector("#tw-p").textContent.length;
  const t0 = w("se") - 0.05;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const f1 = M.type("#tw-p", t0, (wf("talla") - 0.05 - t0) / largo);
  const e1 = f1 + 0.1;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, w("sistema"));
  const paso = (id, tt, d = 0.2) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  paso("r1", e1 + 0.1);
  paso("w1", w("carga") - 0.55);
  paso("b1", w("lo", 3) + 0.0, 0.3);
  M.off("#t-spin", w("en", 2) - 0.05);
  M.respuesta("#x1", w("en", 2) - 0.05); M.exito(w("en", 2) - 0.05);
  // «en el sistema»: la tienda ya tiene su calzado
  const tS = w("sistema") - 0.05;
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.25);

});
