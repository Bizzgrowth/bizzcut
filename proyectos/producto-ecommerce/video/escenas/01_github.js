Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const sc = (t, yCss, d) => tl.to("#c1-s", { y: -yCss * 1.25, duration: d, ease: "sine.inOut" }, t);
  // abre directamente en el README del repo (título y lema), sin la raíz del repo ni la fila del commit
  tl.set("#c1-s", { y: -1352 * 1.25 }, 0);
  M.curIn("cur", 0.2, pt(1250, 520));
  M.curTo("cur", 0.4, pt(1180, 600), 1.6);
  marcar(tl, "#h2", 0.3, w("clienta") - 0.15);
  // «una clienta pregunta por una talla a las once de la noche, nadie le responde»: la tabla de dolores, fila 1
  const tD = w("clienta") - 0.1;
  sc(tD, 2060, 1.7);
  M.camL("cam", tD + 0.3, 1.2, 52, 445, 1.6);
  marcar(tl, "#h1", w("talla") - 0.1, w("Bizzgrowth") - 0.25);
  // «Bizzgrowth Ecommerce es la atención con IA…»: las capturas reales del producto
  const tB = w("Bizzgrowth") - 0.1;
  M.camReset("cam", tB, 1.4);
  sc(tB, 2862, 1.9);
  M.curTo("cur", tB + 0.4, pt(1250, 470), 1.2);
});
