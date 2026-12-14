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
