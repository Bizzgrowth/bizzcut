Motor.iniciar("escena", (M) => {
  // «Ahora lo probamos como lo haría tu maestro: desde el simulador mandamos una nota de voz, «Sala de cuatro por cinco,
  //  muros y techo, hay que resanar una pared…». El sistema la transcribe, arma el presupuesto con tus precios y pregunta
  //  lo que falta. Escribes «Aprobar» y sale el PDF con tu logo. Para el agente que…»
  const A = AY(M), W = V3(M), { tl } = M;
  const pg = A.pagina("sf");
  const POS = POS_AQUI;
  const P = (k, dx = 0, dy = 0) => ({ x: pg.x + POS[k][0] + dx, y: pg.y + POS[k][1] + dy });
  // «Ahora lo probamos»: el simulador en Safari
  M.curIn("cur", 0, { x: pg.x + 760, y: pg.y + 400 });
  M.curTo("cur", 0.05, { x: pg.x + 520, y: pg.y - 30 }, 0.4);
  M.clic("cur", 0.45);
  const nv = M.navegar("sf", 0.5, "localhost:4301", { dominio: "localhost", velocidad: 0.035, carga: 0.5 });
  A.capa("#s0", nv.cambio, "#p0");
  W.rotulo("#rot", nv.cambio + 0.1, 4.6);
  // «tu maestro»: el chat de Wilson Rincón
  M.curTo("cur", nv.cambio + 0.05, P("wilson"), 0.45);
  const tW = Math.max(nv.cambio + 0.55, w("maestro"));
  M.clic("cur", tW);
  A.capa("#s1", tW + 0.08, "#s0");
  // «mandamos una nota de voz»: clip → la nota de voz de la sala
  M.curTo("cur", tW + 0.2, P("clip"), 0.45);
  const tC = Math.max(tW + 0.7, w("simulador"));
  M.clic("cur", tC);
  A.capa("#s1b", tC + 0.08, "#s1");
  M.curTo("cur", tC + 0.25, P("nota"), 0.45);
  const tN = Math.max(tC + 0.75, w("voz", 1));
  M.clic("cur", tN);
  A.capa("#s2", tN + 0.1, "#s1b");
  M.sonido(tN + 0.1, "enviar");
  M.curTo("cur", tN + 0.3, P("audio", 60, 70), 0.6);
  // «Sala de cuatro por cinco…»: acercamiento lento a la nota de voz enviada
  // (sin cortar la lista de clientes: el borde izquierdo del zoom queda en el chat)
  M.camL("cam", w("Sala") - 0.3, 1.4, pg.x + 455, pg.y + 250, 2.2);
  W.plano(wf("pared") - 0.2, 0.8);
  // «El sistema la transcribe, arma el presupuesto con tus precios»
  const tR = w("sistema") - 0.1;
  A.capa("#s3a", tR, "#s2");
  M.sonido(tR, "recibir");
  W.resalte("#hen", w("transcribe") - 0.2, w("precios") - 0.5);
  W.resalte("#hpr", w("precios") - 0.3, w("pregunta") - 0.2);
  // «y pregunta lo que falta»
  A.capa("#s3", w("pregunta") - 0.1, "#s3a");
  W.resalte("#hpq", w("pregunta") + 0.15, w("Escribes") - 0.35);
  // la respuesta del maestro y el borrador ajustado
  A.capa("#s5", w("Escribes") - 0.3, "#s3");
  // «Escribes «Aprobar»»
  M.curTo("cur", w("Escribes") - 0.35, P("texto", 90, 8), 0.3);
  M.clic("cur", w("Escribes") - 0.02);
  tl.set("#tk", { opacity: 1 }, w("Escribes"));
  const fA = M.type("#tw-ap", w("Escribes") + 0.05, Math.max(0.04, (wf("Aprobar") - 0.15 - w("Escribes")) / 7));
  const tE = fA + 0.12;
  M.enter(tE);
  tl.set("#tk", { opacity: 0 }, tE + 0.02);
  A.capa("#s6", tE + 0.02, "#s5");
  M.sonido(tE + 0.05, "enviar");
  // «y sale el PDF»: llega el presupuesto con su PDF; clic en el documento
  const tP = Math.max(tE + 0.4, w("sale") - 0.15);
  A.capa("#s7", tP, "#s6");
  M.sonido(tP, "recibir");
  M.curTo("cur", tP + 0.05, P("doc"), 0.4);
  const tD = Math.max(tP + 0.5, w("PDF") - 0.1);
  M.clic("cur", tD);
  M.cargar("sf", tD + 0.05, 0.3);
  tl.to("#pdf", { opacity: 1, duration: 0.3 }, tD + 0.25);
  M.fout("#cur", tD + 0.3, 0.2);
  // «con tu logo»
  W.resalte("#hpdf", w("logo") - 0.2, null);
  W.zoom(w("logo") - 0.1, 1.3, { x: pg.x + 600, y: pg.y + 260 }, DUR - w("logo") - 0.1);
});
