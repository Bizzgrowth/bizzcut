Motor.iniciar("escena", (M) => {
  // hoy(0) te(1) voy(2) a(3) mostrar(4) cómo(5) hacerlo(6) utilizando(7) un(8) proyecto(9) open(10) source(11) de(12) GitHub(13)
  // y(14) Claude(15) Code(16)
  const { tl } = M;
  M.ocultar(["#logo", "#ttl", "#ch1", "#ch2", "#ch3"], 0);
  tl.fromTo("#logo", { opacity: 0, scale: 0.6, rotation: -8 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.6, ease: "back.out(1.8)" }, 0.1);
  M.sonido(0.15, "pop", { db: -6 });
  M.up("#ttl", t(4) - 0.2);
  M.pop("#ch1", t(10) - 0.05);
  M.pop("#ch2", t(13) - 0.05);
  M.pop("#ch3", t(15) - 0.05);
  M.salta("#cwc", t(16) + 0.1, -10);
  tl.to(".pres", { scale: 1.03, duration: DUR, ease: "none" }, 0);
});
