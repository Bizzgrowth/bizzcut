// HOOK Día 3 · facturación de Nodo Digital · un beat por frase de Dayanne:
//  0–8.7    "¿Cuánto tiempo se te va cada mes haciendo facturas? Buscas los datos del cliente, miras qué número sigue, sacas el IVA, la retención…"
//  8.7–16.6 "Y si se lo pides a tu IA, hoy te queda perfecta y mañana te cambia el formato, se inventa un precio o se salta un impuesto."
// 16.6–21.4 "Y una factura mal hecha no se borra: se anula. Y quedas mal con tu cliente."
// 21.4–32   "Hoy eso se acaba. Hoy le enseñas a tu IA a facturar a tu manera, siempre igual, y le pones a alguien que revise…" (calma desde 29.2)
Motor.iniciar("escena", (M) => {
  const tl = M.tl;

  // ---------- medir (antes de animar) ----------
  const g = M.medir({
    cr0: ["#cr0", 0, 0], cliV: ["#cliV", 0, 0],
    rs1: ["#rs1", 0, 0], rs2: ["#rs2", 0, 0], ivaV: ["#ivaV", 0, 0], retV: ["#retV", 0, 0],
    ivaV1: ["#ivaV", 1, 0], retV1: ["#retV", 1, 0], rs11: ["#rs1", 1, 0], rs21: ["#rs2", 1, 0], calc1: ["#tCalc", 1, 0],
    feA: ["#feA", 0, 0], feA1: ["#feA", 1, 1], slot: ["#slotHoy", 0, 0],
    wB: "#wB", cw: ["#cwm", 0, 0], an: ["#anCw", 0, 0],
    sk: "#skill", f0: "#ff0", f1: "#ff1", f2: "#ff2", fimg: ["#ff0 .hk-fimg", 0, 1], fimg0: ["#ff0 .hk-fimg", 0, 0],
  });
  const ghW = { iva: document.querySelector("#ghIva").offsetWidth, ret: document.querySelector("#ghRet").offsetWidth };
  const fimgH = g.fimg.y - g.fimg0.y;

  // ---------- estado inicial ----------
  M.ocultar(["#form", "#tCli", "#tReg", "#tCalc", ".hk-gh", "#numV", "#numQ", "#cliV", "#ivaV", "#retV", "#totV", "#nxt",
    "#ex1", "#ex2", "#rs1", "#rs2",
    "#pill", "#spw", "#feA", "#b2", "#lbHoy", "#lbMan", "#div", "#wA", "#wB", "#wC", "#kA", "#kB", "#kC", "#pq2", "#stamp",
    "#b4", "#skill", "#audit", "#fl0", "#fl1", "#fl2", "#ff0", "#ff1", "#ff2", "#ff0-ok", "#ff1-ok", "#ff2-ok", "#kw", "#cwm"], 0);
  tl.set("#stamp", { xPercent: -50, yPercent: -50 }, 0);

  const vuela = (gh, de, a, t, d = 0.55, codo = false) => {   // un dato viaja de la herramienta a la factura
    tl.fromTo(gh, { x: de.x, y: de.y, opacity: 0 }, { opacity: 1, duration: 0.12 }, t);
    if (codo) {   // baja por el hueco entre la calculadora y la factura y entra recto a su renglón (no cruza otros textos)
      tl.to(gh, { y: a.y, duration: d * 0.45, ease: "power2.inOut" }, t + 0.1);
      tl.to(gh, { x: a.x, duration: d * 0.55, ease: "power2.inOut" }, t + 0.1 + d * 0.45);
    } else tl.to(gh, { x: a.x, y: a.y, duration: d, ease: "power2.inOut" }, t + 0.1);
    tl.to(gh, { opacity: 0, duration: 0.15 }, t + 0.1 + d);
    M.sonido(t + 0.1, "whip");
  };
  const llena = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 1.15 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }, t);
  const tecla = (sel, t) => { tl.to(sel, { scale: 0.88, filter: "brightness(.85)", duration: 0.07, yoyo: true, repeat: 1 }, t); M.sonido(t, "tic"); };
  const sello = (id, t) => {   // ✓ verde: aparece con rebote y se dibuja la palomita
    tl.fromTo(`#${id}-ok`, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }, t);
    tl.to(`#${id}-ok .hk-ckp`, { strokeDashoffset: 0, duration: 0.25, ease: "power2.out" }, t + 0.12);
  };

  // ================= BEAT 1 · la factura a mano (0–8.7) =================
  M.pop("#form", 0.2, 0.4);
  tl.set("#cwm", { opacity: 1 }, 0.45);
  M.aterriza("#cw", "#ck", 0.45, -700);
  M.blink("ck", 1.6);
  // "Buscas los datos del cliente"
  M.up("#tCli", 2.2, { duration: 0.5 });
  tl.to("#ck-e", { x: 0.6, duration: 0.15 }, 2.4);
  const fs = M.type("#srq", 2.75, 0.09);                     // ≈ 3.4
  M.clase("#cr0", fs + 0.1, "hk-row on");
  M.sonido(fs + 0.1, "tic");
  vuela("#ghCli", { x: g.cr0.x + 4, y: g.cr0.y + 8 }, { x: g.cliV.x - 10, y: g.cliV.y - 4 }, fs + 0.45, 0.6);
  llena("#cliV", fs + 1.15);
  M.fout("#tCli", 4.6, 0.25);
  // "miras qué número sigue"
  M.up("#tReg", 4.75, { duration: 0.45 });
  M.clase("#rr2", 5.25, "hk-row on");
  M.sonido(5.25, "tic");
  M.up("#nxt", 5.5, { duration: 0.4 });
  tl.fromTo("#numQ", { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }, 5.6);
  M.sonido(5.62, "pop");
  M.blink("ck", 5.9);
  tl.to("#numQ", { opacity: 0, duration: 0.12 }, 6.25);
  llena("#numV", 6.3);
  M.fout("#tReg", 6.45, 0.25);
  // "sacas el IVA, la retención…"
  M.up("#tCalc", 6.6, { duration: 0.45 });
  M.fin("#ex1", 6.95, 0.1);
  tecla("#kMul", 6.95); tecla("#kPct", 7.15); tecla("#kEq", 7.35);
  tl.set("#rs0", { opacity: 0 }, 7.4); tl.set("#rs1", { opacity: 1 }, 7.4);
  vuela("#ghIva", { x: g.calc1.x + 16, y: g.rs1.y + 20 }, { x: g.ivaV1.x - ghW.iva + 10, y: g.ivaV.y - 4 }, 7.45, 0.45, true);
  llena("#ivaV", 8.0);
  tl.set("#ex1", { opacity: 0 }, 7.9); M.fin("#ex2", 7.9, 0.1);
  tecla("#kMul", 7.95); tecla("#kPct", 8.1); tecla("#kEq", 8.25);
  tl.set("#rs1", { opacity: 0 }, 8.3); tl.set("#rs2", { opacity: 1 }, 8.3);
  vuela("#ghRet", { x: g.calc1.x + 16, y: g.rs2.y + 20 }, { x: g.retV1.x - ghW.ret + 10, y: g.retV.y - 4 }, 8.35, 0.45, true);
  llena("#retV", 8.9);
  llena("#totV", 9.15);
  tl.to("#ck-e", { x: 0, duration: 0.15 }, 9.0);
  // salida
  M.fout(["#tCalc", "#form"], 9.55, 0.3);
  // Clawd se queda y mira el pedido mientras se escribe
  tl.to("#ck-e", { x: 0.5, y: -0.4, duration: 0.2 }, 9.8);
  M.blink("ck", 10.9);
  M.bob("ck", 11.3, 12.0, -4);
  tl.to("#ck-e", { x: 0.6, y: 0, duration: 0.2 }, 12.1);
  M.blink("ck", 14.1);

  // ================= BEAT 2 · hoy perfecta, mañana distinta (9.7–16.6) =================
  M.pop("#pill", 9.75, 0.35);
  const fq = M.type("#pq", 10.0, 0.016);                    // ≈ 11.25
  M.enter(fq + 0.1);
  tl.to("#pill", { scale: 0.97, duration: 0.07, yoyo: true, repeat: 1 }, fq + 0.1);
  M.fin("#spw", fq + 0.15, 0.15);
  M.spin("sp", fq + 0.15, fq + 0.75);
  M.fout("#spw", fq + 0.75, 0.15);
  const tA = fq + 0.75;                                     // ≈ 12.0 · "hoy te queda perfecta"
  M.respuesta("#feA", tA, "block");
  tl.fromTo("#feA", { opacity: 0, y: 50, scale: 0.96 }, { opacity: 1, y: 0, scale: 1, duration: 0.6, ease: M.E }, tA);
  // pasa a "Hoy" y llega "Mañana"
  M.fin("#b2", 13.0, 0.01);
  const sHoy = 380 / (g.feA1.x - g.feA.x);
  tl.to("#feA", { x: g.slot.x - g.feA.x, y: g.slot.y - g.feA.y, scale: sHoy, transformOrigin: "0 0", duration: 0.65, ease: "power2.inOut" }, 13.0);
  M.sonido(13.05, "whip");
  M.up("#lbHoy", 13.3, { duration: 0.45 });
  M.off("#pq", 13.3);
  tl.set("#pq2", { opacity: 1 }, 13.3);
  const fq2 = M.type("#pq2", 13.35, 0.008);                 // ≈ 13.97
  M.enter(fq2 + 0.05);
  M.up("#lbMan", 13.6, { duration: 0.45 });
  tl.fromTo("#div", { opacity: 0, scaleY: 0, transformOrigin: "50% 0" }, { opacity: 1, scaleY: 1, duration: 0.5, ease: M.E }, 13.6);
  // formato · precio · impuesto
  [["#wA", 13.9, -2.5], ["#wB", 14.6, 1.6], ["#wC", 15.3, -1.4]].forEach(([s, t, r]) => {
    tl.fromTo(s, { opacity: 0, y: -70, rotation: 0 }, { opacity: 1, y: 0, rotation: r, duration: 0.5, ease: "back.out(1.3)" }, t);
    M.sonido(t, "whip");
  });
  M.up("#kA", 14.2, { duration: 0.4 });
  M.up("#kB", 14.95, { duration: 0.4 });
  tl.to("#mk0 .hk-ring path", { strokeDashoffset: 0, duration: 0.35, ease: "power1.inOut" }, 15.0);
  tl.to("#mk1 .hk-ring path", { strokeDashoffset: 0, duration: 0.35, ease: "power1.inOut" }, 15.25);
  M.error(15.05);
  M.up("#kC", 15.65, { duration: 0.4 });
  tl.fromTo("#miss", { scale: 1 }, { scale: 1.06, duration: 0.14, yoyo: true, repeat: 3 }, 15.7);
  M.error(15.75);

  // ================= BEAT 3 · no se borra: se anula (16.6–21.4) =================
  tl.to(["#wA", "#wC"], { y: 60, opacity: 0, duration: 0.35, ease: "power2.in", stagger: 0.05 }, 16.6);
  M.fout(["#feA", "#lbHoy", "#lbMan", "#div", "#kA", "#kB", "#kC", "#pill", "#cwm"], 16.6, 0.3);
  tl.to("#wB", { x: 960 - g.wB.x, y: 540 - g.wB.y, scale: 1.45, rotation: 0, transformOrigin: "50% 50%", duration: 0.75, ease: "power2.inOut" }, 16.75);
  M.sonido(16.8, "whoosh");
  // el sello cae
  tl.fromTo("#stamp", { opacity: 0, scale: 2.6, rotation: -4 }, { opacity: 1, scale: 1, rotation: -14, duration: 0.28, ease: "power3.in" }, 17.75);
  tl.to("#wB", { x: `+=8`, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }, 18.03);
  M.sonido(18.03, "soltar");
  M.error(18.05);
  // "y quedas mal con tu cliente"
  tl.set("#cwm", { x: 260, y: -150, opacity: 1 }, 19.0);
  tl.set("#ck-e", { x: 0.5, y: 0 }, 19.0);
  M.aterriza("#cw", "#ck", 19.0, -700);
  M.blink("ck", 19.9);
  tl.to("#ck-e", { y: 0.6, x: 0.3, duration: 0.2 }, 20.2);              // baja la mirada
  tl.to("#ck", { scaleY: 0.86, transformOrigin: "50% 100%", duration: 0.35, ease: "power2.out" }, 20.2);

  // ================= BEAT 4 · siempre igual, y revisada (21.4–32) =================
  tl.to("#wB", { y: "-=120", opacity: 0, duration: 0.4, ease: "power2.in" }, 21.4);
  M.sonido(21.4, "whoosh");
  tl.to("#ck", { scaleY: 1, duration: 0.2 }, 21.5);
  tl.to("#ck-e", { y: 0, x: 0, duration: 0.15 }, 21.5);
  M.fin("#b4", 21.6, 0.01);
  M.pop("#skill", 22.0, 0.4);
  M.archivo("#skill", 22.0, 0.01);
  M.salta("#cw", 22.2, -50);
  // Clawd va junto a la palabra clave
  tl.to("#cwm", { x: g.an.x - g.cw.x, y: g.an.y - g.cw.y, duration: 0.9, ease: "power2.inOut" }, 22.8);
  M.walk("ck", 22.8, 23.7);
  // tres facturas idénticas salen de la skill
  [0, 1, 2].forEach((k) => {
    const t = 22.85 + k * 0.45, c = g[`f${k}`];
    tl.fromTo(`#ff${k}`, { opacity: 0, scale: 0.2, x: g.sk.x - c.x, y: g.sk.y - c.y },
      { opacity: 1, scale: 1, x: 0, y: 0, duration: 0.55, ease: "back.out(1.2)" }, t);
    M.sonido(t, "whip");
    M.up(`#fl${k}`, t + 0.3, { duration: 0.4 });
  });
  M.up("#kw", 24.9);
  M.salta("#cw", 25.0, -60);
  M.blink("ck", 26.0);
  // el auditor revisa cada una antes de que salga
  M.pop("#audit", 26.5, 0.4);
  M.archivo("#audit", 26.5, 0.01);
  [0, 1, 2].forEach((k) => {
    const t = 27.05 + k * 0.6;
    tl.fromTo(`#ff${k}-scan`, { opacity: 1, y: -70 }, { y: fimgH, duration: 0.45, ease: "power1.inOut" }, t);
    tl.set(`#ff${k}-scan`, { opacity: 0 }, t + 0.45);
    sello(`ff${k}`, t + 0.45);
    M.sonido(t + 0.47, "pop", { tono: k, serie: true });
  });
  M.salta("#cw", 28.85, -60);
  M.exito(28.85);
  // calma
  M.blink("ck", 30.1);
  M.blink("ck", 31.4);
});
