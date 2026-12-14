// 05 · Crea tu primera skill (facturar). Tiempos desde 0. Todo medido con M.medir (nada a ojo).
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const CAM = "cam5", CUR = "cur5";

  // ---------- medición ----------
  // líneas del SKILL.md que son títulos, buscadas por texto
  const filasSk = [...document.querySelectorAll("#es-code .ml")];
  const nLinea = (pref) => filasSk.findIndex((f) => f.querySelector(".t").textContent.startsWith(pref)) + 1;
  // sin parada en "## Paso 7": su ejemplo (FE-0143 · Café Origen) confundiría con la FE-0143 real de la escena 06; se pasa de Paso 6 a Paso 8
  const titulos = [nLinea("# Facturar"), ...[1, 2, 3, 4, 5, 6, 8].map((k) => nLinea(`## Paso ${k} `)), nLinea("## No hagas")];
  const nCalc0 = nLinea("subtotal       ="), nCalc1 = nLinea("vencimiento    =");   // bloque de cálculo del Paso 4

  const base = M.medir({
    term: ["#v5-term", 0, 0], termB: ["#v5-term", 0, 1], panel: "#v5-panel",
    cerrarP: "#v5-panel .p-r .ci:last-child",
  });
  const L = base.term.x + 6;                               // borde izquierdo de la terminal (camL)
  const Ypan = base.panel.y;                               // centro vertical del panel
  // estados del transcript (para encuadrar y "desplazar" la terminal si algo no cabe)
  const H3 = (p) => [`#${p}-sp`, `#${p}`, `#${p}-r`];
  const T0 = ["#c-ub", "#c-u"];
  const TR = [...T0, "#c-x1-sp", "#c-x1", ...H3("c-r1"), ...H3("c-r2"), ...H3("c-r3"), ...H3("c-r4"), "#c-x2-sp", "#c-x2"];
  const sR = M.medir({ x1: "#c-x1", r: ["#c-r2", 0, 0.5], fin: ["#c-in", 0.5, 1] }, { mostrar: [...TR, "#c-spb", "#c-spl"] });
  const T1 = [...TR, "#c-t2-sp", "#c-t2"];
  const sB = M.medir({ q: "#c-p1-q", c: "#c-p1", fin: ["#c-p1", 0.5, 1] }, { mostrar: [...T1, "#c-p1"] });
  const T2 = [...T1, "#c-t2-r", "#c-t3-sp", "#c-t3"];
  const sC = M.medir({ q: "#c-p2-q", c: "#c-p2", fin: ["#c-p2", 0.5, 1] }, { mostrar: [...T2, "#c-p2"] });
  const T3 = [...T2, "#c-t3-r", "#c-res"];
  const sD = M.medir({ c: "#c-res", r0: ["#c-res0", 0, 0], fin: ["#c-in", 0.5, 1] }, { mostrar: T3 });
  const sobra = (p) => Math.max(0, p.fin.y - (base.termB.y - 4));
  // explorador y editor
  const ex = M.medir({ dir: "#x-dir .ex-n", sk: "#x-sk .ex-n" }, { mostrar: ["#x-dir", "#x-kids"] });
  const edSel = { l1: ["#es-l1", 0, 0], l2: ["#es-l2", 0, 0.5], l3: ["#es-l3", 0, 0.5], l4: ["#es-l4", 0, 1],
                  c0: [`#es-l${nCalc0}`, 0, 0], c1: [`#es-l${nCalc1}`, 0, 1] };
  titulos.forEach((n, i) => { edSel["h" + i] = [`#es-l${n}`, 0, 0]; });
  const ed = M.medir(edSel, { mostrar: ["#ed-sk-w"] });
  const LE = ed.l1.x + 22;                                 // borde izquierdo del editor (el explorador queda fuera del encuadre)

  // ---------- 0 · plano general → caja del prompt ----------
  M.ocultar(`#${CUR}`, 0);
  M.camL(CAM, 0.8, 1.35, L, Ypan, 1.0);

  // ---------- 1 · se escribe el prompt (texto exacto del guion) ----------
  M.off("#c-ph", 1.9);
  const f1 = M.type("#c-a1", 1.9, 0.034);
  const f2 = M.type("#c-a2", f1 + 0.1, 0.011);            // segunda mitad más rápida (como si se pegara el resto)
  const tEnter = f2 + 0.5;
  M.enter(tEnter);
  M.off("#c-a1, #c-a2", tEnter);
  M.on("#c-ub, #c-u", tEnter);
  M.on("#c-spb, #c-spl", tEnter + 0.1);
  M.spin("c-sp", tEnter + 0.1, tEnter + 1.8);

  // ---------- 2 · "Voy a revisar…" → Read de las cuatro fuentes ----------
  const tX1 = tEnter + 1.8;
  M.lineas([["#c-x1-sp", tX1], ["#c-x1", tX1]]);
  if (sobra(sR)) tl.set("#c-flow", { y: -sobra(sR) }, tX1);
  M.camL(CAM, tX1 + 0.1, 1.5, L, sR.r.y - sobra(sR), 0.9);
  const tRead = tX1 + 1.6;
  ["c-r1", "c-r2", "c-r3", "c-r4"].forEach((p, i) => {
    const t = tRead + i * 0.45;
    M.lineas([[`#${p}-sp`, t], [`#${p}`, t]]);
    M.clase(`#${p}-d`, t + 0.35, "dot ok");
    M.lineas([`#${p}-r`], t + 0.35);
  });
  M.spin("c-sp", tRead, tRead + 3.6);
  M.off("#c-st1", tRead + 0.6); M.on("#c-st2", tRead + 0.6, "inline");
  const tX2 = tRead + 3.0;
  M.lineas([["#c-x2-sp", tX2], ["#c-x2", tX2]]);

  // ---------- 3 · Write SKILL.md → permiso → 1. Yes ----------
  const tW1 = tX2 + 1.6;
  M.lineas([["#c-t2-sp", tW1], ["#c-t2", tW1]]);
  M.off("#c-spb, #c-spl, #c-in", tW1);
  tl.set("#c-flow", { y: -sobra(sB) }, tW1);
  M.dialogo("#c-p1", tW1, 0.01); M.on("#c-p1", tW1);
  M.camL(CAM, tW1 + 0.1, 1.5, L, sB.c.y - sobra(sB), 0.9);
  const tY1 = tW1 + 3.4;
  M.permiso("#c-p1", tY1);
  M.clase("#c-t2-d", tY1, "dot ok");
  M.lineas(["#c-t2-r"], tY1 + 0.05);
  M.on("#c-spb, #c-spl, #c-in", tY1 + 0.1);
  tl.set("#c-flow", { y: -sobra(sR) }, tY1);
  M.spin("c-sp", tY1 + 0.1, tY1 + 1.9);
  M.on("#x-dir", tY1 + 0.1, "flex"); M.archivo("#x-dir", tY1 + 0.1);   // la carpeta nueva aparece en el explorador
  M.camL(CAM, tY1 + 0.2, 1.35, L, Ypan, 0.8);

  // ---------- 4 · Write plantilla.html → permiso → 1. Yes ----------
  const tW2 = tY1 + 1.9;
  M.lineas([["#c-t3-sp", tW2], ["#c-t3", tW2]]);
  M.off("#c-spb, #c-spl, #c-in", tW2);
  tl.set("#c-flow", { y: -sobra(sC) }, tW2);
  M.dialogo("#c-p2", tW2, 0.01); M.on("#c-p2", tW2);
  M.camL(CAM, tW2 + 0.1, 1.45, L, sC.c.y - sobra(sC), 0.8);
  const tY2 = tW2 + 2.2;
  M.permiso("#c-p2", tY2);
  M.clase("#c-t3-d", tY2, "dot ok");
  M.lineas(["#c-t3-r"], tY2 + 0.05);
  tl.set("#c-flow", { y: -sobra(sR) }, tY2);
  M.on("#c-spb, #c-spl, #c-in", tY2 + 0.1);
  M.camL(CAM, tY2 + 0.2, 1.35, L, Ypan, 0.8);
  M.spin("c-sp", tY2 + 0.1, tY2 + 2.4);

  // ---------- 5 · resumen real (acortado) ----------
  const tRes = tY2 + 2.4;
  M.off("#c-spb, #c-spl", tRes);
  M.respuesta("#c-res", tRes);
  tl.set("#c-flow", { y: -sobra(sD) }, tRes);
  M.camL(CAM, tRes + 0.2, 1.4, L, sD.c.y - sobra(sD), 0.9);

  // ---------- 6 · explorador: .claude/skills/facturar → SKILL.md ----------
  const tX = tRes + 8.5;                                   // 1 s más con el resumen a la vista antes de ir al explorador
  M.cam(CAM, tX, 1.6, ex.dir, 1.0);
  M.curIn(CUR, tX + 0.4, { x: ex.dir.x + 470, y: ex.dir.y + 330 });
  M.curTo(CUR, tX + 0.6, ex.dir, 0.8);
  M.clic(CUR, tX + 1.55);
  M.off("#x-chr", tX + 1.6); M.on("#x-chd", tX + 1.6, "inline-block");
  M.seleccionar("#x-dir", tX + 1.6, "ex-r n0 sel");
  M.clase("#x-rg", tX + 1.6, "ex-r n1");
  M.on("#x-kids", tX + 1.6); M.archivo("#x-kids", tX + 1.6, 0.15);
  const tSk = tX + 3.4;
  M.curTo(CUR, tSk, ex.sk, 0.5);
  M.clic(CUR, tSk + 0.65);
  M.clase("#x-dir", tSk + 0.7, "ex-r n0");
  M.seleccionar("#x-sk", tSk + 0.7, "ex-r n1 sel");
  M.clase("#tb-rg", tSk + 0.7, "v-tab off");
  M.on("#tb-sk", tSk + 0.7, "flex");
  M.on("#ed-sk-w", tSk + 0.7);
  M.off("#v5-lang1", tSk + 0.7); M.on("#v5-lang2", tSk + 0.7, "inline");

  // ---------- 7 · se cierra el panel (la sesión sigue) para leer la skill a lo grande ----------
  const tP = tSk + 2.0;
  M.camReset(CAM, tP, 0.8);
  M.curTo(CUR, tP + 0.1, base.cerrarP, 0.9);
  M.clic(CUR, tP + 1.15);
  M.cerrar("#v5-panel", tP + 1.2, 0); M.off("#v5-panel", tP + 1.2);
  M.fout(`#${CUR}`, tP + 1.6, 0.3);

  // ---------- 8 · encabezado: contexto → zoom ~2x solo a name/description (líneas 2–4), sostenido ----------
  const tH = tP + 1.8;
  M.camL(CAM, tH, 1.4, LE, ed.l3.y + 6, 1.0);
  M.camL(CAM, tH + 2.2, 2.0, LE, (ed.l2.y + ed.l4.y) / 2, 1.0);        // sostenido ~5 s (tH+3.2 → tH+8.5)

  // ---------- 9 · los pasos: # Facturar, ## Paso 1 … ## Paso 8, ## No hagas (desplazamiento del editor, encuadre fijo) ----------
  const tS = tH + 10.5, PASO = 3.3, EXTRA4 = 4.2;          // pausa extra con zoom en "Paso 4 · Calcular"
  const VIS = 1080 / (M.SC * 1.35);                        // alto lógico visible con zoom 1.35
  const Yfijo = ed.l1.y - 30 + VIS / 2;
  M.camL(CAM, tS, 1.35, LE, Yfijo, 1.0);
  const i4 = 4;
  const i6 = 6, PASO6 = 2.3;                               // índice de "## Paso 6"                                            // índice de "## Paso 4" en titulos
  let t = tS;
  titulos.forEach((_, i) => {
    const dy = ed["h" + i].y - ed.l1.y - 18;               // el título queda en la segunda línea visible
    tl.to("#es-code", { y: -dy, duration: 0.9, ease: "power2.inOut" }, t);
    if (i === i4) {
      const yc = (ed.c0.y + ed.c1.y) / 2 - dy;             // centro del bloque de cálculo ya desplazado
      M.camL(CAM, t + 1.6, 1.6, LE, yc, 0.9);
      M.camL(CAM, t + PASO + EXTRA4 - 0.9, 1.35, LE, Yfijo, 0.8);
      t += EXTRA4;
    }
    t += i === i6 ? PASO6 : PASO;                          // en Paso 6 se pasa rápido: abajo asoma el ejemplo de Paso 7 (FE-0143 · Café Origen)
  });

  // ---------- 10 · calma final: plano general con la skill abierta ----------
  const tE = t;
  M.camReset(CAM, tE, 1.0);
  tl.to("#es-code", { y: 0, duration: 1.0, ease: "power2.inOut" }, tE);   // vuelve al inicio: la skill completa a la vista
  window.__dur05 = tE + 4.0;
  window.__tiempos05 = { tEnter, tX1, tRead, tX2, tW1, tY1, tW2, tY2, tRes, tX, tSk, tP, tH, tS, tE };
});
