Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#kk", "#hh", "#p0", "#p1", "#p2", "#p3", "#f1", "#f2", "#f3"], 0);
  M.up("#kk", 0.15); M.up("#hh", t(4) - 0.2);
  const tt = [t(6), t(9), t(10), t(15)];
  tt.forEach((x, k) => {
    if (k) tl.fromTo(`#f${k}`, { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.3 }, x - 0.15);
    tl.fromTo(`#p${k}`, { opacity: 0, y: 40, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, x - 0.1);
    M.sonido(x - 0.05, "pop", { db: -6, tono: k });
  });
  M.blink("cw", t(12)); M.salta("#cw", t(11) + 0.1, -18);
  tl.to(".ag", { scale: 1.025, duration: DUR, ease: "none" }, 0);
});
