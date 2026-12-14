// v2_20 · El reto del Día 3 (30.47 s; tiempos = palabras de Dayanne)
//  0.0  "llegó la parte de dejarte el reto"   RETO · DÍA 3 / Tu reto, grande y centrado, con Clawd
//  2.4  "piensa"                              la cabecera sube a su sitio
//  3.25 "una tarea que tú repitas"            banda "Lo que repites" · 5.7 día a día · 6.7 negocio · 7.8 trabajo
//  8.55                                        la banda baja a la izquierda; cinco huecos
//  9.08 propuestas · 10.38 reportes · 11.3 análisis · 12.54 cotizaciones · 13.8 respuestas a clientes
// 15.35 "tu misión"                           queda la propuesta · 16.0 → · 17.55 Skill · 18.15 → · 18.45 Agente · 19.5 revisa ✓
// 21.0  #Día3
// 23.6  "no sólo se trata de preguntarle…"    Del chat al sistema · 24.6/25.06/25.6 preguntas · 26.94 se apagan
// 27.15 → · 27.65 Sistema · 28.3 Tú / Skill / Agente · 28.88 "sistema" · 29.4 "trabajando contigo": el flujo corre y ✓
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const pt = M.medir({
    k0: ["#hd-k", 0, 0], t1: ["#hd-t0", 1, 1], hd: ["#hd", 0, 0],
    ban: "#a-ban", n0: "#c-n0", n2: "#c-n2",
  });

  // ---------------------------------------------------------------- 0 · cabecera grande y centrada (fotograma 0 ya armado)
  const S0 = 1.5, w = pt.t1.x - pt.k0.x, h = pt.t1.y - pt.k0.y;
  tl.set("#hd", { transformOrigin: "0 0", scale: S0, x: 960 - (S0 * w) / 2 - pt.hd.x, y: 410 - (S0 * h) / 2 - pt.hd.y }, 0);
  M.blink("ak", 1.2);
  tl.to("#hd", { x: 0, y: 0, scale: 1, duration: 0.8, ease: "power3.inOut" }, 2.4);
  M.sonido(2.4, "whoosh", { db: -12 });
  tl.to("#a-cl0", { y: 60, opacity: 0, duration: 0.45, ease: "power2.in" }, 2.45);

  // ---------------------------------------------------------------- 1 · lo que repites (banda centrada → abajo a la izquierda)
  const bx = 960 - pt.ban.x, by = 480 - pt.ban.y;
  tl.fromTo("#a-ban", { opacity: 0, x: bx, y: by + 30, scale: 0.92 }, { opacity: 1, x: bx, y: by, scale: 1.08, duration: 0.6, ease: E }, 3.25);
  tl.fromTo("#a-loop", { rotation: -200, scale: 0.6 }, { rotation: 0, scale: 1, duration: 0.9, ease: "back.out(1.6)" }, 3.3);
  M.sonido(3.27, "pop", { db: -3 });
  [5.7, 6.65, 7.75].forEach((t, k) => {
    tl.fromTo(`#a-ch${k}`, { opacity: 0, y: 16, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, t);
    M.sonido(t + 0.02, "tic", { db: -6, tono: k });
  });
  tl.to("#a-ban", { x: 0, y: 0, scale: 1, duration: 0.8, ease: "power3.inOut" }, 8.5);
  tl.to("#a-loop", { rotation: 360, duration: 1.0, ease: "power2.inOut" }, 8.5);
  M.sonido(8.5, "whoosh", { db: -13 });
  [0, 1, 2, 3, 4].forEach((k) => tl.fromTo(`#a-sl${k}`, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 8.6 + k * 0.06));

  const entra = (k, t) => {
    tl.fromTo(`#a-c${k}`, { opacity: 0, y: 34, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.7)" }, t);
    tl.fromTo(`#a-c${k} .fm-ic`, { scale: 0.6 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, t + 0.08);
    tl.to(`#a-sl${k}`, { opacity: 0, duration: 0.2 }, t + 0.2);
    M.sonido(t, "pop", { db: -5, tono: k });
  };
  [9.05, 10.35, 11.28, 12.52, 13.78].forEach((t, k) => entra(k, t));

  // ---------------------------------------------------------------- 2 · tu misión: skill + agente que revisa
  tl.to("#hd-t0", { opacity: 0, y: -24, duration: 0.3, ease: "power2.in" }, 15.3);
  tl.fromTo("#hd-t1", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 15.45);
  [1, 2, 3, 4].forEach((k) => tl.to(`#a-c${k}`, { opacity: 0, y: 24, duration: 0.35, ease: "power2.in" }, 15.3 + (k - 1) * 0.05));
  [0, 1].forEach((k) => tl.fromTo(`#b-sl${k}`, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 15.65 + k * 0.1));
  tl.to("#a-c0", { borderColor: "#5b3fd9", duration: 0.3 }, 15.5);
  tl.to("#a-c0", { scale: 1.04, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, 15.5);
  M.sonido(15.5, "tic", { db: -5 });

  const flecha = (sel, t) => { tl.fromTo(sel, { opacity: 0, x: -22 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, t); M.sonido(t, "whip", { db: -12 }); };
  flecha("#b-ar0", 16.0);
  tl.fromTo("#b-sk", { opacity: 0, y: 34, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.6)" }, 17.5);
  tl.fromTo("#b-sk .b-ic", { scale: 0.6, rotation: -12 }, { scale: 1, rotation: 0, duration: 0.55, ease: "back.out(2.4)" }, 17.58);
  M.sonido(17.52, "pop", { db: -3 });
  [17.8, 17.95, 18.1].forEach((t, k) => tl.fromTo(`#b-p${k}`, { opacity: 0, x: -18 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, t));

  tl.to("#b-sl0", { opacity: 0, duration: 0.2 }, 17.7);
  flecha("#b-ar1", 18.15);
  tl.fromTo("#b-ag", { opacity: 0, y: 34, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.6)" }, 18.45);
  M.sonido(18.47, "pop", { db: -3, tono: 2 });
  tl.to("#b-sl1", { opacity: 0, duration: 0.2 }, 18.65);
  M.aterriza("#b-clw", "#bk", 18.55, -70);
  tl.fromTo("#b-lupa", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)" }, 19.25);
  tl.fromTo("#b-doc", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 19.5);
  tl.fromTo("#b-ok", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2.6)" }, 20.05);
  tl.to("#b-ag", { borderColor: "#bfe0cf", duration: 0.3 }, 20.05);
  M.sonido(20.07, "aceptar", { db: -7 });
  M.salta("#b-clw", 20.15, -30);

  // ---------------------------------------------------------------- 3 · #Día3 (reemplaza a la banda, en el mismo sitio)
  tl.to("#a-ban", { opacity: 0, y: 24, duration: 0.3, ease: "power2.in" }, 20.65);
  tl.fromTo("#h-card", { opacity: 0, y: 40, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.65, ease: "back.out(1.5)" }, 20.95);
  tl.fromTo("#h-sh", { scale: 0.5, rotation: -90 }, { scale: 1, rotation: 0, duration: 0.7, ease: "back.out(2)" }, 21.05);
  M.sonido(20.97, "pop", { db: -1 });
  M.exito(21.3);
  M.salta("#b-clw", 21.4, -40);
  tl.to("#h-tag", { scale: 1.05, transformOrigin: "0% 50%", duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out" }, 22.3);
  M.blink("bk", 22.6);

  // ---------------------------------------------------------------- 4 · del chat al sistema
  tl.to(["#a-c0", "#b-ar0", "#b-sk", "#b-ar1", "#b-ag"], { opacity: 0, y: 20, duration: 0.35, ease: "power2.in", stagger: 0.04 }, 23.4);
  tl.to("#hd-t1", { opacity: 0, y: -24, duration: 0.3, ease: "power2.in" }, 23.5);
  tl.fromTo("#hd-t2", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 23.65);
  M.sonido(23.5, "whoosh", { db: -13 });
  tl.fromTo("#c-izq", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.55, ease: E }, 23.85);
  [24.6, 25.06, 25.6].forEach((t, k) => {
    tl.fromTo(`#c-q${k}`, { opacity: 0, x: 26, scale: 0.94 }, { opacity: 1, x: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)" }, t);
    M.sonido(t, "tic", { db: -8, tono: k });
  });
  tl.fromTo("#c-sl", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 24.1);
  tl.to("#c-sl", { opacity: 0, duration: 0.25 }, 27.75);
  tl.to("#c-izq", { opacity: 0.68, filter: "grayscale(1)", duration: 0.4 }, 26.94);

  tl.fromTo("#c-ar", { opacity: 0, x: -22 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 27.15);
  M.sonido(27.15, "whip", { db: -12 });
  tl.fromTo("#c-der", { opacity: 0, y: 30, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)" }, 27.6);
  tl.fromTo("#c-der .c-ics", { rotation: -160, scale: 0.6 }, { rotation: 0, scale: 1, duration: 0.8, ease: "back.out(1.6)" }, 27.65);
  M.sonido(27.62, "pop", { db: -3 });
  [28.3, 28.5, 28.7].forEach((t, k) => {
    tl.fromTo(`#c-n${k}`, { opacity: 0, y: 26, scale: 0.85 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(2)" }, t);
    M.sonido(t, "pop", { db: -6, tono: k });
  });
  tl.fromTo("#c-tag", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)" }, 28.9);
  tl.fromTo("#c-line", { strokeDashoffset: 0 }, { strokeDashoffset: -95, duration: 1.6, ease: "none" }, 28.87);
  // el flujo corre: tú → skill → agente → ✓
  const dx = pt.n2.x - pt.n0.x;
  tl.fromTo("#c-dot", { opacity: 0, x: 0 }, { opacity: 1, x: 0, duration: 0.15 }, 29.25);
  tl.to("#c-dot", { x: dx, duration: 0.7, ease: "power1.inOut" }, 29.35);
  tl.to("#c-dot", { opacity: 0, duration: 0.15 }, 30.05);
  tl.to("#c-n1 .c-nd", { scale: 1.08, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, 29.68);
  tl.fromTo("#c-ok", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.6)" }, 30.0);
  M.sonido(30.0, "aceptar", { db: -7 });
  M.salta("#ck", 29.9, -22);
});
