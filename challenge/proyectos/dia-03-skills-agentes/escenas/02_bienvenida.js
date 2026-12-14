Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  // ---- medidas: el título arranca centrado en pantalla y luego sube y se achica (sin el kicker)
  const tit = document.querySelector("#b3-tit"), kick = document.querySelector("#b3-k");
  const top0 = tit.offsetTop, H = tit.offsetHeight;
  const yCentro = (1080 - H) / 2 - top0;
  const S = 0.6, yArriba = 40 - top0 - (kick.offsetHeight + 14) * S;   // "Día 3" queda a 40 px del borde
  const fl = document.querySelector("#b2-fl"), L = fl.getTotalLength();
  tl.set("#b3-tit", { y: yCentro, transformOrigin: "50% 0%" }, 0);
  tl.set(fl, { strokeDasharray: L, strokeDashoffset: L }, 0);
  M.ocultar(["#b3-msg", "#b3-fl", "#b3-cot", "#b3-sello", "#b3-cl"], 0);

  // 1 · Día 3 · Skills y Agentes
  M.up("#b3-k", 0.2);
  tl.fromTo("#b3-d", { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 0.45);
  M.up("#b3-s", 0.95);
  tl.to("#b3-tit", { y: yArriba, scale: S, duration: 0.8, ease: "power3.inOut" }, 2.7);
  M.fout("#b3-k", 2.7, 0.3);

  // 2 · el pedido: a quién y qué
  tl.fromTo("#b3-msg", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.6, ease: E }, 3.3);
  M.sonido(3.33, "pop");

  // 3 · la factura real: la flecha se dibuja y la factura se arma de arriba abajo
  tl.set("#b3-fl", { opacity: 1 }, 4.4);
  tl.to(fl, { strokeDashoffset: 0, duration: 0.4, ease: "power2.out" }, 4.4);
  tl.set("#b3-cot", { opacity: 1 }, 4.7);
  tl.fromTo("#b3-cot", { clipPath: "inset(0% 0% 100% 0% round 12px)", y: 20 },
    { clipPath: "inset(0% 0% 0% 0% round 12px)", y: 0, duration: 1.1, ease: "power2.out" }, 4.7);
  M.sonido(4.75, "archivo");
  tl.set("#b3-cl", { opacity: 1 }, 5.2);
  M.aterriza("#b3-cl", "#ck3", 5.2, -700);
  M.blink("ck3", 6.2);

  // 4 · el auditor la revisa: sello "Lista para enviar" que cae sobre la factura
  tl.fromTo("#b3-sello", { opacity: 0, scale: 1.7, rotation: -12 }, { opacity: 1, scale: 1, rotation: -4, duration: 0.32, ease: "back.out(1.6)" }, 7.0);
  tl.fromTo("#b3-cotw", { x: 0 }, { x: 4, duration: 0.05, yoyo: true, repeat: 3, ease: "none", immediateRender: false }, 7.3);
  M.exito(7.25);
  M.salta("#b3-cl", 7.35, -60);
  M.blink("ck3", 9.2);
  // calma: 7,7 → 11 s
});
