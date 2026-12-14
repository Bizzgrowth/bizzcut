Motor.iniciar("escena", (M) => {
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  // 1 · entrar con el usuario de prueba
  M.cam("cam", 0, 1.25, P(1000, 420), 0.01);
  M.curIn("cur", 0.3, P(1200, 690));
  M.curTo("cur", 0.45, P(1090, 514), 0.8);
  M.mano("cur", 1.2);
  M.clic("cur", t(5));
  M.cargar("sf", t(5) + 0.05, 0.6);
  A.capa("#c2", t(5) + 0.4, "#c1");
  M.mano("cur", t(5) + 0.4, false);
  M.camL("cam", t(5) + 0.4, 1.12, 0, P(0, 380).y, 0.8);
  M.curTo("cur", t(5) + 0.6, P(560, 420), 0.8);
  // 2 · tus leads, por canal
  M.curTo("cur", t(11) - 0.3, P(75, 163), 0.7);
  M.clic("cur", t(12) + 0.1);
  A.capa("#c3", t(12) + 0.3, "#c2");
  M.cam("cam", t(13), 1.55, P(1150, 330), 0.8);
  M.curTo("cur", t(13) + 0.2, P(980, 470), 0.6);
  A.caja("#k1", t(16)); A.caja("#k2", t(17)); A.caja("#k3", t(19));
  tl.to(["#k1", "#k2", "#k3"], { opacity: 0, duration: 0.25 }, t(22) - 0.1);
  // 3 · por temperatura
  M.cam("cam", t(22) - 0.1, 1.45, P(600, 280), 0.7);
  A.caja("#k4", t(24) - 0.1, t(25) + 0.3);
  tl.to("#c3-s", { y: -560, duration: 0.9, ease: "power2.inOut" }, t(25));
  M.cam("cam", t(25), 1.2, P(900, 390), 0.9);
  A.caja("#k5", t(25) + 0.7, t(28));
  A.caja("#k6", t(28) + 0.05);
  M.cam("cam", t(29), 1.6, P(1250, 300), 0.7);
  // 4 · la agenda, por profesional y sin choques
  M.curTo("cur", t(29) + 0.5, P(81, 262), 0.7);
  M.cam("cam", t(30), 1.15, P(700, 380), 0.6);
  M.clic("cur", t(31));
  A.capa("#c4", t(31) + 0.2, "#c3");
  M.curTo("cur", t(31) + 0.4, P(520, 330), 0.6);
  M.cam("cam", t(33), 1.4, P(700, 330), 0.8);
  A.caja("#a1", t(37) - 0.1, t(42) - 0.3);
  A.caja("#a2", t(39) + 0.1, t(42) - 0.3);
  // 5 · inteligencia artificial: cómo habla tu asistente
  M.cam("cam", t(41), 1.15, P(500, 400), 0.6);
  M.curTo("cur", t(41) - 0.1, P(123, 655), 0.6);
  M.clic("cur", t(43));
  A.capa("#c5", t(43) + 0.2, "#c4");
  M.curTo("cur", t(43) + 0.4, P(1150, 480), 0.7);
  M.cam("cam", t(44), 1.5, P(820, 520), 0.8);
  A.caja("#i1", t(47) - 0.15, t(49) - 0.1);
  A.caja("#i2", t(49));
});
