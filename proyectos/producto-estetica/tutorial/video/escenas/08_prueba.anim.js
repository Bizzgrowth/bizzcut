Motor.iniciar("escena", (M) => {
  const W = V3(M), { tl } = M;
  const m = M.medir({ caja: [".tecleo", 0.3, 0.5], env: ["#btn", 0.5, 0.5] });
  // «Y la ponemos a prueba»: IA › Probar
  M.curIn("cur", 0.05, { x: 1000, y: 560 });
  W.rotulo("#rot", 0.3, DUR - 0.3);
  M.curTo("cur", 0.45, m.caja, 0.7);
  M.clic("cur", w("quiero") - 0.2);
  // el mensaje del cliente, mientras la voz lo dice
  const tT = w("quiero") - 0.05;
  const largo = document.querySelector("#tw-cli").textContent.length;
  const fT = M.type("#tw-cli", tT, (w("manana", 1, true) - tT) / largo);
  M.curTo("cur", fT - 0.1, m.env, 0.35);
  M.clic("cur", fT + 0.3);
  // la respuesta: precio, horas libres reales, seña
  const tR = fT + 0.45;
  tl.set("#c2", { opacity: 1 }, tR); tl.set("#c1", { opacity: 0 }, tR + 0.05);
  tl.set("#c2-s", { y: -SCR.r0 }, 0);
  M.sonido(tR, "respuesta");
  M.fout("#cur", tR + 0.1, 0.2);
  W.zoom(tR + 0.15, 1.12, { x: 590, y: 600 }, 0.8);   // borde izquierdo quieto: barra lateral y panel derecho enteros
  W.resalte("#h-pre", w("precio") - 0.15, w("horarios") - 0.15);
  W.resalte("#h-hor", w("horarios") - 0.15, w("pide") - 0.3);
  W.scroll("#c2-s", w("reales") - 0.1, SCR.r1, 0.7);
  W.resalte("#h-sen", w("pide") - 0.2);
});
