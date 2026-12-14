// 02 · Bienvenida (11 s)
// 0.2–3.5   "Día 4 · Prompt and AI engineering" centrado; a los 2.7 s sube y se achica (el kicker se va)
// 3.3–4.4   tarjeta 1: notas de la reunión (las líneas aparecen de arriba abajo)
// 4.5–6.0   flecha → tarjeta 2: la propuesta real de Casa Marea se arma de arriba abajo
// 6.1–7.4   flecha → tarjeta 3: CLAUDE.md (memoria del proyecto)
// 7.6–8.6   Clawd cae sobre el CLAUDE.md y salta
// 8.6–11    calma
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";

  // ---- medidas: el título arranca centrado en pantalla y luego sube y se achica (sin el kicker)
  const pt = M.medir({
    titA: ["#b4-tit", 0.5, 0], titB: ["#b4-tit", 0.5, 1],
    kA: ["#b4-k", 0.5, 0], dA: ["#b4-d", 0.5, 0],
  });
  const H = pt.titB.y - pt.titA.y;
  const yCentro = (1080 - H) / 2 - pt.titA.y;
  const S = 0.6, yArriba = 40 - pt.titA.y - (pt.dA.y - pt.kA.y) * S;   // "Día 4" queda a 40 px del borde
  tl.set("#b4-tit", { y: yCentro, transformOrigin: "50% 0%" }, 0);

  const paths = [0, 1].map((i) => document.querySelector(`#b4-p${i}`));
  paths.forEach((p) => { const L = p.getTotalLength(); tl.set(p, { strokeDasharray: L, strokeDashoffset: L }, 0); });
  M.ocultar(["#b4-c0", "#b4-c1", "#b4-c2", "#b4-fl0", "#b4-fl1", "#b4-cl"], 0);
  const lineas = (card) => [...document.querySelectorAll(`${card} .b4-ln`)];
  M.ocultar([...lineas("#b4-c0"), ...lineas("#b4-c2")], 0);

  // 1 · Día 4 · Prompt and AI engineering
  M.up("#b4-k", 0.2);
  tl.fromTo("#b4-d", { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 0.45);
  M.up("#b4-s", 0.95);
  tl.to("#b4-tit", { y: yArriba, scale: S, duration: 0.8, ease: "power3.inOut" }, 2.7);
  M.fout("#b4-k", 2.7, 0.3);

  // 2 · las notas de la reunión
  tl.fromTo("#b4-c0", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.6, ease: E }, 3.3);
  M.sonido(3.33, "pop");
  lineas("#b4-c0").forEach((el, k) => tl.fromTo(el, { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.3, ease: E }, 3.55 + k * 0.1));

  // 3 · la propuesta real: flecha y la página se arma de arriba abajo
  const flecha = (i, t) => {
    tl.set(`#b4-fl${i}`, { opacity: 1 }, t);
    tl.to(paths[i], { strokeDashoffset: 0, duration: 0.4, ease: "power2.out" }, t);
  };
  flecha(0, 4.5);
  tl.set("#b4-c1", { opacity: 1 }, 4.8);
  tl.fromTo("#b4-c1", { clipPath: "inset(0% 0% 100% 0% round 22px)", y: 20 },
    { clipPath: "inset(0% 0% 0% 0% round 22px)", y: 0, duration: 1.1, ease: "power2.out" }, 4.8);
  M.sonido(4.85, "archivo");

  // 4 · CLAUDE.md
  flecha(1, 6.1);
  tl.fromTo("#b4-c2", { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.6, ease: E }, 6.4);
  M.sonido(6.43, "pop");
  lineas("#b4-c2").forEach((el, k) => tl.fromTo(el, { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.3, ease: E }, 6.65 + k * 0.12));

  // 5 · Clawd cae sobre el CLAUDE.md y celebra
  tl.set("#b4-cl", { opacity: 1 }, 7.6);
  M.aterriza("#b4-cl", "#ck4", 7.6, -700);
  M.salta("#b4-cl", 8.5, -50);
  M.blink("ck4", 9.6);
  // calma: 9 → 11 s
});
