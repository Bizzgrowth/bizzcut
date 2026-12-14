Motor.iniciar("escena", (M) => {
  // porque(0) el(1) futuro(2) de(3) los(4) negocios(5) no(6) es(7) tener(8) más(9) herramientas(10) es(11) construir(12)
  // sistemas(13) que(14) trabajen(15) por(16) ti(17)
  const { tl } = M;
  M.ocultar(["#l1", "#l2"], 0);
  M.up("#l1", Math.max(0.1, t(1) - 0.25));
  M.up("#l2", t(11) - 0.2);
  tl.to("#ac", { backgroundSize: "100% 6px", duration: 0.45, ease: "power2.out" }, t(13));
  tl.to("#ac2", { backgroundSize: "100% 6px", duration: 0.7, ease: "power2.out" }, t(14));
  tl.to(".fr", { scale: 1.03, duration: DUR, ease: "none" }, 0);
});
