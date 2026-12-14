Motor.iniciar("escena", (M) => {
  // Le(177) pedimos a Claude(180): «Cambia(181) la marca a Restrepo Contadores(186), con este logo(189) y estos colores(192).
  // Lo que dice expedientes(196), llámalo procesos(198), y lo que dice audiencias(203), vencimientos(204)». Después(205) las
  // etapas(207), que en contabilidad son otras(212): documentos(213) recibidos(214), en revisión(216), declaración presentada(218),
  // pago confirmado(220). Claude(221) las crea(223) tal cual se las dices(228)
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  tl.set("#mb-q", { opacity: 0 }, 0); tl.set("#mb-v", { opacity: 1 }, 0);
  // primer pedido, al ritmo de la voz
  const t0 = t(181) - 0.1;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const largo = document.querySelector("#tw-p").textContent.length;
  const f1 = M.type("#tw-p", t0, (tf(204) - 0.15 - t0) / largo);
  const e1 = f1 + 0.12;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, tf(228));
  const paso = (id, tt, d = 0.3) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  paso("e1", e1 + 0.2);
  paso("e2", e1 + 0.65);
  M.camL("cam", t(205) - 0.2, 1.38, 443, 600, 0.9);   // de cerca: lo que cambia
  paso("e3", t(207) - 0.1);                  // negocio.json: Procesos, Vencimientos
  paso("b1", t(210), 0.35);
  M.respuesta("#x1", t(212) - 0.1);
  // segundo pedido: las etapas, mientras se dicen
  const t2 = t(213) - 0.1;
  M.off("#in-vacio", t2 - 0.05); M.on("#in-tx2", t2 - 0.05);
  const l2 = document.querySelector("#tw-p2").textContent.length;
  const f2 = M.type("#tw-p2", t2, (tf(220) - 0.1 - t2) / l2);
  const e2 = f2 + 0.1;
  M.enter(e2); M.off("#in-tx2", e2); M.on("#in-vacio", e2);
  M.on("#u2", e2);
  paso("e4", e2 + 0.1, 0.25);
  paso("b2", t(221), 0.3);
  // «Claude las crea tal cual»: el tablero real de Procesos con la marca nueva
  const tS = t(222);
  M.camReset("cam", tS - 0.05, 0.3);
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#a-sf", menubar: "#mb-s" }, 0.3);
  W.resalte("#hc", t(224), DUR + 1);
});
