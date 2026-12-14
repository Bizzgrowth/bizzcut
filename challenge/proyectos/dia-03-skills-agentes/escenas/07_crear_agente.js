// 07 · Crea tu agente auditor. Tiempos desde 0. Todo punto de cursor o cámara sale de M.medir (nada a ojo).
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const CAM = "cam7", CUR = "cur7";
  const SC = M.SC;
  const $ = (s) => document.querySelector(s);

  // ---------- medición ----------
  const base = M.medir({
    term: ["#v7-term", 0, 0], termB: ["#v7-term", 0, 1], panel: "#v7-panel",
    inp: "#c-in", cerrarP: "#v7-panel .p-r .ci:last-child",
  });
  const L = base.term.x + 6;                             // borde izquierdo de la terminal (camL)
  const H3 = (p) => [`#${p}-sp`, `#${p}`, `#${p}-r`];
  const HERR = ["c-b1", "c-r1", "c-r2", "c-r3", "c-r4", "c-r5", "c-g1", "c-r6"];
  const T0 = ["#c-ub", "#c-u"];
  const TR = [...T0, "#c-x1-sp", "#c-x1", ...HERR.flatMap(H3)];
  // estado "trabajando": todo el transcript de lecturas + spinner + caja del prompt
  const selR = { u: ["#c-u", 0, 0], x1: ["#c-x1", 0, 1], fin: ["#c-in", 0.5, 1], spT: ["#c-spb", 0, 0] };
  HERR.forEach((p) => { selR[p] = [`#${p}-r`, 0, 1]; selR[p + "t"] = [`#${p}`, 0, 0]; });
  const sR = M.medir(selR, { mostrar: [...TR, "#c-spb", "#c-spl"] });
  const cola = sR.fin.y - sR.spT.y;                      // alto de spinner + caja del prompt bajo la última línea
  const limite = base.termB.y - 4;
  const desplaza = (yUltima) => Math.max(0, yUltima + cola - limite);   // scroll de la terminal (contenido pegado abajo)
  // permiso de escritura (sin spinner ni caja)
  const T1 = [...TR, "#c-wr-sp", "#c-wr"];
  const sB = M.medir({ c: "#c-p1", q: "#c-p1-q", top: ["#c-wr", 0, 0], fin: ["#c-p1", 0.5, 1] }, { mostrar: [...T1, "#c-p1"] });
  // resumen
  const T2 = [...T1, "#c-wr-r", "#c-res"];
  const sD = M.medir({ r0: ["#c-res0", 0, 0], rep: ["#c-rep", 0, 1], solo: ["#c-solo", 0, 0.5], fin: ["#c-in", 0.5, 1] }, { mostrar: T2 });
  const scD = Math.max(0, sD.fin.y - limite);
  // explorador después del Write (.claude con agents y skills/facturar)
  const ex = M.medir({ ag: ["#x-ag .ex-n", 0.3, 0.5], au: ["#x-au .ex-n", 0.3, 0.5] }, {
    mostrar: ["#x-cl", "#x-ag", "#x-au", "#x-sf"],
    antes: () => { $("#x-c0").style.display = "none"; },
  });
  $("#x-c0").style.display = "";
  // editor con auditor.md (panel cerrado: el editor ocupa toda la altura)
  const ed = M.medir({
    l1: ["#ea-l1", 0, 0], l1c: ["#ea-l1", 0, 0.5], l5: ["#ea-l5", 0, 1], l4: ["#ea-l4", 0, 0.5],
    l9: ["#ea-l9", 0, 0], l11: ["#ea-l11", 0, 1], l76: ["#ea-l76", 0, 0], l78: ["#ea-l78", 0, 0.5], l87: ["#ea-l87", 0, 1], l85: ["#ea-l85", 0, 0.5],
  }, { mostrar: ["#ed-au-w"], antes: () => { $("#v7-panel").style.display = "none"; } });
  $("#v7-panel").style.display = "";
  const LE = ed.l1.x + 22;                               // borde izquierdo del editor (explorador fuera del encuadre)
  const cw = 7.224;                                      // ancho de un carácter mono de 12 px (lógico)
  const ajusta = (chars, max) => Math.min(max, (1920 - 80) / ((chars + 8) * cw * SC));

  M.ocultar(`#${CUR}`, 0);

  // ---------- 1 · se escribe el prompt del auditor (texto exacto del guion) ----------
  M.camL(CAM, 1.0, 1.6, L, base.inp.y - 20, 0.9);       // 0–1 s plano completo (ubicación al cortar desde 06)
  M.off("#c-ph", 2.0);
  const f1 = M.type("#c-a1", 2.0, 0.034);
  const f2 = M.type("#c-a2", f1 + 0.1, 0.011);           // la segunda mitad más rápida
  const tEnter = f2 + 0.5;
  M.enter(tEnter);
  M.off("#c-a1, #c-a2", tEnter);
  M.on("#c-ub, #c-u", tEnter);
  M.on("#c-spb, #c-spl", tEnter + 0.1);
  M.camL(CAM, tEnter + 0.1, 1.45, L, (sR.u.y + sR.x1.y) / 2 + 30, 0.8);   // el pedido completo a la vista

  // ---------- 2 · "Voy a revisar primero…" → ls → Read de fuentes, FE-0143 y la skill ----------
  const tX1 = tEnter + 1.9;
  M.lineas([["#c-x1-sp", tX1], ["#c-x1", tX1]]);
  const tH = tX1 + 1.6;
  const GAP = 0.55;
  let yCam = 0;
  HERR.forEach((p, i) => {
    const t = tH + i * GAP;
    M.lineas([[`#${p}-sp`, t], [`#${p}`, t]]);
    M.clase(`#${p}-d`, t + 0.35, "dot ok");
    M.lineas([`#${p}-r`], t + 0.35);
    const sc = desplaza(sR[p].y);
    tl.set("#c-flow", { y: -sc }, t);
    if (i === 0 || i === 4) {                              // la cámara acompaña el transcript que crece
      yCam = sR[p].y - sc - 60;
      M.camL(CAM, t, 1.5, L, yCam, 0.7);
    }
  });
  M.spin("c-sp", tEnter + 0.1, tH + HERR.length * GAP + 0.8);
  M.off("#c-st1", tH + 1.2); M.on("#c-st2", tH + 1.2, "inline");

  // ---------- 3 · Write auditor.md → permiso → 1. Yes ----------
  const tW = tH + HERR.length * GAP + 0.8;
  M.lineas([["#c-wr-sp", tW], ["#c-wr", tW]]);
  M.off("#c-spb, #c-spl, #c-in", tW);
  const scB = Math.max(0, sB.fin.y - limite);
  tl.set("#c-flow", { y: -scB }, tW);
  M.dialogo("#c-p1", tW, 0.01); M.on("#c-p1", tW);
  M.camL(CAM, tW + 0.1, 1.5, L, (sB.top.y + sB.fin.y) / 2 - scB, 0.9);
  const tY = tW + 3.4;
  M.enter(tY);
  M.permiso("#c-p1", tY);
  M.clase("#c-wr-d", tY, "dot ok");
  M.lineas(["#c-wr-r"], tY + 0.05);
  M.on("#c-spb, #c-spl, #c-in", tY + 0.1);
  tl.set("#c-flow", { y: -desplaza(sR["c-r6"].y + 2 * 15) }, tY);
  M.spin("c-sp", tY + 0.1, tY + 2.2);
  // VS Code ve la carpeta nueva: .claude deja de compactarse (agents + skills/facturar)
  M.off("#x-c0", tY + 0.15);
  M.on("#x-cl, #x-ag, #x-sf", tY + 0.15, "flex");
  M.archivo("#x-ag", tY + 0.15);
  M.camL(CAM, tY + 0.2, 1.5, L, sR["c-r6"].y + 2 * 15 - desplaza(sR["c-r6"].y + 2 * 15) - 40, 0.8);

  // ---------- 4 · resumen real (acortado) → zoom a "Solo tiene las herramientas Read, Glob y Grep…" ----------
  const tRes = tY + 2.2;
  M.off("#c-spb, #c-spl", tRes);
  M.respuesta("#c-res", tRes);
  tl.set("#c-flow", { y: -scD }, tRes);
  M.camL(CAM, tRes + 0.2, 1.4, L, (sD.r0.y + sD.rep.y) / 2 - scD, 0.9);
  const tSolo = tRes + 5.2;
  M.camL(CAM, tSolo, ajusta(104, 2.0), L, (sD.r0.y + sD.rep.y) / 2 - scD + 20, 0.9);   // el resumen completo, grande

  // ---------- 5 · explorador: .claude/agents → auditor.md ----------
  const tX = tSolo + 5.2;
  M.camReset(CAM, tX, 0.8);
  M.cam(CAM, tX + 0.7, 1.7, { x: ex.ag.x + 110, y: ex.ag.y + 70 }, 0.9);
  M.curIn(CUR, tX + 0.8, { x: ex.ag.x + 480, y: ex.ag.y + 320 });
  M.curTo(CUR, tX + 1.0, ex.ag, 0.8);
  M.clic(CUR, tX + 1.95);
  M.clase("#x-rg", tX + 2.0, "ex-r f1");
  M.seleccionar("#x-ag", tX + 2.0, "ex-r d1 sel");
  M.off("#x-agr", tX + 2.0); M.on("#x-agd", tX + 2.0, "inline-block");
  M.on("#x-au", tX + 2.0, "flex"); M.archivo("#x-au", tX + 2.0, 0.15);
  const tAu = tX + 2.6;
  M.curTo(CUR, tAu, ex.au, 0.45);
  M.clic(CUR, tAu + 0.6);
  M.clase("#x-ag", tAu + 0.65, "ex-r d1");
  M.seleccionar("#x-au", tAu + 0.65, "ex-r f2 sel");
  M.clase("#tb-rg", tAu + 0.65, "v-tab off");
  M.on("#tb-au", tAu + 0.65, "flex");
  M.on("#ed-au-w", tAu + 0.65);
  M.off("#v7-lang1", tAu + 0.65); M.on("#v7-lang2", tAu + 0.65, "inline");

  // ---------- 6 · se cierra el panel (la sesión sigue) para leer el agente a lo grande ----------
  const tP = tAu + 1.8;
  M.camReset(CAM, tP, 0.8);
  M.curTo(CUR, tP + 0.1, base.cerrarP, 0.9);
  M.clic(CUR, tP + 1.15);
  M.cerrar("#v7-panel", tP + 1.2, 0); M.off("#v7-panel", tP + 1.2);
  M.fout(`#${CUR}`, tP + 1.6, 0.3);

  // ---------- 7 · encabezado: name + description (una sola tarea) → tools: Read, Glob, Grep (solo lectura) ----------
  const z1 = tP + 1.7;
  M.camL(CAM, z1, 1.4, LE, (ed.l1.y + ed.l5.y) / 2 + 10, 1.0);
  const z1b = z1 + 6.0;
  M.camL(CAM, z1b, 2.2, LE, ed.l4.y, 0.9);

  // ---------- 8 · "Solo lees; no creas, editas ni borras nada." ----------
  const z2 = z1b + 5.0;
  M.camL(CAM, z2, 1.9, LE, (ed.l9.y + ed.l11.y) / 2, 0.9);

  // ---------- 9 · ## Paso 5 · Cobro duplicado (el editor baja; encuadre sobre el bloque) ----------
  const z3 = z2 + 5.0;
  const dy = ed.l76.y - ed.l1.y - 18 * 4;                // "## Paso 5" queda en la quinta línea visible
  tl.to("#ea-code", { y: -dy, duration: 1.0, ease: "power2.inOut" }, z3);
  M.camL(CAM, z3, 1.4, LE, (ed.l76.y + ed.l87.y) / 2 - dy, 1.0);
  const z3b = z3 + 4.5;                                  // la regla clave, más cerca
  M.camL(CAM, z3b, 1.45, LE, ed.l85.y - dy, 0.9);        // 1.45: las líneas 80–81 caben enteras
  // calma final: encuadre quieto hasta el corte (≈ 3 s después del último resaltado)
  window.__beats07 = { tEnter, tX1, tH, tW, tY, tRes, tSolo, tX, tAu, tP, z1, z1b, z2, z3, z3b, fin: z3b + 1.3 };
});
