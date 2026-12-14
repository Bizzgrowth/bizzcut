const VOZ0 = 0, DUR = 8.8333;
const PAL = [[0.067, 0.187, "Y"], [0.187, 0.407, "lo"], [0.407, 0.867, "probamos"], [0.867, 1.167, "ahí"], [1.167, 1.507, "mismo,"], [1.507, 1.767, "desde"], [1.767, 1.947, "la"], [1.947, 2.307, "pestaña"], [2.307, 2.447, "de"], [2.447, 2.887, "inteligencia"], [2.887, 3.427, "artificial:"], [3.667, 3.907, "«¿Tienen"], [3.907, 4.107, "los"], [4.107, 4.367, "tenis"], [4.367, 4.747, "blancos"], [4.747, 4.927, "en"], [4.927, 5.167, "talla"], [5.167, 5.807, "cuarenta?»."], [5.807, 6.007, "El"], [6.007, 6.367, "agente"], [6.367, 6.827, "consulta"], [6.827, 6.967, "el"], [6.967, 7.387, "inventario"], [7.387, 7.587, "de"], [7.587, 7.927, "verdad"], [7.927, 8.227, "y"], [8.227, 8.867, "responde."]];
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
  // Y lo probamos ahí mismo, desde la pestaña de inteligencia artificial: «¿Tienen los tenis blancos en talla
  // cuarenta?». El agente consulta el inventario de verdad y responde.
  const A = AY(M), W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  // Claude termina lo pedido en la 07 (el pedido ya escrito): escribe y corre scripts/ia-rivera.mjs
  M.off("#in-vacio", 0); M.on("#in-tx", 0);
  M.type("#tw-p", 0, 0.0001);
  const e1 = 0.08;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, w("mismo"));
  const paso = (id, tt, d = 0.2) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  paso("w2", 0.25);
  paso("b2", w("probamos") + 0.05, 0.3);
  M.off("#t-spin", w("ahi") + 0.1);
  M.respuesta("#x2", w("ahi") + 0.1); M.exito(w("ahi") + 0.1);
  // «desde la pestaña de inteligencia artificial»: Safari › Inteligencia artificial › Probar y revisar
  const tS = w("desde") - 0.1;
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.25);
  W.rotulo("#rot", tS + 0.3, DUR - 0.2);
  const pg = A.pagina("sf");
  const Q = (k, dy = 0) => ({ x: pg.x + POS[k][0] + POS[k][2] / 2, y: pg.y + POS[k][1] + POS[k][3] / 2 - dy });
  M.curIn("cur", tS + 0.2, { x: pg.x + 900, y: pg.y + 560 });
  M.curTo("cur", tS + 0.25, Q("m-probar"), 0.55);
  M.clic("cur", w("inteligencia") - 0.05);
  M.cargar("sf", w("inteligencia"), 0.25);
  A.capa("#c1", w("inteligencia") + 0.05, "#c0");
  // baja hasta el campo «Mensaje como cliente» (todas las capas de Probar a la vez, como una sola página)
  const DY = 300;
  const capas = ["#c1-s", ...Array.from({ length: NP }, (_, i) => `#p${i + 1}-s`), "#c9-s"].join(",");
  W.scroll(capas, w("artificial") - 0.1, DY, 0.6);
  M.curTo("cur", w("artificial") + 0.1, Q("in-texto", DY), 0.45);
  M.clic("cur", w("Tienen") - 0.2);
  { const q = Q("in-texto", DY); M.curTo("cur", w("Tienen") - 0.05, { x: q.x + 150, y: q.y + 60 }, 0.35); }   // el puntero se aparta del texto
  // «¿Tienen los tenis blancos en talla cuarenta?»: el campo real, palabra a palabra al ritmo de la voz
  const PAL = ["Tienen", "los", "tenis", "blancos", "en", "talla", "cuarenta"];
  let antes = "#c1";
  PAL.forEach((p, i) => { const id = `#p${i + 1}`; tl.set(id, { opacity: 1 }, w(p) + 0.05); tl.set(antes, { opacity: 0 }, w(p) + 0.08); antes = id; });
  // Enviar → la respuesta de Lina y su traza
  M.curTo("cur", w("cuarenta") + 0.15, Q("b-enviar", DY), 0.35);
  const tE = w("El", 1) + 0.0;
  M.clic("cur", tE);
  A.capa("#c9", tE + 0.3, antes);
  M.curTo("cur", tE + 0.4, { x: pg.x + 1330, y: pg.y + 560 }, 0.6);
  // «consulta el inventario de verdad»: consultar_stock con lo que hay en bodega
  W.resalte("#hl-stock", w("consulta") - 0.05, w("y", 2) - 0.05);
  // «y responde»
  W.resalte("#hl-resp", w("responde") - 0.15);
});
