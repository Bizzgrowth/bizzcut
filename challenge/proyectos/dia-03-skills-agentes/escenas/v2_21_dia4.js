// v2_21 · Mañana, Día 4 (24.0 s; tiempos = palabras de Dayanne)
//  0.0  "mañana"                      MAÑANA + Clawd (ya armado)
//  0.74 "día número 4"                Día 4 · 2.02 Prompt · 3.44 and AI Engineering
//  5.75 instrucciones · 8.37 resultados · 10.57 soluciones avanzadas
// 12.6  "recuerda"                    EN RESUMEN · Tres niveles
// 13.44 un buen prompt (Clawd cae en el escalón 1) · 14.54 una tarea
// 15.78 un skill (Clawd sube al 2) · 17.82 un proceso
// 18.54 tu equipo de agentes (Clawd sube al 3 y caen dos más) · 20.8 escalar (flecha que sube, escalones encendidos)
// 22.13 "nos vemos el día de mañana"  Mañana · Día 4 y los tres Clawd saludan
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const pt = M.medir({ s0: ["#e-c0", 0.5, 0], s1: ["#e-c1", 0.5, 0], s2: ["#e-c2", 0.5, 0] });
  const CW = 88, CHh = 64;   // Clawd a 8 px por píxel: 88 × 64
  const pos = (p, dx = 0) => ({ left: p.x - CW / 2 + dx, top: p.y - CHh });

  // ---------------------------------------------------------------- fase A · Día 4 (MAÑANA y Clawd en el fotograma 0)
  M.ocultar(["#a-d4", "#a-s0", "#a-s1"], 0);
  tl.fromTo("#a-d4", { opacity: 0, scale: 0.9, transformOrigin: "0% 60%" }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 0.74);
  M.sonido(0.76, "pop", { db: -2 });
  M.salta("#a-cl", 0.95, -50);
  tl.fromTo("#a-s0", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 2.0);
  tl.fromTo("#a-s1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 3.42);
  M.sonido(2.02, "tic", { db: -7 }); M.sonido(3.44, "tic", { db: -7, tono: 1 });
  M.blink("ak", 4.4);
  M.bob("ak", 5.0, 12.2, -6, 0.45);

  [5.72, 8.35, 10.55].forEach((t, k) => {
    if (k) tl.fromTo(`#q-ar${k - 1}`, { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, t - 0.2);
    tl.fromTo(`#q-c${k}`, { opacity: 0, y: 36, scale: 0.93 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.7)" }, t);
    tl.fromTo(`#q-c${k} .fm-ic`, { scale: 0.6 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, t + 0.08);
    M.sonido(t, "pop", { db: -5, tono: k });
  });
  M.blink("ak", 9.4);
  tl.to("#fa", { opacity: 0, duration: 0.35, ease: "power2.in" }, 12.35);

  // ---------------------------------------------------------------- fase B · tres escalones
  tl.set("#fb", { opacity: 1 }, 12.6);
  M.ocultar(["#b-k", "#b-t"], 0);
  M.up("#b-k", 12.62);
  M.up("#b-t", 12.72);
  M.sonido(12.65, "whoosh", { db: -13 });

  const sube = (k, t) => {
    tl.fromTo(`#e-c${k}`, { opacity: 0, y: 120 }, { opacity: 1, y: 0, duration: 0.65, ease: "power3.out" }, t);
    tl.fromTo(`#e-c${k} .e-ic`, { scale: 0.6, rotation: -10 }, { scale: 1, rotation: 0, duration: 0.55, ease: "back.out(2.4)" }, t + 0.15);
    M.sonido(t, "pop", { db: -3, tono: k });
  };
  const res = (k, t) => {
    tl.fromTo(`#e-r${k}`, { opacity: 0, x: -18, scale: 0.92 }, { opacity: 1, x: 0, scale: 1, duration: 0.45, ease: "back.out(2)" }, t);
    M.sonido(t, "aceptar", { db: -9 });
  };
  // salto en arco de un escalón a otro (left lineal, top sube y baja)
  const hop = (sel, t, a, b, alto = 110) => {
    tl.to(sel, { left: b.left, duration: 0.6, ease: "none" }, t);
    tl.to(sel, { top: Math.min(a.top, b.top) - alto, duration: 0.32, ease: "power2.out" }, t);
    tl.to(sel, { top: b.top, duration: 0.28, ease: "power2.in" }, t + 0.32);
    M.sonido(t, "clawd_salta"); M.sonido(t + 0.6, "clawd_aterriza");
  };

  const p0 = pos(pt.s0), p1 = pos(pt.s1), p2 = pos(pt.s2);
  sube(0, 13.4);
  tl.set("#b-cl0", { ...p0, opacity: 1 }, 13.75);
  M.aterriza("#b-cl0", "#bk0", 13.75, -260);
  res(0, 14.54);

  sube(1, 15.7);
  hop("#b-cl0", 16.05, p0, p1);
  res(1, 17.8);
  M.blink("bk0", 17.2);

  sube(2, 18.45);
  hop("#b-cl0", 18.8, p1, p2);
  tl.set("#b-cl1", { ...pos(pt.s2, -112), opacity: 1 }, 19.0);
  M.aterriza("#b-cl1", "#bk1", 19.0, -380);
  tl.set("#b-cl2", { ...pos(pt.s2, 112), opacity: 1 }, 19.2);
  M.aterriza("#b-cl2", "#bk2", 19.2, -380);

  // escalar: la flecha sube por los escalones y se encienden de abajo arriba
  tl.to("#b-mp", { strokeDashoffset: 0, duration: 0.8, ease: "power2.inOut" }, 20.7);
  tl.to("#b-fh", { opacity: 1, duration: 0.15 }, 21.4);
  tl.fromTo("#b-fl", { strokeDashoffset: 0 }, { strokeDashoffset: -110, duration: 3.3, ease: "none" }, 20.7);
  M.sonido(20.72, "whoosh", { db: -12 });
  res(2, 20.8);
  [0, 1, 2].forEach((k) => {
    tl.to(`#e-c${k}`, { borderColor: "#5b3fd9", duration: 0.2 }, 20.85 + k * 0.15);
    tl.to(`#e-c${k}`, { borderColor: "#ebe5da", duration: 0.5 }, 21.6 + k * 0.1);
  });
  M.salta("#b-cl0", 21.0, -36); M.salta("#b-cl1", 21.1, -36); M.salta("#b-cl2", 21.2, -36);

  // nos vemos mañana: saludo de los tres
  tl.fromTo("#b-bye", { opacity: 0, y: 24, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.8)" }, 22.1);
  M.sonido(22.12, "pop", { db: -3 });
  [["#b-cl1", "bk1"], ["#b-cl0", "bk0"], ["#b-cl2", "bk2"]].forEach(([w, id], k) => {
    M.salta(w, 22.3 + k * 0.14, -48);
    M.salta(w, 23.25 + k * 0.12, -40);
    M.blink(id, 22.9 + k * 0.1);
  });
  tl.to("#bk0", { rotation: 10, transformOrigin: "50% 100%", duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }, 22.85);
});
