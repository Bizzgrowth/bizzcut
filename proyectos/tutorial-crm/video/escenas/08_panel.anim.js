Motor.iniciar("escena", (M) => {
  // Una(0) vez(1) tenemos(2) el(3) sistema(4) funcionando(5) entramos(6) al(7) panel(8) Aquí(9) podemos(10) visualizar(11) los(12)
  // leads(13) organizarlos(14) según(15) su(16) etapa(17) comercial(18) gestionar(19) conversaciones(20) y(21) administrar(22)
  // las(23) citas(24) del(25) equipo(26)
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  // «entramos al panel» con el usuario de prueba
  // solo el formulario: el borde izquierdo cae en el fondo del panel de marca, sin cortar su texto
  M.camL("cam", 0, 1.5, 1536 - 1536 / 1.5 + 36 / (1.25 * 1.5), P(0, 393).y, 0.01);
  M.curIn("cur", 0.2, P(1200, 690));
  M.curTo("cur", 0.3, P(1090, 514), 0.9);
  M.mano("cur", 1.25);
  M.clic("cur", t(6));
  M.cargar("sf", t(6) + 0.05, 0.5);
  // entra directo a los leads (el tablero de hoy está vacío: no se muestra)
  A.capa("#c3", t(6) + 0.35, "#c1");
  M.mano("cur", t(6) + 0.35, false);
  M.cam("cam", t(6) + 0.35, 1.15, P(800, 330), 0.01);
  M.curTo("cur", t(6) + 0.5, P(700, 420), 0.7);
  // «visualizar los leads»: por canal
  M.cam("cam", t(11) - 0.2, 1.5, P(1150, 330), 0.6);
  M.curTo("cur", t(11), P(980, 470), 0.5);
  A.caja("#k1", t(13) - 0.1); A.caja("#k2", t(13) + 0.1); A.caja("#k3", t(13) + 0.3);
  tl.to(["#k1", "#k2", "#k3"], { opacity: 0, duration: 0.25 }, t(14) - 0.1);
  // «organizarlos según su etapa comercial»
  tl.to("#c3-s", { y: -560, duration: 0.8, ease: "power2.inOut" }, t(14));
  M.cam("cam", t(14), 1.2, P(900, 390), 0.8);
  A.caja("#k5", t(17) - 0.1, t(19) - 0.2);
  A.caja("#k6", t(18));
  // «gestionar conversaciones» → la bandeja
  M.fout("#cur", t(19) - 0.3, 0.2);
  A.capa("#c5", t(19) - 0.1, "#c3", 0.2);
  tl.set("#fv1", { display: "none" }, t(19)); tl.set("#fv2", { display: "inline" }, t(19));
  M.cam("cam", t(19) - 0.1, 1.35, P(880, 330), 0.7);
  A.caja("#q1", t(20) + 0.1, t(22) - 0.2);
  // «administrar las citas del equipo» → la agenda
  A.capa("#c4", t(22) - 0.15, "#c5", 0.2);
  tl.set("#fv2", { display: "none" }, t(22)); tl.set("#fv1", { display: "inline" }, t(22));
  M.cam("cam", t(22) - 0.15, 1.3, P(700, 330), 0.6);
  A.caja("#a1", t(24) - 0.1);
  A.caja("#a2", t(26) - 0.1);
});
