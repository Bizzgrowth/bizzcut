Motor.iniciar("escena", (M) => {
  const { tl } = M;
  M.curIn("cur", 0.1, pt(820, 330));
  // 1 · abre Bizz (la mascota abajo a la derecha)
  const tA = Math.max(1.2, w("Bizz") - 0.1);
  M.curTo("cur", tA - 1.0, pt(1452, 700), 0.9);
  M.clic("cur", tA);
  tl.fromTo("#b1", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.25, ease: "power2.out" }, tA + 0.08);
  M.curTo("cur", tA + 0.4, pt(1250, 557), 0.7);
  // 2 · le escribe la pregunta
  const tE = Math.max(tA + 1.3, w("escribes") - 0.1), dE = 1.2;
  M.clic("cur", tE - 0.3);
  M.curTo("cur", tE - 0.1, pt(1190, 632), 0.4);                                // el puntero se aparta del texto
  tl.set("#b2", { opacity: 1 }, tE); tl.set("#tq", { opacity: 1 }, tE); tl.set("#b1", { opacity: 0 }, tE + 0.02);
  tl.fromTo("#tq", { clipPath: "inset(0px 0px 0px 0%)" }, { clipPath: "inset(0px 0px 0px 100%)", duration: dE, ease: "steps(50)", immediateRender: false }, tE);
  M.sonido(tE, "escribir", { dur: dE + 0.1 });
  // 3 · también se le habla (llamada de voz) o se le manda una imagen (adjunto)
  M.curTo("cur", Math.max(tE + dE - 0.4, w("hablas") - 0.4), C.bz_voice, 0.5);
  M.curTo("cur", Math.max(tE + dE + 0.4, w("imagen") - 0.6), C.bz_attach, 0.45);
  // 4 · enviar → la respuesta llega línea a línea
  const tS = Math.max(tE + dE + 1.2, w("responde") - 0.35);
  M.curTo("cur", tS - 0.7, C.bz_send, 0.6);
  M.clic("cur", tS);
  tl.set("#b3", { opacity: 1 }, tS + 0.1); tl.set("#tr", { opacity: 1 }, tS + 0.1); tl.set("#b2, #tq", { opacity: 0 }, tS + 0.12);
  const cortes = [238, 268, 298, 324, 352, 382, 414];
  const t0 = tS + 0.6, paso = Math.min(0.32, Math.max(0.18, (w("solicitud") - t0) / cortes.length));
  cortes.forEach((y, i) => tl.set("#tr", { top: y, height: Math.max(0, 414 - y) }, t0 + i * paso));
  M.sonido(t0, "respuesta");
  M.curTo("cur", tS + 0.3, pt(1250, 470), 0.8);
});
