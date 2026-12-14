Motor.iniciar("escena", (M) => {
  // Una(0) vez(1) tenemos(2) el(3) sistema(4) funcionando(5) entramos(6) al(7) panel(8) Aquí(9) podemos(10) visualizar(11)
  // los(12) leads(13) organizarlos(14) según(15) su(16) etapa(17) comercial(18) gestionar(19) conversaciones(20) y(21)
  // administrar(22) las(23) citas(24) del(25) equipo(26)
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  W.rotulo("#rot", 0.4, 4.4);
  // «Una vez tenemos el sistema funcionando»: localhost:3000 en Safari
  const nv = M.navegar("sf", 0.05, "localhost:3000", { dominio: "localhost", velocidad: 0.04, espera: 0.2, carga: 0.5 });
  tl.set("#c0", { opacity: 1 }, nv.cambio); tl.set("#ini", { opacity: 0 }, nv.cambio + 0.05);
  tl.set("#sf-addr .sf-fav", { opacity: 0 }, 0); tl.set("#sf-addr .sf-fav", { opacity: 1 }, nv.cambio);
  // «entramos al panel»: Safari autocompleta el usuario de prueba y se entra
  M.curIn("cur", nv.cambio + 0.05, P(1180, 230));
  M.curTo("cur", nv.cambio + 0.1, P(1080, 327), 0.45);
  M.clic("cur", nv.cambio + 0.55);
  tl.set("#c1", { opacity: 1 }, nv.cambio + 0.65);
  M.curTo("cur", nv.cambio + 0.7, P(1080, 557), 0.5);
  M.mano("cur", nv.cambio + 1.1);
  const tIn = Math.max(nv.cambio + 1.25, t(8) + 0.1);
  M.clic("cur", tIn);
  M.cargar("sf", tIn + 0.05, 0.45);
  A.capa("#c2", tIn + 0.4, ["#c0", "#c1"]);
  M.mano("cur", tIn + 0.4, false);
  // «Aquí podemos visualizar los leads»
  M.curTo("cur", t(10) - 0.2, P(93, 203), 0.8);
  M.clic("cur", t(13) - 0.25);
  A.capa("#c3", t(13) - 0.1, "#c2");
  // «organizarlos según su etapa comercial»
  M.curTo("cur", t(14), P(101, 243), 0.6);
  M.clic("cur", t(17) - 0.3);
  A.capa("#c4", t(17) - 0.15, "#c3");
  // «gestionar conversaciones»: las columnas del pipeline son la conversación de cada lead
  M.curTo("cur", t(18) + 0.3, P(900, 690), 0.9);
  // «y administrar las citas del equipo»
  M.curTo("cur", t(21), P(101, 325), 0.8);
  M.clic("cur", t(24) - 0.35);
  A.capa("#c5", t(24) - 0.2, "#c4");
});
