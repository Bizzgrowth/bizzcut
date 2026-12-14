Motor.iniciar("escena", (M) => {
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const adr = M.medir({ a: ["#sf-addr", 0.5, 0.5], al: ["#sf-addr", 0, 0], ar: ["#sf-addr", 1, 1] });
  M.ocultar("#cur", 0);
  // tablero: arranca cerca y se acerca despacio mientras baja hasta «Cómo va el negocio»
  M.camL("cam", 0, 1.12, 0, P(0, 380).y, 0.01);
  M.camL("cam", 0.1, 1.3, 0, P(0, 430).y, 2.6);
  tl.to("#c1-s", { y: -380, duration: 2.4, ease: "power2.inOut" }, 0.4);
  A.caja("#b1", 2.0, t(9) - 0.1);
  // «con IA» → la asistente
  A.capa("#c2", t(9) - 0.05, "#c1", 0.25);
  M.cam("cam", t(9) - 0.05, 1.75, P(800, 520), 0.7);
  A.caja("#b2", t(10)); A.caja("#b3", t(11), t(12));
  // «con tu marca» → el logo
  M.cam("cam", t(12), 2.3, P(120, 40), 0.7);
  A.caja("#b4", t(13) + 0.1, t(16) - 0.1);
  // «en tu computador» → localhost
  tl.set("#bar", { left: adr.al.x - 6, top: adr.al.y - 5, width: adr.ar.x - adr.al.x + 12, height: adr.ar.y - adr.al.y + 10 }, 0);
  M.cam("cam", t(16) - 0.15, 1.9, adr.a, 0.7);
  A.caja("#bar", t(17));
});
