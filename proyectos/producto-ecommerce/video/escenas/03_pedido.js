Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // «Ella lo quiere»
  msgOut(M, "a1", w("quiere") - 0.1);
  // «le pide los datos de envío»
  msgIn(M, "w", "a2", w("pide"), 0.7);
  msgOut(M, "a3", w("envío") + 0.45);
  // «le muestra el resumen con el total»
  msgIn(M, "w", "a4", w("resumen"), 0.55);
  // «y, cuando ella confirma, crea el pedido ahí mismo, en el chat»
  msgOut(M, "a5", w("confirma"));
  msgIn(M, "w", "a6", w("crea") + 0.35, 0.5);
  // «En el panel, la talla M baja una unidad»: se recarga Tallas y colores y la M pasa de 3 a 2
  const rl = M.medir({ r: ["#sf-addr > svg", 0.5, 0.5] }).r;
  M.curIn("cur", w("panel") - 0.9, pt(1180, 300));
  M.curTo("cur", w("panel") - 0.8, rl, 0.7);
  M.clic("cur", w("panel"));
  M.cargar("sf", w("panel") + 0.05, 0.6);
  estado(tl, "#c1", "#c2", w("panel") + 0.6);
  M.curTo("cur", w("panel") + 0.7, pt(1330, 640), 0.8);
  marcar(tl, "#h2", w("talla"), w("pedido", 2) - 0.6);
  // «y el pedido aparece al instante»: sale el teléfono; clic en Pedidos y el N.º 1027 está arriba
  tl.to("#ph", { y: 1100, duration: 0.7, ease: "power2.in" }, w("unidad") + 0.1);
  M.curTo("cur", w("unidad") + 0.4, pt(104, 282), 0.8);
  M.clic("cur", w("pedido", 2) - 0.35);
  M.cargar("sf", w("pedido", 2) - 0.3, 0.4);
  estado(tl, "#c2", "#c3", w("pedido", 2) - 0.05);
  M.curTo("cur", w("pedido", 2) + 0.1, pt(760, 700), 0.6);
  marcar(tl, "#h3", w("aparece"));
  camBorde(M, w("aparece") - 0.1, 111.5);
});
