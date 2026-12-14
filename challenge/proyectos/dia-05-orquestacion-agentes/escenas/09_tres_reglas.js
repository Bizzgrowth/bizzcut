// 09 · Tres reglas (42 s; apoyo para pantalla dividida mientras Dayanne habla a cámara)
//  0.0–10.6  "Y esto es lo que de verdad tienes que aprender hoy… como dirigir un equipo de personas:"
//            "3 REGLAS" (0.2), Clawd director (0.5), tres renglones vacíos (1.2); su equipo cae (5.4) y lo conecta (7.6).
// 11.2–18.4  "1. Un brief compartido…"                 Brief compartido (11.2): brief_hotel.md → web · Instagram · WhatsApp (12.6).
// 19.2–25.6  "2. Tareas que no dependan entre sí…"      Tareas independientes · cada una con su carpeta (19.2); carpetas (20.8).
// 26.4–34.0  "3. Tú apruebas el plan y tú revisas…"     Tú apruebas y revisas (26.4); Plan ✓ (27.6) → Revisión ✓ (29.2).
// 34.8–38.7  "Ya no eres quien hace todo. Eres quien dirige."   el equipo trabaja (34.8); "Tú diriges" (36.9); saltan (37.5).
// 38.7–42.0  Calma.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const pt = M.medir({
    dir: ["#r-dir", 0.5, 1],
    tm0: ["#r-tm0", 0.5, 0], tm1: ["#r-tm1", 0.5, 0], tm2: ["#r-tm2", 0.5, 0],
  });
  const latido = (sel, t, s = 1.05) => tl.to(sel, { scale: s, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, t);
  const camina = (id, t0, t1, step = 0.13) => {
    M.walk(id, t0, t1, step);
    tl.to([`#${id}-la`, `#${id}-lb`], { y: 0, duration: 0.08 }, t1 + 2 * step + 0.02);
  };
  const K = [0, 1, 2];

  // el bloque de reglas va centrado en el alto hasta que llega "Tú diriges"; entonces sube y le deja sitio
  tl.set("#r-blk", { y: 76 }, 0);
  // =============================================================== intro (0–10.6)
  M.pop("#r-k", 0.2, 0.4);
  tl.set("#r-dir", { opacity: 1 }, 0.5);
  M.aterriza("#r-dir", "#dir", 0.5, -700);
  K.forEach((k) => tl.fromTo(`#r-ph${k}`, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.45, ease: E }, 1.2 + k * 0.15));
  M.blink("dir", 2.6);
  M.blink("dir", 4.4);
  K.forEach((k) => {
    const t = 5.4 + k * 0.15;
    tl.set(`#r-tm${k}`, { opacity: 1 }, t);
    M.aterriza(`#r-tm${k}`, `#tm${k}`, t, -720);
  });
  const lns = K.map((k) => document.querySelector(`#r-ln${k}`));
  lns.forEach((p, k) => {
    const a = pt.dir, b = pt[`tm${k}`];
    const ay = a.y + 10, by = b.y - 12, my = (ay + by) / 2;
    p.setAttribute("d", `M${a.x} ${ay} C${a.x} ${my} ${b.x} ${my} ${b.x} ${by}`);
    tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.3 }, 7.6 + k * 0.2);
  });
  tl.fromTo(lns, { strokeDashoffset: 0 }, { strokeDashoffset: -26 * 13, duration: 34, ease: "none" }, 7.6);
  M.sonido(7.6, "tic", { db: -9 });
  M.salta("#r-dir", 8.6, -36);
  K.forEach((k) => M.blink(`tm${k}`, 9.3 + k * 0.3));

  // =============================================================== las tres reglas
  const regla = (k, t) => {
    tl.to(`#r-ph${k}`, { opacity: 0, duration: 0.25 }, t);
    tl.fromTo(`#r-c${k}`, { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.55, ease: E }, t);
    tl.fromTo(`#r-c${k} .r-n`, { scale: 0.4 }, { scale: 1, duration: 0.45, ease: "back.out(2.4)" }, t + 0.1);
    tl.to(`#r-c${k}`, { borderColor: ["#d9653b", "#e2a535", "#3f8f6b"][k], duration: 0.25 }, t + 0.1);
    if (k > 0) tl.to(`#r-c${k - 1}`, { borderColor: "#e4ded2", duration: 0.3 }, t);
    M.sonido(t + 0.03, "pop", { db: -3, tono: k });
    tl.to("#r-dir", { x: 14, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.out" }, t);
  };
  // 1 · brief compartido: todos leen el mismo archivo
  regla(0, 11.2);
  M.ocultar(["#r-doc", "#r-fl1", ".r-ag"], 0);
  tl.fromTo("#r-doc", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 11.8);
  tl.fromTo("#r-fl1", { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.3, ease: E }, 12.5);
  K.forEach((k) => {
    tl.fromTo(`#r-ag${k}`, { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 12.7 + k * 0.15);
    M.sonido(12.7 + k * 0.15, "tic", { db: -9, tono: k });
  });
  latido("#r-doc", 15.6, 1.08);
  M.blink("dir", 16.4);

  // 2 · tareas independientes, cada una con su carpeta
  regla(1, 19.2);
  M.ocultar(".r-fd", 0);
  K.forEach((k) => {
    tl.fromTo(`#r-fd${k}`, { opacity: 0, x: 18 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 20.8 + k * 0.18);
    M.sonido(20.8 + k * 0.18, "archivo", { db: -6 });
  });
  K.forEach((k) => M.salta(`#r-tm${k}`, 22.2 + k * 0.12, -30));
  M.blink("dir", 23.8);

  // 3 · tú apruebas y revisas
  regla(2, 26.4);
  M.ocultar(["#r-ch0", "#r-ch1"], 0);
  tl.fromTo("#r-ch0", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 27.0);
  tl.to("#r-ok0", { backgroundColor: "#3f8f6b", duration: 0.2 }, 27.6);
  latido("#r-ok0", 27.6, 1.2);
  M.sonido(27.6, "aceptar", { db: -5 });
  tl.fromTo("#r-ch1", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 28.6);
  tl.to("#r-ok1", { backgroundColor: "#3f8f6b", duration: 0.2 }, 29.2);
  latido("#r-ok1", 29.2, 1.2);
  M.sonido(29.2, "aceptar", { db: -4 });
  M.salta("#r-dir", 30.8, -40);
  M.blink("tm1", 32.0);

  // =============================================================== tú diriges (34.8–)
  tl.to("#r-c2", { borderColor: "#e4ded2", duration: 0.3 }, 34.6);
  K.forEach((k) => camina(`tm${k}`, 34.8, 36.8 - k * 0.2));
  M.blink("dir", 35.4);
  tl.to("#r-blk", { y: 0, duration: 0.6, ease: "power2.inOut" }, 36.4);
  tl.fromTo("#r-fin", { opacity: 0, y: 26, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "back.out(1.6)" }, 36.9);
  M.sonido(36.95, "pop", { db: -2 });
  M.salta("#r-dir", 37.5, -60);
  K.forEach((k) => M.salta(`#r-tm${k}`, 37.7 + k * 0.1, -40));
  M.exito(37.5);
  [[39.0, "dir"], [39.6, "tm0"], [40.3, "tm2"], [41.0, "dir"]].forEach(([t, id]) => M.blink(id, t));
});
