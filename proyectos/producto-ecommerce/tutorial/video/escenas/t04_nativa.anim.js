Motor.iniciar("escena", (M) => {
  // Lo abrimos. Esta es Nativa Moda, la tienda de ejemplo: los pedidos del día, cada prenda con su stock por talla y color,
  // los envíos con su número de guía y los clientes a los que conviene volver a escribirles.
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const Q = (k) => P(POS[k][0] + POS[k][2] / 2, POS[k][1] + POS[k][3] / 2);
  M.ocultar("#cur", 0);
  W.rotulo("#rot", 0.3, w("pedidos") - 0.2);
  // «Lo abrimos»: localhost:3000
  const nv = M.navegar("sf", 0.0, "localhost:3000", { dominio: "localhost", velocidad: 0.028, espera: 0.1, carga: 0.35 });
  tl.set("#c0", { opacity: 1 }, nv.cambio); tl.set("#ini", { opacity: 0 }, nv.cambio + 0.05);
  tl.set("#sf-addr .sf-fav", { opacity: 0 }, 0); tl.set("#sf-addr .sf-fav", { opacity: 1 }, nv.cambio);
  // «Esta es Nativa Moda»: Safari autocompleta el usuario de prueba y se entra
  M.curIn("cur", nv.cambio + 0.05, P(1180, 230));
  M.curTo("cur", nv.cambio + 0.1, Q("in-correo"), 0.4);
  M.clic("cur", nv.cambio + 0.5);
  tl.set("#c1", { opacity: 1 }, nv.cambio + 0.6);
  M.curTo("cur", nv.cambio + 0.65, Q("in-entrar"), 0.45);
  M.mano("cur", nv.cambio + 1.0);
  const tIn = Math.max(nv.cambio + 1.2, w("ejemplo") - 0.55);
  M.clic("cur", tIn);
  M.cargar("sf", tIn + 0.05, 0.35);
  A.capa("#c2", tIn + 0.3, ["#c0", "#c1"]);
  M.mano("cur", tIn + 0.3, false);
  // «los pedidos del día»
  M.curTo("cur", tIn + 0.4, P(900, 600), 0.6);
  W.resalte("#hl-pedidos", w("pedidos") - 0.15, w("cada") - 0.2);
  // «cada prenda con su stock por talla y color»: Productos e inventario › Tallas y colores
  M.curTo("cur", w("dia") + 0.05, Q("m-inventario"), 0.5);
  M.clic("cur", w("cada") - 0.05);
  A.capa("#c3", w("cada") + 0.05, "#c2");
  M.curTo("cur", w("cada") + 0.15, Q("t-tallas"), 0.45);
  M.clic("cur", w("stock") - 0.25);
  A.capa("#c4", w("stock") - 0.15, "#c3");
  W.resalte("#hl-tallas", w("talla") - 0.1, w("envios") - 0.25);
  // «los envíos con su número de guía»: Pedidos › Envíos
  M.curTo("cur", w("color") - 0.05, Q("m-pedidos"), 0.45);
  M.clic("cur", w("los", 2) + 0.0);
  A.capa("#c5", w("los", 2) + 0.1, "#c4");
  M.curTo("cur", w("los", 2) + 0.2, Q("t-envios"), 0.4);
  M.clic("cur", w("con", 2) - 0.05);
  A.capa("#c6", w("con", 2) + 0.05, "#c5");
  W.scroll("#c6-s", w("numero") - 0.45, 700, 0.8);                // las guías de los despachados
  W.resalte("#hl-guia", w("guia") - 0.2, w("clientes") - 0.2);
  // «y los clientes a los que conviene volver a escribirles»: Recompra y novedades
  M.curTo("cur", w("guia") + 0.1, Q("m-recompra"), 0.45);
  M.clic("cur", w("clientes") - 0.15);
  A.capa("#c7", w("clientes") - 0.05, "#c6");
  M.curTo("cur", w("clientes") + 0.2, P(1300, 700), 0.6);
  W.scroll("#c7-s", w("a", 1) + 0.0, 880, 0.9);                    // la recompra: quienes compraron hace 30 a 90 días
  W.resalte("#hl-recompra", w("conviene") + 0.15);
});
