Motor.iniciar("escena", (M) => {
  // En(119) el panel(121) aparece(122) Vega(123) y Andrade(125) el estudio de ejemplo(129) los(130) expedientes(131) por etapa
  // procesal(134) la(135) agenda(136) con las consultas(139) y audiencias(141) y(142) los honorarios(144) por cobrar(146)
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const ME = MR.vega;
  const url = URLS(M, "sf");
  M.ocultar("#cur", 0);
  // la entrada ya cargada (las direcciones las acaba de dar Claude); Safari autocompletó el usuario
  tl.set("#ini", { opacity: 0 }, 0); tl.set("#c1", { opacity: 1 }, 0);
  const bt = ME.boton;
  M.curIn("cur", 0, P(bt[0] + bt[2] * 0.62, bt[1] + bt[3] * 0.5 + 40));
  M.curTo("cur", 0.02, P(bt[0] + bt[2] * 0.5, bt[1] + bt[3] / 2), 0.25);
  const tIn = 0.3;
  M.clic("cur", tIn);
  M.cargar("sf", tIn + 0.05, 0.25);
  A.capa("#c2", tIn + 0.2, ["#c0", "#c1"]); url(tIn + 0.2, "localhost:3000/panel");
  // «aparece Vega y Andrade, el estudio de ejemplo»
  W.resalte("#hm", t(123) - 0.1, t(129) + 0.1);
  const item = (k) => P(ME.menu[k][0] + 30, ME.menu[k][1] + ME.menu[k][3] / 2);
  M.curTo("cur", t(126), item("exp"), 0.8);
  // «los expedientes por etapa procesal»
  M.clic("cur", t(131) - 0.2);
  A.capa("#c3", t(131) - 0.05, "#c2"); url(t(131) - 0.05, "localhost:3000/panel/pipeline-asesoras");
  W.resalte("#he", t(132), t(135));
  // «la agenda con las consultas y audiencias»
  M.curTo("cur", t(134) - 0.2, item("con"), 0.6);
  M.clic("cur", t(136) - 0.15);
  A.capa("#c4", t(136), "#c3"); url(t(136), "localhost:3000/panel/agenda");
  W.resalte("#ha", t(140) - 0.1, t(142) + 0.1);
  // «y los honorarios por cobrar»
  M.curTo("cur", t(141), item("hon"), 0.6);
  M.clic("cur", t(144) - 0.2);
  A.capa("#c5", t(144) - 0.05, "#c4"); url(t(144) - 0.05, "localhost:3000/panel/pagos");
  W.resalte("#hp", t(145), DUR + 1);
});
