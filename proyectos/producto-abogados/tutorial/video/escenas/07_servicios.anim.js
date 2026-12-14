Motor.iniciar("escena", (M) => {
  // También(229) le contamos los servicios(233) y lo que cobramos(237) por la primera asesoría(241), y quién(243)
  // atiende(244) y en qué horarios(248)
  const A = AY(M), W = V3(M);
  const pg = A.pagina("sf");
  const url = URLS(M, "sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const mn = MR.menu_r, it = (k) => P(mn[k][0] + 30, mn[k][1] + mn[k][3] / 2);
  M.curIn("cur", 0.0, P(760, 470));
  M.curTo("cur", 0.05, it("servicios"), 0.75);
  M.clic("cur", t(233) - 0.2);
  A.capa("#c1", t(233) - 0.05, "#c0"); url(t(233) - 0.05, "localhost:3000/panel/servicios");
  // «lo que cobramos por la primera asesoría»
  W.scroll("#c1-s", t(235), MR.serv_y, 0.6);
  W.resalte("#ha", t(237) + 0.05, t(242));
  // «quién atiende»: Asesorías, los contadores con sus citas de hoy
  M.curTo("cur", t(240), it("agenda"), 0.5);
  M.clic("cur", t(242) - 0.05);
  A.capa("#c2", t(242) + 0.1, "#c1"); url(t(242) + 0.1, "localhost:3000/panel/agenda");
  // «y en qué horarios»: la pestaña Horario de los contadores
  const th = MR.tab_horario;
  M.curTo("cur", t(244), P(th[0] + th[2] / 2, th[1] + th[3] / 2), 0.55);
  M.clic("cur", t(247) - 0.1);
  A.capa("#c3", t(247) + 0.05, "#c2"); url(t(247) + 0.05, "localhost:3000/panel/agenda/horario-profesionales");
});
