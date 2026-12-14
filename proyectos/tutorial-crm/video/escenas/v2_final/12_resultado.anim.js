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
  // «con inteligencia artificial»: Luz
  A.capa("#c3", t(5) - 0.15, "#c2", 0.25);
  tl.set("#c1", { opacity: 0 }, t(5) + 0.1);
  M.cam("cam", t(5) - 0.15, 1.65, P(820, 520), 0.6);
  A.caja("#r3", t(6)); A.caja("#r4", t(7));
  // «y preparado para convertirse en el centro de operaciones comerciales de tu negocio»: el tablero
  A.capa("#c6", t(9) - 0.1, "#c3", 0.3);
  M.camReset("cam", t(9) - 0.1, 0.7);
  tl.to("#c6-s", { y: -380, duration: t(20) - t(14), ease: "power1.inOut" }, t(14));
  M.cam("cam", t(14), 1.12, P(800, 420), t(20) - t(14));
  // «Y esto es solo el comienzo: puedes modificarlo, agregar funcionalidades e integrar nuevas automatizaciones»
  M.camReset("cam", t(21), 0.9);
  M.pop("#g0", t(28) - 0.05); M.pop("#g1", t(29) - 0.05); M.pop("#g2", t(32) - 0.05);
});
