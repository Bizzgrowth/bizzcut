Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // del final de la escena anterior: Pedidos, con el cursor sobre la lista. Clic en la pestaña Envíos
  tl.set("#h0", { opacity: 1 }, 0); tl.to("#h0", { opacity: 0, duration: 0.3 }, 0.2);
  camBordeYa(M, 0, 111.5);
  M.camReset("cam", 0.05, 0.8);
  M.curIn("cur", 0, pt(760, 700));
  M.curTo("cur", 0.2, pt(546, 454), 0.6);
  M.clic("cur", 0.9);
  estado(tl, "#c0", "#c1", 1.0); tl.set("#fijo", { opacity: 1 }, 1.0);
  // «su confirmación queda registrada desde el chat»: el N.º 1027 «Confirmado», listo para despachar
  M.curTo("cur", 1.2, pt(1250, 640), 0.9);
  marcar(tl, "#h1", w("confirmación"), w("si") - 0.1);
  camBorde(M, w("confirmación") - 0.1, 105.6);
  // «Y si un pedido no está confirmado»: baja la lista hasta el N.º 1025 «Por confirmar»
  M.camReset("cam", w("Y") - 0.2, 0.9);
  tl.to("#c1-s", { y: -250 * 1.25, duration: 1.0, ease: "sine.inOut" }, w("Y") - 0.1);
  marcar(tl, "#h2", w("pedido") + 0.1, w("sistema") - 0.1);
  // «el sistema no deja despacharlo»: clic en «Registrar despacho» del N.º 1025 → el diálogo lo bloquea
  M.curTo("cur", w("pedido"), pt(1387, 629), 1.0);
  M.clic("cur", w("el", 2) - 0.25);
  tl.fromTo("#c2", { opacity: 0 }, { opacity: 1, duration: 0.25 }, w("el", 2) - 0.15);
  M.curTo("cur", w("el", 2) + 0.2, pt(1000, 560), 0.8);
  marcar(tl, "#h3", w("deja"), w("Menos") + 0.2);
  M.curTo("cur", w("Menos") - 0.1, pt(930, 660), 0.6);
  marcar(tl, "#h4", w("Menos") + 0.35);
});
