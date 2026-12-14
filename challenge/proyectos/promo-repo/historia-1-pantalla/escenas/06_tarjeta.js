// 06 · Tarjeta final. T0 = 67,2.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  fondoV(M);
  tl.fromTo("#t6-card", { opacity: 0, y: 60, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.7, ease: "power3.out", immediateRender: false }, 0.02);
  tl.fromTo("#t6-ico", { opacity: 0, scale: 0.4, rotation: -20 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.6, ease: "back.out(2)", immediateRender: false }, 0.2);
  sfx(M, 0.05, "tarjeta_final");
  tl.fromTo("#t6-q", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out", immediateRender: false }, W(148) - 0.05);
  [153, 154, 155].forEach((k, i) => tl.fromTo(`#t6-w${i}`, { opacity: 0, y: 40, scale: 0.85 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }, W(k) - 0.05));
  sfx(M, W(153) - 0.05, "dm");
  // el avioncito sale volando y vuelve
  tl.to("#t6-ico svg", { x: 26, y: -26, opacity: 0, duration: 0.3, ease: "power2.in" }, W(155) + 0.05);
  tl.fromTo("#t6-ico svg", { x: -26, y: 26, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.35, ease: "power2.out", immediateRender: false }, W(155) + 0.38);
  tl.fromTo("#t6-tag", { opacity: 0 }, { opacity: 1, duration: 0.5, immediateRender: false }, W(155) + 0.6);
  tl.to("#t6-card", { scale: 1.02, duration: DUR - W(155) - 0.5, ease: "sine.inOut" }, W(155) + 0.4);
});
