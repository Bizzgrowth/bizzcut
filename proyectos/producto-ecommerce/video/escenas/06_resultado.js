Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // del final de la escena anterior (la guía del N.º 1023 resaltada, teléfono a la izquierda)
  tl.set("#h0", { opacity: 1 }, 0); tl.to("#h0", { opacity: 0, duration: 0.3 }, 0.15);
  tl.to("#ph", { y: 1100, duration: 0.7, ease: "power2.in" }, 0.05);
  // «Tu equipo ve todo en un solo panel»: Inicio
  M.curIn("cur", 0, pt(1360, 820));
  M.curTo("cur", 0.2, pt(100, 122), 0.8);
  M.clic("cur", 1.05);
  M.cargar("sf", 1.1, 0.4);
  estado(tl, "#c0", "#c1", 1.35);
  // «pedidos, envíos»: Pedidos de hoy, con el N.º 1027 arriba
  M.curTo("cur", 1.5, pt(900, 560), 0.9);
  marcar(tl, "#h1", w("pedidos"), w("inventario") - 0.1);
  // «inventario por talla y color, y alertas antes de que una prenda se agote»: Productos e inventario › Estado
  M.curTo("cur", w("envíos"), pt(165, 403), 0.7);
  M.clic("cur", w("inventario") - 0.05);
  M.cargar("sf", w("inventario"), 0.4);
  estado(tl, "#c1", "#c2", w("inventario") + 0.25); tl.set("#fijo", { opacity: 1 }, w("inventario") + 0.25);
  M.curTo("cur", w("inventario") + 0.4, pt(900, 600), 0.8);
  tl.to("#c2-s", { y: -300 * 1.25, duration: 1.0, ease: "sine.inOut" }, w("alertas") - 0.5);
  marcar(tl, "#h2", w("antes"), w("persona") - 0.1);
  // «lo demás lo resuelve el agente, de día y de noche»: Sofi, la asistente de la tienda
  M.curTo("cur", w("cambios"), pt(155, 483), 0.8);
  M.clic("cur", w("persona") - 0.1);
  M.cargar("sf", w("persona") - 0.05, 0.4);
  estado(tl, "#c2", "#c3", w("persona") + 0.2); tl.set("#fijo", { opacity: 0 }, w("persona") + 0.22);
  M.curTo("cur", w("persona") + 0.35, pt(1200, 700), 0.8);
  marcar(tl, "#h3", w("resuelve"));
  camBorde(M, w("resuelve") - 0.2, 91.2, 1.3);
});
