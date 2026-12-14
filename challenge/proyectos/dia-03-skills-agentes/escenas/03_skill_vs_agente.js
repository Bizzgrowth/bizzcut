// 03 · Skills y Agentes en 1 minuto — la cocina de Clawd (tiempos desde 0)
//  0.0–13.4  Skill: la receta cuelga en la pared; el chef la sigue paso a paso (paso activo marcado) y salen tres
//            platos de pasta idénticos: hoy · mañana · en un mes.
// 13.7–25.1  Agente: entra el ayudante, su tarjeta de tarea en la pared; prueba cada plato (visto bueno ✓) y el
//            plato pasa a la mesa.
// 25.3–34.1  Facturación: la receta se vuelve factura y la tarjeta del ayudante, la hoja del auditor (Skill · cómo se factura / Agente · el
//            auditor); el auditor revisa punto por punto (número, cliente, precios, cobro duplicado) y da el ✓ (32.3);
//            "Texto en español · sin código" (33.7).
// 34.1–41.0  Calma.
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const pt = M.medir({
    chefR: ["#sv-ck", 1, 1],
    pk0: ["#sv-pk0", 0.5, 1], pk1: ["#sv-pk1", 0.5, 1], pk2: ["#sv-pk2", 0.5, 1],
    ms0: "#sv-ms0", ms1: "#sv-ms1", ms2: "#sv-ms2",
    rs0: "#sv-rs0", rs1: "#sv-rs1", rs2: "#sv-rs2", rs3: "#sv-rs3", rs4: "#sv-rs4",
    rc: ["#sv-rc", 0, 0], finRec: ["#sv-fin-rec", 0, 0],
    card: "#sv-card", aud: "#sv-aud",
    chef: ["#sv-chef", 0, 0], finChef: ["#sv-fin-chef", 0, 0],
    hlp: ["#sv-hlp", 0, 0], finHlp: ["#sv-fin-hlp", 0, 0],
  });
  const cardEl = document.querySelector("#sv-card"), shEl = document.querySelector("#sv-aud");
  const latido = (sel, t, s = 1.05) => tl.to(sel, { scale: s, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out" }, t);
  tl.set(".sv-pk", { transformOrigin: "50% 100%" }, 0);
  // camina y deja las patas apoyadas (walk puede terminar con un par levantado)
  const camina = (id, t0, t1, step = 0.14) => {
    M.walk(id, t0, t1, step);
    tl.to([`#${id}-la`, `#${id}-lb`], { y: 0, duration: 0.08 }, t1 + 2 * step + 0.02);
  };

  // =============================================================== 1 · Skill = la receta (0–13.4)
  M.aterriza("#sv-chef", "#sv-ck", 0.15, -820);
  tl.fromTo("#sv-rc", { opacity: 0, y: -70, rotation: -7 }, { opacity: 1, y: 0, rotation: -1.2, duration: 0.7, ease: "back.out(1.6)" }, 0.55);
  M.sonido(0.6, "pop", { db: -5 });
  M.up("#sv-lb1", 1.0);
  M.blink("sv-ck", 1.3);

  const rs = [pt.rs0, pt.rs1, pt.rs2, pt.rs3, pt.rs4];
  const marca = (k, t) => {
    tl.set("#sv-hl", { y: rs[k].y - rs[0].y }, t);
    tl.to(`#sv-rn${k}`, { backgroundColor: "#d9653b", color: "#ffffff", duration: 0.12 }, t);
    if (k > 0) tl.to(`#sv-rn${k - 1}`, { backgroundColor: "rgba(0,0,0,0)", color: "#d9653b", duration: 0.12 }, t);
    M.sonido(t, "tic", { db: -10 });
  };
  const limpiar = (t) => tl.to("#sv-rn4", { backgroundColor: "rgba(0,0,0,0)", color: "#d9653b", duration: 0.15 }, t);
  // un plato: sigue los 5 pasos, sale junto al chef y se acomoda en su lugar de la encimera
  const hornada = (k, t0, paso, dSlide) => {
    tl.to("#sv-hl", { opacity: 1, duration: 0.15 }, t0);
    for (let s = 0; s < 5; s++) marca(s, t0 + s * paso);
    camina("sv-ck", t0, t0 + 5 * paso);
    const tOut = t0 + 5 * paso + 0.1;
    tl.to("#sv-hl", { opacity: 0, duration: 0.15 }, tOut);
    limpiar(tOut);
    const dx = pt.chefR.x + 70 - pt[`pk${k}`].x;
    tl.fromTo(`#sv-pk${k}`, { opacity: 0, x: dx, y: -50, scale: 0.4 }, { opacity: 1, scale: 1, y: -50, duration: 0.25, ease: "back.out(2)" }, tOut);
    M.sonido(tOut, "pop", { db: -3 });
    M.salta("#sv-chef", tOut, -30);
    tl.to(`#sv-pk${k}`, { x: 0, duration: dSlide, ease: "power2.inOut" }, tOut + 0.3);
    tl.to(`#sv-pk${k}`, { y: 0, duration: dSlide, ease: "power2.in" }, tOut + 0.3);
    M.up(`#sv-dia${k}`, tOut + 0.3 + dSlide, { duration: 0.45 });
    return tOut + 0.3 + dSlide;
  };
  hornada(0, 1.7, 0.7, 0.45);    // hoy: paso a paso, despacio   (1.7 → 5.65)
  hornada(1, 6.5, 0.36, 0.6);    // mañana: la misma receta      (6.5 → 9.2)
  hornada(2, 9.8, 0.3, 0.7);     // en un mes: igual             (9.8 → 12.4)
  [0, 1, 2].forEach((k) => latido(`#sv-pk${k}`, 12.9, 1.06));
  M.blink("sv-ck", 13.2);

  // =============================================================== 2 · Agente = el ayudante (13.7–25.1)
  tl.to(["#sv-lb1", "#sv-dia0", "#sv-dia1", "#sv-dia2"], { opacity: 0, duration: 0.3 }, 13.7);
  M.up("#sv-lb2", 13.95);
  tl.fromTo("#sv-hlp", { opacity: 1, x: 560 }, { x: 0, duration: 1.2, ease: "power2.out" }, 14.1);
  camina("sv-ha", 14.1, 15.3, 0.12);
  M.blink("sv-ha", 15.5);
  tl.fromTo("#sv-card", { opacity: 0, y: -50, rotation: 6 }, { opacity: 1, y: 0, rotation: 1.5, duration: 0.6, ease: "back.out(1.6)" }, 15.6);
  M.sonido(15.65, "pop", { db: -4 });
  M.up("#sv-mesa", 16.4);

  // prueba cada plato: se inclina, ✓, y el plato pasa por encima a la mesa
  const pase = pt.pk2.x;
  const prueba = (k, t, destino) => {
    const dxPase = pase - pt[`pk${k}`].x;
    let tt = t;
    if (dxPase) { tl.to(`#sv-pk${k}`, { x: dxPase, duration: 0.5, ease: "power2.inOut" }, tt); M.sonido(tt, "whip", { db: -10 }); tt += 0.6; }
    tl.to("#sv-hlp", { x: -26, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, tt);
    tl.to("#sv-ha", { scaleY: 0.88, scaleX: 1.06, transformOrigin: "50% 100%", duration: 0.18, yoyo: true, repeat: 1 }, tt);
    M.blink("sv-ha", tt + 0.25);
    tl.fromTo(`#sv-ok${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, tt + 0.45);
    M.sonido(tt + 0.45, "aceptar", { db: -4 });
    const ta = tt + 0.95, dA = 0.8;
    const dxMesa = pt[destino].x - pt[`pk${k}`].x;
    tl.to(`#sv-pk${k}`, { x: dxMesa, scale: 0.55, duration: dA, ease: "power1.inOut" }, ta);
    tl.to(`#sv-ok${k}`, { scale: 1.45, duration: dA, ease: "power1.inOut" }, ta);   // el ✓ sigue legible en la mesa
    tl.to(`#sv-pk${k}`, { y: -190, duration: dA / 2, ease: "power2.out" }, ta);
    tl.to(`#sv-pk${k}`, { y: 0, duration: dA / 2, ease: "power2.in" }, ta + dA / 2);
    M.sonido(ta, "whip", { db: -8 });
    M.sonido(ta + dA, "soltar", { db: -6 });
    return ta + dA;
  };
  let t = prueba(2, 17.1, "ms2");     // (17.1 → 18.85)
  t = prueba(1, t + 0.25, "ms1");     // (19.1 → 21.45)
  t = prueba(0, t + 0.25, "ms0");     // (21.7 → 24.05)
  M.salta("#sv-hlp", t + 0.3, -40);
  M.salta("#sv-chef", t + 0.4, -30);
  M.exito(t + 0.3);
  M.blink("sv-ck", 24.9);

  // =============================================================== 3 · En tu facturación (25.3–34)
  const tc = 25.3;
  tl.to(["#sv-lb2", "#sv-counter", "#sv-mesa", ".sv-pk"], { opacity: 0, duration: 0.4 }, tc);
  tl.set(["#sv-chef", "#sv-hlp"], { zIndex: 2 }, tc + 0.25);
  tl.to("#sv-rc", { x: pt.finRec.x - pt.rc.x, y: pt.finRec.y - pt.rc.y, rotation: 0, duration: 0.9, ease: "power2.inOut" }, tc + 0.3);
  tl.to("#sv-chef", { x: pt.finChef.x - pt.chef.x, y: pt.finChef.y - pt.chef.y, duration: 0.9, ease: "power2.inOut" }, tc + 0.3);
  camina("sv-ck", tc + 0.3, tc + 1.2);
  M.sonido(tc + 0.3, "whoosh", { db: -10 });
  tl.to("#sv-hlp", { x: pt.finHlp.x - pt.hlp.x, y: pt.finHlp.y - pt.hlp.y, duration: 0.9, ease: "power2.inOut" }, tc + 0.5);
  camina("sv-ha", tc + 0.5, tc + 1.4, 0.12);

  // la receta se voltea y es una factura; la hoja del ayudante, la del auditor
  const voltea = (de, a, t) => {
    tl.to(de, { scaleX: 0, duration: 0.22, ease: "power2.in" }, t);
    tl.set(de, { opacity: 0 }, t + 0.22);
    tl.fromTo(a, { opacity: 1, scaleX: 0 }, { scaleX: 1, duration: 0.28, ease: "power2.out", immediateRender: false }, t + 0.22);
    M.sonido(t + 0.1, "whip", { db: -8 });
  };
  voltea("#sv-rc", "#sv-fac", 27.0);
  tl.to("#sv-ck-hat", { opacity: 0, duration: 0.3 }, 27.1);       // el chef deja el gorro
  // la tarjeta de tarea del ayudante se abre directo en la hoja del auditor
  const s0 = cardEl.offsetWidth / shEl.offsetWidth, tA = 26.75;
  tl.fromTo("#sv-aud", { x: pt.card.x - pt.aud.x, y: pt.card.y - pt.aud.y, scale: s0 },
    { x: 0, y: 0, scale: 1, duration: 0.9, ease: "power2.inOut" }, tA);
  tl.to("#sv-aud", { opacity: 1, duration: 0.35, ease: "power1.out" }, tA + 0.28);
  tl.to("#sv-card", { x: pt.aud.x - pt.card.x, y: pt.aud.y - pt.card.y, scale: 1 / s0, rotation: 0, duration: 0.9, ease: "power2.inOut" }, tA);
  tl.to("#sv-card", { opacity: 0, duration: 0.28, ease: "power1.in" }, tA);
  M.sonido(tA, "whoosh", { db: -10 });
  tl.fromTo("#sv-hok", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 27.7);
  M.sonido(27.7, "pop", { db: -5 });
  M.up("#sv-cap0", 28.0);
  latido("#sv-fac", 28.0, 1.025);
  M.up("#sv-cap1", 29.0);
  latido("#sv-aud", 29.0, 1.025);

  // el auditor revisa punto por punto y la factura queda aprobada
  const objetivo = [".sv-num", ".sv-para", ".sv-ft", null];
  [0, 1, 2, 3].forEach((k) => {
    const tk = 30.0 + k * 0.55;
    tl.to(`#sv-aub${k}`, { opacity: 0, duration: 0.1 }, tk);
    tl.fromTo(`#sv-auc${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.4)" }, tk);
    if (objetivo[k]) latido(objetivo[k], tk, k === 2 ? 1.03 : 1.08);
    else tl.to(["#sv-fr0", "#sv-fr1"], { backgroundColor: "#e2efe7", duration: 0.2, yoyo: true, repeat: 1, repeatDelay: 0.25 }, tk);   // ¿ya se cobró?
    M.sonido(tk, "tic", { db: -6 });
  });
  M.blink("sv-ha", 30.4);
  tl.fromTo("#sv-facok", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }, 32.3);
  M.exito(32.3);
  // ya están desplazados en y: saltan relativo a su sitio (M.salta llevaría y a un valor absoluto)
  const saltaAqui = (sel, t0, alto) => { tl.to(sel, { y: `-=${alto}`, duration: 0.25, ease: "power2.out", yoyo: true, repeat: 1 }, t0); };
  saltaAqui("#sv-hlp", 32.4, 36);
  saltaAqui("#sv-chef", 32.6, 26);
  // las dos son hojas escritas en español
  M.pop("#sv-pill", 33.7, 0.4);
  M.blink("sv-ck", 34.6);
  M.blink("sv-ha", 35.6);
  M.blink("sv-ck", 36.9);
  M.blink("sv-ha", 38.3);
  M.blink("sv-ck", 39.7);
});
