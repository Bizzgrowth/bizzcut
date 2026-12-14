Motor.iniciar("escena", (M) => {
  // «Ya en el panel vemos a Constructora Horizonte, la empresa de ejemplo: el pipeline con cada cliente en su etapa,
  //  las visitas técnicas de la semana, los presupuestos y el avance de cada obra.»
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  W.rotulo("#rot", 0.2, 3.6);
  // Safari ya trae el panel (el clic en la dirección que dejó Claude): autorrelleno y Entrar
  M.curIn("cur", 0.05, P(1150, 330));
  M.curTo("cur", 0.1, P(1080, 327), 0.35);
  M.clic("cur", 0.45);
  A.capa("#c1", 0.55, "#c0");
  M.curTo("cur", 0.6, P(1080, 557), 0.35);
  M.mano("cur", 0.95);
  const tIn = Math.max(1.05, w("Constructora") - 0.35);
  M.clic("cur", tIn);
  M.cargar("sf", tIn + 0.05, 0.4);
  A.capa("#c2", tIn + 0.35, "#c1");
  M.mano("cur", tIn + 0.35, false);
  // el menú lateral, al ritmo de la voz
  const ir = (k, y, x, tw) => {
    M.curTo("cur", tw - 0.75, P(x, y), 0.6);
    M.clic("cur", tw - 0.12);
    A.capa(`#c${k}`, tw - 0.02, `#c${k - 1}`);
  };
  M.curTo("cur", tIn + 0.5, P(140, 300), 0.8);
  ir(3, 248, 103, w("pipeline"));
  ir(4, 330, 136, w("visitas"));
  ir(5, 453, 164, w("presupuestos"));
  ir(6, 494, 95, w("avance"));
  M.curTo("cur", w("avance") + 0.2, P(900, 420), 1.0);
});
