Motor.iniciar("escena", (M) => {
  // «Y las etapas de venta: para pintura quizá sean contacto, visita, presupuesto enviado, aprobado y en ejecución.
  //  Se las dices a Claude y las crea, con los recordatorios de seguimiento que quieras.»
  const A = AY(M), W = V3(M), { tl } = M;
  JS_PREV_AQUI;
  tl.set("#v-panel", { height: "330px" }, 0);
  tl.set("#c1-s", { y: -250 }, 0);
  // Claude termina la marca (pedido anterior) mientras se escribe el nuevo
  const paso = (id, tt, d = 0.3) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  M.spin("sp", 0, 2.6);
  paso("m-e1", 0.05, 0.2);
  paso("m-e2", 0.4);
  paso("m-e3", 0.8);
  paso("m-b1", 1.15, 0.35);
  paso("m-e4", 1.6);
  paso("m-b2", 1.95, 0.45);
  M.respuesta("#m-x1", 2.6);
  // la caja de Claude: «las etapas de venta…»
  const caja = M.medir({ c: ["#in-vacio", 0.3, 0.5] }).c;
  M.curIn("cur", 0.1, { x: caja.x + 160, y: caja.y - 120 });
  M.curTo("cur", 0.15, caja, 0.45);
  M.clic("cur", 0.62);
  M.fout("#cur", 0.8, 0.2);
  M.off("#in-vacio", 0.7); M.on("#in-tx", 0.7);
  const tramo = (i, t0, t1) => {
    const n = document.querySelector(`#tw-p${i}`).textContent.length;
    return M.type(`#tw-p${i}`, t0, Math.max(0.012, (t1 - t0) / n));
  };
  tramo(0, 0.75, w("contacto") - 0.05);
  tramo(1, w("contacto"), w("visita") - 0.05);
  tramo(2, w("visita"), w("presupuesto") - 0.05);
  tramo(3, w("presupuesto"), w("aprobado") - 0.05);
  tramo(4, w("aprobado"), w("en", 1) - 0.05);
  tramo(5, w("en", 1), wf("ejecucion") - 0.02);
  // «Se las dices a Claude»: el seguimiento y Enter
  const f6 = tramo(6, wf("ejecucion") + 0.05, w("crea") - 0.25);
  const tE = f6 + 0.1;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u-etapas", tE);
  // «y las crea»
  M.spin("sp", tE + 0.05, tE + 1.0);
  paso("e-w1", tE + 0.2, 0.25);
  paso("e-b1", tE + 0.5, 0.35);
  // Safari: el pipeline «Pintura» ya creado
  const tS = Math.max(tE + 0.95, w("recordatorios") - 0.35);
  M.cambiarApp(tS, { app: "#a-vs", menubar: "#mb-v" }, { app: "#sf-app", menubar: "#mb-s" }, 0.3);
  W.resalte("#hp1", tS + 0.25, w("seguimiento") - 0.35);
  // «los recordatorios de seguimiento»: clic en las 3 reglas de «Presupuesto enviado»
  const pg = A.pagina("sf");
  const R = { x: pg.x + 1140, y: pg.y + 767 - 250 };
  M.curIn("cur", tS + 0.2, { x: R.x + 150, y: R.y + 120 });
  M.curTo("cur", tS + 0.25, R, 0.45);
  const tR = w("seguimiento") - 0.3;
  M.clic("cur", tR);
  A.capa("#c2", tR + 0.1, "#c1");
  M.fout("#cur", tR + 0.3, 0.2);
  // baja la ventana: aviso a la hora, seguimiento a los 2 y a los 5 días
  tl.to("#c3", { opacity: 1, duration: 0.6, ease: "sine.inOut" }, Math.min(w("quieras") - 0.2, DUR - 0.9));
  W.rotulo("#rot", 0.3, 4.2);
});
