Motor.iniciar("escena", (M) => {
  // «Abrimos Claude Code y le pedimos: «Instala este proyecto con Docker, con la empresa de ejemplo, el simulador de
  //  WhatsApp y el transcriptor de notas de voz». Ese último detalle es importante, porque es el que convierte el audio
  //  del maestro en un presupuesto. Claude revisa todo lo que hace falta, lo levanta y, si algo no arranca, lo arregla.
  //  Ya en el…»
  const W = V3(M), { tl } = M;
  const m = M.medir({ tg: ["#tg-off", 0.5, 0.5], l1: ["#rd-l1", 0, 0], l2: ["#rd-l2", 0, 0] });
  const LH = m.l2.y - m.l1.y;
  W.rotulo("#rot", 0.3, 4.3);
  // «Abrimos Claude Code»: la terminal integrada y claude
  M.curIn("cur", 0, { x: m.tg.x - 160, y: m.tg.y + 150 });
  M.curTo("cur", 0.02, m.tg, 0.35);
  const tOpen = 0.4;
  M.clic("cur", tOpen);
  tl.set("#v-panel", { display: "flex", height: "330px" }, tOpen + 0.05);
  M.off("#tg-off", tOpen + 0.05); M.on("#tg-on", tOpen + 0.05, "inline-flex");
  M.fout("#cur", tOpen + 0.3, 0.2);
  const fc = M.type("#tw-cl", tOpen + 0.35, 0.05);
  M.enter(fc + 0.08); M.off("#zk", fc + 0.08);
  const tBan = Math.max(fc + 0.1, w("Code") - 0.1);
  M.on("#ban", tBan); M.on("#inw", tBan);
  M.sonido(tBan, "respuesta");
  // el pedido, al ritmo de la voz
  const tP = w("Instala") - 0.1;
  M.off("#in-vacio", tP - 0.05); M.on("#in-tx", tP - 0.05);
  const largo = document.querySelector("#tw-p").textContent.length;
  const fp = M.type("#tw-p", tP, (wf("voz") - 0.15 - tP) / largo);
  const tE = fp + 0.15;
  M.enter(tE);
  M.off("#in-tx", tE); M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  M.spin("sp", tE, w("arregla") + 0.2);
  // «Ese último detalle es importante…»: lee el README; en el editor baja al párrafo del transcriptor y se resalta
  M.lineas(["#r1"], w("Ese") - 0.1);
  M.clase("#r1-d", w("Ese") + 0.3, "dot ok"); M.on("#r1-r", w("Ese") + 0.3);
  const oT = (n) => document.querySelector("#rd-l" + n).offsetTop;
  tl.to("#rd-code", { y: -(oT(119) - 4), duration: 1.0, ease: "sine.inOut" }, w("Ese") + 0.1);
  tl.set("#rd-box", { top: oT(122) - 3, left: 26, width: 590, height: oT(126) - oT(122) + 6, borderColor: "rgba(10,132,255,.85)", backgroundColor: "rgba(10,132,255,.06)", borderRadius: 6 }, 0);
  W.resalte("#rd-box", w("convierte") - 0.2, w("revisa"));
  M.respuesta("#x1", w("presupuesto") - 0.1);
  // «Claude revisa todo lo que hace falta»: Docker
  M.on("#b0", w("revisa") - 0.05);
  M.clase("#b0-d", w("todo") + 0.2, "dot ok"); M.on("#b0-r", w("todo") + 0.2);
  // «lo levanta»: el instalador
  M.on("#b1", w("falta") - 0.1);
  M.off("#sp-a", w("levanta") - 0.3); M.on("#sp-b", w("levanta") - 0.3, "inline");
  M.clase("#b1-d", w("levanta") + 0.1, "dot ok"); M.on("#b1-r", w("levanta") + 0.1);
  tl.to("#v-panel", { height: "470px", duration: 0.5, ease: "power2.inOut" }, w("levanta"));
  // «si algo no arranca»: el transcriptor no arrancó
  M.on("#b2", w("si", 1) - 0.15);
  const tErr = w("arranca") - 0.1;
  M.clase("#b2-d", tErr, "dot err"); M.on("#b2-r", tErr); M.error(tErr);
  // «lo arregla»: lo reinicia, queda en marcha y el resumen con las direcciones
  M.respuesta("#x2", w("arranca") + 0.3);
  M.on("#b3", w("arregla") - 0.1);
  const tOk = w("arregla") + 0.25;
  M.clase("#b3-d", tOk, "dot ok"); M.on("#b3-r", tOk);
  M.off("#t-spin", tOk + 0.2);
  M.respuesta("#x3", tOk + 0.2); M.exito(tOk + 0.2);
  // el resumen, a tamaño de lectura
  W.zoom(tOk - 0.1, 1.35, { x: 980, y: 700 }, 0.7);
});
