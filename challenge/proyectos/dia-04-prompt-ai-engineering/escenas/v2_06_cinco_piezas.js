// v2_06 · Las cinco piezas del prompt (51.13 s; tiempos = palabras de Dayanne, relativos al segundo 0)
//  0.0   fotograma 0 = final de v2_05: tarjeta "❯ PROMPT" con 5 renglones vacíos y el chef a la izquierda
//  0.12  la tarjeta crece a la tarjeta grande (llega 0.97); Clawd salta a la columna derecha y se le cae el gorro
//  1.2   "cinco elementos" (1.45): título "Las 5 piezas del prompt" y números 1–5 en cascada
//  3.39  Rol            · 6.77 director comercial · 8.41 experto en ventas · 10.51 estratega de marketing
// 13.05  Contexto       · 15.29 empresa · 15.99 servicios · 16.81 clientes
// 17.85  Tarea          · 19.31 qué hacer, exactamente (19.59 "exactamente": se marca)
// 20.92  Formato        · 24.25 documento · 25.01 tabla · 25.41 página web
// 29.45  Límites        · 32.55 no inventar precios · 33.77 no dar información
// 35.34  "elemento adicional": + y la tarjeta dorada; Clawd se sube encima · 38.12 Ejemplos · 40.66 resultados ✓
// 44.36  "prompt engineering": sello · 46.96 "= instrucciones claras" · 47.54 "claras": subrayado y salto · quieta 48.2–51.13
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const E = "power3.out";

  // ------------------------------------------------------------------ medidas (rectángulos = dos esquinas)
  const SELS = {
    o: "#e06-o", card: "#e06-card", ock: "#e06-ock", ocg: "#e06-ock .e06-ocg", cg: "#e06-ck .e06-cg",
    oln: "#e06-oln", ln: "#e06-ln", opin: "#e06-opin", pin: "#e06-pin",
  };
  for (let k = 0; k < 5; k++) {
    SELS[`on${k}`] = `#e06-on${k}`; SELS[`ph${k}`] = `#e06-ph${k}`;
    SELS[`ob${k}`] = `#e06-ob${k}`; SELS[`bar${k}`] = `#e06-bar${k}`;
  }
  const mapa = {};
  for (const [k, sel] of Object.entries(SELS)) { mapa[k + "_a"] = [sel, 0, 0]; mapa[k + "_b"] = [sel, 1, 1]; }
  const m = M.medir(mapa);
  const R = (k) => ({ l: m[k + "_a"].x, t: m[k + "_a"].y, w: m[k + "_b"].x - m[k + "_a"].x, h: m[k + "_b"].y - m[k + "_a"].y });
  const r = Object.fromEntries(Object.keys(SELS).map((k) => [k, R(k)]));
  document.querySelector("#e06-obg").style.height = r.o.h + "px";

  // Lleva el elemento `sel` (sin transformar: rect Ebox) para que su sub-rect A caiga sobre B (origen 0 0).
  const T0 = 0.12, TD = 0.85, TFIN = T0 + TD;
  const flip = (sel, Ebox, A, B, uniforme) => {
    const sx = B.w / A.w, sy = uniforme ? sx : B.h / A.h;
    const x = B.l - Ebox.l - sx * (A.l - Ebox.l), y = B.t - Ebox.t - sy * (A.t - Ebox.t);
    tl.to(sel, { x, y, scaleX: sx, scaleY: sy, transformOrigin: "0 0", duration: TD, ease: "power2.inOut" }, T0);
  };

  // ================================================================ 0–1: la tarjeta de v2_05 crece a la tarjeta grande
  tl.to("#e06-obg", { left: r.card.l, top: r.card.t, width: r.card.w, height: r.card.h, duration: TD, ease: "power2.inOut" }, T0);
  flip("#e06-ock", r.ock, r.ocg, r.cg, true);
  flip("#e06-oln", r.oln, r.oln, r.ln, false);
  flip("#e06-opin", r.opin, r.opin, r.pin, true);
  for (let k = 0; k < 5; k++) {
    flip(`#e06-on${k}`, r[`on${k}`], r[`on${k}`], r[`ph${k}`], true);
    flip(`#e06-ob${k}`, r[`ob${k}`], r[`ob${k}`], r[`bar${k}`], false);
  }
  tl.set(["#e06-o", "#e06-obg"], { opacity: 0 }, TFIN);
  tl.set("#e06-card", { opacity: 1 }, TFIN);
  M.sonido(T0, "whoosh", { db: -12 });

  // Clawd: del puesto del chef de v2_05 (tamaño 30, left 30, top 350 → pie en 195, 740) a la columna derecha
  // (pie en 1624, 492; escala 14/30). Se le cae el gorro.
  const SC = 14 / 30, PIE = { x: 195, y: 740 };
  tl.to("#e06-cw", { x: 1624 - PIE.x, duration: TD, ease: "power1.inOut" }, T0);
  tl.to("#e06-cw", { scale: SC, duration: TD, ease: "power2.out" }, T0);
  tl.to("#e06-cw", { y: 455 - PIE.y, duration: 0.45, ease: "power2.out" }, T0);
  tl.to("#e06-cw", { y: 492 - PIE.y, duration: 0.4, ease: "sine.in" }, T0 + 0.45);
  tl.to("#e06-cl-hat", { y: -3.5, rotation: -18, opacity: 0, transformOrigin: "50% 50%", duration: 0.4, ease: "power2.out" }, T0 + 0.05);
  tl.to("#e06-cl", { scaleY: 0.84, scaleX: 1.08, transformOrigin: "50% 100%", duration: 0.09, yoyo: true, repeat: 1 }, TFIN);
  M.sonido(T0, "salto", { db: -8 });
  M.sonido(TFIN, "aterriza", { db: -8 });
  tl.fromTo("#e06-ia", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 1.05);

  // título: "cinco elementos"
  tl.to("#e06-h0", { opacity: 0, y: -16, duration: 0.25 }, 1.2);
  tl.fromTo("#e06-h1", { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 1.3);
  for (let k = 0; k < 5; k++) {
    tl.fromTo(`#e06-n${k}`, { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }, 1.45 + k * 0.1);
    M.sonido(1.45 + k * 0.1, "tic", { db: -12, tono: k });
  }

  // ================================================================ las cinco piezas
  const hop = (t, alto = -46) => M.salta("#e06-cj", t, alto);
  let activa = -1;
  const pieza = (k, t) => {
    if (activa >= 0) tl.to(`#e06-hl${activa}`, { opacity: 0, duration: 0.3 }, t);
    activa = k;
    tl.fromTo(`#e06-hl${k}`, { opacity: 0 }, { opacity: 1, duration: 0.3 }, t);
    tl.fromTo(`#e06-icf${k}`, { opacity: 0, scale: 0.4, rotation: -30 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2)" }, t);
    tl.to(`#e06-ph${k}`, { opacity: 0, duration: 0.2 }, t + 0.15);
    tl.to(`#e06-bar${k}`, { opacity: 0, scaleX: 0.6, duration: 0.25, ease: "power2.in" }, t);
    tl.fromTo(`#e06-nm${k}`, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.45, ease: E }, t + 0.1);
    M.sonido(t, "pop", { db: -4, tono: k });
    hop(t + 0.1);
  };
  const chip = (id, t) => {
    tl.fromTo(id, { opacity: 0, y: 14, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(2)", transformOrigin: "0% 50%" }, t);
    M.sonido(t, "tic", { db: -9 });
  };

  // 1 · Rol
  pieza(0, 3.39);
  M.blink("e06-cl", 5.4);
  chip("#e06-c00", 6.77);
  chip("#e06-c01", 8.41);
  chip("#e06-c02", 10.51);
  M.blink("e06-cl", 11.9);
  // 2 · Contexto
  pieza(1, 13.05);
  chip("#e06-c10", 15.29);
  chip("#e06-c11", 15.99);
  chip("#e06-c12", 16.81);
  // 3 · Tarea
  pieza(2, 17.85);
  chip("#e06-c20", 19.31);
  tl.to("#e06-c20 b", { color: "#ffffff", backgroundColor: "#7a5aa6", padding: "0 10px", borderRadius: "10px", duration: 0.2 }, 19.75);
  M.blink("e06-cl", 20.2);
  // 4 · Formato
  pieza(3, 20.92);
  M.blink("e06-cl", 23.1);
  chip("#e06-c30", 24.25);
  chip("#e06-c31", 25.01);
  chip("#e06-c32", 25.41);
  M.blink("e06-cl", 27.4);
  // 5 · Límites
  pieza(4, 29.45);
  M.blink("e06-cl", 31.2);
  chip("#e06-c40", 32.55);
  chip("#e06-c41", 33.77);

  // ================================================================ + Ejemplos (la pieza extra)
  tl.to(`#e06-hl${activa}`, { opacity: 0, duration: 0.3 }, 35.3);
  tl.to("#e06-ia", { opacity: 0, y: 10, duration: 0.25 }, 35.3);
  tl.fromTo("#e06-ej", { opacity: 0, y: 46 }, { opacity: 1, y: 0, duration: 0.55, ease: "back.out(1.4)" }, 35.34);
  tl.fromTo("#e06-plus", { opacity: 0, scale: 0.3, rotation: -90 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.2)" }, 35.56);
  M.sonido(35.56, "pop", { db: -3 });
  // Clawd se sube encima de la tarjeta dorada (pie en y 342)
  tl.to("#e06-cw", { y: 280 - PIE.y, duration: 0.24, ease: "power2.out" }, 35.62);
  tl.to("#e06-cw", { y: 342 - PIE.y, duration: 0.24, ease: "power2.in" }, 35.86);
  tl.to("#e06-cl", { scaleY: 0.86, scaleX: 1.06, transformOrigin: "50% 100%", duration: 0.08, yoyo: true, repeat: 1 }, 36.1);
  M.sonido(35.62, "salto", { db: -9 });
  M.blink("e06-cl", 37.0);
  tl.fromTo("#e06-ejh", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.45, ease: E }, 38.12);
  tl.fromTo("#e06-ejs", { scale: 0.4, rotation: -40 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.2)" }, 38.12);
  tl.to("#e06-ej", { borderColor: "#e2a535", duration: 0.3 }, 38.12);
  tl.to("#e06-ejp", { opacity: 0, duration: 0.2 }, 38.12);
  M.sonido(38.12, "pop", { db: -4 });
  [40.66, 40.82, 40.98].forEach((t, k) => {
    tl.fromTo(`#e06-d${k}`, { opacity: 0, y: 16, scale: 0.85 }, { opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(2)" }, t);
    M.sonido(t, "archivo", { db: -10 });
  });
  tl.fromTo("#e06-ejc", { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 41.0);
  [41.52, 41.66, 41.8].forEach((t, k) => {
    tl.fromTo(`#e06-dk${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }, t);
    M.sonido(t, "aceptar", { db: -10 });
  });
  hop(41.9, -41);
  M.blink("e06-cl", 43.0);

  // ================================================================ prompt engineering = instrucciones claras
  tl.to("#e06-head", { opacity: 0, y: -18, duration: 0.25, ease: "power2.in" }, 44.1);
  tl.fromTo("#e06-stp", { opacity: 0, scale: 1.45, rotation: -8 }, { opacity: 1, scale: 1, rotation: -2, duration: 0.42, ease: "back.out(1.7)" }, 44.36);
  M.sonido(44.5, "zap", { db: -4 });
  tl.fromTo("#e06-steq", { opacity: 0, x: -34 }, { opacity: 1, x: 0, duration: 0.5, ease: E }, 46.96);
  M.sonido(46.96, "whip", { db: -8 });
  tl.to("#e06-sub", { scaleX: 1, duration: 0.4, ease: "power2.out" }, 47.54);
  // todas las piezas, juntas: un latido en cascada y Clawd salta
  [0, 1, 2, 3, 4].forEach((k) => tl.to(`#e06-icf${k}`, { scale: 1.12, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, 47.0 + k * 0.1));
  tl.to("#e06-ejs", { scale: 1.12, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, 47.5);
  hop(47.54, -60);
  M.exito(47.6);
  M.blink("e06-cl", 49.0);
  M.blink("e06-cl", 50.3);
});
