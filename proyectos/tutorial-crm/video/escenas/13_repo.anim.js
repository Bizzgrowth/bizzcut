Motor.iniciar("escena", (M) => {
  // El(0) repositorio(1) es(2) open(3) source(4) y(5) te(6) dejo(7) enlace(8) en(9) la(10) descripción(11)
  const { tl } = M;
  M.ocultar(["#k1", "#bu", "#lk"], 0);
  M.up("#bu", 0.02);
  const f = M.type("#tw-r", 0.15, { pegar: true });
  M.parpadeo("#bk", f + 0.05, DUR + 1, 1);
  tl.to("#bu", { scale: 1.03, duration: 0.25, yoyo: true, repeat: 1 }, t(1));
  M.pop("#k1", t(3) - 0.1);
  M.pop("#lk", t(8) - 0.1);
  tl.to("#lk .flecha", { y: 8, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, t(8) + 0.2);
  tl.to(".cz", { scale: 1.025, duration: DUR, ease: "none" }, 0);
});
