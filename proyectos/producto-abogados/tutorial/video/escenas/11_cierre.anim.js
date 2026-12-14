Motor.iniciar("escena", (M) => {
  // Y(363) ahora tu estudio filtra consultas(368), cobra(369) la primera asesoría(372) y responde(374) cómo va cada
  // proceso(378), con tu nombre(381) y tu marca(384)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const url = URLS(M, "sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  M.cam("cam", 0.2, 1.12, P(900, 380), 2.4);
  M.camReset("cam", t(369) - 0.5, 0.5);
  A.capa("#c1", t(369) - 0.1, "#c0"); url(t(369) - 0.1, "localhost:3000/panel/pagos");
  A.capa("#c2", t(374) - 0.1, "#c1"); url(t(374) - 0.1, "localhost:3000/panel/pipeline-asesoras");
  // la entrada del panel, con el nombre y la marca de la firma
  A.capa("#c3", t(379) - 0.15, "#c2"); url(t(379) - 0.15, "localhost:3000/entrar");
  M.cam("cam", t(380), 1.25, P(MR.entrar_marca[0], MR.entrar_marca[1]), 1.6);
});
