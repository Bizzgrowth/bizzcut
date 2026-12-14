// v2_04 · El proyecto: facturación para una agencia de marketing (31.53 s; tiempos = palabras de Dayanne)
//  0.0  tarjetas vacías del proyecto
//  2.32 "un sistema de facturación"      título
//  3.70 "una agencia digital de marketing"  tarjeta de la agencia (3.65) · "marketing" late (4.86)
// 12.92 "tiene clientes"                 los cinco clientes (12.85 → 13.6)
// 14.06 "les cobra mensualmente"         pagos que van de cada cliente a la agencia · tarjeta Cada mes (14.0)
// 15.18 "diferentes servicios"           cuatro lugares (y su ícono en cada cliente que lo paga) · mantenimiento web 16.5 · redes 18.0 · soporte 19.4 · hosting y dominios 20.6
// 22.03 "el problema es que cada mes"    se recoge todo; título El problema de cada mes · tira de meses oct → mar (22.85)
// 23.57 buscar al cliente · 25.52 ver la tarifa · 27.02 calcular el impuesto · 27.88 preparar la factura
// 28.86 "montón de tiempo"               reloj que corre y suma horas (+1 h → +16 h); cada mes se marca +16 h
// 30.0  "automatizar"                    Automatizar · la barra recorre los cuatro pasos y quedan resueltos ✓
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const entra = (sel, t, d = 0.55) => tl.fromTo(sel, { opacity: 0, y: 34, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: d, ease: "back.out(1.5)" }, t);

  // =============================================================== la agencia (0–12.8)
  tl.fromTo("#a-t0", { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 2.2);
  entra("#a-ag", 3.6);
  tl.to("#a-sl0", { opacity: 0, duration: 0.2 }, 3.9);
  tl.fromTo("#a-ag .a-agi", { scale: 0.5 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, 3.7);
  M.sonido(3.62, "pop", { db: -4 });
  tl.to("#a-ag .a-agt em", { color: "#8b6cff", duration: 0.15, yoyo: true, repeat: 1 }, 4.85);
  tl.fromTo("#a-ag .a-agk", { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 4.05);
  tl.to("#a-ag .a-agi", { rotation: -8, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }, 6.2);

  // =============================================================== sus clientes, cada mes (12.8–15.1)
  entra("#a-cli", 12.8);
  tl.to("#a-sl1", { opacity: 0, duration: 0.2 }, 13.1);
  M.sonido(12.82, "pop", { db: -5 });
  [0, 1, 2, 3, 4].forEach((k) => {
    tl.fromTo(`#a-cl${k}`, { opacity: 0, x: 24 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 12.95 + k * 0.15);
    M.sonido(12.95 + k * 0.15, "tic", { db: -12, tono: k });
  });
  entra("#a-mes", 14.0);
  tl.to("#a-sl2", { opacity: 0, duration: 0.2 }, 14.3);
  tl.fromTo("#a-mes .a-mesi svg", { rotation: -90 }, { rotation: 0, duration: 0.6, ease: "back.out(1.6)" }, 14.05);
  M.sonido(14.02, "pop", { db: -4 });
  // pagos mensuales: una moneda sale de cada cliente y entra a la agencia (dos vueltas)
  [0, 1].forEach((v) => {
    [0, 1, 2, 3, 4].forEach((k) => {
      const t = 14.1 + v * 1.6 + k * 0.13;
      tl.fromTo(`#a-co${k}`, { opacity: 0, x: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.18, ease: "back.out(2)" }, t);
      tl.to(`#a-co${k}`, { x: -150, duration: 0.5, ease: "power2.in" }, t + 0.18);
      tl.to(`#a-co${k}`, { opacity: 0, duration: 0.12 }, t + 0.58);
    });
    tl.to("#a-ag", { scale: 1.02, duration: 0.12, yoyo: true, repeat: 1 }, 14.75 + v * 1.6 + 0.4);
    M.sonido(14.8 + v * 1.6, "soltar", { db: -10 });
  });

  // =============================================================== los servicios (15.1–21.8)
  [0, 1, 2, 3].forEach((k) => tl.fromTo(`#a-ssl${k}`, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 15.1 + k * 0.08));
  [16.5, 18.0, 19.4, 20.6].forEach((t, k) => {
    entra(`#a-sv${k}`, t);
    tl.fromTo(`#a-sv${k} .fm-ic`, { scale: 0.5 }, { scale: 1, duration: 0.5, ease: "back.out(2.6)" }, t + 0.08);
    tl.to(`#a-ssl${k}`, { opacity: 0, duration: 0.2 }, t + 0.3);
    tl.fromTo(`.a-mini.s${k}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.6)", stagger: 0.1 }, t + 0.2);
    M.sonido(t, "pop", { db: -4, tono: k });
  });

  // =============================================================== el problema de cada mes (21.8–28.8)
  tl.to(["#a-ag", "#a-cli", "#a-mes"], { opacity: 0, y: -30, duration: 0.35, ease: "power2.in", stagger: 0.05 }, 21.8);
  tl.to([".a-sv"], { opacity: 0, y: 30, duration: 0.35, ease: "power2.in", stagger: 0.04 }, 21.85);
  M.sonido(21.85, "whoosh", { db: -12 });
  tl.to("#a-t0", { opacity: 0, y: -16, duration: 0.25 }, 22.0);
  tl.fromTo("#a-t1", { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, 22.1);
  tl.to("#a-t1 em", { color: "#8b6cff", duration: 0.15, yoyo: true, repeat: 1 }, 22.9);
  // cada mes, otra vez: la tira de meses
  [0, 1, 2, 3, 4, 5].forEach((k) => {
    tl.fromTo(`#a-m${k}`, { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.4, ease: E }, 22.85 + k * 0.09);
    M.sonido(22.85 + k * 0.09, "tic", { db: -12, tono: k });
  });
  const paso = (k, t) => {
    entra(`#a-ps${k}`, t);
    tl.fromTo(`#a-ps${k} .a-num`, { scale: 0.4 }, { scale: 1, duration: 0.45, ease: "back.out(3)" }, t + 0.08);
    tl.fromTo(`#a-ps${k} .a-det`, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, t + 0.35);
    M.sonido(t, "pop", { db: -4, tono: k });
    if (k > 0) {
      tl.fromTo(`#a-fl${k - 1}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, t - 0.12);
    }
  };
  paso(0, 23.5);
  paso(1, 25.45);
  paso(2, 26.95);
  paso(3, 27.8);

  // =============================================================== un montón de tiempo (28.8–29.9)
  entra("#a-rl", 28.75, 0.45);
  M.sonido(28.78, "pop", { db: -4 });
  tl.to("#a-mh", { rotation: 360 * 7, svgOrigin: "110 110", duration: 1.25, ease: "power1.in" }, 28.85);
  tl.to("#a-hh", { rotation: 300, svgOrigin: "110 110", duration: 1.25, ease: "power1.in" }, 28.85);
  M.contador("a-h", 16, 28.9, 0.12, 0.88, 0.04);
  tl.to("#a-rl", { rotation: -1.5, duration: 0.07, yoyo: true, repeat: 7, ease: "sine.inOut" }, 29.3);
  [0, 1, 2, 3].forEach((k) => tl.to(`#a-ps${k}`, { borderColor: "#f3c2d3", duration: 0.3 }, 29.0 + k * 0.08));
  [0, 1, 2, 3, 4, 5].forEach((k) => {
    const t = 29.0 + k * 0.12;
    tl.to(`#a-m${k}`, { borderColor: "#f3c2d3", duration: 0.2 }, t);
    tl.to(`#a-m${k} b`, { y: -20, duration: 0.25, ease: E }, t);
    tl.fromTo(`#a-mh${k}`, { opacity: 0, y: 6 }, { opacity: 1, y: -14, duration: 0.25, ease: E }, t);
  });
  tl.to(".a-m", { opacity: 0, y: 20, duration: 0.25, ease: "power2.in", stagger: 0.03 }, 29.75);

  // =============================================================== automatizar (29.95–31.53)
  tl.fromTo("#a-auto", { opacity: 0, y: 30, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.7)" }, 29.95);
  tl.fromTo("#a-auto .a-ri svg", { rotation: -20, scale: 0.6 }, { rotation: 0, scale: 1, duration: 0.5, ease: "back.out(3)" }, 30.05);
  M.sonido(29.97, "exito", { db: -4 });
  tl.to("#a-bar", { opacity: 1, duration: 0.15 }, 30.05);
  tl.to("#a-barf", { scaleX: 1, duration: 0.85, ease: "power1.inOut" }, 30.1);
  [0, 1, 2, 3].forEach((k) => {
    const t = 30.2 + k * 0.2;
    tl.to(`#a-ps${k}`, { borderColor: "#cfe5d8", duration: 0.2 }, t);
    tl.fromTo(`#a-pok${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2.6)" }, t);
    M.sonido(t, "tic", { db: -8, tono: k });
  });
});
