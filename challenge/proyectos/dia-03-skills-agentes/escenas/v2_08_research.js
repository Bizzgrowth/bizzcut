// v2_08 · Un research primero (40.9 s; tiempos = palabras de Dayanne, beats/v2_08.txt)
//  0.0  "pedirle a mi Claude": Clawd con su lupa, protagonista
//  3.6  "que haga un research": Clawd va arriba a la izquierda (Investigando…) · cuatro casillas · 3.9 paso 1 Investiga
//  7.0  "las leyes de Colombia" ✓ · 8.6 "otros proyectos" ✓
// 12.4  "tome esas decisiones por mí": paso 2 Decide (estados, impuestos, pantallas)
// 16.6  "empiece a desarrollar": paso 3 · 19.3 "un MVP ya desarrollado": sello MVP
// 21.5  "hacerle mejoras": paso 4 Mejora (v1 → v2 → v3)
// 23.7  "que vaya a investigar… tomar las decisiones": se encienden los pasos 1 y 2
// 25.6  el prompt que le dicta, escrito a su ritmo (26.3 → 40.3)
//       27.6 sus dudas (B1–B8) · 30.2 sistemas que ya existen · 32.8 leyes de Colombia (DIAN): se leen y quedan ✓
// 36.0  "te empapes de todo ese contexto": Clawd investiga · 38.6 "las mejores decisiones": decide y salta
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // nota: prompts completos en la descripción
  tl.fromTo("#pdesc", { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.8);
  tl.fromTo("#pdesc .pdesc-fl", { y: -4 }, { y: 4, duration: 0.55, yoyo: true, repeat: 5, ease: "sine.inOut" }, 1.3);
  const E = "power3.out";
  const pt = M.medir({ cw: "#cw" });

  // ---------- 0 · Clawd protagonista ----------
  tl.set("#cw", { x: 1120 - pt.cw.x, y: 620 - pt.cw.y, scale: 1.9 }, 0);
  M.bob("cl", 0.2, 3.4, -6, 0.36);
  M.blink("cl", 1.4);
  tl.fromTo("#lupa", { rotation: -14 }, { rotation: 10, duration: 0.5, yoyo: true, repeat: 5, ease: "sine.inOut" }, 0.3);

  // etiqueta de lo que hace Clawd (con el ✻ girando)
  let actual = -1;
  const lab = (k, t) => {
    if (actual >= 0) tl.to(`#l${actual}`, { opacity: 0, y: -10, duration: 0.2 }, t);
    tl.fromTo(`#l${k}`, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, t + 0.08);
    actual = k;
  };
  const gira = (t0, t1) => tl.fromTo("#csp", { rotation: 0 }, { rotation: 90 * Math.round((t1 - t0) / 0.25), duration: t1 - t0, ease: "none" }, t0);

  // ---------- A · el plan ----------
  tl.to("#t0", { opacity: 0, y: -16, duration: 0.25 }, 3.55);
  tl.fromTo("#t1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 3.65);
  tl.to("#cw", { x: 0, y: 0, scale: 1, duration: 0.8, ease: "power3.inOut" }, 3.6);
  M.sonido(3.6, "whoosh", { db: -12 });
  [0, 1, 2, 3].forEach((k) => tl.fromTo(`#sl${k}`, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 3.75 + k * 0.12));
  tl.fromTo("#clb", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 4.0);
  lab(0, 4.0);
  gira(4.0, 25.5);
  M.walk("cl", 4.4, 6.4);

  const carta = (k, t) => {
    tl.fromTo(`#pc${k}`, { opacity: 0, y: 34, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)" }, t);
    tl.fromTo(`#pc${k} .fm-ic`, { scale: 0.5 }, { scale: 1, duration: 0.5, ease: "back.out(2.5)" }, t + 0.1);
    tl.to(`#sl${k}`, { opacity: 0, duration: 0.2 }, t + 0.3);
    if (k > 0) {
      tl.fromTo(`#ar${k - 1}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.5)" }, t + 0.15);
    }
    M.sonido(t, "pop", { db: -4, tono: k });
  };
  const fila = (id, t) => {
    tl.fromTo(`#${id}`, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, t);
    tl.fromTo(`#${id} .p-ok`, { scale: 0.3 }, { scale: 1, duration: 0.35, ease: "back.out(3)" }, t + 0.12);
    M.sonido(t + 0.12, "tic", { db: -9 });
  };

  // 1 · investiga
  carta(0, 3.9);
  tl.fromTo("#lupa", { rotation: -14 }, { rotation: 14, duration: 0.3, yoyo: true, repeat: 7, ease: "sine.inOut" }, 6.6);
  fila("r0a", 7.0);
  fila("r0b", 8.6);
  M.blink("cl", 10.2);
  // 2 · decide por mí
  carta(1, 12.4);
  lab(1, 12.4);
  fila("r1a", 12.9); fila("r1b", 13.3); fila("r1c", 13.7);
  M.blink("cl", 15.0);
  // 3 · desarrolla → MVP
  carta(2, 16.6);
  lab(2, 16.6);
  M.walk("cl", 16.8, 18.8);
  tl.fromTo("#mini", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 17.1);
  tl.fromTo("#mini .mbars i", { scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 1, duration: 0.5, stagger: 0.08, ease: E }, 17.4);
  tl.fromTo("#mvp", { opacity: 0, scale: 0.4, rotation: -8 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.5)" }, 19.3);
  M.sonido(19.3, "pop", { db: -3 });
  // 4 · mejora (iteraciones)
  carta(3, 21.5);
  lab(3, 21.5);
  [21.95, 22.35, 22.75].forEach((t, k) => {
    tl.fromTo(`#v${k}`, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, t);
    M.sonido(t, "tic", { db: -9, tono: k });
  });
  tl.fromTo("#pc3 .fm-ic svg", { rotation: 0 }, { rotation: 360, duration: 1.2, ease: "power2.inOut" }, 21.9);
  M.salta("#ccl", 22.8, -40);
  // "que vaya a investigar… que tome las decisiones"
  lab(0, 23.7);
  tl.to("#pc0", { borderColor: "#5b3fd9", duration: 0.25 }, 23.7);
  tl.to("#pc0", { scale: 1.03, duration: 0.18, yoyo: true, repeat: 1 }, 23.7);
  tl.to("#pc1", { borderColor: "#5b3fd9", duration: 0.25 }, 24.6);
  tl.to("#pc1", { scale: 1.03, duration: 0.18, yoyo: true, repeat: 1 }, 24.6);

  // ---------- B · el prompt ----------
  [0, 1, 2, 3].forEach((k) => tl.to(`#pc${k}`, { opacity: 0, y: -24, duration: 0.3, ease: "power2.in" }, 25.55 + k * 0.04));
  [0, 1, 2].forEach((k) => tl.to(`#ar${k}`, { opacity: 0, duration: 0.2 }, 25.55));
  tl.to("#clb", { opacity: 0, duration: 0.25 }, 25.55);
  tl.to("#t1", { opacity: 0, y: -16, duration: 0.25 }, 25.6);
  tl.fromTo("#t2", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 25.7);
  tl.fromTo("#qp", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 25.8);
  M.sonido(25.8, "pop", { db: -6 });
  M.bob("cl", 26.0, 35.8, -5, 0.4);
  M.blink("cl", 27.2); M.blink("cl", 31.0); M.blink("cl", 34.6);

  // escritura al ritmo de su dictado
  const tramos = [[26.3, 29.2], [29.4, 32.3], [32.5, 35.5], [35.7, 38.4], [38.5, 40.25]];
  tramos.forEach(([a, b], k) => {
    const n = document.querySelectorAll(`#s${k} .c`).length;
    M.type(`#s${k}`, a, (b - a) / n);
  });

  // fuentes: aparecen, se leen y quedan ✓
  const fuente = (k, t, lee) => {
    tl.fromTo(`#qf${k}`, { opacity: 0, y: 34, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)" }, t);
    M.sonido(t, "pop", { db: -6, tono: k });
    tl.to(`#qb${k}`, { width: "100%", duration: lee, ease: "power1.inOut" }, t + 0.3);
    const fin = t + 0.3 + lee;
    tl.to(`#qb${k}`, { backgroundColor: "#3f8f6b", duration: 0.2 }, fin);
    tl.to(`#qst${k} .q-a`, { opacity: 0, duration: 0.15 }, fin);
    tl.to(`#qst${k} .q-b`, { opacity: 1, duration: 0.2 }, fin + 0.05);
    tl.fromTo(`#qok${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(3)" }, fin);
    M.sonido(fin, "aceptar", { db: -9 });
  };
  fuente(0, 27.6, 1.1);
  fuente(1, 30.2, 1.2);
  fuente(2, 32.8, 1.4);

  // "te empapes de todo ese contexto": Clawd investiga las tres
  tl.fromTo("#clb", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 36.0);
  lab(0, 36.0);
  gira(36.0, 40.9);
  M.walk("cl", 36.2, 38.4);
  tl.fromTo("#lupa", { rotation: -14 }, { rotation: 14, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }, 36.2);
  [0, 1, 2].forEach((k) => {
    tl.to(`#qf${k}`, { borderColor: "#5b3fd9", duration: 0.25 }, 36.3 + k * 0.35);
    tl.to(`#qf${k}`, { y: -10, duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out" }, 36.3 + k * 0.35);
  });
  // "las mejores decisiones"
  lab(1, 38.6);
  M.salta("#ccl", 39.0, -36);
  M.blink("cl", 39.9);
});
