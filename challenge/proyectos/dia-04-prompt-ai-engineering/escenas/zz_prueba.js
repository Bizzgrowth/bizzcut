Motor.iniciar("escena", (M) => {
  const { tl } = M;
  tl.set("#m1", { opacity: 1 }, 0.5);
  tl.to("#pg", { y: -600, duration: 2, ease: "power2.inOut" }, 1);
});
