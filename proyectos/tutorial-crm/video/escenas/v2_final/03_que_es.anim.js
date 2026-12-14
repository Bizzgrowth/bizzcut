Motor.iniciar("escena", (M) => {
  // Este(0) CRM(1) está(2) pensado(3) para(4) negocios(5) que(6) venden(7) por(8) WhatsApp(9) Instagram(10) y(11) Facebook(12)
  // inmobiliarias(13) agencias(14) clínicas(15) academias(16) y(17) e(18) -commerce(19) Centraliza(20) tus(21) clientes(22)
  // potenciales(23) conversaciones(24) citas(25) y(26) procesos(27) comerciales(28) en(29) un(30) solo(31) lugar(32) Y(33) lo(34)
  // mejor(35) puedes(36) integrar(37) agentes(38) de(39) IA(40) para(41) automatizar(42) la(43) atención(44) y(45) gestionar(46)
  // tus(47) leads(48)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  tl.set("#c2-s", { y: 0 }, 0);
  // el tablero, mientras se nombran canales y negocios
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  M.cam("cam", 0.2, 1.12, P(800, 330), t(20) - 0.6);
  [9, 10, 12].forEach((i, k) => M.pop(`#k${k}`, t(i) - 0.05));
  tl.to("#cans", { opacity: 0, y: 20, duration: 0.3 }, t(13) - 0.35);
  [13, 14, 15, 16, 19].forEach((i, k) => M.pop(`#n${k}`, t(i) - 0.05));
  tl.to("#negs", { opacity: 0, y: 20, duration: 0.35 }, t(20) - 0.4);
  // «tus clientes potenciales» → leads
  A.capa("#c2", t(22) - 0.2, "#c1", 0.2);
  M.cam("cam", t(22) - 0.2, 1.25, P(900, 330), 0.6);
  // «conversaciones» → la bandeja de Chatwoot
  A.capa("#c4", t(24) - 0.1, "#c2", 0.15);
  tl.set("#fv1", { display: "none" }, t(24)); tl.set("#fv2", { display: "inline" }, t(24));
  M.cam("cam", t(24) - 0.1, 1.3, P(880, 330), 0.6);
  // «citas» → la agenda
  A.capa("#c3", t(25) - 0.1, "#c4", 0.15);
  tl.set("#fv2", { display: "none" }, t(25)); tl.set("#fv1", { display: "inline" }, t(25));
  M.cam("cam", t(25) - 0.1, 1.35, P(850, 400), 0.5);
  A.caja("#b3", t(25) + 0.25, t(27) - 0.2);
  // «procesos comerciales» → las etapas
  A.capa("#c2", t(27) - 0.15, "#c3", 0.15);
  tl.set("#c2-s", { y: -560 }, t(27) - 0.15);
  M.cam("cam", t(27) - 0.15, 1.2, P(900, 390), 0.6);
  A.caja("#b2", t(27) + 0.2, t(30));
  // «en un solo lugar»
  A.capa("#c1", t(29) - 0.1, "#c2", 0.25);
  M.camReset("cam", t(29) - 0.1, 0.7);
  // «agentes de IA para automatizar la atención» → la IA respondiendo en la bandeja
  A.capa("#c4", t(37) - 0.15, "#c1", 0.25);
  tl.set("#fv1", { display: "none" }, t(37)); tl.set("#fv2", { display: "inline" }, t(37));
  M.cam("cam", t(37) - 0.15, 1.45, P(880, 300), 0.8);
  A.caja("#b4", t(40), t(46) - 0.2);
  // «y gestionar tus leads»: la ficha del contacto
  M.cam("cam", t(46) - 0.25, 1.8, P(1330, 200), 0.6);
  A.caja("#b5", t(46) + 0.1);
});
