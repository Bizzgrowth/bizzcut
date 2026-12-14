Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#os", "#gh", "#ln"], 0);
  M.pop("#lg", 0.02, 0.35);
  M.up("#gh", w("repositorio") - 0.1);
  M.type("#g1", w("repositorio") + 0.05, 0.022);
  M.up("#os", w("open") - 0.1);
  M.up("#ln", w("enlace") - 0.1);
  tl.to("#gh", { boxShadow: "0 0 0 4px rgba(217,101,59,.55), 0 14px 44px rgba(60,45,30,.10)", duration: 0.3 }, w("descripción"));
  tl.fromTo("#ci", { scale: 1 }, { scale: 1.04, duration: DUR, ease: "none" }, 0);
});
