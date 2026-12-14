Motor.iniciar("escena", (M) => {
  // El(0) resultado(1) Un(2) CRM(3) personalizado(4) con(5) inteligencia(6) artificial(7) y(8) preparado(9) para(10)
  // convertirse(11) en(12) el(13) centro(14) de(15) operaciones(16) comerciales(17) de(18) tu(19) negocio(20) Y(21) esto(22)
  // es(23) solo(24) el(25) comienzo(26) Puedes(27) modificarlo(28) agregar(29) funcionalidades(30) e(31) integrar(32)
  // nuevas(33) automatizaciones(34)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  // «¿El resultado? Un CRM personalizado»: la marca nueva barre la vieja
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  M.pop("#et1", 0.05);
  const w0 = t(1), w1 = t(4) - 0.1;
  tl.fromTo("#c2", { clipPath: "inset(0 0 0 100%)" }, { clipPath: "inset(0 0 0 0%)", duration: w1 - w0, ease: "power2.inOut" }, w0);
  tl.fromTo("#corte", { left: 1920 }, { left: 0, duration: w1 - w0, ease: "power2.inOut" }, w0);
  tl.to("#corte", { opacity: 0, duration: 0.2 }, w1);
  M.sonido(w0, "whoosh", { db: -10 });
  tl.to("#et1", { opacity: 0, duration: 0.2 }, w1 - 0.25);
  M.pop("#et2", w1 - 0.3);
  A.caja("#r1", t(4)); A.caja("#r2", t(4) + 0.2);
  tl.to(["#et2", "#r1", "#r2"], { opacity: 0, duration: 0.25 }, t(5) - 0.2);
  // «con inteligencia artificial»: Luz, real en el panel y respondiendo en el chat (teléfono ilustrativo)
  A.capa("#c3", t(5) - 0.15, "#c2");
  tl.set("#c1", { opacity: 0 }, t(5) - 0.15);
  M.cam("cam", t(5) - 0.15, 1.45, P(700, 470), 0.01);
  A.caja("#r3", t(5)); A.caja("#r4", t(7));
  tl.set("#ph", { x: 520 }, 0);
  tl.to("#ph", { x: 0, duration: 0.5, ease: "power3.out" }, t(5) - 0.1); M.sonido(t(5) - 0.1, "whoosh", { db: -12 });
  tl.set("#w5", { opacity: 1 }, t(5) - 0.1);
  M.on("#m1", t(5) + 0.35); M.sonido(t(5) + 0.35, "envio", { db: -8 });
  M.on("#w5-typ", t(5) + 0.7, "block"); M.off("#w5-typ", t(7) + 0.1);
  M.on("#m2", t(7) + 0.1); M.sonido(t(7) + 0.1, "envio", { db: -8 });
  // «preparado para convertirse en el centro de operaciones comerciales de tu negocio»: los leads de Faro (corte)
  tl.to("#ph", { x: 520, duration: 0.35, ease: "power2.in" }, t(11) - 0.45);
  A.capa("#c6", t(11) - 0.1, "#c3");
  M.camL("cam", t(11) - 0.1, 1.04, 0, 432 / 1.04, 0.01);
  M.camL("cam", t(11) - 0.08, 1.17, 0, 432 / 1.17, t(21) - t(11) - 0.1);
  // «y esto es solo el comienzo: puedes modificarlo, agregar funcionalidades e integrar nuevas automatizaciones»: la agenda
  A.capa("#c7", t(21) - 0.1, "#c6");
  M.camL("cam", t(21) - 0.1, 1.0, 0, 432 / 1.0, 0.01);
  M.camL("cam", t(21) - 0.08, 1.08, 0, 432 / 1.08, DUR - t(21));
  M.pop("#g0", t(28) - 0.05); M.pop("#g1", t(29) - 0.05); M.pop("#g2", t(32) - 0.05);
});
