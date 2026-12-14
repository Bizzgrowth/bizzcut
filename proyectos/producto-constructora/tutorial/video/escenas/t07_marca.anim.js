Motor.iniciar("escena", (M) => {
  // «Después, la marca: «Cambia el nombre a Pinturas Medina, usa este logo y estos colores, y pon el logo también en el
  //  PDF del presupuesto».»
  const W = V3(M), { tl } = M;
  JS_PREV_AQUI;
  tl.set("#v-panel", { height: "330px" }, 0);
  // Claude termina las partidas (pedido anterior)
  const paso = (id, tt, d = 0.3) => { M.on(`#${id}`, tt); M.clase(`#${id}-d`, tt + d, "dot ok"); M.on(`#${id}-r`, tt + d); M.sonido(tt + d, "archivo"); };
  M.spin("sp", 0, w("presupuesto") + 0.4);
  paso("p-r1", 0.05, 0.2);
  paso("p-w1", 0.35);
  paso("p-e1", 0.8);
  paso("p-b1", 1.2, 0.45);
  M.respuesta("#p-x1", 1.9);
  // «la marca»: se abre el logo en el explorador
  const m = M.medir({ iso: ["#x-isotipo", 0.3, 0.5], caja: ["#in-vacio", 0.3, 0.5] });
  M.curIn("cur", 0.1, { x: m.iso.x + 120, y: m.iso.y + 120 });
  M.curTo("cur", 0.15, m.iso, 0.6);
  const tIso = w("marca") - 0.2;
  M.clic("cur", tIso);
  tl.set("#tb-svg", { display: "" }, tIso + 0.05);
  tl.set("#tb-tx", { className: "v-tab prev" }, tIso + 0.05);
  tl.set("#ip", { display: "block" }, tIso + 0.05);
  tl.set("#lg-tx", { display: "none" }, tIso + 0.05); tl.set("#lg-svg", { display: "inline" }, tIso + 0.05);
  tl.set("#x-isotipo", { className: "ex-r f0 act" }, tIso + 0.05);
  tl.set("#x-precios-pinturas-medina_txt", { className: "ex-r f0" }, tIso + 0.05);
  // a la caja de Claude y se escribe el pedido
  M.curTo("cur", tIso + 0.2, m.caja, 0.5);
  M.clic("cur", tIso + 0.75);
  M.fout("#cur", tIso + 0.95, 0.2);
  const t0 = w("Cambia") - 0.05;
  M.off("#in-vacio", t0 - 0.05); M.on("#in-tx", t0 - 0.05);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", t0, (wf("presupuesto") - 0.1 - t0) / largo);
  const tE = Math.min(fp + 0.12, DUR - 0.3);
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on("#u-marca", tE);
  W.rotulo("#rot", 0.3, 4.0);
});
