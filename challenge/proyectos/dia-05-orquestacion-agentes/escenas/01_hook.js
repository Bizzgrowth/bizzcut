// 01 · Hook (41 s; narración a ~140 palabras/min)
//  0.0– 3.4  "Aldaba dijo que sí. Valentina aprobó la propuesta,"   propuesta centrada (0.15) y sello APROBADA (1.3);
//            se corre a la izquierda (4.7).
//  3.6–15.0  "…tres cosas antes de la temporada: web, Instagram, WhatsApp"   "3 entregables" (5.4) · 15 dic (7.3) ·
//            Página web (9.0) · Instagram de diciembre (10.8) · WhatsApp de recepción (12.6).
// 15.4–20.9  "Si las haces una detrás de otra, se te va la semana."   semana lun–vie; Clawd llena la barra tarea tras tarea
//            (16.3–20.8); "1 semana" (21.0).
// 21.5–29.0  "¿y si… un equipo completo, trabajando los tres a la vez?"   "Un equipo" (21.8); caen tres Clawd (23.0);
//            las tres barras avanzan juntas (25.4–27.8) y terminan a mitad de semana.
// 29.2–35.0  "Hoy armas ese equipo… aprendes a dirigirlo."   tablero Plan → Equipo → Revisión (29.5), el equipo entra (29.6);
//            Clawd director (31.0), líneas y ✓ (32.1–33.2), "Dirigir" (33.6), salta (34.5).
// 35.0–41.0  Calma.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const pt = M.medir({
    uno: "#h-uno", prop: "#h-prop",
    tm0: ["#h-tm0", 0, 0], tm1: ["#h-tm1", 0, 0], tm2: ["#h-tm2", 0, 0],
    ts0: ["#h-ts0", 0, 0], ts1: ["#h-ts1", 0, 0], ts2: ["#h-ts2", 0, 0],
    dir: ["#h-dir", 0.5, 1],
    t0: ["#h-t0", 0.5, 0], t1: ["#h-t1", 0.5, 0], t2: ["#h-t2", 0.5, 0],
    aweb: ["#h-aweb", 1, 0.5], aig: ["#h-aig", 1, 0.5], awa: ["#h-awa", 1, 0.5],
  });
  const latido = (sel, t, s = 1.05) => tl.to(sel, { scale: s, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, t);
  const camina = (id, t0, t1, step = 0.13) => {
    M.walk(id, t0, t1, step);
    tl.to([`#${id}-la`, `#${id}-lb`], { y: 0, duration: 0.08 }, t1 + 2 * step + 0.02);
  };
  const llena = (sel, t, d, ease = "none") =>
    tl.fromTo(sel, { clipPath: "inset(0% 100% 0% 0% round 16px)" }, { clipPath: "inset(0% 0% 0% 0% round 16px)", duration: d, ease }, t);

  // =============================================================== A · aprobada y tres entregables (0–15)
  // la propuesta entra centrada y grande; cuando llegan los entregables se corre a la izquierda
  tl.set("#h-prop", { x: 960 - pt.prop.x, y: 540 - pt.prop.y, scale: 1.4 }, 0);
  tl.to("#h-prop", { x: 0, y: 0, scale: 1, duration: 0.8, ease: "power2.inOut" }, 4.7);
  M.sonido(4.7, "whip", { db: -10 });
  tl.fromTo("#h-prop", { opacity: 0 }, { opacity: 1, duration: 0.6, ease: E }, 0.15);
  M.sonido(0.2, "pop", { db: -6 });
  tl.fromTo("#h-sello", { opacity: 0, scale: 1.9 }, { opacity: 1, scale: 1, duration: 0.26, ease: "power2.in" }, 1.3);
  latido("#h-prop", 1.56, 1.02);
  M.sonido(1.56, "aceptar", { db: -3 });
  M.exito(1.6);

  M.up("#h-tres", 5.4);
  [0, 1, 2].forEach((k) => tl.fromTo(`#h-sl${k}`, { opacity: 0 }, { opacity: 1, duration: 0.35 }, 5.8 + k * 0.1));
  tl.fromTo("#h-cal", { opacity: 0, scale: 0.6, rotation: -8 }, { opacity: 1, scale: 1, rotation: 3, duration: 0.5, ease: "back.out(2)" }, 7.3);
  M.sonido(7.32, "pop", { db: -3 });
  [9.0, 10.8, 12.6].forEach((t, k) => {
    tl.fromTo(`#h-c${k}`, { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.55, ease: E }, t);
    tl.to(`#h-sl${k}`, { opacity: 0, duration: 0.2 }, t + 0.3);
    M.sonido(t + 0.02, "pop", { db: -4, tono: k });
  });
  latido("#h-cal", 14.1, 1.08);

  // =============================================================== B · una detrás de otra (15.2–21)
  tl.to(["#h-prop", "#h-der"], { opacity: 0, y: -20, duration: 0.4, ease: "power2.in" }, 15.2);
  M.sonido(15.2, "whoosh", { db: -12 });
  M.up("#h-titB", 15.5);
  // en B la fila va al centro con los días y "1 semana" justo debajo; en C la fila sube y los días bajan para dejar sitio al equipo
  tl.set("#h-rowA", { y: 190 }, 0);
  tl.set("#h-days", { y: -280 }, 0);
  tl.set("#h-grid", { y: 200, scaleY: 170 / 650, transformOrigin: "50% 0%" }, 0);
  // cámara de B: el bloque (Clawd 364 → "1 semana" 780, x 316–1780) a 1,3 y centrado bajo el título
  const SB = 1.26, cxB = 1048, cyB = 572;
  tl.set("#h-tlc", { scale: SB, x: 960 - cxB * SB, y: 610 - cyB * SB }, 0);
  tl.fromTo("#h-week", { opacity: 0 }, { opacity: 1, duration: 0.45 }, 15.5);
  tl.set("#h-uno", { opacity: 1 }, 15.7);
  M.aterriza("#h-uno", "#uno", 15.7, -520);

  const cx0 = pt.uno.x;                     // centro de Clawd al empezar (sobre el inicio de la barra)
  const seg = [["#h-aweb", pt.aweb.x, 16.3, 1.3], ["#h-aig", pt.aig.x, 17.6, 2.1], ["#h-awa", pt.awa.x, 19.7, 1.1]];
  seg.forEach(([sel, xFin, t, d], k) => {
    llena(sel, t, d);
    tl.to("#h-uno", { x: xFin - 40 - cx0, duration: d, ease: "none" }, t);
    M.sonido(t, "tic", { db: -9, tono: k });
  });
  camina("uno", 16.3, 20.8);
  M.up("#h-sem", 21.0, { duration: 0.5 });
  tl.fromTo("#h-finA", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 21.0);
  M.blink("uno", 21.3);

  // =============================================================== C · un equipo, a la vez (21.6–29)
  tl.to("#h-titB", { opacity: 0, duration: 0.3 }, 21.6);
  tl.to("#h-sem", { opacity: 0, duration: 0.3 }, 21.6);
  tl.to(["#h-rowA", "#h-days"], { y: 0, duration: 0.7, ease: "power2.inOut" }, 21.6);
  tl.to("#h-grid", { y: 0, scaleY: 1, duration: 0.7, ease: "power2.inOut" }, 21.6);
  tl.to("#h-tlc", { scale: 1, x: 0, y: 0, duration: 0.7, ease: "power2.inOut" }, 21.6);
  M.up("#h-titC", 21.8);
  M.up("#h-rlA", 21.9);
  M.up("#h-rlB", 22.4);
  [0, 1, 2].forEach((k) => {
    const t = 23.0 + k * 0.12;
    tl.set(`#h-tm${k}`, { opacity: 1 }, t);
    M.aterriza(`#h-tm${k}`, `#tm${k}`, t, -620);
  });
  M.blink("uno", 23.9);
  // las tres barras avanzan juntas; cada una dura lo que duró su agente
  const T0 = 25.4, IG = 2.4;
  const dur = { web: IG * 96 / 155, ig: IG, wa: IG * 80 / 155 };
  ["web", "ig", "wa"].forEach((key, k) => {
    llena(`#h-b${key}`, T0, dur[key]);
    camina(`tm${k}`, T0, T0 + dur[key]);
    const tf = T0 + dur[key];
    tl.fromTo(`#h-ok${key}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, tf);
    M.sonido(tf, "aceptar", { db: -6, tono: k });
    M.salta(`#h-tm${k}`, tf + 0.05, -34);
  });
  M.sonido(T0, "pop", { db: -6 });
  tl.fromTo("#h-finB", { opacity: 0 }, { opacity: 1, duration: 0.3 }, T0 + IG + 0.1);
  M.exito(T0 + IG + 0.1);
  M.blink("tm1", 28.4);

  // =============================================================== D · dirigir (29.2–35)
  const fuera = ["#h-titC", "#h-week", "#h-rlA", "#h-rlB", "#h-finA", "#h-finB", "#h-uno", ".h-bar", ".h-ok"];
  tl.to(fuera, { opacity: 0, duration: 0.4 }, 29.2);
  M.sonido(29.2, "whoosh", { db: -12 });
  [["#h-t0", 29.5], ["#h-tfl0", 29.7], ["#h-t1", 29.8], ["#h-tfl1", 30.0], ["#h-t2", 30.1]].forEach(([s, t]) => M.up(s, t));
  // el equipo entra al tablero
  [0, 1, 2].forEach((k) => {
    const a = pt[`tm${k}`], b = pt[`ts${k}`];
    const t = 29.6 + k * 0.06;               // en arco, por encima del tablero
    tl.to(`#h-tm${k}`, { x: b.x - a.x, duration: 0.9, ease: "power1.inOut" }, t);
    tl.to(`#h-tm${k}`, { y: Math.min(b.y, a.y) - a.y - 230, duration: 0.45, ease: "power2.out" }, t);
    tl.to(`#h-tm${k}`, { y: b.y - a.y, duration: 0.45, ease: "power2.in" }, t + 0.45);
    camina(`tm${k}`, 29.6, 30.5);
  });
  M.sonido(29.65, "whip", { db: -9 });

  // el director llega y dirige
  tl.set("#h-dir", { opacity: 1 }, 31.0);
  M.aterriza("#h-dir", "#dir", 31.0, -600);
  M.blink("dir", 31.8);
  const lns = [0, 1, 2].map((k) => document.querySelector(`#h-ln${k}`));
  lns.forEach((p, k) => {
    const a = pt.dir, b = pt[`t${k}`];
    const ay = a.y + 10, by = b.y - 12, my = (ay + by) / 2;
    p.setAttribute("d", `M${a.x} ${ay} C${a.x} ${my} ${b.x} ${my} ${b.x} ${by}`);
    const t = 32.1 + k * 0.4;
    tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.25 }, t);
    tl.fromTo(`#h-tok${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, t + 0.25);
    tl.to(`#h-t${k}`, { borderColor: "#3f8f6b", duration: 0.2 }, t + 0.25);
    M.sonido(t + 0.25, "aceptar", { db: -6, tono: k });
  });
  tl.fromTo(lns, { strokeDashoffset: 0 }, { strokeDashoffset: -168, duration: 9, ease: "none" }, 32.1);
  M.up("#h-titD", 33.6);
  M.salta("#h-dir", 34.5, -56);
  M.exito(34.5);
  [0, 1, 2].forEach((k) => tl.to(`#h-tm${k}`, { y: `-=26`, duration: 0.22, ease: "power2.out", yoyo: true, repeat: 1 }, 34.7 + k * 0.1));

  // calma
  [[36.2, "dir"], [36.9, "tm0"], [37.6, "tm2"], [38.4, "dir"], [39.2, "tm1"], [40.0, "dir"]].forEach(([t, id]) => M.blink(id, t));
});
