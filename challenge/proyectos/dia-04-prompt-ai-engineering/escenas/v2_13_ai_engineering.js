// v2_13 · AI engineering (28.64 s; tiempos = palabras de Dayanne, relativos al segundo 0 de la escena)
//  1  0     armada: Clawd + "CONCEPTO 2" + "AI engineering" · 3.50 "AI Engineering": pulso y subrayado
//  2  5.45  kicker "AI ENGINEERING" · 6.0 Casa Marea ✓ · 6.32 "¿Qué pasa si mañana…": "Otro cliente" · 7.14 "llega otro cliente": Cliente nuevo
//  3  8.52  "volverle a explicar": "Otra vez" + chat con tu IA · 9.92 Quiénes somos · 10.72 Qué vendemos · 11.56 Cuánto cobramos
//     13.05 Cómo hacemos propuestas · 13.6–14.7 bucle (×2, ×3) · 14.84 "que no": se tachan
//  4  15.41 "pasamos": dos tarjetas (como v2_04) · 16.73 "prompt engineering" · 17.51 flecha · 18.03 "AI engineering"
//  5  18.7  la tarjeta 2 se abre en el entorno; Clawd aterriza · 19.17 "Sin repetir"
//     20.2–21.55 "dejar de darle las mismas instrucciones": las cuatro caen dentro · 24.19 "construir": el muro se traza
//     24.79 "entorno" · 25.5 un archivo sin nombre · 26.81 "reglas" · 27.49 "contexto" · quieta desde 28.1
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";

  // ---------------- medir antes de animar
  const mapa = {
    t1a: ["#e13-t1", 0, 0], t1b: ["#e13-t1", 1, 1],
    co2a: ["#e13-co2", 0, 0], co2b: ["#e13-co2", 1, 1],
    enva: ["#e13-env", 0, 0], envb: ["#e13-env", 1, 1],
  };
  for (let k = 0; k < 12; k++) mapa[`b${k}`] = [`#e13-b${k}`, 0, 0];
  const m = M.medir(mapa);
  const rect = (a, b) => ({ left: m[a].x, top: m[a].y, width: m[b].x - m[a].x, height: m[b].y - m[a].y });
  const co2 = rect("co2a", "co2b"), env = rect("enva", "envb");
  tl.set("#e13-ttach", { width: m.t1b.x - m.t1a.x + 20 }, 0);

  const entra = (sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, y: 34, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.4)", ...extra }, t);
  const popc = (sel, t, s = 0.4) => tl.fromTo(sel, { opacity: 0, scale: s }, { opacity: 1, scale: 1, duration: 0.38, ease: "back.out(2.4)" }, t);
  const tin = (sel, t) => tl.fromTo(sel, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.5, ease: E }, t);
  const tout = (sel, t) => tl.to(sel, { opacity: 0, y: -24, duration: 0.25, ease: "power2.in" }, t);
  const enciende = (card, inner, t) => {
    tl.to(inner, { opacity: 1, duration: 0.35, ease: "power2.out" }, t);
    tl.to(card, { scale: 1.025, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, t);
    M.sonido(t + 0.02, "pop", { db: -5 });
  };

  // =============================== 1 · AI engineering (armado desde el fotograma 0)
  M.bob("e13hc", 0, 3.3, -6);
  M.blink("e13hc", 1.2);
  tl.fromTo("#e13-hta", { scale: 1 }, { scale: 1.12, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1 }, 3.5);
  tl.to("#e13-hsub", { scaleX: 1, duration: 0.45, ease: "power2.out" }, 3.76);
  M.sonido(3.5, "pop", { db: -4 });
  M.salta("#e13-hcwm", 3.6, -40);
  M.blink("e13hc", 4.5);
  tl.to("#e13-H", { opacity: 0, y: -40, duration: 0.35, ease: "power2.in" }, 5.1);

  // =============================== 2 · otro cliente
  tl.fromTo("#e13-k", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 5.45);
  entra("#e13-cm", 5.7);
  tin("#e13-t0", 6.32);
  tl.fromTo("#e13-nv", { opacity: 0, x: -120, rotation: -3 }, { opacity: 1, x: 0, rotation: 0, duration: 0.6, ease: "back.out(1.3)" }, 7.14);
  M.sonido(7.16, "whip", { db: -7 });
  tl.fromTo("#e13-nv .e13-q", { scale: 0.3, rotation: -30 }, { scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.6)" }, 7.6);
  M.sonido(7.62, "pop", { db: -6 });

  // =============================== 3 · otra vez: el chat en bucle
  tout("#e13-t0", 8.3);
  tin("#e13-t1", 8.52);
  entra("#e13-chat", 8.6);
  M.blink("e13cc", 9.3);
  const burbuja = (k, t, d = 0.4) => {
    tl.fromTo(`#e13-b${k}`, { opacity: 0, x: 70, scale: 0.9 }, { opacity: 1, x: 0, scale: 1, duration: d, ease: "back.out(1.6)", transformOrigin: "100% 100%" }, t);
    M.sonido(t, "envio", { db: k < 4 ? -6 : -12 });
  };
  [9.92, 10.72, 11.56, 13.05].forEach((t, k) => burbuja(k, t));
  M.blink("e13cc", 12.3);
  // bucle: la misma tanda otra vez, cada vez más rápido; el chat sube una burbuja por cada nueva
  const RONDA2 = [13.62, 13.8, 13.98, 14.16], RONDA3 = [14.3, 14.42, 14.54, 14.66];
  popc("#e13-cnt", 13.6, 0.5);
  M.sonido(13.6, "tic", { db: -6 });
  tl.to("#e13-cn2", { opacity: 0, y: -14, duration: 0.12 }, 14.28);
  tl.fromTo("#e13-cn3", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.14 }, 14.3);
  tl.fromTo("#e13-cnt", { scale: 1 }, { scale: 1.12, duration: 0.1, yoyo: true, repeat: 1 }, 14.3);
  [...RONDA2, ...RONDA3].forEach((t, j) => {
    const k = 4 + j;
    tl.to("#e13-feed", { y: -(m[`b${k - 3}`].y - m.b0.y), duration: 0.13, ease: "power2.out" }, t);
    burbuja(k, t, 0.2);
  });
  M.walk("e13cc", 13.6, 14.8, 0.1);
  // "que no": se tachan
  for (let k = 8; k < 12; k++) {
    const t = 14.84 + (k - 8) * 0.06;
    tl.to(`#e13-x${k}`, { scaleX: 1, duration: 0.22, ease: "power2.out" }, t);
    tl.to(`#e13-b${k}`, { backgroundColor: "#ece8df", color: "#9a9488", boxShadow: "0 0 0 rgba(0,0,0,0)", duration: 0.25 }, t + 0.1);
  }
  tl.to("#e13-cnt", { backgroundColor: "#ece8df", color: "#9a9488", duration: 0.25 }, 14.95);
  tl.to("#e13-ttach", { scaleX: 1, duration: 0.25, ease: "power2.out" }, 14.9);
  M.sonido(14.86, "whip", { db: -6 });
  tl.to(["#e13-C", "#e13-chat"], { opacity: 0, x: -60, duration: 0.35, ease: "power2.in" }, 15.25);
  tl.to(["#e13-t1", "#e13-ttach"], { opacity: 0, y: -24, duration: 0.25, ease: "power2.in" }, 15.2);

  // =============================== 4 · del prompt engineering al AI engineering
  tin("#e13-t2", 15.45);
  entra("#e13-co1", 15.55);
  entra("#e13-co2", 15.7);
  const prende = (n, t) => {
    enciende(`#e13-co${n}`, `#e13-coin${n}`, t);
    tl.to(`#e13-num${n}`, { backgroundColor: "#5a63e8", color: "#ffffff", boxShadow: "0 12px 24px -10px rgba(90, 99, 232, .6)", duration: 0.3, ease: "power2.out" }, t);
    tl.fromTo(`#e13-num${n}`, { scale: 1 }, { scale: 1.15, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1 }, t);
  };
  prende(1, 16.73);
  popc("#e13-fl", 17.51, 0.5);
  tl.fromTo("#e13-fl", { x: -20 }, { x: 0, duration: 0.38, ease: "back.out(2)" }, 17.51);
  M.sonido(17.53, "whip", { db: -8 });
  prende(2, 18.03);
  tl.to("#e13-coin1", { opacity: 0.45, duration: 0.3 }, 18.03);
  M.salta(".e13-menvcw", 18.1, -24);

  // =============================== 5 · el entorno
  const T = 18.7;
  tl.to(["#e13-co1", "#e13-fl"], { opacity: 0, x: -60, duration: 0.35, ease: "power2.in" }, T - 0.05);
  tout("#e13-t2", T - 0.05);
  tl.to("#e13-coin2", { opacity: 0, duration: 0.2 }, T);
  tl.to("#e13-num2", { opacity: 0, scale: 0.6, duration: 0.2 }, T);
  tl.to("#e13-co2", { left: env.left, top: env.top, width: env.width, height: env.height, opacity: 0, duration: 0.6, ease: "power3.inOut" }, T);
  tl.fromTo("#e13-env", { left: co2.left, top: co2.top, width: co2.width, height: co2.height, opacity: 0 },
    { left: env.left, top: env.top, width: env.width, height: env.height, opacity: 1, duration: 0.6, ease: "power3.inOut" }, T);
  M.sonido(T, "whoosh", { db: -12 });
  tl.fromTo("#e13-glow", { opacity: 0 }, { opacity: 1, duration: 0.5 }, T + 0.4);
  tl.set("#e13-ecwm", { opacity: 1 }, T + 0.4);
  M.aterriza("#e13-ecww", "#e13ec", T + 0.4, -420);
  tin("#e13-t3", 18.95);
  tl.fromTo("#e13-colr .e13-slots", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 19.4);
  M.blink("e13ec", 19.9);
  // "dejar de darle las mismas instrucciones": las cuatro de antes caen dentro, una vez
  [20.2, 20.65, 21.1, 21.55].forEach((t, k) => {
    tl.fromTo(`#e13-c${k}`, { opacity: 0, y: -60, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, t);
    M.sonido(t, "archivo", { db: -7 });
  });
  M.walk("e13ec", 22.0, 23.4);
  // "construir": el muro se traza
  tl.to("#e13-murr", { strokeDashoffset: 0, duration: 1.0, ease: "power1.inOut" }, 24.19);
  M.sonido(24.19, "whoosh", { db: -14 });
  tl.to("#e13-env", { backgroundColor: "rgba(236, 238, 255, .72)", borderColor: "rgba(184, 189, 242, 0)", duration: 0.4 }, 24.9);
  // "entorno"
  tout("#e13-t3", 24.6);
  tin("#e13-t4", 24.79);
  tl.fromTo("#e13-env", { scale: 1 }, { scale: 1.012, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1 }, 24.85);
  M.sonido(24.85, "pop", { db: -5 });
  // el archivo sin nombre (lo que viene)
  tl.fromTo("#e13-doc", { opacity: 0, y: 30, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, 25.5);
  M.sonido(25.5, "archivo", { db: -8 });
  M.salta("#e13-ecwm", 25.97, -36);
  // "reglas"
  tl.fromTo("#e13-hr", { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 26.81);
  M.sonido(26.82, "pop", { db: -4 });
  tl.to("#e13-colr .e13-slots", { opacity: 0, duration: 0.3 }, 27.1);
  [26.9, 27.04, 27.18].forEach((t, k) => {
    tl.fromTo(`#e13-r${k}`, { opacity: 0, x: -30, scale: 0.94 }, { opacity: 1, x: 0, scale: 1, duration: 0.4, ease: "back.out(1.6)" }, t);
    M.sonido(t, "tic", { db: -9 });
  });
  // "contexto"
  tl.fromTo("#e13-hc", { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.4, ease: E }, 27.49);
  M.sonido(27.5, "pop", { db: -4 });
  [0, 1, 2, 3].forEach((k) => tl.fromTo(`#e13-c${k}`, { scale: 1 }, { scale: 1.04, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, 27.6 + k * 0.08));
  M.salta("#e13-ecwm", 27.95, -44);
  M.exito(28.0);
});
