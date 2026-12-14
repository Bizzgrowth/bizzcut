Motor.iniciar("escena", (M) => {
  M.pop("#lg", 0.05, 0.5);
  M.up("#sb", w("mostrar") - 0.1);
  M.ocultar(["#c1", "#c2", "#c3"], 0);
  M.pop("#c1", w("Open") - 0.05); M.pop("#c2", w("GitHub") - 0.05); M.pop("#c3", w("Cloud") - 0.05);
  M.tl.fromTo("#lam", { scale: 1 }, { scale: 1.035, duration: DUR, ease: "none" }, 0);
});
