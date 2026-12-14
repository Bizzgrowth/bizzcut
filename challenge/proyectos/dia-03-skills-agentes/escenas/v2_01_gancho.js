// v2_01 · Gancho (36.7 s; tiempos = palabras de Dayanne, relativos al segundo 0 de la escena)
//  A  0     gafete de Clawd armado · 1.61 "empleado" título + EMPLEADO · 3.47 "cada tarea" tarjeta y filas
//     5.42  "siga las instrucciones": chip Instrucciones y las tareas se van haciendo
//     7.83  "otros agentes": dos Clawd con lupa · 8.68 "revisando su trabajo": escaneo y ✓ por fila
//  B  10.83 "eso" las tarjetas rebotan · 11.81 "construir" → "Lo construimos hoy" · 14.35 sale
//  C  15.2  "pedirle… una instrucción": chat genérico, se escribe el pedido · 16.86 "ChatGPT" responde con una factura
//     17.38 "no significa" ≠ · 18.4 tarjeta Sistema · 19.04 "sistema" ✗ · 19.7 sale
//  D  20.29 "mañana" · 22.58 "otra IA" · 24.24 el mismo pedido · 26.1 "diferente": tres resultados distintos
//     27.94 "formato" · 28.62 "puede cometer" precio en rojo · 29.0 falta una línea · 30.0 sale
//  E  30.12 "hoy" · 30.68 huecos · 32.18 "trabajar" tres facturas iguales · 33.1 "a nuestra manera"
//     34.81 "skill" · 35.95 "agente" (aterriza el auditor) · 36.15 ✓ ✓ ✓
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";

  // ---------------- medir antes de animar
  const pt = M.medir({
    card: ["#a-tasks", 0.5, 0],
    r0: "#a-r0", r3: "#a-r3",
    ia: "#d-ia",
  });
  // la tarjeta "Otra IA" empieza grande en el centro de la zona útil y luego se va a su columna
  const IA_S = 1.45, iaDx = 738 - pt.ia.x, iaDy = 520 - pt.ia.y;
  const scanY0 = pt.r0.y - pt.card.y - 70, scanY1 = pt.r3.y - pt.card.y - 20;

  const entra = (sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, y: 34, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.4)", ...extra }, t);
  const popc = (sel, t, s = 0.4) => tl.fromTo(sel, { opacity: 0, scale: s }, { opacity: 1, scale: 1, duration: 0.38, ease: "back.out(2.4)" }, t);
  const tit = (sel, t) => tl.fromTo(sel, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, t);

  // estado inicial: todo lo de B–E oculto
  M.ocultar(["#a-t1", "#a-t2", "#c-t", "#c-ne", "#c-t3", "#d-t1", "#d-t2", "#e-t1", "#e-t2"], 0);

  // =============================== A · el empleado
  M.bob("emp", 0, 5.3, -6);
  M.blink("emp", 0.9);
  tit("#a-t1", 1.45);
  popc("#a-role", 1.62, 0.6);
  M.sonido(1.62, "pop", { db: -5 });
  M.blink("emp", 2.6);

  entra("#a-tasks", 3.35);
  tl.to("#a-sl0", { opacity: 0, duration: 0.2 }, 3.6);
  M.sonido(3.4, "pop", { db: -6 });
  [3.55, 3.85, 4.15, 4.45].forEach((t, k) => tl.fromTo(`#a-r${k}`, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, t));

  popc("#a-instr", 5.42, 0.7);
  M.sonido(5.44, "archivo", { db: -5 });
  M.walk("emp", 5.6, 7.1);
  [5.65, 5.95, 6.25, 6.55].forEach((t, k) => tl.to(`#a-b${k}`, { scaleX: 1, duration: 0.42, ease: "power2.inOut" }, t));
  M.blink("emp", 7.3);

  entra("#a-rev", 7.75);
  tl.to("#a-sl1", { opacity: 0, duration: 0.2 }, 8.0);
  M.aterriza("#a-rc0", "#rv0", 7.85, -90);
  M.aterriza("#a-rc1", "#rv1", 8.05, -90);
  // escaneo de las cuatro filas y ✓ al pasar
  tl.set("#a-scan", { y: scanY0 }, 0);
  tl.to("#a-scan", { opacity: 1, duration: 0.15 }, 8.6);
  tl.to("#a-scan", { y: scanY1, duration: 0.85, ease: "none" }, 8.62);
  tl.to("#a-scan", { opacity: 0, duration: 0.2 }, 9.47);
  [8.72, 8.94, 9.16, 9.38].forEach((t, k) => {
    tl.to(`#a-r${k} .g1-bar`, { opacity: 0, duration: 0.12 }, t);
    popc(`#a-ok${k}`, t, 0.3);
    M.sonido(t, "aceptar", { db: -9 + k });
  });
  tl.to(".g1-rc .g1-lupa", { x: 6, y: 6, rotation: 12, duration: 0.18, yoyo: true, repeat: 5, ease: "sine.inOut" }, 8.6);
  M.blink("rv0", 9.8); M.blink("rv1", 10.0);

  // =============================== B · lo construimos hoy
  ["#a-badge", "#a-tasks", "#a-rev"].forEach((s, k) => tl.to(s, { y: -14, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, 10.8 + k * 0.1));
  tl.to("#a-t1", { opacity: 0, y: -26, duration: 0.25, ease: "power2.in" }, 11.55);
  tit("#a-t2", 11.78);
  M.sonido(11.81, "exito", { db: -6 });
  M.salta("#a-cw", 11.85, -46);
  M.salta("#a-rc0", 12.0, -26);
  M.salta("#a-rc1", 12.1, -26);
  M.bob("emp", 12.6, 14.2, -5);
  M.blink("emp", 13.2);
  tl.to("#A", { opacity: 0, y: -30, duration: 0.4, ease: "power2.in" }, 14.35);

  // =============================== C · un chat no es un sistema
  tl.set("#c-ne, #c-t3", { opacity: 0 }, 0);
  tit("#c-t", 14.85);
  entra("#c-chat", 14.9);
  M.sonido(14.95, "pop", { db: -7 });
  tl.fromTo("#c-bu", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.25, ease: E }, 15.12);
  M.type("#c-q", 15.2, 0.0175);
  M.enter(16.85);
  tl.set("#c-car", { opacity: 0 }, 16.85);
  tl.fromTo("#c-re", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 16.95);
  [0, 1, 2].forEach((k) => tl.to(`#c-dots i:nth-child(${k + 1})`, { y: -8, duration: 0.15, yoyo: true, repeat: 1, ease: "sine.inOut" }, 17.0 + k * 0.1));
  M.off("#c-dots", 17.45);
  M.on("#c-fx", 17.45);
  tl.fromTo("#c-fx", { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: 0.35, ease: E, transformOrigin: "0 0" }, 17.45);
  M.sonido(17.45, "respuesta");
  popc("#c-ne", 17.4, 0.3);
  M.sonido(17.42, "pop", { db: -4 });
  tl.fromTo("#c-sis", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, 18.4);
  tit("#c-t3", 18.95);
  popc("#c-x", 19.05, 0.3);
  M.error(19.06);
  tl.to("#c-sis", { x: -10, duration: 0.06, yoyo: true, repeat: 5, ease: "sine.inOut" }, 19.1);
  tl.to(["#c-t", "#c-chat", "#c-sis"], { opacity: 0, y: -30, duration: 0.35, ease: "power2.in" }, 19.7);

  // =============================== D · mañana, otra IA
  tit("#d-t1", 20.1);
  tl.fromTo("#d-ia", { opacity: 0, x: iaDx, y: iaDy + 30, scale: IA_S }, { opacity: 1, x: iaDx, y: iaDy, scale: IA_S, duration: 0.5, ease: E }, 20.0);
  popc("#d-cal", 20.1, 0.4);
  tl.set("#d-c31", { opacity: 0 }, 0);
  tl.to("#d-c30", { yPercent: -60, opacity: 0, duration: 0.25, ease: "power2.in" }, 20.3);
  tl.fromTo("#d-c31", { yPercent: 60, opacity: 0 }, { yPercent: 0, opacity: 1, duration: 0.3, ease: E }, 20.45);
  M.sonido(20.3, "pop", { db: -5 });
  tit("#d-t2", 22.5);
  popc("#d-av", 22.55, 0.4);
  tl.to("#d-avph", { opacity: 0, duration: 0.15 }, 22.6);
  tl.to("#d-ph0", { opacity: 0, duration: 0.15 }, 22.65);
  tl.to("#d-ph1", { opacity: 0, duration: 0.15 }, 24.12);
  tl.fromTo("#d-iat", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 22.65);
  M.sonido(22.58, "pop", { db: -5 });
  tl.fromTo("#d-pill", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 24.1);
  M.type("#d-q", 24.24, 0.034);
  tl.to("#d-ia", { x: 0, y: 0, scale: 1, duration: 0.6, ease: "power3.inOut" }, 25.45);
  M.sonido(25.5, "whoosh", { db: -12 });
  // "hacerlo diferente": salen tres resultados distintos desde la otra IA
  [26.05, 26.3, 26.55].forEach((t, k) => {
    tl.fromTo(`#d-v${k}`, { opacity: 0, x: 120, rotation: k === 0 ? -2.2 : 0 }, { opacity: 1, x: 0, rotation: k === 0 ? -1.2 : 0, duration: 0.5, ease: E }, t);
    M.sonido(t, "whip", { db: -10 });
  });
  // formato
  tl.fromTo("#d-l0", { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 27.85);
  M.clase("#d-v0", 27.9, "g1-crop plano bad");
  M.error(27.92);
  // precio
  tl.fromTo("#d-l1", { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 28.6);
  tl.to("#d-v1 .g1-ring path", { strokeDashoffset: 0, duration: 0.4, ease: "power2.out" }, 28.62);
  M.clase("#d-v1", 28.65, "g1-crop bad");
  M.error(28.66);
  // falta una línea
  tl.fromTo("#d-l2", { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 29.0);
  tl.fromTo("#d-miss", { opacity: 0, scaleX: 0.9 }, { opacity: 1, scaleX: 1, duration: 0.3, ease: E, transformOrigin: "0 50%" }, 29.02);
  M.clase("#d-v2", 29.05, "g1-crop bad");
  M.error(29.06);
  tl.to("#D", { opacity: 0, y: -30, duration: 0.3, ease: "power2.in" }, 29.8);

  // =============================== E · hoy, a nuestra manera
  tit("#e-t1", 30.08);
  [0, 1, 2, 3, 4].forEach((k) => tl.fromTo(`#e-sl${k}`, { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.35, ease: E }, 30.6 + k * 0.08));
  [32.1, 32.3, 32.5].forEach((t, k) => {
    entra(`#e-f${k}`, t);
    tl.to(`#e-sl${k}`, { opacity: 0, duration: 0.2 }, t + 0.3);
    M.sonido(t, "archivo", { db: -7 });
  });
  tit("#e-t2", 33.05);
  ["#e-f0", "#e-f1", "#e-f2"].forEach((s, k) => tl.to(s, { y: -12, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, 33.4 + k * 0.08));
  entra("#e-sk", 34.72);
  tl.to("#e-sl3", { opacity: 0, duration: 0.2 }, 35.0);
  tl.fromTo("#e-sk .g1-ic", { scale: 0.6 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, 34.8);
  M.sonido(34.78, "pop", { db: -4 });
  entra("#e-ag", 35.72);
  tl.to("#e-sl4", { opacity: 0, duration: 0.2 }, 36.0);
  M.aterriza("#e-acw", "#aud", 35.74, -60);
  M.sonido(35.74, "pop", { db: -4 });
  [36.12, 36.24, 36.36].forEach((t, k) => { popc(`#e-f${k}-ok`, t, 0.3); M.sonido(t, "aceptar", { db: -8 + k }); });
});
