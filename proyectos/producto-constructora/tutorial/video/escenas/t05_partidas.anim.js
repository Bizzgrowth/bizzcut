Motor.iniciar("escena", (M) => {
  // «Pero el corazón del sistema es la lista de partidas y precios. De ahí sale cada presupuesto. Así que lo primero
  //  para adaptarlo es cargar la tuya.»
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  // el cursor viene de Obras (escena anterior)
  M.curIn("cur", 0, P(900, 420));
  M.curTo("cur", 0.6, P(150, 575), 1.0);
  const t1 = w("partidas") - 0.2;
  M.clic("cur", t1);
  M.cargar("sf", t1 + 0.05, 0.3);
  A.capa("#c1", t1 + 0.1, "#c0");
  W.resalte("#h1", w("precios") - 0.3, w("sale") - 0.1);
  // «De ahí sale cada presupuesto»: Presupuesto por audio, sus precios unitarios
  M.curTo("cur", w("precios") + 0.05, P(170, 453), 0.5);
  const t2 = w("ahi") - 0.1;
  M.clic("cur", t2);
  M.cargar("sf", t2 + 0.05, 0.3);
  A.capa("#c2", t2 + 0.1, "#c1");
  M.curTo("cur", t2 + 0.3, P(820, 520), 0.6);
  W.scroll("#c2-s", t2 + 0.35, 560, 1.0);
  W.resalte("#h2", w("presupuesto") - 0.15, w("cargar") - 0.5);
  // «lo primero para adaptarlo es cargar la tuya»: Partidas y precios → «Importar precios»
  M.curTo("cur", w("primero") - 0.35, P(150, 575), 0.6);
  const t3 = w("adaptarlo") - 0.05;
  M.clic("cur", t3);
  M.cargar("sf", t3 + 0.05, 0.3);
  A.capa("#c3", t3 + 0.1, "#c2");
  M.curTo("cur", t3 + 0.3, P(1200, 132), 0.8);
  M.mano("cur", w("cargar"));
});
