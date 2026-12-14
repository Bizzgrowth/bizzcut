// v2_03 · Skill vs. agente en la cocina de Clawd (57.53 s; tiempos = palabras de Dayanne)
//  0.0  "dos conceptos" (1.18)          tarjetas Skill (1.18) y Agente (1.40)
//  7.4  "un restaurante" (8.75)         la cocina sube, cae el chef, aparece la mesa del comedor
//  9.47 "un skill… la receta" (10.77)   título Skill · la receta; la receta cuelga en la pared
// 14.96 "ese procedimiento… prepare un plato"  el chef sigue los 5 pasos → plato 1 (18.3)
// 20.92 "no importa quién lo prepare"   otro cocinero cae (21.4) y sigue la misma receta → plato 2 (22.6)
// 22.74 "o cuántas veces"               plato 3 (23.65) · 24.08 "instrucciones": = Siempre igual
// 26.3  "un agente… el empleado especializado" (28.48)  título Agente · el empleado; el chef baja, cae el ayudante; su tarea (30.1)
// 33.13 "revisar cada plato… antes de llegar a la mesa"  prueba cada plato, ✓ y a la mesa (33.9 · 35.4 · 36.9)
// 38.82 "la diferencia"                 la cocina se recoge; vuelve la receta
// 40.85 "skill define cómo se trabaja"  la receta se voltea: factura FOL-2026-0017 · Skill · cómo se trabaja (41.69)
// 43.08 "el agente tiene una función específica"  la tarea se abre en la hoja del auditor · Agente · una función (43.88)
// 45.6  "ejecuta una tarea siguiendo esas instrucciones"  revisa punto por punto → ✓ (47.66)
// 51.87 "tanto el skill como el agente, en lenguaje natural" (52.96)  tarjeta Lenguaje natural
// 56.4  "miles de líneas de código"     Código tachado ✗
Motor.iniciar("escena", (M) => {
  const tl = M.tl;
  const E = "power3.out";
  const pt = M.medir({
    chefR: ["#k-ck", 1, 1],
    pk0: ["#k-pk0", 0.5, 1], pk1: ["#k-pk1", 0.5, 1], pk2: ["#k-pk2", 0.5, 1], pase: ["#k-pase", 0.5, 1],
    ms0: "#k-ms0", ms1: "#k-ms1", ms2: "#k-ms2",
    rs0: "#k-rs0", rs1: "#k-rs1", rs2: "#k-rs2", rs3: "#k-rs3", rs4: "#k-rs4",
    card: "#k-card", aud: "#k-aud",
    chef2: ["#k-chef2", 0, 0], finChef: ["#k-fin-chef", 0, 0], finC2: ["#k-fin-c2", 0, 0],
    hlp: ["#k-hlp", 0, 0], finHlp: ["#k-fin-hlp", 0, 0],
  });
  const latido = (sel, t, s = 1.05) => tl.to(sel, { scale: s, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out" }, t);
  const titulo = (de, a, t) => {
    tl.to(de, { opacity: 0, y: -16, duration: 0.25 }, t);
    tl.fromTo(a, { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, t + 0.1);
  };
  const camina = (id, t0, t1, step = 0.14) => {
    M.walk(id, t0, t1, step);
    tl.to([`#${id}-la`, `#${id}-lb`], { y: 0, duration: 0.08 }, t1 + 2 * step + 0.02);
  };
  tl.set(".k-pk", { transformOrigin: "50% 100%" }, 0);
  tl.set(["#k-chef", "#k-chef2"], { opacity: 0 }, 0);

  // =============================================================== 0 · dos conceptos (0–7.4)
  tl.set(["#k-cs .k-cci", "#k-cs .k-ccw", "#k-ca .k-cci", "#k-ca .k-ccw"], { opacity: 0 }, 0);
  const concepto = (id, t) => {
    tl.fromTo(`${id} .k-cci`, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(2)" }, t);
    tl.fromTo(`${id} .k-ccw`, { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.45, ease: E }, t + 0.08);
    M.sonido(t, "pop", { db: -4 });
  };
  concepto("#k-cs", 1.15);
  concepto("#k-ca", 1.4);
  M.bob("k-cac", 1.9, 7.1, -0.5, 0.36);
  M.blink("k-cac", 2.6);
  M.blink("k-cac", 5.2);
  latido("#k-cs", 3.5, 1.02);
  latido("#k-ca", 3.85, 1.02);

  // =============================================================== 1 · el restaurante (7.4–9.4)
  tl.to("#k-cs", { opacity: 0, y: -40, scale: 0.96, duration: 0.4, ease: "power2.in" }, 7.35);
  tl.to("#k-ca", { opacity: 0, y: -40, scale: 0.96, duration: 0.4, ease: "power2.in" }, 7.45);
  tl.fromTo("#k-counter", { y: 260 }, { y: 0, duration: 0.7, ease: E }, 7.7);
  M.sonido(7.7, "whoosh", { db: -12 });
  titulo("#k-t0", "#k-t1", 8.55);
  tl.set("#k-chef", { opacity: 1 }, 8.2);
  M.aterriza("#k-chef", "#k-ck", 8.2, -900);
  tl.fromTo("#k-mesa", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.55, ease: E }, 8.9);
  M.sonido(8.9, "pop", { db: -6 });

  // =============================================================== 2 · Skill = la receta (9.4–26.3)
  titulo("#k-t1", "#k-t2", 9.4);
  tl.fromTo("#k-rc", { opacity: 0, y: -70, rotation: -7 }, { opacity: 1, y: 0, rotation: -1.2, duration: 0.7, ease: "back.out(1.6)" }, 10.6);
  M.sonido(10.65, "pop", { db: -5 });
  M.blink("k-ck", 11.6);
  M.blink("k-ck", 13.4);

  const rs = [pt.rs0, pt.rs1, pt.rs2, pt.rs3, pt.rs4];
  const marca = (k, t) => {
    tl.set("#k-hl", { y: rs[k].y - rs[0].y }, t);
    tl.to(`#k-rn${k}`, { backgroundColor: "#5b3fd9", color: "#ffffff", duration: 0.1 }, t);
    if (k > 0) tl.to(`#k-rn${k - 1}`, { backgroundColor: "rgba(0,0,0,0)", color: "#5b3fd9", duration: 0.1 }, t);
    M.sonido(t, "tic", { db: -10 });
  };
  const limpiar = (t) => tl.to("#k-rn4", { backgroundColor: "rgba(0,0,0,0)", color: "#5b3fd9", duration: 0.15 }, t);
  // un plato: sigue los 5 pasos, sale junto al chef y se acomoda en su lugar de la encimera
  const hornada = (chef, k, t0, paso, dSlide) => {
    tl.to("#k-hl", { opacity: 1, duration: 0.12 }, t0);
    for (let s = 0; s < 5; s++) marca(s, t0 + s * paso);
    camina(chef.svg, t0, t0 + 5 * paso);
    const tOut = t0 + 5 * paso + 0.1;
    tl.to("#k-hl", { opacity: 0, duration: 0.12 }, tOut);
    limpiar(tOut);
    const dx = pt.chefR.x + 70 - pt[`pk${k}`].x;
    tl.fromTo(`#k-pk${k}`, { opacity: 0, x: dx, y: -50, scale: 0.4 }, { opacity: 1, scale: 1, y: -50, duration: 0.25, ease: "back.out(2)" }, tOut);
    M.sonido(tOut, "pop", { db: -3 });
    M.salta(chef.wrap, tOut, -30);
    tl.to(`#k-pk${k}`, { x: 0, duration: dSlide, ease: "power2.inOut" }, tOut + 0.3);
    tl.to(`#k-pk${k}`, { y: 0, duration: dSlide, ease: "power2.in" }, tOut + 0.3);
    return tOut;
  };
  const A = { wrap: "#k-chef", svg: "k-ck" }, B = { wrap: "#k-chef2", svg: "k-ck2" };
  hornada(A, 0, 14.9, 0.66, 0.45);            // el procedimiento, paso a paso → 18.3
  // no importa quién: el chef baja tras la encimera y cae otro cocinero
  tl.to("#k-chef", { y: 250, duration: 0.35, ease: "power2.in" }, 20.75);
  tl.set("#k-chef", { opacity: 0 }, 21.1);
  tl.set("#k-chef2", { opacity: 1 }, 20.9);
  M.aterriza("#k-chef2", "#k-ck2", 20.9, -900);
  M.blink("k-ck2", 21.5);
  hornada(B, 1, 21.62, 0.17, 0.5);            // misma receta → 22.57
  hornada(B, 2, 22.75, 0.16, 0.55);           // y otra vez → 23.65
  latido("#k-rc", 24.08, 1.03);
  tl.fromTo("#k-igual", { opacity: 0, y: 24, scale: 0.9 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)" }, 24.15);
  M.sonido(24.15, "pop", { db: -4 });
  [0, 1, 2].forEach((k) => latido(`#k-pk${k}`, 24.6 + k * 0.12, 1.07));
  M.blink("k-ck2", 25.4);

  // =============================================================== 3 · Agente = el empleado especializado (26.3–38.6)
  titulo("#k-t2", "#k-t3", 26.7);
  tl.to("#k-rc", { x: -760, opacity: 0, duration: 0.7, ease: "power2.in" }, 26.3);
  tl.to("#k-igual", { opacity: 0, y: 16, duration: 0.3 }, 26.3);
  // el cocinero termina su parte y baja; los platos se corren hacia el pase
  tl.to("#k-chef2", { y: 250, duration: 0.4, ease: "power2.in" }, 26.45);
  tl.set("#k-chef2", { opacity: 0 }, 26.9);
  tl.to(".k-pk", { x: -300, duration: 0.9, ease: "power2.inOut", stagger: 0.06 }, 26.6);
  M.sonido(26.6, "whoosh", { db: -12 });
  tl.set("#k-hlp", { opacity: 1 }, 27.9);
  M.aterriza("#k-hlp", "#k-ha", 27.95, -900);
  M.blink("k-ha", 28.9);
  // su tarea, escrita (30.12 "tarea")
  tl.fromTo("#k-card", { opacity: 0, y: -60, rotation: 5 }, { opacity: 1, y: 0, rotation: 1.2, duration: 0.65, ease: "back.out(1.6)" }, 29.85);
  M.sonido(29.9, "pop", { db: -4 });
  M.blink("k-ha", 31.4);

  // revisa cada plato: pasa al frente del ayudante, se inclina, ✓, y el plato vuela a la mesa
  const prueba = (k, t) => {
    tl.to(`#k-pk${k}`, { x: pt.pase.x - pt[`pk${k}`].x, duration: 0.4, ease: "power2.inOut" }, t);
    M.sonido(t, "whip", { db: -12 });
    const tt = t + 0.45;
    tl.to("#k-hlp", { x: -26, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, tt);
    tl.to("#k-ha", { scaleY: 0.88, scaleX: 1.06, transformOrigin: "50% 100%", duration: 0.18, yoyo: true, repeat: 1 }, tt);
    tl.fromTo(`#k-ok${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, tt + 0.45);
    M.sonido(tt + 0.45, "aceptar", { db: -4 });
    const ta = tt + 0.85, dA = 0.75;
    const dx = pt[`ms${k}`].x - pt[`pk${k}`].x, dy = pt[`ms${k}`].y - pt[`pk${k}`].y;
    tl.to(`#k-pk${k}`, { x: dx, scale: 0.55, duration: dA, ease: "power1.inOut" }, ta);
    tl.to(`#k-ok${k}`, { scale: 1.45, duration: dA, ease: "power1.inOut" }, ta);
    tl.to(`#k-pk${k}`, { y: dy - 140, duration: dA * 0.55, ease: "power2.out" }, ta);
    tl.to(`#k-pk${k}`, { y: dy, duration: dA * 0.45, ease: "power2.in" }, ta + dA * 0.55);
    M.sonido(ta, "whip", { db: -8 });
    M.sonido(ta + dA, "soltar", { db: -6 });
    return ta + dA;
  };
  prueba(2, 33.0);     // ✓ 33.9 · mesa 35.05
  prueba(1, 34.5);     // ✓ 35.4 · mesa 36.55
  const tMesa = prueba(0, 36.0);   // ✓ 36.9 · mesa 38.05
  M.salta("#k-hlp", tMesa + 0.05, -40);
  M.salta("#k-chef2", tMesa + 0.15, -30);
  M.exito(tMesa + 0.05);

  // =============================================================== 4 · la diferencia (38.6–51.5)
  titulo("#k-t3", "#k-t4", 38.7);
  tl.to(["#k-counter", "#k-mesa", ".k-pk"], { opacity: 0, duration: 0.4 }, 38.65);
  tl.set(["#k-chef2", "#k-hlp"], { zIndex: 2 }, 38.9);
  const cdx = pt.finChef.x - pt.chef2.x, cdy = pt.finChef.y - pt.chef2.y;
  tl.set("#k-chef2", { opacity: 1 }, 39.5);
  tl.fromTo("#k-chef2", { x: cdx, y: cdy - 900 }, { x: cdx, y: cdy, duration: 0.55, ease: "power2.in", immediateRender: false }, 39.5);
  tl.to("#k-ck2", { scaleY: 0.82, scaleX: 1.08, transformOrigin: "50% 100%", duration: 0.09, yoyo: true, repeat: 1 }, 40.05);
  M.sonido(40.05, "clawd_aterriza");
  tl.to("#k-card", { x: pt.aud.x - pt.card.x, rotation: 0, duration: 0.85, ease: "power2.inOut" }, 38.85);
  tl.to("#k-hlp", { x: pt.finHlp.x - pt.hlp.x, y: pt.finHlp.y - pt.hlp.y, duration: 0.9, ease: "power2.inOut" }, 39.0);
  camina("k-ha", 39.0, 39.9, 0.12);
  tl.to("#k-rc", { x: 0, rotation: 0, opacity: 1, duration: 0.8, ease: "power3.out" }, 39.05);
  M.sonido(39.05, "whoosh", { db: -10 });

  // la receta se voltea y es la factura de Folio (40.85 "skill define")
  const voltea = (de, a, t) => {
    tl.to(de, { scaleX: 0, duration: 0.22, ease: "power2.in" }, t);
    tl.set(de, { opacity: 0 }, t + 0.22);
    tl.fromTo(a, { opacity: 1, scaleX: 0 }, { scaleX: 1, duration: 0.28, ease: "power2.out", immediateRender: false }, t + 0.22);
    M.sonido(t + 0.1, "whip", { db: -8 });
  };
  voltea("#k-rc", "#k-fac", 40.75);
  tl.to("#k-ck2-hat", { opacity: 0, duration: 0.3 }, 40.9);
  M.up("#k-cap0", 41.6);
  latido("#k-fac", 41.65, 1.02);
  M.blink("k-ck2", 42.3);

  // la tarea del ayudante se abre en la hoja del auditor (43.08 "el agente")
  voltea("#k-card", "#k-aud", 42.9);
  M.up("#k-cap1", 43.8);
  M.blink("k-ha", 44.6);

  // ejecuta su tarea siguiendo las instrucciones: revisa punto por punto (45.6)
  const objetivo = ["#k-fnum", "#k-para", "#k-ft", null];
  [0, 1, 2, 3].forEach((k) => {
    const tk = 45.6 + k * 0.5;
    tl.to(`#k-aub${k}`, { opacity: 0, duration: 0.1 }, tk);
    tl.fromTo(`#k-auc${k}`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.4)" }, tk);
    if (objetivo[k]) latido(objetivo[k], tk, k === 2 ? 1.03 : 1.07);
    else tl.to(["#k-fr0", "#k-fr1"], { backgroundColor: "#e2efe7", duration: 0.2, yoyo: true, repeat: 1, repeatDelay: 0.25 }, tk);
    M.sonido(tk, "tic", { db: -6 });
  });
  tl.fromTo("#k-facok", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }, 47.65);
  M.exito(47.65);
  const saltaAqui = (sel, t0, alto) => { tl.to(sel, { y: `-=${alto}`, duration: 0.25, ease: "power2.out", yoyo: true, repeat: 1 }, t0); };
  saltaAqui("#k-hlp", 47.75, 36);
  saltaAqui("#k-chef2", 47.95, 26);
  M.blink("k-ck2", 49.2);
  M.blink("k-ha", 50.3);

  // =============================================================== 5 · en lenguaje natural, sin código (51.5–57.53)
  latido("#k-fac", 51.85, 1.025);
  latido("#k-aud", 52.3, 1.025);
  tl.fromTo("#k-nat", { opacity: 0, y: 36, scale: 0.95 }, { opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)" }, 52.9);
  tl.fromTo("#k-nat .k-aa", { scale: 0.4 }, { scale: 1, duration: 0.5, ease: "back.out(3)" }, 53.0);
  M.sonido(52.95, "pop", { db: -3 });
  M.blink("k-ck2", 54.4);
  tl.fromTo("#k-code", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.35, ease: E }, 56.2);
  tl.to("#k-strike", { scaleX: 1, duration: 0.3, ease: "power2.out" }, 56.55);
  tl.fromTo("#k-x", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 56.75);
  M.error(56.75);
  M.blink("k-ha", 57.1);
  tl.fromTo("#k-nok", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 53.45);
});
