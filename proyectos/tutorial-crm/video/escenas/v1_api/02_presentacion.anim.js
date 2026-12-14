Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // índices: Te(0) presento(1) un(2) CRM(3) open(4) source(5) que(6) puedes(7) instalar(8) y(9) adaptar(10) a(11) tu(12) negocio(13)
  M.ocultar(["#logo", "#ttl", "#tag", "#ch1", "#ch2", "#ch3"], 0);
  tl.fromTo("#logo", { opacity: 0, scale: 0.6, rotation: -8 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.6, ease: "back.out(1.8)" }, Math.max(0.15, t(0) - 0.2));
  M.sonido(Math.max(0.15, t(0) - 0.2) + 0.05, "pop", { db: -6 });
  M.up("#ttl", t(3) - 0.15);
  M.pop("#ch1", t(4)); M.pop("#ch2", t(5) + 0.1);
  M.up("#tag", t(8) - 0.2);
  M.pop("#ch3", t(10));
  tl.to(".pres", { scale: 1.03, duration: DUR, ease: "none" }, 0);
});
