Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // índices: El(0) proyecto(1) es(2) open(3) source(4) y(5) está(6) en(7) GitHub(8) te(9) dejo(10) el(11) link(12) en(13) la(14)
  //          descripción(15) Y(16) si(17) quieres(18) que(19) te(20) lo(21) implementemos(22) en(23) tu(24) negocio(25) escríbenos(26)
  M.ocultar(["#k1", "#bu", "#lk", "#cta", "#esc"], 0);
  M.up("#bu", 0.2);
  M.pop("#k1", t(3) - 0.1);
  const f = M.type("#tw-r", t(8) - 0.1, Math.max(0.03, Math.min(0.07, (tf(10) - t(8)) / 25)));
  M.parpadeo("#bk", 0.3, t(8) - 0.1, 1); M.parpadeo("#bk", f + 0.1, DUR + 1, 1);
  tl.to("#bu", { scale: 1.03, duration: 0.25, yoyo: true, repeat: 1 }, f + 0.1);
  M.pop("#lk", t(12) - 0.05);
  tl.to("#lk .flecha", { y: 8, duration: 0.35, yoyo: true, repeat: 3, ease: "sine.inOut" }, t(12) + 0.3);
  M.up("#cta", t(16) - 0.1);
  M.pop("#esc", Math.min(t(22), t(26) - 0.6));
  tl.to("#esc", { scale: 1.06, duration: 0.22, yoyo: true, repeat: 1 }, t(26));
  tl.to(".cz", { scale: 1.025, duration: DUR, ease: "none" }, 0);
});
