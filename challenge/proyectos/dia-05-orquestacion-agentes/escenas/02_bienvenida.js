// 02 · Bienvenida (11 s)
// 0.2–3.5   "Día 5 · Orquestación de agentes en paralelo" centrado; a los 2.7 s sube y se achica (el kicker se va)
// 3.3–4.4   tarjeta 1: el plan (líneas de arriba abajo)
// 4.5–6.9   flecha → tarjeta 2: tres agentes arrancan juntos; cada uno termina a su ritmo (1m 20s · 1m 36s · 2m 35s);
//           "a la vez 2 min 44 s" (6.9)
// 7.0–8.6   flecha → tarjeta 3: el revisor marca precios, políticas y forma de reservar; "Coincide con el brief"
// 8.6–9.6   Clawd cae sobre el revisor y salta
// 9.6–11    calma
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";

  const pt = M.medir({
    titA: ["#b5-tit", 0.5, 0], titB: ["#b5-tit", 0.5, 1],
    kA: ["#b5-k", 0.5, 0], dA: ["#b5-d", 0.5, 0],
  });
  const H = pt.titB.y - pt.titA.y;
  const yCentro = (1080 - H) / 2 - pt.titA.y;
  const S = 0.6, yArriba = 40 - pt.titA.y - (pt.dA.y - pt.kA.y) * S;
  tl.set("#b5-tit", { y: yCentro, transformOrigin: "50% 0%" }, 0);

  const paths = [0, 1].map((i) => document.querySelector(`#b5-p${i}`));
  paths.forEach((p) => { const L = p.getTotalLength(); tl.set(p, { strokeDasharray: L, strokeDashoffset: L }, 0); });
  const lineas = [...document.querySelectorAll("#b5-c0 .b5-ln, #b5-c0 .b5-tr")];
  M.ocultar(["#b5-c0", "#b5-c1", "#b5-c2", "#b5-fl0", "#b5-fl1", "#b5-cl", ".b5-ok", ".b5-tm", "#b5-tot",
    ".b5-ri", "#b5-pill", "#b5-c2 .b5-src .b5-ln", ...lineas], 0);

  // 1 · título
  M.up("#b5-k", 0.2);
  tl.fromTo("#b5-d", { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: 0.8, ease: "expo.out" }, 0.45);
  M.up("#b5-s", 0.95);
  tl.to("#b5-tit", { y: yArriba, scale: S, duration: 0.8, ease: "power3.inOut" }, 2.7);
  M.fout("#b5-k", 2.7, 0.3);

  // 2 · el plan
  tl.fromTo("#b5-c0", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.6, ease: E }, 3.3);
  M.sonido(3.33, "pop");
  lineas.forEach((el, k) => tl.fromTo(el, { opacity: 0, x: -10 }, { opacity: 1, x: 0, duration: 0.3, ease: E }, 3.55 + k * 0.09));

  const flecha = (i, t) => {
    tl.set(`#b5-fl${i}`, { opacity: 1 }, t);
    tl.to(paths[i], { strokeDashoffset: 0, duration: 0.4, ease: "power2.out" }, t);
  };

  // 3 · tres agentes a la vez
  flecha(0, 4.5);
  tl.fromTo("#b5-c1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.55, ease: E }, 4.75);
  M.sonido(4.78, "pop");
  const T0 = 5.25, IG = 1.5;
  const d = [IG * 96 / 155, IG, IG * 80 / 155];
  d.forEach((dk, k) => {
    tl.to(`#b5-bf${k}`, { scaleX: 1, duration: dk, ease: "power1.inOut" }, T0);
    M.walk(`a5${k}`, T0, T0 + dk, 0.12);
    tl.fromTo(`#b5-ok${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.4)" }, T0 + dk);
    tl.fromTo(`#b5-tm${k}`, { opacity: 0 }, { opacity: 1, duration: 0.2 }, T0 + dk);
    M.sonido(T0 + dk, "aceptar", { db: -7, tono: k });
  });
  M.up("#b5-tot", T0 + IG + 0.1, { duration: 0.45 });

  // 4 · revisor
  flecha(1, 7.0);
  tl.fromTo("#b5-c2", { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.6, ease: E }, 7.25);
  M.sonido(7.28, "pop");
  tl.to("#b5-c2 .b5-src .b5-ln", { opacity: 1, duration: 0.25, stagger: 0.15 }, 7.45);
  [0, 1, 2].forEach((k) => {
    tl.fromTo(`#b5-ri${k}`, { opacity: 0, x: -12 }, { opacity: 1, x: 0, duration: 0.3, ease: E }, 7.75 + k * 0.2);
    M.sonido(7.75 + k * 0.2, "tic", { db: -8, tono: k });
  });
  tl.fromTo("#b5-pill", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, 8.45);

  // 5 · Clawd cae sobre el revisor y celebra
  tl.set("#b5-cl", { opacity: 1 }, 8.6);
  M.aterriza("#b5-cl", "#ck5", 8.6, -700);
  M.salta("#b5-cl", 9.4, -50);
  M.exito(9.4);
  M.blink("ck5", 10.3);
  [0, 1, 2].forEach((k) => M.blink(`a5${k}`, 9.9 + k * 0.3));
});
