Motor.iniciar("escena", (M) => {
  // Vamos(0) a(1) construirlo(2) — tarjetas seguidas; la pausa después de la frase deja leerlas
  const { tl } = M;
  M.ocultar(["#kk", "#hh", "#p0", "#p1", "#p2", "#p3", "#f1", "#f2", "#f3"], 0);
  M.up("#kk", 0.05); M.up("#hh", 0.12);
  [0, 1, 2, 3].forEach((k) => {
    const x = t(1) + k * 0.2;
    if (k) tl.fromTo(`#f${k}`, { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.25 }, x - 0.1);
    tl.fromTo(`#p${k}`, { opacity: 0, y: 40, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, x);
    M.sonido(x + 0.03, "pop", { db: -8, tono: k });
  });
  M.salta("#cw", t(2) + 0.5, -18);
  tl.to(".ag", { scale: 1.025, duration: DUR, ease: "none" }, 0);
});
