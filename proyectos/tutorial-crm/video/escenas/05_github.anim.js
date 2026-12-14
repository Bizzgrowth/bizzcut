Motor.iniciar("escena", (M) => {
  // Primero(0) entramos(1) a(2) GitHub(3) buscamos(4) el(5) repositorio(6) y(7) copiamos(8) su(9) dirección(10)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  A.titulo("tt", t(1) - 0.1);
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  // «entramos a GitHub, buscamos el repositorio»: nombre y descripción
  M.cam("cam", t(1), 1.35, P(560, 300), 0.9);
  A.caja("#b1", t(6) - 0.1, t(8));
  // botón Code
  const code = P(1010, 277), copiar = P(1031, 401);
  M.curIn("cur", t(4), { x: code.x - 260, y: code.y + 300 });
  M.curTo("cur", t(4) + 0.05, code, 0.8);
  M.cam("cam", t(7), 1.55, P(880, 320), 0.6);
  M.clic("cur", t(8) - 0.1);
  A.capa("#c2", t(8) - 0.02, "#c1");
  // «copiamos su dirección»
  A.caja("#b2", t(8) + 0.15);
  M.curTo("cur", t(8) + 0.1, copiar, 0.4);
  M.clic("cur", t(10));
  M.sonido(t(10) + 0.05, "copiar", { db: -4 });
  tl.set("#ok", { opacity: 1 }, t(10) + 0.08);
  tl.fromTo("#tip", { opacity: 0, y: 4 }, { opacity: 1, y: 0, duration: 0.2 }, t(10) + 0.1);
  M.cam("cam", t(10) - 0.1, 1.9, P(860, 395), 0.6);
});
