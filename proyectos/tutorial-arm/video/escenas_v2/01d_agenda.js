Motor.iniciar("escena", (M) => {
  M.up("#h", 0, 0.3);
  ["#p1", "#p2", "#p3", "#p4"].forEach((s, i) => M.pop(s, 0.15 + i * 0.12, 0.25));
  M.tl.fromTo("#ag", { scale: 1 }, { scale: 1.03, duration: DUR, ease: "none" }, 0);
});
