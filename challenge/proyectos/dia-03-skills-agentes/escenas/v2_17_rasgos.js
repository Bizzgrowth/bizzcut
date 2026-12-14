// v2_17 · Las tres características del agente (26.67 s; tiempos = palabras de Dayanne)
//  0.0  "este agente"                    Clawd auditor grande al centro, con su lupa y auditor.md
//  3.1  "tres características"           Clawd va a la columna derecha; tres columnas numeradas
//  4.34 "primero la función"             1 · Una función → 5.08 Revisar facturas + lo que revisa
//  6.56 "segundo… instrucciones y contexto"  2 · auditor.md (7.6) + clientes.csv, tarifas.md, registro.csv (8.9)
// 10.04 "tercero… permisos limitados"   3 · candado (10.86) · 12.93 Leer ✓ · 13.97 Modificar ✗ · 15.2 "fundamental"
// 15.9  "sistemas con varios agentes"   Varios agentes: Auditor, Facturador, Cobranza (16.1 · 16.65 · 17.45)
// 19.0  "no todos necesitan el mismo acceso"  permisos de cada uno (19.0–20.1) · 20.34 "Cada uno, su acceso" (columna derecha)
// 24.6  "a qué agente le estoy delegando qué función"  se enciende la tarea de cada agente (24.6 · 25.15 · 25.85)
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const pt = M.medir({ cw: "#r-cw" });

  // --- fotograma 0: el auditor como protagonista
  tl.set("#r-cw", { x: 860 - pt.cw.x, y: 610 - pt.cw.y, scale: 1.5 }, 0);
  M.bob("au", 0.2, 2.9, -6, 0.36);
  M.blink("au", 1.3);
  tl.fromTo("#r-lupa", { rotation: -14 }, { rotation: 10, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0.3);

  // --- tres características (3.1)
  tl.to("#r-t0", { opacity: 0, y: -16, duration: 0.25 }, 3.05);
  tl.fromTo("#r-t1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 3.15);
  tl.to("#r-cw", { x: 0, y: 0, scale: 1, duration: 0.8, ease: "power3.inOut" }, 3.1);
  M.sonido(3.1, "whoosh", { db: -12 });
  [0, 1, 2].forEach((k) => {
    tl.fromTo(`#r-sl${k}`, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 3.3 + k * 0.15);
    M.sonido(3.3 + k * 0.15, "tic", { db: -10, tono: k });
  });
  const carta = (k, t) => {
    tl.fromTo(`#r-c${k}`, { opacity: 0, y: 34, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)" }, t);
    tl.fromTo(`#r-c${k} .r-num`, { scale: 0.4 }, { scale: 1, duration: 0.5, ease: "back.out(3)" }, t + 0.1);
    tl.to(`#r-sl${k}`, { opacity: 0, duration: 0.2 }, t + 0.3);
    M.sonido(t, "pop", { db: -4, tono: k });
  };

  // 1 · una función
  carta(0, 4.3);
  tl.fromTo("#r-task", { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.45, ease: E }, 5.05);
  M.sonido(5.1, "pop", { db: -8 });
  [0, 1, 2, 3].forEach((k) => tl.fromTo(`#r-ch${k}`, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.3, ease: E }, 5.5 + k * 0.14));
  M.blink("au", 5.9);

  // 2 · instrucciones y contexto
  carta(1, 6.55);
  tl.fromTo("#r-md", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 7.6);
  M.sonido(7.62, "archivo", { db: -8 });
  [0, 1, 2].forEach((k) => {
    tl.fromTo(`#r-f${k}`, { opacity: 0, y: 14, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(2)" }, 8.9 + k * 0.18);
    M.sonido(8.9 + k * 0.18, "archivo", { db: -10 });
  });
  M.blink("au", 9.4);

  // 3 · permisos limitados
  carta(2, 10.0);
  tl.fromTo("#r-lock", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 10.8);
  tl.fromTo("#r-arco", { y: -6 }, { y: 0, duration: 0.18, ease: "power2.in" }, 11.3);
  M.sonido(11.45, "clic", { db: -4 });
  tl.to("#r-lock", { scale: 1.06, duration: 0.12, yoyo: true, repeat: 1 }, 11.45);
  tl.fromTo("#r-leer", { opacity: 0, x: 24 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 12.9);
  M.sonido(12.95, "aceptar", { db: -6 });
  tl.to("#r-lupa", { rotation: 16, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }, 12.95);
  tl.fromTo("#r-mod", { opacity: 0, x: 24 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 13.95);
  tl.to("#r-mod", { x: 8, duration: 0.06, yoyo: true, repeat: 5, ease: "none" }, 14.4);
  M.error(14.0);
  tl.fromTo("#r-solo", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 14.5);
  M.blink("au", 13.4);
  // "eso es fundamental"
  tl.to("#r-c2", { borderColor: "#5b3fd9", duration: 0.25 }, 15.15);
  tl.to("#r-c2", { scale: 1.03, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, 15.15);

  // --- fase 2: varios agentes (15.7)
  [0, 1, 2].forEach((k) => tl.to(`#r-c${k}`, { opacity: 0, y: -24, duration: 0.3, ease: "power2.in" }, 15.85 + k * 0.05));
  tl.to("#r-cw", { opacity: 0, y: 20, duration: 0.3, ease: "power2.in" }, 15.85);
  tl.to("#r-t1", { opacity: 0, y: -16, duration: 0.25 }, 16.0);
  tl.fromTo("#r-t2", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 16.1);
  const llega = [16.1, 16.65, 17.45];
  llega.forEach((t, k) => {
    tl.fromTo(`#r-ag${k}`, { opacity: 0, y: 40, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)" }, t);
    M.aterriza(`#r-agc${k}`, `#ag${k}`, t + 0.05, -110);
    M.sonido(t, "pop", { db: -5, tono: k });
  });
  M.blink("ag0", 18.3); M.blink("ag2", 18.7);
  // sus permisos: no todos tienen el mismo acceso (fila por fila)
  [0, 1, 2].forEach((j) => [0, 1, 2].forEach((k) => {
    const t = 19.0 + j * 0.42 + k * 0.08;
    tl.fromTo(`#r-a${k}p${j}`, { opacity: 0, x: -18 }, { opacity: 1, x: 0, duration: 0.3, ease: E }, t);
  }));
  [0, 1, 2].forEach((j) => M.sonido(19.0 + j * 0.42, "tic", { db: -8, tono: j }));
  tl.fromTo("#r-pill", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.55, ease: "back.out(1.5)" }, 20.3);
  tl.fromTo("#r-pk svg", { rotation: -90 }, { rotation: 0, duration: 0.6, ease: "back.out(2)" }, 20.4);
  M.sonido(20.35, "pop", { db: -3 });
  M.blink("ag1", 21.0);
  // "varios agentes": ola
  [0, 1, 2].forEach((k) => tl.to(`#r-ag${k}`, { y: -12, duration: 0.2, yoyo: true, repeat: 1, ease: "power2.out" }, 22.5 + k * 0.1));
  M.blink("ag0", 23.3); M.blink("ag2", 23.6);
  // delegar: a cada agente, su tarea
  [24.6, 25.15, 25.85].forEach((t, k) => {
    tl.to(`#r-tk${k}`, { backgroundColor: "#5b3fd9", color: "#ffffff", duration: 0.2 }, t);
    tl.fromTo(`#r-tk${k}`, { scale: 1 }, { scale: 1.12, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out", transformOrigin: "0% 50%" }, t);
    tl.to(`#r-ag${k}`, { borderColor: "#c9bdf5", duration: 0.25 }, t);
    M.salta(`#r-agc${k}`, t, -30);
  });
});
