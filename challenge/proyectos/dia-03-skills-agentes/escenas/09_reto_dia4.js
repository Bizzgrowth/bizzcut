Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.ocultar(["#s9-b", "#s9-cw", "#s9-cw2"], 0);

  // 1 · el reto: tu documento → skill → agente que lo revisa
  M.up("#s9-k", 0.3);
  M.up("#r3-t0", 0.7);
  tl.fromTo("#r3-s0", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power2.out" }, 1.4);
  M.up("#r3-t1", 1.6);
  tl.fromTo("#r3-s1", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power2.out" }, 2.4);
  M.up("#r3-t2", 2.6);

  // 2 · #Día3 y Clawd que cae a su lado (por detrás de las tarjetas) y celebra
  tl.fromTo("#s9-h", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.7, ease: "expo.out" }, 3.5);
  M.sonido(3.52, "pop");
  tl.set("#s9-cw", { opacity: 1 }, 3.8);
  M.aterriza("#s9-cw", "#ck9", 3.8, -760);
  M.salta("#s9-cw", 4.65, -60);
  M.fout("#s9-a", 5.9, 0.35);

  // 3 · mañana: Día 4 · Prompt and AI engineering
  tl.set("#s9-b", { opacity: 1 }, 6.3);
  M.up("#s9-bk", 6.35);
  tl.fromTo("#s9-l1", { opacity: 0, scale: 0.93 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 6.65);
  tl.set("#s9-cw2", { opacity: 1 }, 6.8);
  M.aterriza("#s9-cw2", "#ck9b", 6.8, -820);
  M.up("#s9-l2", 7.25);
  M.blink("ck9b", 8.7);
  // calma: 7,9 → 11 s
});
