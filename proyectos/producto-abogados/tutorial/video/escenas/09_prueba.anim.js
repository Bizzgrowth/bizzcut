Motor.iniciar("escena", (M) => {
  // La(288) probamos(289) como lo haría un cliente(294): «Hola(295), ¿cómo va mi declaración de renta?(301)». Si(302) el número
  // está registrado(306), responde(307) con la etapa(310) del proceso(312) y la próxima fecha(316), sin dar detalles sensibles(320)
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const P = (x, y) => ({ x: pg.x + x, y: pg.y + y });
  const S = MR.sim;
  // ya está abierto el chat de Carla (el simulador del proyecto); se escribe en el campo
  M.ocultar("#cur", 0);
  const tx = S.texto, en = S.enviar;
  M.curIn("cur", 0.15, P(tx[0] + tx[2] * 0.5, tx[1] - 70));
  M.curTo("cur", 0.2, P(tx[0] + 60, tx[1] + tx[3] / 2), 0.7);
  M.clic("cur", t(293));
  M.on(["#tp-tapa", "#tp"], t(293) + 0.05, "flex"); tl.set("#tp-tapa", { display: "block" }, t(293) + 0.05);
  const largo = document.querySelector("#tw-m").textContent.length;
  const fT = M.type("#tw-m", t(295) - 0.05, (tf(301) - 0.2 - t(295)) / largo);
  M.curTo("cur", fT - 0.5, P(en[0] + en[2] / 2, en[1] + en[3] / 2), 0.45);
  const tE = fT + 0.08;
  M.clic("cur", tE); M.sonido(tE + 0.05, "envio");
  M.off(["#tp", "#tp-tapa"], tE + 0.05);
  A.capa("#c1", tE + 0.05, "#c0");
  // «Si el número está registrado»: es Carla, clienta de la firma
  W.resalte("#hr", t(303), t(307) - 0.1);
  M.fout("#cur", t(304), 0.2);
  // «responde con la etapa del proceso y la próxima fecha»
  A.capa("#c2", t(307) - 0.05, "#c1"); M.sonido(t(307), "pop");
  W.resalte("#he", t(310) - 0.1, t(314) - 0.1);
  W.resalte("#hf", t(314), DUR + 1);
  // de cerca: el chat, con el borde izquierdo justo después de la lista (sin cortar nombres)
  M.camL("cam", t(308), 1.4, P(436, 0).x, P(0, 390).y, 1.0);
});
