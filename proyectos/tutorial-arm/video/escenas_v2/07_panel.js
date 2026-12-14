Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const Y = 76;
  M.ocultar(["#db", "#ld", "#em"], 0);
  const hlOn = (s, t, t2) => { tl.to(s, { opacity: 1, duration: 0.2 }, t); if (t2) tl.to(s, { opacity: 0, duration: 0.2 }, t2); };
  // entra al panel
  M.cam("cam", 0, 1.2, { x: 768, y: 430 }, 0.01);
  const tD = w("panel") - 0.1;
  M.camReset("cam", tD, 0);
  tl.set("#db", { opacity: 1 }, tD); M.sonido(tD, "clic", { db: -10 });
  // leads, citas y conversión
  M.cam("cam", w("leads") - 0.3, 1.45, { x: 1040, y: 320 + Y }, 0.8);
  hlOn("#h1", w("leads") - 0.05, w("citas") - 0.05);
  hlOn("#h2", w("citas") - 0.05, w("conversión") - 0.05);
  hlOn("#h3", w("conversión") - 0.05, w("Los") - 0.2);
  // leads calificados, con lo que buscan y su presupuesto
  const tL = w("Los") - 0.1;
  M.camReset("cam", tL, 0);
  tl.set("#ld", { opacity: 1 }, tL); M.sonido(tL, "clic", { db: -10 });
  M.cam("cam", tL + 0.1, 1.45, { x: 900, y: 470 + Y }, 0.9);
  M.cam("cam", w("buscan") - 0.2, 1.9, { x: 1230, y: 470 + Y }, 0.8);
  // el Empleado IA, paso a paso
  const tE = w("empleado") - 0.15;
  M.camReset("cam", tE, 0);
  tl.set("#em", { opacity: 1 }, tE); M.sonido(tE, "clic", { db: -10 });
  M.cam("cam", tE + 0.1, 1.3, { x: 880, y: 520 + Y }, 0.9);
  M.cam("cam", w("configuras") - 0.2, 1.55, { x: 840, y: 520 + Y }, 0.8);
  hlOn("#h4", w("Reglas") - 0.05, w("tono") - 0.05);
  hlOn("#h5", w("tono") - 0.05, w("agenda") - 0.05);
  hlOn("#h6", w("agenda") - 0.05, w("mensajes") - 0.05);
  hlOn("#h7", w("mensajes") - 0.05);
  M.cam("cam", w("mensajes") - 0.15, 1.6, { x: 840, y: 400 + Y }, 0.5);
});
