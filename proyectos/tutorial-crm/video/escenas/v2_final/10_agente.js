const VOZ0 = 0.0, DUR = 8.7667;
const PAL = [[0.287, 0.767, "Segundo,"], [1.107, 1.527, "configuramos"], [1.527, 1.807, "nuestro"], [1.807, 2.147, "agente"], [2.147, 2.307, "de"], [2.307, 2.787, "inteligencia"], [2.787, 3.267, "artificial"], [3.267, 3.567, "para"], [3.567, 3.807, "que"], [3.807, 4.067, "conozca"], [4.067, 4.747, "negocio,"], [5.027, 5.327, "entienda"], [5.327, 5.547, "los"], [5.547, 5.987, "servicios"], [5.987, 6.267, "y"], [6.267, 6.527, "tenga"], [6.527, 7.067, "instrucciones"], [7.067, 7.347, "para"], [7.347, 7.687, "atender"], [7.687, 7.827, "a"], [7.827, 8.107, "nuestros"], [8.107, 9.847, "clientes."]];
const t = (i) => VOZ0 + PAL[i][0], tf = (i) => VOZ0 + PAL[i][1];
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

Motor.iniciar("escena", (M) => {
  // Segundo(0) configuramos(1) nuestro(2) agente(3) de(4) inteligencia(5) artificial(6) para(7) que(8) conozca(9) negocio(10)
  // entienda(11) los(12) servicios(13) y(14) tenga(15) instrucciones(16) para(17) atender(18) a(19) nuestros(20) clientes(21)
  const A = AY(M), { tl } = M;
  M.ocultar("#cur", 0);
  const L = M.medir({ m: ["#v .v-main", 0, 0] }).m.x + 18;
  const VH = 864, abajo = (s) => VH - 22 - (VH / s) / 2 + 6;
  M.camL("cam", 0, 1.95, L, abajo(1.95), 0.01);
  // «configuramos nuestro agente de inteligencia artificial»: el pedido, el PATCH y la publicación
  const largo = document.querySelector("#tw-p").textContent.length;
  M.off("#in-vacio", 0.1); M.on("#in-tx", 0.1);
  const f2 = M.type("#tw-p", 0.15, (t(6) + 0.1 - 0.15) / largo);
  const e2 = f2 + 0.12;
  M.enter(e2); M.off("#in-tx", e2); M.on("#in-vacio", e2);
  M.on(["#u2", "#t-spin"], e2); M.spin("sp", e2, t(9) - 0.3);
  M.on("#p1", e2 + 0.2); M.clase("#p1-d", e2 + 0.45, "dot ok"); M.on("#p1-r", e2 + 0.45);
  M.on("#p2", e2 + 0.6); M.clase("#p2-d", e2 + 0.85, "dot ok"); M.on("#p2-r", e2 + 0.85);
  M.off("#t-spin", e2 + 0.85); M.exito(e2 + 0.85);
  M.camL("cam", e2, 1.75, L, abajo(1.75), 0.5);
  // «para que conozca el negocio»: la IA publicada en el panel
  const tV = t(9) - 0.25;
  tl.set("#mb-v", { opacity: 0 }, tV); tl.set("#mb-s", { opacity: 1 }, tV);
  tl.to("#a-vs", { opacity: 0, duration: 0.3 }, tV);
  tl.fromTo("#a-sf", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, tV);
  M.sonido(tV + 0.1, "cambiar_app");
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.camReset("cam", tV, 0.01);
  M.cam("cam", tV + 0.05, 1.45, P(640, 420), 0.6);
  A.caja("#r1", t(9) + 0.05, t(11) - 0.1);
  A.caja("#r2", t(10), t(13) - 0.1);
  // «entienda los servicios»
  M.cam("cam", t(11), 1.8, P(820, 560), 0.6);
  A.caja("#r3", t(13) - 0.05, t(16) - 0.15);
  // «y tenga instrucciones para atender a nuestros clientes»
  M.cam("cam", t(16) - 0.2, 1.7, P(820, 690), 0.6);
  A.caja("#r4", t(16));
});
