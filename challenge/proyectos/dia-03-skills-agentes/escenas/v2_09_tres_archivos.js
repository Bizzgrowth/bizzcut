// v2_09 · Sus tres archivos de documentación (80.7 s; tiempos = palabras de Dayanne, relativos a 9:39.7 del montaje)
//  0.0  "mientras él va leyendo este prompt"   research ✓ + decisiones que se marcan (Claude leyendo)
//  3.2  "mi siguiente prompt"                  prompts encadenados · 4.15 llega el prompt 3
//  6.7  "crear los archivos" · 8.5 "de documentación"   docs/ con tres archivos .md
// 10.8  "los tres" · 12.78 bitácora · 13.70 tablero · 14.64 reglas
// 15.0  BITÁCORA.md · 17.2 qué se hizo · 20.6 actualizado · 23.24 cambios · 24.2 decisiones · 25.5 errores · 26.14 correcciones
// 26.8  TABLERO.md · 29.83 fases · 30.63 tareas · 31.7 dependencias · 33.26 estado · 34.42 criterios de aceptación
// 35.7  REGLAS.md · 38.1 permanentes · 41.07 instrucción puntual que rebota · 44.0 "puntual ≠ permanente" · 46.6 otra
// 52.4  "prompts así estructurados… una base para arrancar" · 54.0 prompts · 55.2 archivos · 56.1 base
// 58.1  sincronizar bitácora y tablero · 62.1 completes · 62.6 modifiques · 64.2 actualiza ambos
// 65.8  antes de retomar · 67.6 consulta sus archivos · 68.8 últimos cambios
// 70.7  no marques terminado sin evidencia · 72.4 rebota · 74.5 evidencia · 75.3 hecha · 76.97 "regla de oro" (sello)
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // nota: prompts completos en la descripción
  tl.fromTo("#pdesc", { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.8);
  tl.fromTo("#pdesc .pdesc-fl", { y: -4 }, { y: 4, duration: 0.55, yoyo: true, repeat: 5, ease: "sine.inOut" }, 1.3);
  const E = "power3.out", B = "back.out(1.6)";
  const pt = M.medir({
    res: "#s1-res", dec: "#s1-dec", p0: "#p0", p1: "#p1",
    d0: "#d0", d1: "#d1", d2: "#d2", r0: "#r0", r1: "#r1", r2: "#r2",
    sr2: ["#se2", 0.5, 0.5], sr3: ["#se3", 0.5, 0.5], sync: "#sync", sbl: ["#sbl", 0.5, 0], sbll: ["#sbl", 0, 0],
  });

  // ---------- utilidades
  const tit = (a, b, t) => {
    tl.to(`#tt${a}`, { opacity: 0, y: -16, duration: 0.25 }, t);
    tl.fromTo(`#tt${b}`, { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, t + 0.1);
    M.sonido(t, "whip", { db: -12 });
  };
  const kick = (a, b, t) => {
    tl.to(`#k${a}`, { opacity: 0, duration: 0.2 }, t);
    tl.fromTo(`#k${b}`, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, t + 0.1);
  };
  const entra = (sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, y: 34, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: B, ...extra }, t);
  const sale = (sel, t, extra = {}) => tl.to(sel, { opacity: 0, y: -24, duration: 0.3, ease: "power2.in", ...extra }, t);
  const chipPop = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)" }, t);
  const marca = (sel, t) => {
    tl.to(sel, { backgroundColor: "#3f8f6b", borderColor: "#3f8f6b", duration: 0.18 }, t);
    tl.to(`${sel} svg`, { opacity: 1, duration: 0.12 }, t + 0.05);
    tl.fromTo(sel, { scale: 0.8 }, { scale: 1, duration: 0.35, ease: "back.out(3)" }, t);
  };
  // el ✻ de "pensando" gira siempre
  tl.to(".star", { rotation: 360 * 40, duration: 80.7, ease: "none" }, 0);

  // =====================================================================  1 · research ✓ → decisiones (0–3.2)
  M.bob("c1", 0.1, 3.0, -6, 0.36);
  M.blink("c1", 1.2);
  [0.45, 0.95, 1.45, 1.95, 2.45].forEach((t, k) => { marca(`#s1-c${k}`, t); M.sonido(t, "tic", { db: -8, tono: k }); });

  // =====================================================================  2 · prompts encadenados (3.2–10.8)
  tit(0, 1, 3.2);
  tl.to("#s1-res", { x: pt.p0.x - pt.res.x, y: pt.p0.y - pt.res.y, scale: 0.92, opacity: 0, duration: 0.32, ease: "power2.in" }, 3.2);
  tl.to("#s1-dec", { x: pt.p1.x - pt.dec.x, y: pt.p1.y - pt.dec.y, scale: 0.5, opacity: 0, duration: 0.32, ease: "power2.in" }, 3.2);
  tl.to("#s1-cw", { opacity: 0, x: 40, duration: 0.3 }, 3.2);
  M.sonido(3.2, "whoosh", { db: -12 });
  entra("#p0", 3.5);
  entra("#p1", 3.6);
  tl.fromTo("#pa0", { opacity: 0, scaleX: 0 }, { opacity: 1, scaleX: 1, transformOrigin: "0% 50%", duration: 0.35, ease: E }, 3.8);
  M.blink("c2", 3.9);
  // "mi siguiente prompt": llega el prompt 3
  tl.fromTo("#p2", { opacity: 0, x: 260 }, { opacity: 1, x: 0, duration: 0.6, ease: "back.out(1.3)" }, 4.1);
  M.sonido(4.15, "envio", { db: -4 });
  tl.fromTo("#pa1", { opacity: 0, scaleX: 0 }, { opacity: 1, scaleX: 1, transformOrigin: "0% 50%", duration: 0.35, ease: E }, 4.5);
  chipPop("#p-env", 4.7);
  M.blink("c2", 5.6);
  // "crear los archivos" → docs/
  tl.fromTo("#p-link", { opacity: 0, scaleY: 0 }, { opacity: 1, scaleY: 1, transformOrigin: "50% 0%", duration: 0.35 }, 6.55);
  tl.fromTo("#p-docs", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.45, ease: E }, 6.7);
  [7.05, 7.25, 7.45].forEach((t, k) => { entra(`#st${k}`, t); M.sonido(t, "archivo", { db: -8 }); });
  // "de documentación": los archivos se vuelven .md del proyecto
  [8.55, 8.75, 8.95].forEach((t, k) => {
    tl.to(`#st${k} .stt`, { backgroundColor: "#ece8ff", color: "#5b3fd9", duration: 0.25 }, t);
    tl.to(`#st${k} .smd`, { color: "#5b3fd9", duration: 0.25 }, t);
    tl.to(`#st${k}`, { borderColor: "#c9bdf5", duration: 0.25 }, t);
    tl.to(`#st${k} .sb i`, { backgroundColor: "#e3ddf7", duration: 0.25 }, t);
  });
  tl.to("#p-docs", { scale: 1.08, duration: 0.18, yoyo: true, repeat: 1, transformOrigin: "0% 50%" }, 9.07);
  M.blink("c2", 9.5);

  // =====================================================================  3 · tres archivos (10.8–15.0)
  kick(0, 1, 10.8);
  tit(1, 2, 10.8);
  ["#p0", "#p1", "#p2", "#pa0", "#pa1", "#p-docs", "#p-link"].forEach((s, k) => sale(s, 10.8 + k * 0.03));
  [0, 1, 2].forEach((k) => {
    tl.to(`#st${k}`, { y: -280, opacity: 0, duration: 0.5, ease: "power2.in" }, 10.9 + k * 0.05);
    tl.fromTo(`#sl${k}`, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 11.15 + k * 0.15);
  });
  [12.78, 13.7, 14.64].forEach((t, k) => {
    tl.fromTo(`#d${k}`, { opacity: 0, y: 40, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: B }, t - 0.1);
    tl.fromTo(`#d${k} .tile`, { scale: 0.4, rotation: -12 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.6)" }, t);
    tl.to(`#sl${k}`, { opacity: 0, duration: 0.2 }, t + 0.25);
    M.sonido(t, "pop", { db: -4, tono: k });
  });

  // =====================================================================  4 · BITÁCORA.md (15.0–26.8)
  [0, 1, 2].forEach((k) => {
    const d = pt[`d${k}`], r = pt[`r${k}`];
    tl.to(`#d${k}`, { x: r.x - d.x, y: r.y - d.y, scale: 0.28, opacity: 0, duration: 0.55, ease: "power2.inOut" }, 15.0 + k * 0.06);
    tl.fromTo(`#r${k}`, { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.35, ease: E }, 15.35 + k * 0.06);
  });
  M.sonido(15.0, "whoosh", { db: -12 });
  const activa = (k, t) => {
    tl.to(`#r${k}`, { opacity: 1, borderColor: "#5b3fd9", backgroundColor: "#f6f4ff", scale: 1.04, duration: 0.3 }, t);
    [0, 1, 2].filter((j) => j !== k).forEach((j) => tl.to(`#r${j}`, { opacity: 0.45, borderColor: "#ebe5da", backgroundColor: "#ffffff", scale: 1, duration: 0.3 }, t));
  };
  const abre = (sel, t) => { tl.fromTo(sel, { opacity: 0, x: -60, scale: 0.97 }, { opacity: 1, x: 0, scale: 1, duration: 0.55, ease: E }, t); M.sonido(t, "ventana", { db: -8 }); };
  const cierra = (sel, t) => tl.to(sel, { opacity: 0, x: -40, duration: 0.3, ease: "power2.in" }, t);
  activa(0, 15.8);
  abre("#bd0", 15.86);
  [0, 1, 2, 3].forEach((k) => tl.fromTo(`#lph${k}`, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 16.3 + k * 0.1));
  chipPop("#b-que", 17.2);
  chipPop("#b-act", 20.6);
  tl.to("#b-act .dot", { scale: 1.35, duration: 0.4, yoyo: true, repeat: 7, ease: "sine.inOut" }, 21.0);
  [23.24, 24.2, 25.5, 26.14].forEach((t, k) => {
    tl.fromTo(`#lr${k}`, { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, t);
    tl.to(`#lph${k}`, { opacity: 0, duration: 0.2 }, t);
    tl.fromTo(`#lr${k} .ld`, { scale: 0 }, { scale: 1, duration: 0.35, ease: "back.out(3)" }, t + 0.05);
    M.sonido(t, "tic", { db: -6, tono: k });
  });
  tl.to("#lr2 .tag", { x: 6, duration: 0.06, yoyo: true, repeat: 5, ease: "none" }, 25.75);

  // =====================================================================  5 · TABLERO.md (26.8–35.7)
  cierra("#bd0", 26.8);
  activa(1, 26.95);
  abre("#bd1", 27.1);
  [0, 1, 2].forEach((i) => tl.fromTo(`#tch${i}`, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 29.83 + i * 0.16));
  M.sonido(29.83, "tic", { db: -8 });
  let n = 0;
  [0, 1, 2].forEach((i) => [0, 1].forEach((j) => {
    const t = 30.63 + n * 0.11; n++;
    tl.fromTo(`#tk${i}${j}`, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, t);
  }));
  M.sonido(30.63, "pop", { db: -8 });
  tl.fromTo("#tdep0", { opacity: 0, scaleX: 0 }, { opacity: 1, scaleX: 1, transformOrigin: "0% 50%", duration: 0.35, ease: E }, 31.75);
  tl.fromTo("#tdep1", { opacity: 0, scaleX: 0 }, { opacity: 1, scaleX: 1, transformOrigin: "0% 50%", duration: 0.35, ease: E }, 32.1);
  M.sonido(31.75, "whip", { db: -12 });
  const EST = { "00": "h", "01": "h", "10": "c", "11": "p", "20": "p", "21": "p" };
  Object.keys(EST).forEach((id, k) => {
    const t = 33.26 + k * 0.12;
    chipPop(`#te${id}`, t);
    if (EST[id] === "h") tl.to(`#tk${id}`, { backgroundColor: "#f0f8f3", borderColor: "#cfe6d9", duration: 0.25 }, t);
    if (EST[id] === "c") tl.to(`#tk${id}`, { backgroundColor: "#f6f4ff", borderColor: "#d6cdfa", duration: 0.25 }, t);
  });
  M.sonido(33.3, "tic", { db: -6 });
  tl.to("#tk11", { borderColor: "#5b3fd9", duration: 0.25 }, 34.3);
  tl.fromTo("#crit", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 34.42);
  M.sonido(34.45, "pop", { db: -5 });
  [34.75, 34.95, 35.15].forEach((t, k) => tl.fromTo(`#cr${k}`, { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.3, ease: E }, t));

  // =====================================================================  6 · REGLAS.md (35.7–52.4)
  cierra("#bd1", 35.7);
  activa(2, 35.85);
  abre("#bd2", 36.0);
  [38.08, 38.4, 38.72, 39.04].forEach((t, k) => {
    tl.fromTo(`#rr${k}`, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, t);
    tl.fromTo(`#rr${k} .tile`, { rotation: -25, scale: 0.6 }, { rotation: 0, scale: 1, duration: 0.45, ease: "back.out(2.5)" }, t + 0.05);
    M.sonido(t, "tic", { db: -7, tono: k });
  });
  chipPop("#g-perm", 39.2);
  // instrucción puntual: intenta entrar, rebota y se queda fuera ("solo esta vez")
  const rebota = (k, t0, yTray, rot) => {
    tl.fromTo(`#nt${k}`, { opacity: 0, scale: 0.7, x: 40 }, { opacity: 1, scale: 1, x: 0, duration: 0.45, ease: "back.out(1.8)" }, t0);
    M.sonido(t0, "pop", { db: -6 });
    tl.to(`#nt${k}`, { x: -110, duration: 0.35, ease: "power2.in" }, t0 + 0.95);
    tl.to("#rg", { borderColor: "#d6336c", duration: 0.1, yoyo: true, repeat: 1, repeatDelay: 0.25 }, t0 + 1.3);
    tl.to("#rg", { x: -8, duration: 0.07, yoyo: true, repeat: 3, ease: "none" }, t0 + 1.3);
    tl.to(`#nt${k}`, { x: 30, rotation: rot, duration: 0.45, ease: "back.out(2.2)" }, t0 + 1.3);
    M.error(t0 + 1.3);
    tl.fromTo(`#nx${k}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }, t0 + 1.5);
    tl.to(`#nt${k}`, { x: 12, y: yTray, rotation: -rot / 2, duration: 0.6, ease: "power2.inOut" }, t0 + 2.55);
  };
  tl.fromTo("#tray", { opacity: 0 }, { opacity: 1, duration: 0.35 }, 43.0);
  rebota(0, 41.0, 258, 7);
  tl.fromTo("#neq", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 43.95);
  M.sonido(43.95, "pop", { db: -6 });
  rebota(1, 46.55, 384, -6);
  tl.to("#neq", { scale: 1.08, duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out" }, 49.4);
  tl.to("#rg", { borderColor: "#3f8f6b", duration: 0.3 }, 50.6);
  tl.to("#neq", { scale: 1.08, duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out" }, 51.45);

  // =====================================================================  6b · tu base (52.4–58.9)
  tl.to("#bd2", { opacity: 0, scale: 0.97, duration: 0.35, ease: "power2.in" }, 52.45);
  tl.to("#rail", { opacity: 0, duration: 0.3 }, 52.45);
  tit(2, 3, 52.6);
  [54.03, 54.15, 54.27].forEach((t, k) => { entra(`#bp${k}`, t); M.sonido(t, "tic", { db: -8, tono: k }); });
  [55.21, 55.35, 55.49].forEach((t, k) => { entra(`#bf${k}`, t); M.sonido(t, "pop", { db: -7, tono: k }); });
  tl.fromTo("#bbase", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.55, ease: B }, 56.09);
  M.sonido(56.1, "aceptar", { db: -6 });
  tl.to("#bro", { y: -14, rotation: 8, duration: 0.22, yoyo: true, repeat: 3, ease: "power2.out" }, 56.93);

  // =====================================================================  7 · sincronizados (58.9–65.8)
  ["#bp0", "#bp1", "#bp2", "#bf0", "#bf1", "#bf2", "#bbase"].forEach((s, k) => sale(s, 58.85 + k * 0.025));
  tit(3, 4, 59.25);
  tl.fromTo("#sync", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2.2)" }, 59.4);
  tl.to("#sync svg", { rotation: 180, duration: 0.8, ease: "power2.inOut" }, 59.5);
  tl.fromTo("#sy1", { opacity: 0, x: 60 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, 60.05);
  tl.fromTo("#sy0", { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, 60.8);
  M.sonido(60.05, "ventana", { db: -8 });
  M.sonido(60.8, "ventana", { db: -8 });
  // tarea → pulso por el sync → entrada nueva en la bitácora
  const viaje = (desde, t) => {
    tl.set("#pul", { x: desde.x - 15, y: desde.y - 15, opacity: 1, scale: 1 }, t);
    tl.to("#pul", { x: pt.sync.x - 15, y: pt.sync.y - 15, duration: 0.22, ease: "power1.in" }, t);
    tl.to("#pul", { x: pt.sbl.x - 15, y: pt.sbl.y + 50, duration: 0.24, ease: "power1.out" }, t + 0.22);
    tl.to("#pul", { opacity: 0, scale: 2.2, duration: 0.18 }, t + 0.46);
    tl.to("#sync", { scale: 1.12, duration: 0.12, yoyo: true, repeat: 1 }, t + 0.2);
  };
  const nueva = (sel, t) => {
    tl.to(sel, { height: 120, marginBottom: 16, opacity: 1, borderWidth: 2, duration: 0.4, ease: E }, t);
    tl.fromTo(sel, { backgroundColor: "#ece8ff" }, { backgroundColor: "#faf8f4", duration: 1.2 }, t + 0.2);
    M.sonido(t, "tic", { db: -6 });
  };
  // "cada vez que completes…"
  marca("#sc2", 62.1);
  tl.to("#se2", { opacity: 0, duration: 0.15 }, 62.1);
  chipPop("#se2b", 62.15);
  tl.to("#sync svg", { rotation: 540, duration: 0.9, ease: "power2.inOut" }, 62.15);
  viaje(pt.sr2, 62.2);
  nueva("#sn0", 62.62);
  // "…o modifiques una tarea"
  tl.to("#se3", { opacity: 0, duration: 0.15 }, 62.7);
  chipPop("#se3b", 62.75);
  viaje(pt.sr3, 62.8);
  tl.to("#sync svg", { rotation: 900, duration: 0.9, ease: "power2.inOut" }, 62.85);
  nueva("#sn1", 63.22);
  // "actualiza ambos"
  tl.to("#sync svg", { rotation: 1260, duration: 0.9, ease: "power2.inOut" }, 64.1);
  tl.to(["#sy0", "#sy1"], { borderColor: "#5b3fd9", duration: 0.2, yoyo: true, repeat: 1, repeatDelay: 0.5 }, 64.16);
  chipPop("#ad0", 64.5);
  chipPop("#ad1", 64.6);
  M.exito(64.55);

  // =====================================================================  8a · antes de retomar (65.8–70.7)
  ["#sy0", "#sy1", "#sync"].forEach((s, k) => sale(s, 65.8 + k * 0.04));
  tit(4, 5, 66.0);
  tl.set(["#r0", "#r1", "#r2"], { opacity: 1, borderColor: "#ebe5da", backgroundColor: "#ffffff", scale: 1 }, 66.0);
  tl.set("#rail", { opacity: 0, x: -30 }, 66.0);
  tl.to("#rail", { opacity: 1, x: 0, duration: 0.45, ease: E }, 66.2);
  tl.fromTo("#s8-cw", { opacity: 0 }, { opacity: 1, duration: 0.2 }, 66.15);
  M.aterriza("#s8-cj", "#c8", 66.15, -420);
  abre("#rtb", 66.5);
  // "consulta sus archivos": uno a uno
  [67.63, 67.9, 68.17].forEach((t, k) => {
    tl.to(`#r${k}`, { borderColor: "#5b3fd9", backgroundColor: "#f6f4ff", x: 12, duration: 0.18, yoyo: true, repeat: 1, repeatDelay: 0.3 }, t);
    M.sonido(t, "tic", { db: -9, tono: k });
  });
  M.blink("c8", 67.4);
  // "los últimos cambios"
  chipPop("#ult", 69.1);
  tl.fromTo("#rlupa", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.5)" }, 68.83);
  tl.to("#rl0", { backgroundColor: "#f4f1ff", borderColor: "#c9bdf5", duration: 0.25 }, 68.9);
  tl.to("#rlupa", { y: 140, duration: 0.45, ease: "power2.inOut" }, 69.45);
  tl.to("#rl1", { backgroundColor: "#f4f1ff", borderColor: "#c9bdf5", duration: 0.25 }, 69.6);
  M.blink("c8", 69.9);

  // =====================================================================  8b · nada terminado sin evidencia (70.7–80.7)
  tl.to("#rtb", { opacity: 0, x: 40, duration: 0.3, ease: "power2.in" }, 70.67);
  tl.to("#rail", { opacity: 0, duration: 0.3 }, 70.67);
  tl.to("#s8-th", { opacity: 0, duration: 0.2 }, 70.67);
  tl.fromTo("#evt", { opacity: 0, y: 36, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: B }, 70.9);
  M.sonido(70.9, "pop", { db: -5 });
  // intenta marcarla terminada → rebota
  tl.fromTo("#eno", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }, 72.45);
  tl.to("#evt", { x: 12, duration: 0.06, yoyo: true, repeat: 5, ease: "none" }, 72.6);
  M.error(72.5);
  tit(5, 6, 73.55);
  kick(1, 2, 73.55);
  tl.to("#e-c", { opacity: 0, duration: 0.15 }, 74.1);
  chipPop("#e-sin", 74.2);
  // evidencia
  [74.5, 74.68, 74.86].forEach((t, k) => {
    entra(`#ev${k}`, t);
    tl.fromTo(`#ev${k} .evk`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }, t + 0.35);
    M.sonido(t, "archivo", { db: -7 });
  });
  tl.to("#eno", { opacity: 0, duration: 0.15 }, 75.35);
  tl.fromTo("#eok", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.5)" }, 75.35);
  tl.to("#e-sin", { opacity: 0, duration: 0.15 }, 75.35);
  chipPop("#e-ok", 75.4);
  M.exito(75.4);
  M.salta("#s8-cj", 75.5, -60);
  // "regla de oro": sello
  tl.fromTo("#sello", { opacity: 0, scale: 2.2, rotation: -16 }, { opacity: 1, scale: 1, rotation: -8, duration: 0.3, ease: "power3.in" }, 76.85);
  tl.to("#evt", { y: 6, duration: 0.07, yoyo: true, repeat: 1 }, 77.15);
  M.sonido(77.15, "zap", { db: -4 });
  M.salta("#s8-cj", 77.6, -70);
  M.bob("c8", 78.4, 80.5, -6, 0.36);
  M.blink("c8", 79.2);
});
