const VOZ0 = 0, DUR = 11.8333;
const PAL = [[0.113, 0.293, "Lo"], [0.293, 0.873, "abrimos."], [1.153, 1.333, "Esta"], [1.333, 1.613, "es"], [1.613, 2.013, "Nativa"], [2.013, 2.333, "Moda,"], [2.493, 2.613, "la"], [2.613, 2.873, "tienda"], [2.873, 3.113, "de"], [3.113, 3.433, "ejemplo:"], [3.733, 3.793, "los"], [3.793, 4.173, "pedidos"], [4.173, 4.413, "del"], [4.413, 4.673, "día,"], [4.933, 5.153, "cada"], [5.153, 5.473, "prenda"], [5.473, 5.653, "con"], [5.653, 5.873, "su"], [5.873, 6.113, "stock"], [6.113, 6.413, "por"], [6.413, 6.713, "talla"], [6.713, 6.773, "y"], [6.773, 7.113, "color,"], [7.373, 7.593, "los"], [7.593, 7.913, "envíos"], [7.913, 8.093, "con"], [8.093, 8.213, "su"], [8.213, 8.533, "número"], [8.533, 8.753, "de"], [8.753, 8.973, "guía"], [8.973, 9.193, "y"], [9.193, 9.513, "los"], [9.513, 9.813, "clientes"], [9.813, 9.933, "a"], [9.933, 10.053, "los"], [10.053, 10.293, "que"], [10.293, 10.573, "conviene"], [10.573, 10.913, "volver"], [10.913, 11.153, "a"], [11.153, 11.673, "escribirles."]];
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
  // Lo abrimos. Esta es Nativa Moda, la tienda de ejemplo: los pedidos del día, cada prenda con su stock por talla y color,
  // los envíos con su número de guía y los clientes a los que conviene volver a escribirles.
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const Q = (k) => P(POS[k][0] + POS[k][2] / 2, POS[k][1] + POS[k][3] / 2);
  M.ocultar("#cur", 0);
  W.rotulo("#rot", 0.3, w("pedidos") - 0.2);
  // «Lo abrimos»: localhost:3000
  const nv = M.navegar("sf", 0.0, "localhost:3000", { dominio: "localhost", velocidad: 0.028, espera: 0.1, carga: 0.35 });
  tl.set("#c0", { opacity: 1 }, nv.cambio); tl.set("#ini", { opacity: 0 }, nv.cambio + 0.05);
  tl.set("#sf-addr .sf-fav", { opacity: 0 }, 0); tl.set("#sf-addr .sf-fav", { opacity: 1 }, nv.cambio);
  // «Esta es Nativa Moda»: Safari autocompleta el usuario de prueba y se entra
  M.curIn("cur", nv.cambio + 0.05, P(1180, 230));
  M.curTo("cur", nv.cambio + 0.1, Q("in-correo"), 0.4);
  M.clic("cur", nv.cambio + 0.5);
  tl.set("#c1", { opacity: 1 }, nv.cambio + 0.6);
  M.curTo("cur", nv.cambio + 0.65, Q("in-entrar"), 0.45);
  M.mano("cur", nv.cambio + 1.0);
  const tIn = Math.max(nv.cambio + 1.2, w("ejemplo") - 0.55);
  M.clic("cur", tIn);
  M.cargar("sf", tIn + 0.05, 0.35);
  A.capa("#c2", tIn + 0.3, ["#c0", "#c1"]);
  M.mano("cur", tIn + 0.3, false);
  // «los pedidos del día»
  M.curTo("cur", tIn + 0.4, P(900, 600), 0.6);
  W.resalte("#hl-pedidos", w("pedidos") - 0.15, w("cada") - 0.2);
  // «cada prenda con su stock por talla y color»: Productos e inventario › Tallas y colores
  M.curTo("cur", w("dia") + 0.05, Q("m-inventario"), 0.5);
  M.clic("cur", w("cada") - 0.05);
  A.capa("#c3", w("cada") + 0.05, "#c2");
  M.curTo("cur", w("cada") + 0.15, Q("t-tallas"), 0.45);
  M.clic("cur", w("stock") - 0.25);
  A.capa("#c4", w("stock") - 0.15, "#c3");
  W.resalte("#hl-tallas", w("talla") - 0.1, w("envios") - 0.25);
  // «los envíos con su número de guía»: Pedidos › Envíos
  M.curTo("cur", w("color") - 0.05, Q("m-pedidos"), 0.45);
  M.clic("cur", w("los", 2) + 0.0);
  A.capa("#c5", w("los", 2) + 0.1, "#c4");
  M.curTo("cur", w("los", 2) + 0.2, Q("t-envios"), 0.4);
  M.clic("cur", w("con", 2) - 0.05);
  A.capa("#c6", w("con", 2) + 0.05, "#c5");
  W.scroll("#c6-s", w("numero") - 0.45, 700, 0.8);                // las guías de los despachados
  W.resalte("#hl-guia", w("guia") - 0.2, w("clientes") - 0.2);
  // «y los clientes a los que conviene volver a escribirles»: Recompra y novedades
  M.curTo("cur", w("guia") + 0.1, Q("m-recompra"), 0.45);
  M.clic("cur", w("clientes") - 0.15);
  A.capa("#c7", w("clientes") - 0.05, "#c6");
  M.curTo("cur", w("clientes") + 0.2, P(1300, 700), 0.6);
  W.scroll("#c7-s", w("a", 1) + 0.0, 880, 0.9);                    // la recompra: quienes compraron hace 30 a 90 días
  W.resalte("#hl-recompra", w("conviene") + 0.15);
});
