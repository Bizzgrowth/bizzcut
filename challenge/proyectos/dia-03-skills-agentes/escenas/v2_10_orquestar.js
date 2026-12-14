// v2_10 · Fase 3 y 4: orquestar (40.5 s; tiempos = palabras de Dayanne, relativos a 11:01.0 del montaje)
//  0.0  "lo que voy a hacer ya es enviarle…"      prompts 1 y 2 hechos, Claude esperando
//  3.87 / 5.15 "todos estos prompts"             llegan los prompts 3 y 4 · 6.25 "fase 3" · 6.79 "fase 4"
//  8.42 "contexto" ✓ · 9.22 "research" ✓ · 10.24 "darle las instrucciones": se envían a Claude
// 13.6  "organizar el proyecto por módulos (14.59) y carpetas (15.11)"   el árbol se arma
// 17.25 análisis · 17.97 documentación · 18.99 planifique
// 21.4  "orquestar" · 23.31 Claude · 24.33 subagentes · 25.97 en paralelo (barras desde 26.13) · 27.11 diferentes tareas
// 31.1  "end-to-end" · 31.7–34.8 la línea va de extremo a extremo (datos → lógica → pantallas → pruebas)
// 35.3  "voy a copiar esto, se lo voy a enviar"   vuelve el equipo trabajando
// 38.15 "esperar que Claude termine"            barras al 100 % (38.3–39.0) · 39.35 Folio terminado
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  // nota: prompts completos en la descripción
  tl.fromTo("#pdesc", { opacity: 0, y: -14 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.8);
  tl.fromTo("#pdesc .pdesc-fl", { y: -4 }, { y: 4, duration: 0.55, yoyo: true, repeat: 5, ease: "sine.inOut" }, 1.3);
  const E = "power3.out", B = "back.out(1.6)";
  const pt = M.medir({ p2: ["#pr2", 1, 0.5], p3: ["#pr3", 1, 0.5], ca: "#ca" });

  const tit = (a, b, t) => {
    tl.to(`#tt${a}`, { opacity: 0, y: -16, duration: 0.25 }, t);
    tl.fromTo(`#tt${b}`, { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, t + 0.1);
    M.sonido(t, "whip", { db: -12 });
  };
  const entra = (sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, y: 34, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: B, ...extra }, t);
  const chipPop = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.4)" }, t);
  tl.to(".star", { rotation: 360 * 20, duration: 40.5, ease: "none" }, 0);

  // =====================================================================  A · prompts de la fase 3 y 4 (0–13)
  M.bob("ca", 0.2, 10.0, -7, 0.4);
  M.blink("ca", 1.6); M.blink("ca", 5.8);
  tl.fromTo("#pr2", { opacity: 0, x: 80 }, { opacity: 1, x: 0, duration: 0.55, ease: B }, 3.87);
  tl.fromTo("#pr3", { opacity: 0, x: 80 }, { opacity: 1, x: 0, duration: 0.55, ease: B }, 5.15);
  M.sonido(3.87, "pop", { db: -6 }); M.sonido(5.15, "pop", { db: -6, tono: 1 });
  // "fase 3" · "fase 4"
  [6.25, 6.79].forEach((t, j) => {
    tl.to(`#pr${j + 2}`, { borderColor: "#5b3fd9", duration: 0.2 }, t);
    tl.to(`#pr${j + 2}`, { scale: 1.04, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, t);
    M.sonido(t, "tic", { db: -6, tono: j });
  });
  // "ya tiene el contexto" · "ya hice el research"
  [8.42, 9.22].forEach((t, k) => {
    tl.fromTo(`#pr${k} .pok`, { scale: 1 }, { scale: 1.3, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, t);
    tl.to(`#pr${k}`, { borderColor: "#3f8f6b", duration: 0.2, yoyo: true, repeat: 1, repeatDelay: 0.5 }, t);
    M.sonido(t, "aceptar", { db: -9 });
  });
  // "darle las instrucciones": los prompts 3 y 4 se envían a Claude
  [0, 1].forEach((j) => {
    const p = pt[`p${j + 2}`], t = 10.24 + j * 0.16;
    tl.set(`#pl${j}`, { x: p.x - 42, y: p.y - 42 }, t);
    tl.fromTo(`#pl${j}`, { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.2 }, t);
    tl.to(`#pl${j}`, { x: pt.ca.x - 42, y: pt.ca.y - 42, duration: 0.6, ease: "power2.in" }, t + 0.1);
    tl.to(`#pl${j}`, { opacity: 0, scale: 0.4, duration: 0.15 }, t + 0.7);
    chipPop(`#pf${j + 2}`, t + 0.05);
    M.sonido(t, "envio", { db: -6 });
  });
  tl.to("#ca", { scaleY: 0.85, scaleX: 1.08, transformOrigin: "50% 100%", duration: 0.1, yoyo: true, repeat: 1 }, 10.95);
  tl.fromTo("#a-th", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 11.0);
  M.blink("ca", 11.8);

  // =====================================================================  B · módulos y carpetas (13–20.9)
  tl.to("#sa", { opacity: 0, x: -40, duration: 0.3, ease: "power2.in" }, 13.0);
  tit(0, 1, 13.5);
  tl.fromTo("#tree", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 13.35);
  const TT = [13.63, 13.95, 14.59, 14.74, 14.89, 15.04, 15.2, 15.35, 15.5, 15.66, 15.8, 15.94];
  TT.forEach((t, k) => {
    tl.fromTo(`#tr${k}`, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.3, ease: E }, t);
    M.sonido(t, "tic", { db: -12, tono: k % 4 });
  });
  tl.to(["#tr2", "#tr3", "#tr4", "#tr5"], { backgroundColor: "#f4f1ff", duration: 0.25, yoyo: true, repeat: 1, repeatDelay: 0.6 }, 14.6);
  [17.25, 17.97, 18.99].forEach((t, k) => {
    tl.fromTo(`#sd${k}`, { opacity: 0, x: 50 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, t);
    tl.fromTo(`#sd${k} .sdk`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }, t + 0.55);
    M.sonido(t, "pop", { db: -6, tono: k });
  });
  tl.to(["#tr8", "#tr9", "#tr10", "#tr11"], { backgroundColor: "#f4f1ff", duration: 0.25 }, 18.0);

  // =====================================================================  C · orquestar (20.9–30.5)
  tl.to("#sb", { opacity: 0, y: -24, duration: 0.3, ease: "power2.in" }, 20.9);
  tl.to("#k0", { opacity: 0, duration: 0.2 }, 21.3);
  tl.fromTo("#k1", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 21.4);
  tit(1, 2, 21.35);
  tl.fromTo("#hub", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(2)" }, 21.5);
  tl.fromTo("#hubl", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 21.75);
  M.sonido(21.5, "pop", { db: -4 });
  M.bob("ch", 22.0, 30.4, -5, 0.38);
  tl.to("#hub", { scale: 1.07, duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out" }, 23.31);
  M.blink("ch", 23.5);
  // "subagentes": Claude reparte
  [0, 1, 2, 3, 4].forEach((k) => {
    const t = 24.33 + k * 0.12;
    tl.to(`#ln${k}`, { strokeDashoffset: 0, duration: 0.4, ease: "power2.out" }, t);
    tl.fromTo(`#ag${k}`, { opacity: 0, x: 50 }, { opacity: 1, x: 0, duration: 0.45, ease: E }, t + 0.2);
    M.aterriza(`#agc${k}`, `#m${k}`, t + 0.2, -60);
    M.sonido(t + 0.2, "pop", { db: -8, tono: k });
  });
  tit(2, 3, 25.9);
  // en paralelo: todas las barras a la vez (siguen avanzando aunque no se vean durante el end-to-end)
  const MID = [62, 48, 55, 40, 52], FIN = [38.3, 38.5, 38.68, 38.85, 39.0];
  [0, 1, 2, 3, 4].forEach((k) => {
    tl.to(`#bar${k}`, { width: MID[k] + "%", duration: 35.3 - 26.13, ease: "power1.out" }, 26.13);
    tl.to(`#bar${k}`, { width: "100%", duration: FIN[k] - 35.3, ease: "power1.in" }, 35.3);
    tl.to(`#bar${k}`, { background: "#3f8f6b", duration: 0.2 }, FIN[k]);
    tl.fromTo(`#ag${k} .agok`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }, FIN[k]);
    tl.to(`#ag${k}`, { borderColor: "#cfe6d9", duration: 0.25 }, FIN[k]);
    M.sonido(FIN[k], "tic", { db: -7, tono: k });
    M.walk(`m${k}`, 26.13, 30.4);
  });
  // "diferentes tareas": cada uno la suya
  [0, 1, 2, 3, 4].forEach((k) => tl.to(`#ag${k} .tile`, { y: -10, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out" }, 27.11 + k * 0.1));
  M.blink("m1", 28.4); M.blink("m3", 28.9);

  // =====================================================================  D · de extremo a extremo (30.5–35.3)
  tl.to("#sc", { opacity: 0, duration: 0.3 }, 30.55);
  tit(3, 4, 31.0);
  tl.fromTo(".e2e-l", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 31.05);
  chipPop("#cap0", 31.1); chipPop("#cap1", 31.2);
  [0, 1, 2, 3].forEach((k) => entra(`#nd${k}`, 31.2 + k * 0.1));
  tl.fromTo("#e2e-dot", { opacity: 0 }, { opacity: 1, duration: 0.15 }, 31.7);
  tl.to("#e2e-f", { scaleX: 1, duration: 3.1, ease: "none" }, 31.7);
  tl.to("#e2e-dot", { x: 1360, duration: 3.1, ease: "none" }, 31.7);
  M.sonido(31.7, "whoosh", { db: -14 });
  [670, 990, 1310, 1630].forEach((x, k) => {
    const t = 31.7 + ((x - 470) / 1360) * 3.1;
    tl.to(`#ndt${k}`, { borderColor: "#5b3fd9", backgroundColor: "#ece8ff", color: "#5b3fd9", duration: 0.2 }, t);
    tl.to(`#ndt${k}`, { scale: 1.1, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out" }, t);
    M.sonido(t, "tic", { db: -6, tono: k });
  });
  tl.fromTo("#e2e-k0", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 34.15);
  tl.fromTo("#e2e-k1", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 34.75);
  tl.to("#cap1", { scale: 1.3, duration: 0.15, yoyo: true, repeat: 1 }, 34.8);

  // =====================================================================  E · esperar a que termine → Folio (35.3–40.5)
  tl.to("#sdd", { opacity: 0, duration: 0.3 }, 35.25);
  tit(4, 3, 35.3);
  tl.to("#sc", { opacity: 1, duration: 0.35 }, 35.45);
  M.bob("ch", 35.6, 38.9, -5, 0.38);
  [0, 1, 2, 3, 4].forEach((k) => M.walk(`m${k}`, 35.5, FIN[k]));
  tit(3, 5, 38.1);
  M.salta("#hub-j", 39.05, -40);
  tl.to("#sc", { opacity: 0, scale: 0.97, duration: 0.18, ease: "power2.in" }, 39.22);
  tl.fromTo("#fol", { opacity: 0, scale: 0.92, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: E }, 39.35);
  M.exito(39.4);
});
