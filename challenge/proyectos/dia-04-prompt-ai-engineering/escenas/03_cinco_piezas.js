// 03 · Un buen prompt en 1 minuto — la cocina de Clawd (tiempos desde 0; narración a ~140 palabras/min)
//  0.0– 2.0  "Volvamos a la cocina."                     cocina, el chef aterriza, el comensal en la mesa 4.
//  2.2– 8.4  "…'hazme algo rico'… adivina."              papel "algo rico" en la pared (3.8); el chef duda: ? ? ? (7.6).
//  8.7–13.9  "…te sirve pescado… no comes pescado."      sale un pescado (10.6) y llega a la mesa; mueca del comensal (13.0).
// 14.2–25.8  "…la comanda completa, para quién…"         el pescado vuelve (14.4); el papel se voltea y es la comanda (16.4);
//                                                        Para (17.9) · Alergias (19.6) · Término (21.0) · Hora (22.8);
//                                                        sale la carne (23.6), llega a la mesa y el comensal sonríe (25.2).
// 26.1–30.8  "El chef es el mismo… cambió la comanda."   el chef parpadea y salta (27.0); latido de la comanda (30.2).
// 31.1–35.8  "Con la IA pasa igual… cinco piezas"        la cocina se va y la comanda se vuelve la tarjeta PROMPT (31.3);
//                                                        cinco renglones vacíos (34.6).
// 36.1–60.6  Rol (36.1) · Contexto (42.0) · Tarea (48.3) · Formato (51.6) · Límites (56.2), una a una.
// 60.8–68.6  "+ Ejemplo" (62.5); llega un ejemplo aprobado (66.2); latido (67.8).
// 68.9–79.3  "prompt engineering" (71.5); llega alguien nuevo (76.4); saltan los dos (78.8).
// 79.3–83.0  Calma.
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const pt = M.medir({
    chefR: ["#cp-ck", 1, 1], chef: ["#cp-chef", 0, 0], finChef: ["#cp-fin-chef", 0, 0],
    home: "#cp-home", ms: "#cp-ms", pk: ["#cp-fish", 0.5, 1],
    com: "#cp-com", card: "#pz-card", cardB: ["#pz-card", 0.5, 1], nota: "#cp-nota",
    nw: ["#cp-new", 0, 0],
  });
  const comEl = document.querySelector("#cp-com"), cardEl = document.querySelector("#pz-card");
  const latido = (sel, t, s = 1.05) => tl.to(sel, { scale: s, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out" }, t);
  const camina = (id, t0, t1, step = 0.14) => {
    M.walk(id, t0, t1, step);
    tl.to([`#${id}-la`, `#${id}-lb`], { y: 0, duration: 0.08 }, t1 + 2 * step + 0.02);
  };
  tl.set(".cp-pk", { transformOrigin: "50% 100%" }, 0);

  // =============================================================== 1 · "algo rico" (0–14)
  M.aterriza("#cp-chef", "#cp-ck", 0.15, -820);
  // el comensal se sienta en su banco
  tl.set("#cp-din", { opacity: 1 }, 0.9);
  M.aterriza("#cp-din", "#cp-dc", 0.9, -300);
  M.blink("cp-ck", 1.6);
  M.blink("cp-dc", 2.4);

  // el papel llega a la pared
  tl.fromTo("#cp-nota", { opacity: 0, y: -70, rotation: -8 }, { opacity: 1, y: 0, rotation: -2, duration: 0.7, ease: "back.out(1.6)" }, 3.8);
  M.sonido(3.85, "pop", { db: -5 });
  M.blink("cp-ck", 5.2);
  // el chef mira el papel… y duda
  tl.to("#cp-ck", { scaleX: -1, transformOrigin: "50% 50%", duration: 0.01 }, 5.9);
  tl.to("#cp-ck", { scaleX: 1, duration: 0.01 }, 7.3);
  [0, 1, 2].forEach((k) => {
    const tq = 7.6 + k * 0.22;
    tl.fromTo(`#cp-q${k}`, { opacity: 0, scale: 0.3, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2.6)" }, tq);
    tl.to(`#cp-q${k}`, { rotation: k % 2 ? 10 : -10, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut" }, tq + 0.35);
    M.sonido(tq, "tic", { db: -8, tono: k });
  });
  M.blink("cp-ck", 8.3);
  tl.to(".cp-q", { opacity: 0, y: -16, duration: 0.3 }, 9.6);

  // adivina: sale un pescado y va a la mesa
  const plato = (sel, t0) => {
    camina("cp-ck", t0 - 0.9, t0 - 0.1, 0.13);
    const dxChef = pt.chefR.x + 90 - pt.pk.x;
    tl.fromTo(sel, { opacity: 0, x: dxChef, y: -50, scale: 0.4 }, { opacity: 1, x: dxChef, scale: 1, y: -50, duration: 0.25, ease: "back.out(2)" }, t0);
    M.sonido(t0, "pop", { db: -3 });
    M.salta("#cp-chef", t0, -26);
    const ta = t0 + 0.45, dA = 0.9, dxMesa = pt.ms.x - pt.pk.x;
    tl.to(sel, { x: dxMesa, scale: 0.92, duration: dA, ease: "power1.inOut" }, ta);
    tl.to(sel, { y: -200, duration: dA / 2, ease: "power2.out" }, ta);
    tl.to(sel, { y: 0, duration: dA / 2, ease: "power2.in" }, ta + dA / 2);
    M.sonido(ta, "whip", { db: -8 });
    M.sonido(ta + dA, "soltar", { db: -6 });
    return ta + dA;
  };
  plato("#cp-fish", 10.6);                                         // llega 11.95
  M.blink("cp-dc", 12.3);
  // mueca (sin culpas): ojos entrecerrados, boquita torcida, se echa un poco atrás
  tl.to("#cp-dc-e", { scaleY: 0.45, transformOrigin: "50% 50%", duration: 0.12 }, 13.0);
  tl.to("#cp-meh", { opacity: 1, duration: 0.12 }, 13.0);
  tl.to("#cp-din", { x: 18, duration: 0.25, ease: "power2.out" }, 13.0);
  M.sonido(13.0, "tic", { db: -9, tono: -3 });

  // =============================================================== 2 · la comanda completa (14.2–31)
  // el pescado vuelve a la cocina
  const dxMesa = pt.ms.x - pt.pk.x;
  tl.to("#cp-fish", { x: dxMesa - 260, opacity: 0, duration: 0.6, ease: "power2.in" }, 14.4);
  M.sonido(14.4, "whip", { db: -10 });
  tl.to("#cp-dc-e", { scaleY: 1, duration: 0.12 }, 14.7);
  tl.to("#cp-meh", { opacity: 0, duration: 0.12 }, 14.7);
  tl.to("#cp-din", { x: 0, duration: 0.3, ease: "power2.out" }, 14.7);

  // el papel se voltea: ahora es la comanda completa
  tl.set("#cp-com", { x: pt.nota.x - pt.com.x, y: pt.nota.y - pt.com.y }, 0);
  tl.to("#cp-nota", { scaleX: 0, duration: 0.22, ease: "power2.in" }, 16.2);
  tl.set("#cp-nota", { opacity: 0 }, 16.42);
  tl.fromTo("#cp-com", { opacity: 1, scaleX: 0, rotation: -2 }, { scaleX: 1, rotation: -1, duration: 0.3, ease: "power2.out", immediateRender: false }, 16.42);
  tl.to("#cp-com", { x: 0, y: 0, duration: 0.6, ease: "power2.inOut" }, 16.5);
  M.sonido(16.3, "whip", { db: -7 });
  M.blink("cp-ck", 17.2);
  [17.9, 19.6, 21.0, 22.8].forEach((tf, k) => {
    tl.fromTo(`#cp-c${k}`, { opacity: 0, x: -18 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, tf);
    M.sonido(tf, "tic", { db: -7 });
  });
  M.blink("cp-dc", 20.2);

  // ahora sí: el plato correcto
  plato("#cp-steak", 23.6);                                        // llega 24.95
  tl.to("#cp-sonrisa", { opacity: 1, duration: 0.12 }, 25.2);
  M.salta("#cp-din", 25.2, -44);
  M.exito(25.2);
  M.blink("cp-dc", 26.4);

  // el chef es el mismo; lo que cambió fue la comanda
  M.blink("cp-ck", 26.8);
  M.salta("#cp-chef", 27.1, -30);
  latido("#cp-com", 30.0, 1.04);
  tl.to("#cp-com", { rotation: 0, duration: 0.3 }, 30.0);
  M.blink("cp-dc", 29.3);

  // =============================================================== 3 · las cinco piezas (31.1–)
  const tc = 31.2;
  tl.to(["#cp-counter", "#cp-mesa", "#cp-banco", "#cp-steak", "#cp-din"], { opacity: 0, duration: 0.45 }, tc);
  tl.set("#cp-chef", { zIndex: 3 }, tc);                          // pasa por detrás de la tarjeta, no encima
  // el chef se acomoda junto a la tarjeta (su base, a la altura del borde inferior de la tarjeta)
  const dyChef = pt.cardB.y - 208 - pt.chef.y;
  tl.to("#cp-chef", { x: pt.finChef.x - pt.chef.x, y: dyChef, duration: 1.0, ease: "power2.inOut" }, tc + 0.3);
  camina("cp-ck", tc + 0.3, tc + 1.3);
  // la comanda se abre en la tarjeta del prompt
  const s0 = comEl.offsetWidth / cardEl.offsetWidth, tA = tc + 0.4;
  tl.fromTo("#pz-card", { x: pt.com.x - pt.card.x, y: pt.com.y - pt.card.y, scale: s0 },
    { x: 0, y: 0, scale: 1, duration: 1.0, ease: "power2.inOut" }, tA);
  tl.to("#pz-card", { opacity: 1, duration: 0.4, ease: "power1.out" }, tA + 0.25);
  tl.to("#cp-com", { x: pt.card.x - pt.com.x, y: pt.card.y - pt.com.y, scale: 1 / s0, rotation: 0, duration: 1.0, ease: "power2.inOut" }, tA);
  tl.to("#cp-com", { opacity: 0, duration: 0.3, ease: "power1.in" }, tA);
  M.sonido(tA, "whoosh", { db: -10 });
  M.blink("cp-ck", 33.2);

  // cinco renglones vacíos
  [0, 1, 2, 3, 4].forEach((k) => {
    const tk = 34.3 + k * 0.13;
    tl.fromTo([`#pz-n${k}`, `#pz-ph${k}`], { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, tk);
  });
  M.sonido(34.3, "pop", { db: -8 });

  // se encienden una a una
  const T = [36.1, 42.0, 48.3, 51.6, 56.2];
  // colores de 05_pedido_completo: Rol · Contexto · Tarea · Formato · Límites (fondo suave = el mismo tono, claro)
  const COL = ["#d9653b", "#3f8f6b", "#7a5aa6", "#2b7a8c", "#5a6270"];
  const SUAVE = ["#f8e3d8", "#e2efe7", "#ece6f4", "#dcecef", "#e6e8eb"];
  const transparente = (hex) => hex + "00";
  T.forEach((tk, k) => {
    tl.fromTo(`#pz${k}`, { backgroundColor: transparente(SUAVE[k]) }, { backgroundColor: SUAVE[k], duration: 0.2, immediateRender: false }, tk);
    if (k > 0) tl.to(`#pz${k - 1}`, { backgroundColor: transparente(SUAVE[k - 1]), duration: 0.3 }, tk);
    tl.to(`#pz-n${k}`, { backgroundColor: COL[k], borderColor: COL[k], color: "#ffffff", duration: 0.15 }, tk);
    latido(`#pz-n${k}`, tk, 1.15);
    tl.to(`#pz-ph${k}`, { opacity: 0, duration: 0.15 }, tk);
    tl.fromTo(`#pz-t${k}`, { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }, tk + 0.05);
    tl.fromTo(`#pz-i${k}`, { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }, tk + 0.2);
    M.sonido(tk, "pop", { db: -5, tono: k });
  });
  tl.to("#pz4", { backgroundColor: transparente(SUAVE[4]), duration: 0.4 }, 60.4);
  // vida mientras habla
  [38.4, 40.6, 44.6, 47.0, 50.2, 53.9, 58.4].forEach((tb) => M.blink("cp-ck", tb));
  M.salta("#cp-chef", 36.25, -22);

  // + Ejemplo, con otro tono
  tl.fromTo("#pz-ej", { opacity: 0, y: 24, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.8)" }, 62.5);
  M.sonido(62.55, "pop", { db: -3 });
  M.blink("cp-ck", 64.3);
  // llega un ejemplo que ya salió bien
  tl.fromTo("#pz-doc", { opacity: 0, y: -90, rotation: -12 }, { opacity: 1, y: 0, rotation: -4, duration: 0.55, ease: "back.out(1.7)" }, 66.2);
  M.sonido(66.7, "soltar", { db: -6 });
  latido("#pz-ej", 67.8, 1.035);
  tl.fromTo("#pz-star", { rotation: 0 }, { rotation: 72, scale: 1.2, duration: 0.4, yoyo: true, repeat: 1, ease: "power2.out" }, 67.8);
  M.sonido(67.8, "aceptar", { db: -5 });

  // prompt engineering
  M.pop("#pz-tag", 71.5, 0.4);
  M.blink("cp-ck", 73.0);
  // alguien nuevo en el equipo
  tl.set("#cp-new", { y: pt.cardB.y - 88 - pt.nw.y }, 0);           // misma base que el chef
  tl.fromTo("#cp-new", { opacity: 1, x: 520 }, { x: 0, duration: 1.1, ease: "power2.out" }, 76.4);
  camina("cp-nw", 76.4, 77.5, 0.12);
  M.blink("cp-nw", 77.9);
  tl.to("#cp-new", { y: `-=40`, duration: 0.25, ease: "power2.out", yoyo: true, repeat: 1 }, 78.8);
  M.sonido(78.8, "clawd_salta");
  // el chef ya está desplazado en y: salta relativo a su sitio
  tl.to("#cp-chef", { y: `-=28`, duration: 0.25, ease: "power2.out", yoyo: true, repeat: 1 }, 79.0);
  M.exito(78.8);
  [80.2, 81.6].forEach((tb, k) => M.blink(k ? "cp-nw" : "cp-ck", tb));
  M.blink("cp-nw", 82.4);
});
