Motor.iniciar("escena", (M) => {
  const { tl } = M;
  tl.set("#cur", { opacity: 0 }, 0);
  tl.fromTo("#cam", { scale: 1, x: 0, y: 0 }, { scale: 1.12, x: -1920 * 0.12 * 0.85, y: -1080 * 0.12 * 0.4, duration: DUR, ease: "sine.inOut" }, 0);
});
