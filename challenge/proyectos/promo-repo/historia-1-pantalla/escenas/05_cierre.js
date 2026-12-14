// 05 · Cierre. T0 = 56,8.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  fondoV(M);
  subsV(M);
  // ---------- tres cosas que ya no hacen falta (se tachan en su palabra) ----------
  const tramos = [[127, 130], [131, 134], [135, 139]];
  tramos.forEach(([a, z], i) => {
    const t = W(a) - 0.15;
    tl.fromTo(`#c5c${i}`, { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: 0.55, ease: "power3.out", immediateRender: false }, Math.max(0.02, t));
    sfx(M, Math.max(0.02, t), "tarjeta", { i });
    tl.to(`#c5t${i}`, { scaleX: 1, duration: 0.35, ease: "power2.inOut" }, W(z) + 0.05);
    tl.to(`#c5c${i} .c5-lab span, #c5c${i} .c5-ico`, { opacity: 0.38, duration: 0.3 }, W(z) + 0.2);
    sfx(M, W(z) + 0.05, "tachar", { i });
  });
  // las horas corren mientras dice «pasar horas»
  tl.fromTo("#c5-aguja", { rotation: 0, transformOrigin: "24px 25px" }, { rotation: 720, duration: W(134) - W(132) + 0.3, ease: "power2.in", immediateRender: false }, W(132));
  const tOut = W(139) + 0.32;
  [0, 1, 2].forEach((i) => tl.to(`#c5c${i}`, { opacity: 0, y: -40, scale: 0.94, duration: 0.25, ease: "power2.in" }, tOut + i * 0.03));

  // ---------- «Tú solo hablas.» ----------
  const tT = W(140) - 0.12;
  tl.fromTo("#c5-cam", { opacity: 0, scale: 0.85, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.6, ease: "power3.out", immediateRender: false }, tT);
  sfx(M, tT, "aparece");
  bocaV(M, "av5", tT, DUR);
  $$(".lw").forEach((w) => {
    const k = +w.dataset.k;
    tl.fromTo(w, { opacity: 0, y: 30, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(2)", immediateRender: false }, W(k) - 0.04);
  });

  // ---------- «Lo demás se arma solo.»: las pantallas llegan y la cara pasa a la esquina ----------
  const tA = W(143) - 0.1;
  const desde = [{ x: -700, y: -200, r: -14 }, { x: 700, y: -260, r: 12 }, { x: -640, y: 120, r: 10 }, { x: 0, y: 0, r: 0 }];
  const hasta = [{ x: -40, y: -70, r: -6, s: 0.86 }, { x: 40, y: -40, r: 5, s: 0.9 }, { x: -20, y: -16, r: -2.5, s: 0.95 }, { x: 0, y: 0, r: 0, s: 1 }];
  [0, 1, 2, 3].forEach((i) => {
    const t = tA + i * 0.13;
    tl.fromTo(`#c5s${i}`, { opacity: 0, x: desde[i].x, y: desde[i].y, rotation: desde[i].r, scale: i === 3 ? 0.6 : 0.8 },
      { opacity: 1, x: hasta[i].x, y: hasta[i].y, rotation: hasta[i].r, scale: hasta[i].s, duration: 0.6, ease: "power3.out", immediateRender: false }, t);
    if (i < 3) tl.to(`#c5s${i}`, { filter: "brightness(.45)", duration: 0.4 }, t + 0.5);
    sfx(M, t, "vuela", { i });
  });
  // la cámara al recuadro de la esquina (abajo a la derecha del cuadro principal)
  tl.set("#c5-cam", { zIndex: 5 }, tA);
  tl.to("#c5-cam", { x: 880 - 24 - 340 * 0.42 / 2 - (316 + 170), y: 863 - 24 - 410 * 0.42 / 2 - (360 + 205), scale: 0.42, duration: 0.75, ease: "power3.inOut" }, tA + 0.3);
  tl.to("#c5-cam .cam-card", { boxShadow: "0 0 0 7px rgba(255,255,255,.92), 0 24px 60px rgba(0,0,0,.6)", duration: 0.5 }, tA + 0.5);
  // «solo»: golpe final y barrido de luz
  const tS = W(147);
  tl.fromTo("#c5-comp", { scale: 1.035, transformOrigin: "486px 640px" }, { scale: 1, duration: 0.5, ease: "power3.out", immediateRender: false }, tS);
  tl.fromTo("#c5-luz", { opacity: 1, backgroundPosition: "120% 0" }, { backgroundPosition: "-60% 0", duration: 0.8, ease: "power2.inOut", immediateRender: false }, tS);
  tl.to("#c5-luz", { opacity: 0, duration: 0.2 }, tS + 0.8);
  sfx(M, tS, "golpe");
});
