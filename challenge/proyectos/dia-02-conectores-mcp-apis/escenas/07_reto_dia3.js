Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#s9-b"], 0);
  M.up("#s9-a .kicker", 0.3);
  M.up(["#t0", "#t1", "#t2"], 0.6, { stagger: 0.18 });
  M.fin("#s9-cw", 1.1);
  [0, 1, 2].forEach((i) => {
    const t = 1.9 + i * 0.9;
    tl.to("#s9-cw", { y: -46, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, t - 0.2);
    tl.fromTo(`#f${i}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }, t);
  });
  M.blink("ck9", 4.4);
  M.fout("#s9-a", 5.4, 0.35);
  tl.set("#s9-b", { opacity: 1 }, 5.8);
  M.up("#s9-b .kicker", 5.85);
  tl.fromTo("#s9-l1", { opacity: 0, scale: 0.93 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 6.2);
  M.up("#s9-l2", 6.8);
});
