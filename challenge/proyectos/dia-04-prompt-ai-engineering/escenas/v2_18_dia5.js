// v2_18 · Mañana, Día 5 (18.23 s; tiempos = palabras de Dayanne, relativos al segundo 0 de la escena)
//  1  0     armada: escalera Día 1 → Día 5, Clawd en "Día 4 · HOY" · 0.35 "mañana": MAÑANA late
//     1.13  "subir": Clawd salta al Día 5 · 1.57 "nivel": aterriza y el Día 5 se enciende
//  2  2.43  "mañana vamos a aprender": la cámara sube al título (Día 5) · 3.47 "orquestación" · 4.29 "agentes": llegan
//           cuatro Clawd · 5.01 "paralelo": subrayado y saltan a la vez
//  3  5.58  "cómo hacer que": los cuatro bajan a sus tarjetas · 6.04 "varios agentes" · 7.70 "trabajen": barras a la vez
//     8.47  "simultáneamente": "a la vez" · 9.40–11.16 "cada uno con una responsabilidad diferente": Propuestas · Correos ·
//           Reportes · Redes
//  4  11.92 "imagínate": el equipo baja y aterriza el orquestador · 12.60 "equipo": líneas · 13.12 "agentes": reparte
//     13.4–14.9 terminan con ✓ · 15.18 "para tu": Tu negocio · 16.81 "implementándolos": BizzGrowth · Tus clientes
//     quieta desde 17.2 hasta 18.23
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const OFF = 190;   // en la fase 3 el equipo va 190 px más arriba

  // ---------------- medir antes de animar
  const mapa = {
    s4: ["#e18-st4", 0.5, 0], s5: ["#e18-st5", 0.5, 0],
    orb: ["#e18-or", 0.5, 1], orr: ["#e18-or", 1, 0.5],
    ng1: ["#e18-ng1", 0, 0.5], ng2: ["#e18-ng2", 0, 0.5],
  };
  for (let k = 0; k < 4; k++) {
    mapa[`ag${k}`] = [`#e18-ag${k}`, 0.5, 0];
    mapa[`cw${k}`] = `#e18-acw${k}`;
    mapa[`ts${k}`] = `#e18-ts${k}`;
  }
  const m = M.medir(mapa);

  // líneas del orquestador (geometría medida)
  const curvaV = (a, b) => `M${a.x} ${a.y} C${a.x} ${a.y + 70} ${b.x} ${b.y - 70} ${b.x} ${b.y}`;
  const curvaH = (a, b) => `M${a.x} ${a.y} C${a.x + 170} ${a.y} ${b.x - 170} ${b.y} ${b.x} ${b.y}`;
  const D = [0, 1, 2, 3].map((k) => curvaV(m.orb, m[`ag${k}`]));
  D.push(curvaH(m.orr, m.ng1), curvaH(m.orr, m.ng2));
  D.forEach((d, k) => {
    document.querySelector(`#e18-ln${k}`).setAttribute("d", d);
    document.querySelector(`#e18-pu${k}`).setAttribute("d", d);
  });
  // (ocultas hasta usarse: el remate redondo de un trazo de largo 0 deja un punto)
  const dibuja = (k, t, d = 0.45) => {
    tl.set(`#e18-ln${k}`, { opacity: 1 }, t);
    tl.to(`#e18-ln${k}`, { strokeDashoffset: 0, duration: d, ease: "power2.out" }, t);
  };
  const pulso = (k, t, d = 0.45) => {
    tl.set(`#e18-pu${k}`, { opacity: 1 }, t);
    tl.fromTo(`#e18-pu${k}`, { strokeDashoffset: 0.07 }, { strokeDashoffset: -1, duration: d, ease: "power1.in" }, t);
    tl.set(`#e18-pu${k}`, { opacity: 0 }, t + d);
  };

  const tin = (sel, t, d = 0.5) => tl.fromTo(sel, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: d, ease: E }, t);
  const tout = (sel, t) => tl.to(sel, { opacity: 0, y: -24, duration: 0.25, ease: "power2.in" }, t);
  const popc = (sel, t, s = 0.4) => tl.fromTo(sel, { opacity: 0, scale: s }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.2)" }, t);

  // ---------------- estados iniciales
  tl.set("#e18-T", { y: -1080 }, 0);
  M.ocultar(["#e18-ta", "#e18-tb1", "#e18-tb2"], 0);
  tl.set("#e18-team", { y: -OFF }, 0);
  for (let k = 0; k < 4; k++) {
    tl.set(`#e18-acw${k}`, { x: m[`ts${k}`].x - m[`cw${k}`].x, y: m[`ts${k}`].y - m[`cw${k}`].y + OFF }, 0);
  }
  tl.set("#e18-h0b", { opacity: 0 }, 0);

  // =============================== 1 · la escalera (armada en el fotograma 0)
  M.bob("e18sc", 0, 1.0, -6);
  M.blink("e18sc", 0.5);
  tl.fromTo("#e18-sman", { scale: 1 }, { scale: 1.16, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1 }, 0.35);
  M.sonido(0.36, "tic", { db: -8 });
  // "subir": salto en arco del Día 4 al Día 5; "nivel": aterriza
  const dx = m.s5.x - m.s4.x, dy = m.s5.y - m.s4.y;
  tl.to("#e18-scw", { x: dx, duration: 0.47, ease: "power1.inOut" }, 1.13);
  tl.to("#e18-scwi", { y: dy - 70, duration: 0.24, ease: "power2.out" }, 1.13);
  tl.to("#e18-scwi", { y: dy, duration: 0.23, ease: "power2.in" }, 1.37);
  M.sonido(1.13, "salto", { db: -6 });
  tl.to("#e18sc", { scaleY: 0.82, scaleX: 1.08, transformOrigin: "50% 100%", duration: 0.09, yoyo: true, repeat: 1 }, 1.6);
  M.sonido(1.6, "aterriza", { db: -6 });
  // el Día 5 se enciende
  tl.set("#e18-st5", { borderStyle: "solid" }, 1.6);
  tl.to("#e18-st5", { backgroundColor: "#5a63e8", borderColor: "#5a63e8", boxShadow: "0 30px 60px -22px rgba(90, 99, 232, .7)", duration: 0.3 }, 1.6);
  tl.to("#e18-st5 b", { color: "#ffffff", duration: 0.3 }, 1.6);
  tl.to("#e18-sman", { backgroundColor: "#ffffff", color: "#4a52c9", duration: 0.3 }, 1.6);
  tl.to("#e18-st4", { borderColor: "#ebe5da", duration: 0.3 }, 1.6);
  M.sonido(1.62, "pop", { db: -4 });
  M.blink("e18sc", 2.0);

  // =============================== 2 · la cámara sube al título
  tl.to("#e18-S", { y: 1080, duration: 0.85, ease: "power3.inOut" }, 2.43);
  tl.to("#e18-T", { y: 0, duration: 0.85, ease: "power3.inOut" }, 2.43);
  M.sonido(2.45, "whoosh", { db: -12 });
  tl.fromTo("#e18-td", { scale: 1 }, { scale: 1.06, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1 }, 3.1);
  tin("#e18-ta", 3.47);
  M.sonido(3.48, "pop", { db: -5 });
  tin("#e18-tb1", 4.29);
  // "agentes": llegan cuatro Clawd (son los mismos que después trabajan en las tarjetas)
  for (let k = 0; k < 4; k++) {
    const t = 4.3 + k * 0.08;
    tl.fromTo(`#e18-acw${k}`, { opacity: 0 }, { opacity: 1, duration: 0.15 }, t);
    tl.fromTo(`#e18-acwi${k}`, { scale: 0.3, y: 20 }, { scale: 1, y: 0, transformOrigin: "50% 100%", duration: 0.42, ease: "back.out(2.4)" }, t);
    M.sonido(t + 0.02, "pop", { db: -9, tono: k });
  }
  tin("#e18-tb2", 5.01);
  tl.to("#e18-tsub", { scaleX: 1, duration: 0.45, ease: "power2.out" }, 5.12);
  M.sonido(5.02, "pop", { db: -4 });
  // "paralelo": saltan los cuatro a la vez
  for (let k = 0; k < 4; k++) M.salta(`#e18-acwi${k}`, 5.06, -46);

  // =============================== 3 · cuatro agentes, a la vez
  tl.to("#e18-T", { opacity: 0, y: -60, duration: 0.28, ease: "power2.in" }, 5.45);
  M.sonido(5.6, "whoosh", { db: -14 });
  for (let k = 0; k < 4; k++) {
    tl.to(`#e18-acw${k}`, { x: 0, y: 0, duration: 0.6, ease: "power3.inOut" }, 5.62 + k * 0.04);
    tl.fromTo(`#e18-ag${k}`, { opacity: 0, y: 40, scale: 0.97 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.4)" }, 5.76 + k * 0.07);
  }
  tl.fromTo("#e18-k1", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 5.8);
  tin("#e18-h0", 6.04);
  [6.6, 6.75, 6.9, 7.05].forEach((t, k) => M.blink(`e18a${k}`, t));

  // "trabajen": las cuatro barras arrancan juntas; cada una termina a su ritmo
  const FIN = [0, 1, 2, 3].map((k) => 14.2 + k * 0.18);
  const PASO = [0.14, 0.16, 0.13, 0.15];
  for (let k = 0; k < 4; k++) {
    tl.to(`#e18-bf${k}`, { scaleX: 1, duration: FIN[k] - 7.7, ease: "none" }, 7.7);
    M.walk(`e18a${k}`, 7.7, FIN[k], PASO[k]);
  }
  M.sonido(7.72, "tic", { db: -8 });
  // "simultáneamente"
  tl.fromTo("#e18-h0b", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 8.47);
  for (let k = 0; k < 4; k++) tl.to(`#e18-ag${k}`, { scale: 1.03, duration: 0.16, ease: "power2.out", yoyo: true, repeat: 1 }, 8.5);
  M.sonido(8.5, "pop", { db: -6 });

  // "cada uno con una responsabilidad diferente": las etiquetas, escalonadas
  [9.55, 9.95, 10.35, 10.75].forEach((t, k) => {
    tl.fromTo(`#e18-lab${k}`, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.42, ease: "back.out(2.2)" }, t);
    M.sonido(t + 0.02, "pop", { db: -5, tono: k });
  });
  // lo que va saliendo de cada uno
  const tile = (k, j, t) => {
    tl.fromTo(`#e18-tl${k}${j}`, { opacity: 0, scale: 0.4, y: -16 }, { opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(2.2)" }, t);
    M.sonido(t + 0.02, "archivo", { db: -10 });
  };
  for (let k = 0; k < 4; k++) tile(k, 0, 10.3 + k * 0.4);

  // =============================== 4 · un equipo con orquestador
  tl.to("#e18-team", { y: 0, duration: 0.65, ease: "power3.inOut" }, 11.92);
  M.sonido(11.93, "whoosh", { db: -14 });
  tl.fromTo("#e18-or", { opacity: 0, y: -30, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.4)" }, 12.05);
  tl.fromTo("#e18-orcwi", { scale: 0.3, y: 16 }, { scale: 1, y: 0, transformOrigin: "50% 100%", duration: 0.45, ease: "back.out(2.4)" }, 12.2);
  tout("#e18-h0", 12.4);
  tin("#e18-h1", 12.6);
  M.sonido(12.6, "pop", { db: -4 });
  for (let k = 0; k < 4; k++) dibuja(k, 12.62 + k * 0.06);
  M.blink("e18o", 12.95);
  // "agentes": reparte (un pulso por línea) y cada tarjeta lo recibe
  M.salta("#e18-orcwi", 13.1, -26);
  for (let k = 0; k < 4; k++) {
    pulso(k, 13.12 + k * 0.05);
    tl.to(`#e18-ag${k}`, { scale: 1.03, duration: 0.15, ease: "power2.out", yoyo: true, repeat: 1 }, 13.52 + k * 0.05);
  }
  M.sonido(13.12, "envio", { db: -8 });
  for (let k = 0; k < 4; k++) tile(k, 1, 13.62 + k * 0.16);
  // terminan: tercer resultado, ✓ y un saltito
  for (let k = 0; k < 4; k++) {
    tile(k, 2, FIN[k] - 0.05);
    popc(`#e18-ok${k}`, FIN[k] + 0.05, 0.3);
    M.salta(`#e18-acwi${k}`, FIN[k] + 0.1, -16);
  }
  M.sonido(14.3, "aceptar", { db: -8 });

  // "para tu (negocio)"
  dibuja(4, 15.0, 0.4);
  tl.fromTo("#e18-ng1", { opacity: 0, x: 30, scale: 0.96 }, { opacity: 1, x: 0, scale: 1, duration: 0.5, ease: "back.out(1.4)" }, 15.25);
  M.sonido(15.26, "pop", { db: -4 });
  pulso(4, 15.55, 0.5);
  M.blink("e18o", 15.9);
  // "implementándolos para un negocio": BizzGrowth, para tus clientes
  dibuja(5, 16.6, 0.4);
  tl.fromTo("#e18-ng2", { opacity: 0, x: 30, scale: 0.96 }, { opacity: 1, x: 0, scale: 1, duration: 0.5, ease: "back.out(1.4)" }, 16.81);
  tl.fromTo("#e18-ng2 .e18-logo", { scale: 0.5, rotation: -12 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.2)" }, 16.88);
  M.sonido(16.82, "pop", { db: -4 });
  // calma desde 17.4
  M.blink("e18a1", 17.6);
});
