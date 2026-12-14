Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.up("#h0", 0.05);
  M.up("#h1", w("pensado") - 0.1);
  M.ocultar(["#v1", "#v2"], 0);
  M.pop("#v1", w("venden") - 0.05); M.pop("#v2", w("arriendan") - 0.05);
  tl.fromTo("#qe", { scale: 1 }, { scale: 1.05, transformOrigin: "0 0", duration: w("portal"), ease: "none" }, 0);
  M.up("#c1", w("portal") - 0.15);
  M.up("#c2", w("panel") - 0.15);
  M.up("#c3", w("empleado") - 0.15);
  M.pop("#wa", w("segundos") - 0.1);
  // las capturas se recorren despacio para que nada quede quieto
  tl.fromTo("#cards", { scale: 1 }, { scale: 1.03, transformOrigin: "50% 0", duration: 8, ease: "none" }, w("portal"));
  M.sonido(w("esperando"), "pop", { db: -6 });
  tl.to("#wa", { scale: 1.08, duration: 0.25, yoyo: true, repeat: 1 }, w("ningún"));
});
