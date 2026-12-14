Motor.iniciar("escena", (M) => {
  // Con(249) la asistente hay que ser claros(255). Le(256) pedimos a Claude que le enseñe qué documentos(264) pedir según el
  // trámite(268)… y que nunca(271) opine(272) sobre un caso(275): si le preguntan algo de fondo(281), pasa(282) la
  // conversación(284) a un contador(287)
  const W = V3(M), { tl } = M;
  M.ocultar("#cur", 0);
  const t0 = t(250);
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const largo = document.querySelector("#tw-p").textContent.length;
  const f1 = M.type("#tw-p", t0, (t(271) - 0.2 - t0) / largo);
  const e1 = f1 + 0.1;
  M.enter(e1); M.off("#in-tx", e1); M.on("#in-vacio", e1);
  M.on(["#u1", "#t-spin"], e1); M.spin("sp", e1, t(275));
  M.camL("cam", e1 - 0.4, 1.38, 443, 640, 0.8);
  M.on("#e1", e1 + 0.15); M.clase("#e1-d", e1 + 0.4, "dot ok"); M.on("#e1-r", e1 + 0.4); M.sonido(e1 + 0.4, "archivo");
  M.on("#e1x", e1 + 0.45);
  M.on("#b1", t(272)); M.clase("#b1-d", t(274), "dot ok"); M.on("#b1-r", t(274)); M.exito(t(274));
  M.off("#t-spin", t(275));
  // el panel: IA › Comportamiento
  const tS = t(275) + 0.15;
  M.camReset("cam", tS - 0.05, 0.3);
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#a-sf", menubar: "#mb-s" }, 0.3);
  tl.set("#c0-s", { y: -MR.comp_y1 }, 0);
  W.resalte("#hn", tS + 0.35, t(282) - 0.1);
  W.scroll("#c0-s", t(281) - 0.2, MR.comp_y2, 0.7);
  W.resalte("#ht", t(282), DUR + 1);
});
