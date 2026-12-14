Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#c1", "#c2", "#c3", "#m1", "#m2", "#o1", "#o2", "#o3"], 0);
  M.up("#h", 0.02, 0.3);
  M.up("#c1", w("atiende") - 0.15); M.up("#c2", w("califica") - 0.15); M.up("#c3", w("agenda") - 0.15);
  M.pop("#m1", w("marca") - 0.1);
  M.pop("#m2", w("inteligencia") - 0.05);
  tl.to("#m2", { scale: 1.08, duration: 0.25, yoyo: true, repeat: 1 }, w("24"));
  tl.fromTo("#cards", { scale: 1 }, { scale: 1.03, transformOrigin: "50% 0", duration: 8, ease: "none" }, w("atiende"));
  // y esto es solo el comienzo
  const tC = w("esto") - 0.2;
  tl.set("#co", { opacity: 1 }, tC);
  M.up("#ct", tC + 0.05);
  M.pop("#o1", w("modificarlo") - 0.1); M.pop("#o2", w("agregar") - 0.1); M.pop("#o3", w("integrar") - 0.1);
  tl.fromTo("#co", { scale: 1 }, { scale: 1.04, duration: DUR - tC, ease: "none", immediateRender: false }, tC);
});
