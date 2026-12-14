Motor.iniciar("escena", (M) => {
  const A = AY(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  M.ocultar("#cur", 0);
  // tablero: sirve para cualquier negocio que vende por chat
  M.cam("cam", 0, 1.0, P(768, 400), 0.01);
  M.cam("cam", 0.2, 1.12, P(800, 330), 5.6);
  [11, 13, 15, 17].forEach((i, k) => M.pop(`#n${k}`, t(i) - 0.05));
  tl.to("#negs", { opacity: 0, y: 20, duration: 0.35 }, t(19) - 0.1);
  // tus leads (por temperatura)
  A.capa("#c2", t(21) - 0.15, "#c1", 0.2);
  tl.set("#c2-s", { y: -330 }, 0);
  M.cam("cam", t(21) - 0.15, 1.2, P(900, 400), 0.6);
  A.caja("#b2", t(21) + 0.1, t(23) - 0.2);
  // tu agenda
  A.capa("#c3", t(23) - 0.15, "#c2", 0.2);
  M.cam("cam", t(23) - 0.15, 1.2, P(900, 380), 0.5);
  // y tus cobros (el grupo Ventas y cobros del menú)
  M.cam("cam", t(26) - 0.2, 1.75, P(170, 370), 0.6);
  A.caja("#b3", t(26) + 0.1, t(29) + 0.2);
  // en un solo panel
  M.camReset("cam", t(29) - 0.1, 0.8);
  // con un agente de IA: la bandeja de Chatwoot, la IA respondiendo
  A.capa("#c4", t(31) - 0.1, "#c3", 0.25);
  tl.set("#fv1", { display: "none" }, t(31)); tl.set("#fv2", { display: "inline" }, t(31));
  M.cam("cam", t(31) - 0.1, 1.45, P(880, 300), 0.8);
  A.caja("#b4", t(33) + 0.1, t(39) - 0.3);
  // por WhatsApp…
  M.cam("cam", t(39) - 0.3, 1.7, P(250, 250), 0.6);
  A.caja("#b5", t(39), t(43));
  // …y le pasa a tu equipo lo que necesita una persona
  A.caja("#b6", t(44));
  A.caja("#b7", t(51) - 0.2);
  M.cam("cam", t(51) - 0.3, 1.95, P(300, 225), 0.8);
});
