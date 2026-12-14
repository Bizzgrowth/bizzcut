Motor.iniciar("escena", (M) => {
  const { tl } = M;
  tl.set("#c1-s", { y: -1352 * 1.25 }, 0);
  M.curIn("cur", 0.1, pt(1250, 520));
  // «Bizzgrowth Ecommerce: tu tienda vendiendo por chat, con el stock real, a cualquier hora»
  marcar(tl, "#h1", w("Bizzgrowth") + 0.1);
  M.cam("cam", w("Bizzgrowth"), 1.15, pt(573, 150), 2.2);
  M.curTo("cur", 0.6, pt(1180, 600), 2.0);
});
