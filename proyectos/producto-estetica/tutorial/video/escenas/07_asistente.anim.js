Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  // «Después viene la asistente»: VS Code con Claude Code
  M.cambiarApp(0.3, { menubar: "#mb-s", app: "#sf-app" }, { menubar: "#mb-v", app: "#a-vs" }, 0.3);
  W.rotulo("#rot", 0.6, w("cuidados") - 0.2);
  // «Le pedimos a Claude que le enseñe…»: el pedido se pega (⌘V) y se envía
  const tP = w("pedimos") - 0.05;
  M.off("#in-vacio", tP); M.on("#in-tx", tP);
  M.type("#tw-p", tP, 0.004); M.sonido(tP, "atajo");
  const tE = w("claude") + 0.15;
  M.enter(tE); M.off("#in-tx", tE); M.on("#in-vacio", tE); M.on("#u7", tE);
  M.on("#w7", tE + 0.1); M.clase("#w7-d", tE + 0.35, "dot ok"); M.on("#w7-r", tE + 0.35);
  M.on("#b7", tE + 0.45); M.clase("#b7-d", w("forma") - 0.2, "dot ok"); M.on("#b7-r", w("forma") - 0.2);
  M.respuesta("#x7", w("forma") - 0.05);
  // a Safari: lo que quedó en el panel, en cada palabra
  const tS = w("hablar") - 0.05;
  M.sonido(tS + 0.15, "cambiar_app");
  tl.set("#mb-v", { opacity: 0 }, tS); tl.set("#mb-s", { opacity: 1 }, tS);
  tl.to("#a-vs", { opacity: 0, duration: 0.3 }, tS);
  tl.to("#sf-app", { opacity: 1, scale: 1, duration: 0.3 }, tS);
  const ver = (id, t) => { M.cargar("sf", t - 0.25, 0.25); tl.set(id, { opacity: 1 }, t); };
  ver("#c1", tS); tl.set("#c0", { opacity: 0 }, tS + 0.05);
  W.resalte("#h-tono", tS + 0.3, w("seña") - 0.2);
  ver("#c2", w("seña") - 0.05); tl.set("#c1", { opacity: 0 }, w("seña"));
  tl.set("#c2-s", { y: -SCR.sena }, 0);
  W.resalte("#h-sena", w("seña") + 0.2, w("cuidados") - 0.2);
  ver("#c3", w("cuidados") - 0.05); tl.set("#c2", { opacity: 0 }, w("cuidados"));
  tl.set("#c3-s", { y: -SCR.cuid }, 0);
  W.resalte("#h-cuid", w("cuidados") + 0.2, w("regla") - 0.2);
  // «y una regla clara: si alguien pregunta algo médico, la conversación pasa a una persona»
  ver("#c4", w("regla") - 0.05); tl.set("#c3", { opacity: 0 }, w("regla"));
  tl.set("#c4-s", { y: -SCR.med0 }, 0);
  W.scroll("#c4-s", w("regla") + 0.3, SCR.med, 0.9);
  W.resalte("#h-med", w("medico") - 0.2, w("pasa") - 0.2);
  W.resalte("#h-per", w("pasa") - 0.15);
});
