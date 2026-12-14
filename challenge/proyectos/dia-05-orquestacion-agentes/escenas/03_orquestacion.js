// 03 · Orquestación en 1 minuto — la cocina de Clawd en noche de banquete (76 s; narración a ~130–140 palabras/min)
//  0.0– 2.2  "Volvamos a la cocina."                              cocina; el jefe aterriza.
//  2.5– 5.6  "Llega un banquete para cien personas."              la comanda del banquete (2.6): 100 personas · entradas, plato fuerte,
//                                                                 postres; cartel "100" en la mesa (4.3).
//  6.2–10.2  "El jefe de cocina no cocina todo él solo."          el jefe mira la comanda (6.6) y niega (7.2); entran tres cocineros (8.0).
// 10.8–18.2  "Le pasa las entradas… el plato fuerte… los postres"  un ticket a cada cocinero: 11.0 · 13.9 · 16.2.
// 18.4–22.0  "…y los tres trabajan al mismo tiempo."              los tres cocinan a la vez (18.6): ✻, barras y platos; terminan a su
//                                                                 ritmo (21.4 · 23.0 · 22.1).
// 23.0–28.6  "Antes de que salga cualquier plato, el jefe lo prueba."  cada plato pasa por el jefe (23.3 · 25.1 · 26.9), ✓ y a la mesa.
// 30.4–32.6  "En tu IA es igual:"                                 la comanda se va; "EN TU IA" (30.6).
// 33.4–40.4  "El orquestador es el jefe…"                         "Orquestador · el jefe" (33.6); reparte: líneas a los tickets (35.4).
// 41.0–47.6  "Los agentes son los cocineros…"                     "Agentes · los cocineros" (41.2); vuelven a trabajar a la vez (42.0).
// 48.6–52.2  "El revisor prueba todo antes de que salga."         "Revisor · prueba antes de servir" (48.8); latido de los ✓ (49.6).
// 53.2–59.2  "Hay una regla clave: solo se reparte lo que no depende entre sí."  la regla (53.6); línea de tiempo: uno detrás de otro
//                                                                 (54.7–57.8).
// 60.2–64.0  "El postre no necesita esperar a la entrada."        a la vez (60.5): el postre baja y arranca con los demás; "no depende" (61.6).
// 64.8–69.4  "Pero no puedes servir el plato antes de cocinarlo." cocinar → servir (65.0); servir intenta adelantarse y rebota (66.7);
//                                                                 "depende" (67.4).
// 69.4–76.0  Calma.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const E = "power3.out";
  const pt = M.medir({
    cl0: "#o-cl0", cl1: "#o-cl1", cl2: "#o-cl2",
    tk0: "#o-tk0", tk1: "#o-tk1", tk2: "#o-tk2",
    tb0: ["#o-tk0", 0.5, 1], tb1: ["#o-tk1", 0.5, 1], tb2: ["#o-tk2", 0.5, 1],
    pk0: ["#o-pk0", 0.5, 1], pk1: ["#o-pk1", 0.5, 1], pk2: ["#o-pk2", 0.5, 1],
    ms0: "#o-ms0", ms1: "#o-ms1", ms2: "#o-ms2",
    pase: "#o-pase", chefR: ["#chef", 0.86, 0.12],
    a2: ["#o-a2", 0, 0], b2: ["#o-b2", 0, 0],
  });
  const latido = (sel, t, s = 1.05) => tl.to(sel, { scale: s, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, t);
  const camina = (id, t0, t1, step = 0.13) => {
    M.walk(id, t0, t1, step);
    tl.to([`#${id}-la`, `#${id}-lb`], { y: 0, duration: 0.08 }, t1 + 2 * step + 0.02);
  };
  const llena = (sel, t, d, ease = "power1.inOut") =>
    tl.fromTo(sel, { clipPath: "inset(0% 100% 0% 0% round 16px)" }, { clipPath: "inset(0% 0% 0% 0% round 16px)", duration: d, ease }, t);
  const K = [0, 1, 2];
  tl.set(".o-pk", { transformOrigin: "50% 100%" }, 0);
  // cámara sobre la cocina: plano = escala + esquina superior izquierda visible (px de la escena, medidos sobre el layout)
  const plano = (t, s, x0, y0, d = 1.0) => {
    const x = Math.max(1920 - 1920 * s, Math.min(0, -x0 * s)), y = Math.max(1080 - 1080 * s, Math.min(0, -y0 * s));
    if (d === 0) return tl.set("#o-kitchen", { scale: s, x, y }, t);
    M.sonido(t + d * 0.4, "zoom_suave", { db: -12 });
    return tl.to("#o-kitchen", { scale: s, x, y, duration: d, ease: "power2.inOut" }, t);
  };
  plano(0, 2.0, 0, 520, 0);        // el jefe y la mesa, de cerca
  plano(2.1, 1.9, 215, 0);         // la comanda del banquete llena el cuadro
  plano(5.9, 1.1, 0, 25);          // conjunto: el jefe mira la comanda y entran los cocineros
  plano(10.4, 1.22, 346, 7);       // reparto: comanda → tickets
  plano(17.9, 1.75, 811, 331);     // los tres cocinando
  plano(22.5, 1.62, 0, 412);       // el pase: el jefe prueba y sale a la mesa
  plano(29.4, 1.0, 0, 0);          // conjunto: "en tu IA"
  plano(33.0, 1.22, 346, 147);     // orquestador → tickets
  plano(40.6, 1.65, 756, 200);     // agentes
  plano(48.2, 1.63, 0, 330);       // revisor
  K.forEach((k) => tl.set(`#o-food${k}`, { opacity: 0 }, 0));

  // =============================================================== 1 · el banquete (0–10)
  M.aterriza("#o-chef", "#chef", 0.15, -820);
  M.blink("chef", 1.4);
  tl.fromTo("#o-com", { opacity: 0, y: -70, rotation: -7 }, { opacity: 1, y: 0, rotation: -1.5, duration: 0.7, ease: "back.out(1.6)" }, 2.6);
  M.sonido(2.65, "pop", { db: -5 });
  K.forEach((k) => tl.fromTo(`#o-cl${k}`, { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 3.2 + k * 0.18));
  tl.fromTo("#o-tent", { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(2)" }, 4.3);
  M.sonido(4.3, "tic", { db: -8 });

  // el jefe mira la comanda… y no lo hace solo
  tl.to("#chef", { scaleX: -1, transformOrigin: "50% 50%", duration: 0.01 }, 6.6);
  tl.to("#chef", { scaleX: 1, duration: 0.01 }, 7.1);
  tl.to("#o-chef", { rotation: 4, transformOrigin: "50% 100%", duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }, 7.2);
  M.blink("chef", 7.9);
  K.forEach((k) => {
    const t = 8.0 + k * 0.18;
    tl.set(`#o-c${k}`, { x: 760 }, 0);
    tl.set(`#o-c${k}`, { opacity: 1 }, t);
    tl.to(`#o-c${k}`, { x: 0, duration: 1.3, ease: "power2.out" }, t);
    camina(`ck${k}`, t, t + 1.3, 0.12);
  });
  M.sonido(8.0, "whoosh", { db: -12 });
  K.forEach((k) => M.blink(`ck${k}`, 9.7 + k * 0.2));

  // =============================================================== 2 · reparte (10.8–18.2)
  const reparte = (k, t) => {
    tl.to(`#o-cl${k}`, { backgroundColor: ["#f8e3d8", "#fbeed3", "#e2efe7"][k], duration: 0.15 }, t);
    tl.to(`#o-cl${k}`, { backgroundColor: "rgba(255,255,255,0)", duration: 0.3 }, t + 1.1);
    const a = pt[`cl${k}`], b = pt[`tk${k}`];
    tl.set(`#o-tk${k}`, { opacity: 1 }, t + 0.2);
    tl.fromTo(`#o-tk${k}`, { x: a.x - b.x, y: a.y - b.y, scale: 0.4, rotation: -12 },
      { x: 0, y: 0, scale: 1, rotation: k === 1 ? 1.5 : -1.5, duration: 0.75, ease: "power2.inOut", immediateRender: false }, t + 0.2);
    M.salta("#o-chef", t + 0.15, -26);
    M.sonido(t + 0.2, "whip", { db: -7 });
    M.sonido(t + 0.95, "soltar", { db: -7 });
    M.salta(`#o-c${k}`, t + 1.0, -30);
  };
  reparte(0, 11.0);
  reparte(1, 13.9);
  reparte(2, 16.2);
  M.blink("chef", 15.3);
  tl.to("#o-com", { opacity: 0, y: -30, duration: 0.4, ease: "power2.in" }, 18.0);   // la comanda ya se repartió

  // =============================================================== 3 · los tres a la vez (18.6–23)
  const T0 = 18.6;
  const FIN = [21.4, 23.0, 22.1];
  K.forEach((k) => {
    tl.fromTo(`#o-pk${k}`, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, T0 + 0.1 + k * 0.05);
    tl.to(`#o-tbf${k}`, { scaleX: 1, duration: FIN[k] - T0, ease: "power1.inOut" }, T0);
    M.spin(`sp${k}`, T0, FIN[k]);
    camina(`ck${k}`, T0, FIN[k]);
    tl.to(`#o-food${k}`, { opacity: 1, duration: 0.2 }, FIN[k]);
    latido(`#o-pk${k}`, FIN[k], 1.12);
    M.salta(`#o-c${k}`, FIN[k] + 0.05, -30);
    M.sonido(FIN[k], "pop", { db: -5, tono: k });
  });
  M.sonido(T0, "pop", { db: -6 });
  M.blink("chef", 20.2);

  // =============================================================== 4 · el jefe prueba antes de servir (23.3–28.6)
  const prueba = (k, t) => {
    const p = `#o-pk${k}`, dxP = pt.pase.x - pt[`pk${k}`].x;
    tl.set(p, { zIndex: 8 }, t);
    tl.to(p, { x: dxP, duration: 0.5, ease: "power2.inOut" }, t);
    tl.to(p, { y: -150, duration: 0.25, ease: "power2.out" }, t);
    tl.to(p, { y: 0, duration: 0.25, ease: "power2.in" }, t + 0.25);
    M.sonido(t, "whip", { db: -9 });
    // el jefe se inclina y prueba
    tl.to("#o-chef", { x: 24, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out" }, t + 0.55);
    tl.to("#chef", { scaleY: 0.9, scaleX: 1.05, transformOrigin: "50% 100%", duration: 0.16, yoyo: true, repeat: 1 }, t + 0.55);
    M.blink("chef", t + 0.65);
    tl.fromTo(`#o-ok${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2.4)" }, t + 0.85);
    M.sonido(t + 0.85, "aceptar", { db: -4 });
    // y sale a la mesa
    const ta = t + 1.05, dA = 0.75, dxM = pt[`ms${k}`].x - pt[`pk${k}`].x;
    tl.to(p, { x: dxM, scale: 0.55, duration: dA, ease: "power1.inOut" }, ta);
    tl.to(`#o-ok${k}`, { scale: 1.45, duration: dA, ease: "power1.inOut" }, ta);
    tl.to(p, { y: -200, duration: dA / 2, ease: "power2.out" }, ta);
    tl.to(p, { y: 0, duration: dA / 2, ease: "power2.in" }, ta + dA / 2);
    M.sonido(ta, "whip", { db: -8 });
    M.sonido(ta + dA, "soltar", { db: -6 });
    return ta + dA;
  };
  prueba(0, 23.3);
  prueba(2, 25.1);
  const tFin = prueba(1, 26.9);                          // 28.7
  M.salta("#o-chef", tFin + 0.15, -30);
  M.exito(tFin + 0.15);

  // =============================================================== 5 · en tu IA (30.4–52)
  M.pop("#o-ia", 30.7, 0.4);
  M.blink("chef", 31.6);
  K.forEach((k) => M.blink(`ck${k}`, 32.0 + k * 0.3));

  // Orquestador: el jefe entiende, divide y reparte
  tl.fromTo("#o-r0", { opacity: 0, y: 24, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, 33.6);
  M.sonido(33.62, "pop", { db: -3 });
  M.salta("#o-chef", 34.0, -30);
  const lns = K.map((k) => document.querySelector(`#o-ln${k}`));
  lns.forEach((p, k) => {
    const a = pt.chefR, b = pt[`tb${k}`];
    const by = b.y + 10;
    p.setAttribute("d", `M${a.x} ${a.y} C${a.x + 140} ${a.y - 70} ${b.x - 140} ${by + 10} ${b.x} ${by}`);
    const t = 35.4 + k * 0.35;
    tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: 0.25 }, t);
    latido(`#o-tk${k}`, t + 0.2, 1.06);
    M.sonido(t + 0.2, "tic", { db: -7, tono: k });
  });
  tl.fromTo(lns, { strokeDashoffset: 0 }, { strokeDashoffset: -150, duration: 5.4, ease: "none" }, 35.4);
  M.blink("chef", 37.8);
  tl.to(lns, { opacity: 0, duration: 0.35 }, 40.6);
  tl.to("#o-r0", { opacity: 0, duration: 0.3 }, 40.5);                 // fuera del plano de los agentes
  tl.to("#o-r0", { opacity: 1, duration: 0.3 }, 48.3);                 // vuelve en el plano del revisor

  // Agentes: cada uno con su tarea, a la vez
  tl.fromTo("#o-r1", { opacity: 0, y: 24, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, 41.2);
  M.sonido(41.22, "pop", { db: -3 });
  K.forEach((k) => {
    latido(`#o-tk${k}`, 41.8 + k * 0.12, 1.05);
    M.spin(`sp${k}`, 42.2, 46.6 - k * 0.3);
    camina(`ck${k}`, 42.2, 46.6 - k * 0.3);
  });
  M.blink("chef", 44.0);

  tl.to("#o-r1", { opacity: 0, duration: 0.3 }, 47.9);
  // Revisor: prueba todo antes de que salga
  tl.fromTo("#o-r2", { opacity: 0, y: 24, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, 48.8);
  M.sonido(48.82, "pop", { db: -3 });
  K.forEach((k) => tl.to(`#o-ok${k}`, { scale: 1.75, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, 49.6 + k * 0.15));
  M.sonido(49.6, "aceptar", { db: -6 });
  tl.to("#o-chef", { x: 24, duration: 0.16, yoyo: true, repeat: 1, ease: "power2.out" }, 50.3);
  M.blink("chef", 51.2);

  // =============================================================== 6 · la regla (53.2–69.4)
  tl.to("#o-kitchen", { opacity: 0, duration: 0.5 }, 53.1);
  M.sonido(53.1, "whoosh", { db: -12 });
  M.up("#o-regla", 53.6);
  latido("#o-regla", 57.0, 1.02);
  tl.fromTo("#o-tl", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 54.7);
  // uno detrás de otro
  [[0, 55.0, 0.75], [1, 55.75, 1.2], [2, 56.95, 0.8]].forEach(([k, t, d]) => {
    llena(`#o-a${k}`, t, d, "none");
    M.sonido(t, "tic", { db: -8, tono: k });
  });
  tl.fromTo("#o-finA", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 57.8);
  tl.set("#o-chef2", { opacity: 1 }, 59.0);
  M.aterriza("#o-chef2", "#chef2", 59.0, -500);

  // a la vez: entradas y plato fuerte arrancan; el postre baja de la fila de arriba y arranca con ellos
  llena("#o-b0", 60.5, 0.8);
  llena("#o-b1", 60.5, 1.25);
  tl.set("#o-b2", { clipPath: "inset(0% 0% 0% 0% round 16px)", x: pt.a2.x - pt.b2.x, y: pt.a2.y - pt.b2.y, zIndex: 5 }, 60.5);
  tl.to("#o-b2", { x: 0, y: 0, duration: 0.9, ease: "power2.inOut" }, 60.5);
  tl.set("#o-b2", { opacity: 0 }, 0);
  tl.set("#o-b2", { opacity: 1 }, 60.5);
  M.sonido(60.5, "whoosh", { db: -10 });
  tl.fromTo("#o-tagP", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "back.out(2)" }, 61.6);
  M.sonido(61.6, "aceptar", { db: -4 });
  latido("#o-b2", 61.6, 1.05);
  tl.fromTo("#o-finB", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 61.9);
  M.salta("#o-chef2", 61.8, -40);
  M.blink("chef2", 63.0);

  // cocinar → servir: eso sí depende
  M.up("#o-rlC", 65.0);
  tl.fromTo("#o-ejeC", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 65.0);
  llena("#o-cc", 65.3, 1.0);
  tl.set("#o-sv", { clipPath: "inset(0% 0% 0% 0% round 16px)", opacity: 0 }, 0);
  tl.fromTo("#o-sv", { opacity: 0, x: 30 }, { opacity: 1, x: 0, duration: 0.35, ease: E }, 66.2);
  tl.to("#o-sv", { x: -150, duration: 0.32, ease: "power2.in" }, 66.7);
  tl.to("#o-sv", { x: 0, duration: 0.55, ease: "back.out(3)" }, 67.02);
  M.sonido(67.02, "tic", { db: -5, tono: -3 });
  tl.fromTo("#o-link", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 67.1);
  tl.fromTo("#o-tagS", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "back.out(2)" }, 67.4);
  M.sonido(67.4, "pop", { db: -5 });
  tl.to("#chef2", { scaleX: -1, transformOrigin: "50% 50%", duration: 0.01 }, 66.8);
  tl.to("#chef2", { scaleX: 1, duration: 0.01 }, 67.9);

  // calma
  [68.8, 70.6, 72.4, 74.3].forEach((t) => M.blink("chef2", t));
  latido("#o-regla", 70.0, 1.015);
});
