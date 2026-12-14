Motor.iniciar("escena", (M) => {
  const { tl } = M;
  bajarYa(M, "#c0-s", 0, 452);
  M.ocultar("#cur", 0);
  // «Después de la visita, el maestro manda una nota de voz desde la obra con las medidas»
  tl.fromTo("#ph", { y: 1100 }, { y: 0, duration: 0.9, ease: "power3.out" }, 0.2);
  M.on("#b1", w("nota"), "flex"); M.sonido(w("nota"), "envio", { db: -8 });
  msgOut(M, "b2", w("medidas") - 0.2);
  // «Al minuto recibe el presupuesto por partidas»: el borrador en el chat y en Presupuesto por audio
  msgIn(M, "w", "b3", w("recibe"), 1.0);
  const dir = M.medir({ a: ["#sf-addr", 0.5, 0.5] }).a;
  M.curIn("cur", w("minuto") - 0.9, pt(1150, 380));
  M.curTo("cur", w("minuto") - 0.8, dir, 0.7);
  M.clic("cur", w("minuto"));
  M.cargar("sf", w("minuto") + 0.05, 0.5);
  estado(tl, "#c0", "#c1", w("recibe") + 0.1); estado(tl, "#f0", "#f1", w("recibe") + 0.1);
  M.curTo("cur", w("recibe") + 0.2, pt(1180, 330), 0.8);
  // «con la lista de precios de la empresa»: las partidas con su precio unitario
  bajar(M, "#c1-s", w("partidas") - 0.2, 760, 1.3);
  M.curTo("cur", w("partidas"), pt(1330, 470), 1.0);
  marcar(tl, "#h2", w("lista"), w("pregunta") - 0.2);
  // «y le pregunta lo que falta»
  bajar(M, "#c1-s", w("pregunta") - 0.1, 0, 1.0);
  M.curTo("cur", w("pregunta"), pt(1200, 560), 1.0);
  marcar(tl, "#h1", w("pregunta") + 0.7, w("Aprobar") + 0.7);
  // «Escribe "Aprobar"»: responde lo que faltaba y aprueba; el presupuesto queda aprobado con su orden
  msgOut(M, "b4", w("falta") + 0.45);
  msgOut(M, "b5", w("Aprobar"));
  msgIn(M, "w", "b6", w("Aprobar") + 0.75, 0.5);
  estado(tl, "#c1", "#c2", w("Aprobar") + 0.85);
  marcar(tl, "#h3", w("Aprobar") + 0.95, w("sale") + 0.3);
  // «y sale el PDF con logo e IVA, listo para el cliente»: clic en Ver PDF
  M.curTo("cur", w("Aprobar") + 0.6, pt(1376, 424), 0.8);
  tl.to("#ph", { y: 1100, duration: 0.7, ease: "power2.in" }, w("sale") - 0.7);
  M.clic("cur", w("sale"));
  M.cargar("sf", w("sale") + 0.05, 0.4);
  estado(tl, null, "#c3", w("sale") + 0.35);
  M.curTo("cur", w("sale") + 0.5, pt(1340, 300), 0.8);
  marcar(tl, "#h4", w("logo") - 0.2, w("IVA") - 0.4);
  bajar(M, "#c3-s", w("IVA") - 0.6, 600, 1.2);
  marcar(tl, "#h5", w("IVA") + 0.5);
});
