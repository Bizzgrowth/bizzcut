// Escena 08 · Momento wow: pedido de Ferretería El Tornillo → skill → FE-0144 → auditor la frena (mantenimiento
// de octubre ya cobrado en FE-0141) → Safari con la FE-0144 errada → "quita el mantenimiento y deja solo el hosting" →
// Update ×2 → registro → auditor aprueba → Safari recarga la FE-0144 corregida ($773.500).
// Tres fases: 1) estado (líneas, apps) · 2) medición en cada beat con tl.seek + M.medir · 3) cámara y cursor.
Motor.iniciar("escena", (M) => {
  const { tl } = M;

  // =============================== 1 · ESTADO ===============================
  // --- pedido (run4)
  const tA = M.type("#w-ask", 2.2, 0.026);           // 0–1,5 s: plano completo; luego encuadre de la terminal
  const e1 = tA + 0.5;
  M.enter(e1); M.off("#w-ask", e1); M.on("#w-u1", e1);
  M.on("#w-spin", e1 + 0.1);
  const t0 = e1 + 1.2;
  M.respuesta("#w-t0", t0);
  const sk = t0 + 1.3;                               // Skill(facturar): se activó sola
  M.lineas(["#w-skill"], sk);
  const rd1 = sk + 2.4, rd2 = rd1 + 0.45, rd3 = rd2 + 0.45, rd4 = rd3 + 0.45;
  M.lineas([["#w-rd1", rd1], ["#w-rd2", rd2], ["#w-rd3", rd3], ["#w-rd4", rd4]]);
  const tail = rd4 + 0.9;                            // numera con la última línea del registro
  M.lineas(["#w-tail"], tail);
  const wr = tail + 2.6;                             // Write FE-0144 + archivo nuevo en el explorador
  M.lineas(["#w-write"], wr);
  M.on("#w-f144", wr + 0.15, "flex"); M.archivo("#w-f144", wr + 0.15, 0.25);
  const reg = wr + 2.8;
  M.lineas(["#w-reg"], reg);
  const t1 = reg + 2.0;
  M.respuesta("#w-t1", t1);
  const aud = t1 + 1.3;                              // el auditor trabaja
  M.lineas(["#w-aud"], aud);
  const a1 = [0, 1, 2, 3, 4, 5].map((k) => aud + 0.7 + 0.6 * k);
  M.lineas(a1.map((t, k) => [`#w-a1-${k}`, t]));
  const done = a1[5] + 1.4;
  M.lineas(["#w-a1-done"], done); tl.set("#w-aud-dot", { color: "#2c7a39" }, done);
  const rep = done + 0.8;                            // ⛔ reporte del auditor (clímax)
  M.respuesta("#w-rep", rep); M.error(rep + 0.3);
  const r1 = rep + 10.5;                             // Claude resume: no apta, qué sigue
  M.off("#w-spin", r1); M.respuesta("#w-r1", r1);
  M.spin("w-sp", e1 + 0.1, r1);
  // --- abrir la FE-0144: clic derecho → Reveal in Finder → doble clic → Safari
  const fR = r1 + 3.8;
  const rc = fR + 2.0;
  M.seleccionar("#w-f144", rc + 0.05, "tx tf sel");
  M.menu("#w-ctx", rc + 0.08);
  const rv = rc + 1.2;
  M.resaltar("#w-ctx-i2", rv - 0.2);
  M.cerrar("#w-ctx", rv + 0.1, 0);
  const tF = rv + 0.35;
  M.cambiarApp(tF, { menubar: "#w-mbC" }, { menubar: "#w-mbF", app: "#w-fdapp" });
  const dc = tF + 1.6;
  tl.set("#w-fc", { attr: { class: "fd-item sel" } }, dc - 0.3);
  const tS = dc + 0.6;
  M.cambiarApp(tS, { menubar: "#w-mbF" }, { menubar: "#w-mbS", app: "#w-sfapp" });
  M.cargar("w-sf", tS + 0.05, 0.8);
  const sI = tS + 1.1, sT = sI + 3.8;               // ítems (mantenimiento duplicado) → totales $2.201.500
  // --- de vuelta a la terminal (run5)
  const tV = sT + 3.8;
  // VS Code nunca se ocultó: basta con quitar Safari y Finder de encima (cambiarApp usa fromTo y la dejaría en 0 antes)
  M.cambiarApp(tV, { menubar: "#w-mbS" }, { menubar: "#w-mbC" });
  tl.set("#w-mbF", { opacity: 0 }, tV); tl.set("#w-fdapp", { opacity: 0 }, tV);
  tl.to("#w-sfapp", { opacity: 0, duration: 0.3 }, tV);
  const k2 = tV + 0.9;
  const tB = M.type("#w-ask2", k2, 0.07);
  const e2 = tB + 0.45;
  M.enter(e2); M.off("#w-ask2", e2); M.on("#w-u2", e2);
  M.on("#w-spin", e2 + 0.1);
  const t2 = e2 + 1.3;
  M.respuesta("#w-t2", t2);
  const up1 = t2 + 1.1, up2 = up1 + 3.8, reg2 = up2 + 3.2;
  M.lineas([["#w-up1", up1], ["#w-up2", up2], ["#w-reg2", reg2]]);
  const t3 = reg2 + 1.6;
  M.respuesta("#w-t3", t3);
  const aud2 = t3 + 1.2;
  M.lineas(["#w-aud2"], aud2);
  const a2 = [0, 1, 2].map((k) => aud2 + 0.7 + 0.6 * k);
  M.lineas(a2.map((t, k) => [`#w-a2-${k}`, t]));
  const done2 = a2[2] + 1.4;
  M.lineas(["#w-a2-done"], done2); tl.set("#w-aud2-dot", { color: "#2c7a39" }, done2);
  const ok = done2 + 0.8;                            // ✅ lista para enviar
  M.respuesta("#w-ok", ok); M.exito(ok + 0.2);
  const t4 = ok + 4.5;
  M.off("#w-spin", t4); M.respuesta("#w-t4", t4);
  M.spin("w-sp", e2 + 0.1, t4);
  // --- Safari: recargar la FE-0144 corregida
  const tS2 = t4 + 2.5;
  M.cambiarApp(tS2, { menubar: "#w-mbC" }, { menubar: "#w-mbS" });
  tl.to("#w-sfapp", { opacity: 1, duration: 0.3 }, tS2);
  const rl = tS2 + 2.1;                              // clic en recargar (con zoom a la barra, para que se lea)
  M.cargar("w-sf", rl + 0.05, 0.7);
  tl.set("#w-pg1", { opacity: 0 }, rl + 0.45); tl.set("#w-pg2", { opacity: 1 }, rl + 0.45);
  const sR = rl + 0.9, sT2 = sR + 3.3, tE = sT2 + 3.6;

  // =============================== 2 · MEDICIÓN ===============================
  const en = (t, mapa, opc) => { tl.seek(t, true); return M.medir(mapa, opc); };
  const L = en(0, { l: ["#w-in .tr:nth-child(2)", 0, 0.5] }).l.x;   // borde izquierdo del texto de la terminal
  const y = (t, sel, ay = 0.5) => en(t, { a: [sel, 0, ay] }).a.y;
  const p = {
    in0: y(1.0, "#w-in .tr:nth-child(2)"),
    u1: y(e1 + 0.2, "#w-u1"),
    t0: y(t0 + 0.05, "#w-t0"),
    skill: y(sk + 0.05, "#w-skill", 0.4),
    rds: y(rd4 + 0.05, "#w-rd3", 0),
    tail: y(tail + 0.05, "#w-tail", 0.4),
    reg: y(reg + 0.05, "#w-reg", 0.45),
    t1: y(t1 + 0.05, "#w-t1", 0.6),
    aud: y(done + 0.05, "#w-a1-3", 0.5),
    repA: y(rep + 0.05, "#w-rep0", 0),
    repB: y(rep + 0.05, "#w-rep3", 1),
    repC: y(rep + 0.05, "#w-rep4", 0),
    repD: y(rep + 0.05, "#w-rep7", 1),
    r1: y(r1 + 0.05, "#w-r1", 0.5),
    in2: y(k2 + 0.1, "#w-in .tr:nth-child(2)"),
    u2: y(e2 + 0.2, "#w-u2"),
    t2: y(t2 + 0.05, "#w-t2"),
    d1: y(up1 + 0.05, "#w-da4", 0.5),
    d2: y(up2 + 0.05, "#w-db3", 0),
    reg2: y(reg2 + 0.05, "#w-reg2", 0.45),
    t3: y(aud2 + 0.05, "#w-t3", 0.8),
    okA: y(ok + 0.05, "#w-ok0", 0),
    okB: y(t4 + 0.05, "#w-t4", 0.6),
  };
  const exW = en(wr + 0.5, { fila: "#w-f144" });
  const ex = en(rc, { fila: ["#w-f144", 0.35, 0.5], filaC: "#w-f144" },
    { antes: (P) => {   // el menú contextual abre justo en la punta del cursor
      const q = P("#w-f144", 0.35, 0.5), m = document.querySelector("#w-ctx");
      m.style.left = q.x + 3 + "px"; m.style.top = q.y + 3 + "px";
    } });
  const mn = en(rc + 0.1, { reveal: ["#w-ctx-i2", 0.3, 0.5], menu: "#w-ctx" });
  const fd = en(tF + 0.5, { icono: ["#w-fc svg", 0.5, 0.5], item: "#w-fc" });
  const s1 = en(tS + 1.0, { mant: "#w-h1-mant", all: "#w-h1-all" });
  const s2 = en(rl + 0.6, { reload: "#w-sf-addr > svg", row: "#w-h2-row", all: "#w-h2-all",
    head: ["#w-h2-head", 0.5, 0], bot: ["#w-h2-tots", 0.5, 1] });
  const rb = en(tS2 + 0.5, { reload: "#w-sf-addr > svg" }).reload;
  tl.seek(0, true);

  // =============================== 3 · CÁMARA Y CURSOR ===============================
  const C = "cam";
  const Y0 = 318;                                   // centro mínimo: el encuadre empieza bajo la barra de título
  M.camL(C, 1.5, 1.5, L, Math.max(p.in0, Y0), 0.9);               // tras 1,5 s de plano completo: solo la terminal
  M.camL(C, e1 + 0.05, 1.5, L, Math.max(p.u1, Y0), 0.6);
  M.camL(C, t0 - 0.1, 1.6, L, Math.max(p.t0, Y0), 0.7);
  M.camL(C, sk - 0.1, 1.85, L, p.skill, 0.8);       // Skill(facturar) sostenido
  M.camL(C, rd1 + 0.2, 1.5, L, p.rds, 0.8);
  M.camL(C, tail - 0.1, 1.75, L, p.tail, 0.8);      // última línea del registro: FE-0143
  M.camReset(C, wr + 0.05, 0.8);                    // el archivo nuevo en el explorador
  M.cam(C, wr + 0.9, 1.6, { x: exW.fila.x + 140, y: exW.fila.y + 40 }, 0.8);
  M.camL(C, reg - 0.2, 1.6, L, p.reg, 0.9);
  M.camL(C, t1 - 0.1, 1.6, L, p.t1, 0.8);
  M.camL(C, aud + 0.5, 1.55, L, p.aud, 0.8);        // el auditor trabaja
  M.camL(C, rep - 0.05, 1.8, L, (p.repA + p.repB) / 2, 0.9);   // ⛔ duplicado (clímax, sostenido)
  M.camL(C, rep + 6.6, 1.65, L, (p.repC + p.repD) / 2, 0.9);   // lo demás está correcto
  M.camL(C, r1 - 0.05, 1.5, L, p.r1, 0.9);

  // abrir la FE-0144 en Safari
  M.camReset(C, fR, 0.8);
  M.curIn("w-cur", fR + 0.7, { x: 700, y: 560 });
  M.cam(C, fR + 0.9, 1.5, { x: ex.filaC.x + 120, y: ex.filaC.y + 120 }, 0.9);
  M.curTo("w-cur", fR + 1.0, ex.fila, 0.8);
  M.clicDerecho("w-cur", rc);
  M.cam(C, rc + 0.1, 1.6, mn.menu, 0.6);
  M.curTo("w-cur", rc + 0.35, mn.reveal, 0.5);
  M.clic("w-cur", rv);
  M.camReset(C, tF, 0);
  M.cam(C, tF + 0.3, 1.6, fd.item, 0.8);
  M.curTo("w-cur", tF + 0.4, fd.icono, 0.8);
  M.dobleClic("w-cur", dc - 0.3);
  M.fout("#w-cur", tS - 0.05, 0.1);
  M.camReset(C, tS, 0);
  M.cam(C, sI, 1.9, s1.mant, 1.0);                  // la fila del mantenimiento de octubre (el duplicado)
  M.cam(C, sT, 1.75, s1.all, 1.0);                  // ítems + total a pagar $2.201.500

  // de vuelta a la terminal
  M.camReset(C, tV, 0);
  M.camL(C, tV + 0.3, 1.5, L, p.in2, 0.7);
  M.camL(C, e2 + 0.05, 1.5, L, p.u2, 0.6);
  M.camL(C, t2 - 0.1, 1.6, L, p.t2, 0.7);
  M.camL(C, up1 - 0.05, 1.6, L, p.d1, 0.8);         // se va la fila del mantenimiento
  M.camL(C, up2 - 0.05, 1.6, L, p.d2, 0.8);         // $2.201.500 → $773.500
  M.camL(C, reg2 - 0.1, 1.6, L, p.reg2, 0.8);
  M.camL(C, t3 - 0.1, 1.55, L, p.t3, 0.8);
  M.camL(C, ok - 0.05, 1.85, L, (p.okA + p.okB) / 2, 0.9);    // ✅ lista para enviar (sostenido)

  // Safari: recargar y ver la factura corregida
  M.camReset(C, tS2, 0);
  M.curIn("w-cur", tS2 + 0.4, { x: 1000, y: 420 });
  M.curTo("w-cur", tS2 + 0.6, rb, 0.9);
  M.clic("w-cur", rl);
  M.fout("#w-cur", rl + 0.6, 0.3);
  M.cam(C, sR, 1.9, s2.row, 1.0);                   // única fila: hosting y dominio
  M.cam(C, sT2, 1.75, s2.all, 1.0);                 // única fila + total a pagar $773.500
  M.cam(C, tE, 1.12, { x: s2.all.x, y: (s2.head.y + s2.bot.y) / 2 }, 1.2);   // calma final: de FE-0144 al total
});
