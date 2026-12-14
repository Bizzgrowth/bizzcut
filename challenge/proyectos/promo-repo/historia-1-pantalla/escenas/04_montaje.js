// 04 · El montaje. T0 = 42,4.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  fondoV(M);
  subsV(M);
  const pt = M.medir({ k0: "#m4k0", k1: "#m4k1", k2: "#m4k2", k3: "#m4k3" });
  camSet(M, 0, 1.0, { x: 486 / 1.25, y: 800 / 1.25 });
  camV(M, 0.01, 1.035, { x: 486 / 1.25, y: 800 / 1.25 }, DUR - 0.02, 800, 486, "sine.inOut");

  // ---------- 1a · «Cada frase se volvió una pantalla»: cada frase con su pantalla ----------
  [94, 95, 97, 99].forEach((k, i) => {
    const t = Math.max(0.05, W(k) - 0.05);
    tl.fromTo(`#m4c${i}`, { opacity: 0, y: 40, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }, t);
    sfx(M, t, "tarjeta", { i });
  });
  // ---------- 1b · «justo en la palabra exacta»: cada pantalla se alinea con su palabra en la voz ----------
  const tF = W(100) - 0.2;
  tl.to(".m4-a1", { opacity: 1, duration: 0.4 }, tF - 0.1);
  [0, 1, 2, 3].forEach((i) => {
    const c = $(`#m4c${i}`), x0 = c.offsetLeft + 195, y0 = c.offsetTop + 56 + 109.5, p = pt["k" + i];
    const t = tF + i * 0.08;
    tl.to(`#m4c${i}`, { x: p.x - x0, y: p.y - y0, scale: 0.34, transformOrigin: "195px 165.5px", duration: 0.7, ease: "power3.inOut" }, t);
    tl.to(`#m4c${i}`, { opacity: 0, duration: 0.15 }, t + 0.62);
    tl.fromTo(`#m4k${i}`, { opacity: 0 }, { opacity: 1, duration: 0.12, immediateRender: false }, t + 0.6);
    sfx(M, t, "vuela", { i });
  });
  [0, 1, 2, 3].forEach((i) => {
    const t = W(103) - 0.1 + i * 0.07;
    tl.fromTo(`#m4m${i}`, { opacity: 0, scaleY: 0, transformOrigin: "50% 100%" }, { opacity: 1, scaleY: 1, duration: 0.35, ease: "power3.out", immediateRender: false }, t);
  });
  tl.to(".m4-mk", { filter: "brightness(1.8)", duration: 0.12, yoyo: true, repeat: 1 }, W(104));
  sfx(M, W(104), "encaje");

  // ---------- 2 · «Después, el montaje»: el editor se arma ----------
  const tE = W(105) - 0.15;
  tl.to("#m4-tl", { y: 260, duration: 0.8, ease: "power3.inOut" }, tE);
  tl.fromTo("#m4-pv", { opacity: 0, y: -40, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.8, ease: "power3.out" }, tE + 0.15);
  sfx(M, tE + 0.15, "editor");
  bocaV(M, "av4", tE, DUR);
  $$(".m4-ico").forEach((e, i) => tl.fromTo(e, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out", immediateRender: false }, tE + 0.5 + i * 0.08));
  tl.fromTo(".m4-v1", { opacity: 1, clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: "power2.out", immediateRender: false }, W(106) - 0.1);
  tl.to(".m4-mk", { opacity: 0.35, duration: 0.4 }, W(106));
  tl.fromTo("#m4-regla", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, W(107) - 0.2);
  tl.fromTo("#m4-ph", { opacity: 0, x: 0 }, { opacity: 1, duration: 0.25, immediateRender: false }, W(107));

  // ---------- 3 · «Su cara pasó a una esquina» ----------
  const tC = W(110) - 0.1;
  tl.set("#m4s0", { opacity: 1 }, tC);
  tl.to("#m4-cam", { scale: 0.3, x: -22, y: -22, borderRadius: 56, boxShadow: "0 0 0 8px rgba(255,255,255,.9), 0 30px 60px rgba(0,0,0,.6)", duration: 0.8, ease: "power3.inOut" }, tC);
  sfx(M, tC, "esquina");

  // ---------- 4 · «Los silencios se cortaron» ----------
  const gaps = $$(".m4-gap");
  gaps.forEach((g) => tl.set(g, { attr: { class: "m4-col m4-gap rojo" } }, W(115)));
  gaps.forEach((g, i) => {
    const t = W(116) - 0.12 + i * 0.07;
    tl.fromTo(g.querySelectorAll(".m4-cut"), { opacity: 0, scaleY: 0.3 }, { opacity: 1, scaleY: 1, duration: 0.1, immediateRender: false }, t);
    tl.to(g.querySelectorAll(".m4-cut"), { opacity: 0, duration: 0.2 }, t + 0.35);
    sfx(M, t, "corte", { i });
  });
  gaps.forEach((g) => tl.to(g, { width: 0, opacity: 0, duration: 0.5, ease: "power3.inOut" }, W(117)));
  sfx(M, W(117), "ripple");

  // ---------- 5 · «Y cada pantalla entró a tiempo, una tras otra»: reproducción ----------
  const paradas = [[W(118) - 0.1, 0], [W(120), 12], [W(121), 172], [W(124), 332], [W(126), 477], [DUR - 0.02, 596]];
  for (let i = 1; i < paradas.length; i++) {
    const [ta, xa] = paradas[i - 1], [tb, xb] = paradas[i];
    tl.fromTo("#m4-ph", { x: xa }, { x: xb, duration: tb - ta, ease: "none", immediateRender: false }, ta);
  }
  [W(120), W(121), W(124), W(126)].forEach((t, i) => {
    if (i > 0) { tl.set(`#m4s${i}`, { opacity: 1 }, t); tl.set(`#m4s${i - 1}`, { opacity: 0 }, t + 0.02); }
    tl.set(`#m4k${i}`, { attr: { class: "m4-clip on" } }, t);
    if (i > 0) tl.set(`#m4k${i - 1}`, { attr: { class: "m4-clip" } }, t);
    tl.fromTo("#m4-flash", { opacity: 0.22 }, { opacity: 0, duration: 0.25, immediateRender: false }, t);
    sfx(M, t, "entra_pantalla", { i });
  });
});
