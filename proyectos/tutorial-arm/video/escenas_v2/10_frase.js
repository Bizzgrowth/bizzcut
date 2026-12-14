Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#l2", "#l3", "#l4"], 0);
  M.up("#l1", 0.0, 0.35);
  M.up("#l2", w("no") - 0.1);
  M.up("#l3", w("construir") - 0.15);
  M.up("#l4", w("trabajen") - 0.15);
  tl.fromTo("#fr", { scale: 1 }, { scale: 1.04, transformOrigin: "30% 50%", duration: DUR, ease: "none" }, 0);
});
