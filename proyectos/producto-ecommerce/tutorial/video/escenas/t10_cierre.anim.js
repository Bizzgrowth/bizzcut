Motor.iniciar("escena", (M) => {
  // Y ya está. Tu tienda con tu marca, tu catálogo y un agente que vende por chat a cualquier hora.
  // Y si mañana necesitas algo más, se lo pides a Claude y lo agrega.
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  const F = (id, t, d = 0.35) => tl.to(id, { opacity: 1, duration: d, ease: "sine.inOut" }, t);
  // «Tu tienda con tu marca»: el mismo inicio pasa de la tienda de ejemplo a Calzado Rivera (fundido lento)
  tl.fromTo("#rA", { opacity: 0 }, { opacity: 1, duration: 0.35 }, 0.05);
  const tD = w("marca") - 0.45;
  F("#d0", tD, 0.8);
  tl.set("#fvA", { display: "none" }, tD + 0.4); tl.set("#fvD", { display: "" }, tD + 0.4);
  tl.to("#rA", { opacity: 0, duration: 0.25 }, tD); tl.to("#rD", { opacity: 1, duration: 0.35 }, tD + 0.3);
  // «tu catálogo»: los tenis con sus fotos, talla por talla
  F("#k1", w("catalogo") - 0.2);
  W.scroll("#k1-s", w("catalogo") + 0.1, 380 * 1.25, 1.1);
  // «y un agente que vende por chat a cualquier hora»: Lina respondiendo con el stock real
  tl.set("#p2-s", { y: -300 }, 0);
  F("#p2", w("agente") - 0.2);
  W.resalte("#hl-resp", w("vende") - 0.1);
  // «Y si mañana necesitas algo más»: otra vez el catálogo, ahora las baletas
  F("#k3", w("si") - 0.2);
  W.scroll("#k3-s", w("si") + 0.05, 380 * 1.25, 1.3);
  // «se lo pides a Claude y lo agrega»: cierra en el Inicio de Calzado Rivera, con las tareas y los pedidos del día
  const tF = w("se") - 0.2;
  F("#d4", tF, 0.5);
  tl.to("#rD", { opacity: 0, duration: 0.4 }, tF);
  // acercamiento lento a lo del día; el plano empieza justo después del menú lateral (nunca lo corta a media etiqueta)
  const sF = 1.32;
  M.camL("cam", tF + 0.3, sF, 373 + 36 / (1.25 * sF), 620, DUR - tF - 0.5);
});
