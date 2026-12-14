Motor.iniciar("escena", (M) => {
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  A.titulo("tt", 1.25);
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  // el repo: nombre y descripción
  M.cam("cam", 1.3, 1.35, P(560, 300), 1.2);
  A.caja("#b1", t(1), t(6));
  // botón Code
  const code = P(1010, 277), copiar = P(1031, 401);
  M.curIn("cur", t(6) - 0.2, { x: code.x - 260, y: code.y + 300 });
  M.curTo("cur", t(6), code, 0.65);
  M.cam("cam", t(6), 1.55, P(880, 320), 0.8);
  M.clic("cur", t(10));
  A.capa("#c2", t(10) + 0.08, "#c1");
  // copiar la dirección
  A.caja("#b2", t(11) + 0.1);
  M.curTo("cur", t(12), copiar, 0.5);
  M.clic("cur", t(14));
  M.sonido(t(14) + 0.05, "copiar", { db: -4 });
  tl.set("#ok", { opacity: 1 }, t(14) + 0.08);
  tl.fromTo("#tip", { opacity: 0, y: 4 }, { opacity: 1, y: 0, duration: 0.2 }, t(14) + 0.1);
  M.cam("cam", t(14) - 0.1, 1.9, P(860, 395), 0.7);
});
