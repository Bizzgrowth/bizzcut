Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const Y = 76;
  // elegimos el proveedor de IA
  M.cam("cam", 0, 1.05, { x: 768, y: 430 }, 0.01);
  M.cam("cam", w("elegimos") - 0.3, 1.55, { x: 560, y: 210 + Y }, 0.6);
  tl.to("#h1", { opacity: 1, duration: 0.2 }, w("proveedor") - 0.1);
  tl.to("#h1", { opacity: 0, duration: 0.2 }, w("pegamos") - 0.1);
  // pegamos la clave (de ejemplo, enmascarada)
  M.curIn("cur", w("pegamos") - 0.6, { x: 700, y: 520 });
  M.curTo("cur", w("pegamos") - 0.5, { x: 560, y: 354 + Y }, 0.4);
  M.clic("cur", w("pegamos") - 0.05);
  tl.set("#kc", { opacity: 0 }, w("pegamos") + 0.1);
  M.sonido(w("pegamos") + 0.1, "atajo", { db: -8 });
  tl.to("#h2", { opacity: 1, duration: 0.2 }, w("pegamos") + 0.1);
  M.cam("cam", w("pegamos") - 0.1, 1.9, { x: 560, y: 360 + Y }, 0.5);
  // y las respuestas automáticas quedan activas
  M.curTo("cur", w("respuestas") - 0.2, { x: 385, y: 431 + Y }, 0.4);
  tl.to("#h2", { opacity: 0, duration: 0.2 }, w("respuestas"));
  tl.to("#h3", { opacity: 1, duration: 0.2 }, w("respuestas"));
  M.clic("cur", w("quedan") - 0.1);
  M.cam("cam", w("quedan"), 2.1, { x: 400, y: 431 + Y }, 0.5);
});
