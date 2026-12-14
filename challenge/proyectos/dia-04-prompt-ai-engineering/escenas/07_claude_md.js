// 07 · CLAUDE.md: la terminal sube al pedido largo de 05 → baja → se escribe el prompt del CLAUDE.md (dos párrafos) →
// Enter → spinner → Write(CLAUDE.md) con permiso → aparece en el explorador → resumen real de run3 → clic en CLAUDE.md →
// se cierra el panel → zooms en el orden de la narración: general · Quiénes somos · Qué vendemos · Cómo escribimos · Reglas
// (sostenido) → calma. Todo punto de cámara y cursor sale de M.medir.
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam", CUR = "cur";
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const ROW = 15;                                             // alto de una línea de terminal (lógico)

  // ---------- medición por estados (el transcript está pegado al fondo de la terminal) ----------
  const estado = (mapa, mostrar = [], ocultar = [], letras = [], extra) => {
    const ocultos = ocultar.flatMap((s) => $$(s));
    const chars = letras.flatMap((s) => $$(s + " .c"));
    let filas = null;
    const r = M.medir({ ...mapa, fin: ["#flow", 0.5, 1], termT: ["#v-term", 0.5, 0], termB: ["#v-term", 0.5, 1] }, {
      mostrar,
      antes: () => {
        ocultos.forEach((e) => (e.style.display = "none"));
        chars.forEach((c) => (c.style.display = "inline"));
        if (extra) filas = extra();
      },
    });
    ocultos.forEach((e) => (e.style.display = ""));
    chars.forEach((c) => (c.style.display = ""));
    r.sobra = Math.max(0, r.fin.y - (r.termB.y - 6));
    r.filas = filas;
    return r;
  };
  // índice del primer carácter de cada fila nueva (para que la terminal suba una línea cuando el prompt se ajusta)
  const cortes = (sel) => {
    const tops = $$(sel + " .c").map((c) => Math.round(c.getBoundingClientRect().top));
    const out = [];
    for (let i = 1; i < tops.length; i++) if (tops[i] > tops[i - 1] + 2) out.push(i);
    return out;
  };

  // 0 · estado inicial (final de 05): historial completo, caja vacía
  const s0 = estado({ vacio: ["#in-vacio", 0, 0.5], u1T: ["#u1", 0, 0], u1B: ["#u1", 0, 1], u1R: ["#u1 .um", 1, 0.5] });
  const L = s0.vacio.x - 2;                                   // borde izquierdo del texto de la terminal
  const ajusta = (derecha, max) => Math.min(max, (1920 - 36 - 50) / ((derecha - L) * SC));
  // A · prompt escrito entero (para saber dónde se parte cada párrafo)
  const sA = estado({ i1: ["#in-1", 0, 0], i2: ["#in-2", 0, 1] }, ["#in-1", "#in-2"], ["#in-vacio"], ["#tw-1", "#tw-2"],
    () => ({ c1: cortes("#tw-1"), c2: cortes("#tw-2") }));
  // B · enviado: mensaje + spinner
  const sB = estado({ u3T: ["#u3", 0, 0], u3B: ["#u3", 0, 1], u3R: ["#u3-1", 1, 0.5], spin: ["#t-spin", 0, 1] }, ["#u3", "#t-spin"]);
  // F · Write con el permiso abierto (sin spinner ni caja)
  const sF = estado({ w1: ["#wr-1", 0, 0], permB: ["#perm", 0, 1] }, ["#u3", "#g-wr", "#perm"], ["#inw"]);
  // G · escrito: Wrote 51 lines + spinner + CLAUDE.md en el explorador
  const sG = estado({ w1: ["#wr-1", 0, 0], spin: ["#t-spin", 0, 1], u3T: ["#u3", 0, 0] }, ["#u3", "#g-wr", "#wr-2", "#t-spin"]);
  // H · resumen
  const sH = estado({
    r0: ["#r-0", 0, 0], r1B: ["#r-1", 0, 1], r2: ["#r-2", 0, 0], r5B: ["#r-5", 0, 1], r6: ["#r-6", 0, 0], r6B: ["#r-6", 0, 1],
    rR: ["#r-1", 1, 0.5], fl: ["#flow", 0, 0],
    ...Object.fromEntries([0, 1, 2, 3, 4, 5, 6].flatMap((i) => [[`q${i}`, [`#r-${i}`, 0, 0]], [`z${i}`, [`#r-${i}`, 0, 1]]])),
  }, ["#u3", "#g-wr", "#wr-2", "#res"]);
  // explorador con CLAUDE.md
  const ex = M.medir({ cm: ["#x-cm .ex-n", 0.3, 0.5] }, { antes: () => { $("#x-cm").style.display = "flex"; } });
  $("#x-cm").style.display = "none";
  // panel restaurado (al abrir un archivo el panel deja de estar maximizado): botón de cerrar
  const vEd = $("#v .v-ed"), panel = $("#v-panel");
  const edSt = vEd.getAttribute("style"), paSt = panel.getAttribute("style");
  const PANEL_RESTAURADO = "height:330px";
  const pr = M.medir({ x: "#v-panel .p-r .ci:last-child" }, { antes: () => { vEd.style.display = "flex"; panel.setAttribute("style", PANEL_RESTAURADO); } });
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  // editor con el panel cerrado (ocupa toda la altura)
  const N = [1, 3, 5, 9, 11, 15, 17, 26, 28, 30, 40, 45];
  const mapaE = { cod: ["#ec-code", 0, 0] };
  N.forEach((n) => { mapaE["t" + n] = [`#ec-l${n}`, 0, 0]; mapaE["b" + n] = [`#ec-l${n}`, 0, 1]; });
  mapaE.txt = ["#ec-l1 .t", 0, 0];
  mapaE.tab = ["#tb-cm", 0, 0];
  mapaE.vB = ["#ec .ed-view", 0, 1];
  const ed = M.medir(mapaE, { antes: () => { vEd.style.display = "flex"; panel.style.display = "none"; } });
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  const LE = ed.t1.x + 22;                                    // borde izquierdo del editor (explorador fuera del encuadre)
  const CW = 7.224;                                           // un carácter mono de 12 px (lógico)
  const largo = (a, b) => Math.max(...Array.from({ length: b - a + 1 }, (_, k) => $(`#ec-l${a + k} .t`).textContent.length));
  const WCH = 80;                                             // word wrap a 80 columnas (como en 04)
  const ajustaE = (a, b, max) => {
    const chars = Math.min(WCH, largo(a, b));
    return Math.min(max, (1920 - 36 - 50) / ((ed.txt.x + chars * CW - LE) * SC));
  };

  // encuadre de terminal pegado al fondo: el borde de arriba cae justo entre dos líneas (ref = tope de una línea en pantalla)
  const encT = (t, refY, d = 0.9, sDes = 1.85) => {
    const top0 = 864 - 1080 / (SC * sDes);
    let k = Math.round((refY - top0) / ROW);
    let s = 1080 / (SC * (864 - (refY - ROW * k)));
    while (s > 2.0) { k++; s = 1080 / (SC * (864 - (refY - ROW * k))); }
    const top = refY - ROW * k;
    M.camL(CAM, t, s, L, top + 540 / (SC * s), d);
    return s;
  };

  M.ocultar(`#${CUR}`, 0);
  const scroll = (y, t) => tl.set("#flow", { y: -y }, t);
  scroll(s0.sobra, 0);

  // ---------- 1 · la terminal sube hasta el pedido largo de 05 (lo que habría que volver a escribir) ----------
  const tUp = 1.0;
  tl.to("#flow", { y: 0, duration: 1.2, ease: "power2.inOut" }, tUp);
  // banner fuera del cuadro: el borde de arriba cae en la fila en blanco que abre el pedido; zoom que llena las 100 columnas
  // y alto = número entero de líneas (nada cortado abajo)
  const nU = Math.ceil(1080 / (SC * ajusta(L + 100 * CW, 2.1)) / ROW), sU = 1080 / (SC * nU * ROW);
  M.camL(CAM, tUp + 0.1, sU, L, s0.u1T.y + 540 / (SC * sU), 1.1);
  const tDown = 6.6;
  tl.to("#flow", { y: -s0.sobra, duration: 1.0, ease: "power2.inOut" }, tDown);
  // la caja del prompt está pegada al fondo: crece hacia arriba y la cámara se queda quieta
  const sIn = ajusta(L + 100 * CW, 1.85);
  const yIn = s0.vacio.y - s0.sobra - 2.2 * ROW;
  encT(tDown + 0.1, s0.vacio.y - ROW / 2 - s0.sobra, 1.0);

  // ---------- 2 · se escribe el prompt del CLAUDE.md (texto exacto del guion), dos párrafos ----------
  const P1 = 0.06, P2 = 0.048;
  const tT1 = 9.0;
  const tChar = (t0, step, i) => t0 + i * step + ((i * 7) % 5) * 0.006;
  let filas = 0;
  M.off("#in-vacio", tT1);
  M.on("#in-1", tT1);
  M.on("#ck-1", tT1, "inline-block");
  const f1 = M.type("#tw-1", tT1 + 0.05, P1);
  sA.filas.c1.forEach((i) => { filas++; scroll(s0.sobra + filas * ROW, tChar(tT1 + 0.05, P1, i)); });
  const tT2 = f1 + 0.45;                                      // Shift+Enter: nuevo párrafo
  M.off("#ck-1", tT2);
  M.on("#in-2", tT2);
  M.on("#ck-2", tT2, "inline-block");
  filas++; scroll(s0.sobra + filas * ROW, tT2);
  const f2 = M.type("#tw-2", tT2 + 0.05, P2);
  sA.filas.c2.forEach((i) => { filas++; scroll(s0.sobra + filas * ROW, tChar(tT2 + 0.05, P2, i)); });
  if (Math.abs(s0.sobra + filas * ROW - sA.sobra) > 1) console.warn("07: scroll del prompt no cuadra", s0.sobra + filas * ROW, sA.sobra);
  scroll(sA.sobra, f2 + 0.05);

  // ---------- 3 · Enter → el mensaje queda arriba y Claude piensa ----------
  const tE = f2 + 0.9;
  M.enter(tE);
  M.off(["#in-1", "#in-2"], tE);
  M.on("#in-vacio", tE);
  M.on("#u3", tE);
  M.on("#t-spin", tE);
  scroll(sB.sobra, tE);
  encT(tE + 0.1, sB.u3T.y + ROW - sB.sobra, 0.9);
  M.off("#sp-a", tE + 2.6); M.on("#sp-b", tE + 2.6, "inline");

  // ---------- 4 · Write(CLAUDE.md) con permiso → Wrote 51 lines → aparece en el explorador ----------
  const tW = tE + 3.5;
  M.spin("sp", tE, tW);
  M.lineas(["#g-wr"], tW);
  M.off(["#inw", "#t-spin"], tW);
  M.dialogo("#perm", tW + 0.05);
  M.on("#perm", tW + 0.05);
  scroll(sF.sobra, tW);
  encT(tW + 0.05, sF.w1.y - sF.sobra, 0.8);
  const tY = tW + 2.4;
  M.enter(tY);
  M.permiso("#perm", tY);
  M.on("#wr-2", tY);
  M.clase("#wr-d", tY, "dot ok");
  M.on("#inw", tY);
  M.on("#t-spin", tY);
  M.off("#sp-b", tY); M.on("#sp-c", tY, "inline");
  scroll(sG.sobra, tY);
  M.on("#x-cm", tY + 0.15, "flex");
  M.archivo("#x-cm", tY + 0.15);
  M.cam(CAM, tY + 0.3, 1.9, { x: ex.cm.x + 60, y: ex.cm.y + 40 }, 0.8);   // CLAUDE.md en la raíz del proyecto
  encT(tY + 2.9, sG.w1.y - sG.sobra, 0.8);
  const tRes = tY + 3.6;
  M.spin("sp", tY, tRes);

  // ---------- 5 · resumen real de run3 (acortado) ----------
  M.off("#t-spin", tRes);
  M.respuesta("#res", tRes);
  scroll(sH.sobra, tRes);
  const yH = (y) => y - sH.sobra;
  const sR = ajusta(sH.rR.x, 1.85);
  encT(tRes + 0.1, yH(sH.q0.y) - ROW, 0.9);                               // del Write al final del resumen
  // foco como en 09: lo que no se está leyendo se atenúa (el resumen entero cabe en el encuadre)
  const BLOQ = ["u3", "g-wr", "r-0", "r-1", "r-2", "r-3", "r-4", "r-5", "r-6"];
  const foco = (t, ids = BLOQ) => {
    const on = BLOQ.filter((b) => ids.includes(b)).map((b) => `#${b}`);
    const off = BLOQ.filter((b) => !ids.includes(b)).map((b) => `#${b}`);
    if (on.length) tl.to(on, { opacity: 1, duration: 0.4 }, t);
    if (off.length) tl.to(off, { opacity: 0.55, duration: 0.4 }, t);
    const r = ids.length === 1 && ids[0].startsWith("r-") ? +ids[0].slice(2) : null;
    if (r === null) { tl.to("#fbox", { opacity: 0, duration: 0.3 }, t); return; }
    const caja = { left: L - sH.fl.x - 8, width: 100 * CW + 16, top: sH["q" + r].y - sH.fl.y - 1, height: sH["z" + r].y - sH["q" + r].y + 2 };   // ceñido: no pisa las líneas vecinas
    if (!cajaT) tl.set("#fbox", caja, t), tl.to("#fbox", { opacity: 1, duration: 0.3 }, t);
    else tl.to("#fbox", { ...caja, opacity: 1, duration: 0.4, ease: "power2.inOut" }, t);
    cajaT = true;
  };
  let cajaT = false;
  const tR1 = tRes + 1.2;
  foco(tR1, ["r-0"]);                                                      // Creé CLAUDE.md… se carga solo en cada sesión
  const tR2 = tR1 + 3.0;
  foco(tR2, ["r-1"]);                                                      // Reglas (las tres + la cuarta)
  const tR3 = tR2 + 3.6;
  ["r-2", "r-3", "r-4", "r-5"].forEach((r, i) => foco(tR3 + i * 1.9, [r]));   // Quiénes · Qué vendemos · Cómo escribimos · Formato
  const tR4 = tR3 + 4 * 1.9;
  foco(tR4, ["r-6"]);                                                      // los precios no se copian: se consultan en tarifas.md
  foco(tR4 + 3.0);

  // ---------- 6 · clic en CLAUDE.md → se abre; se cierra el panel para leerlo grande ----------
  const tCur = tR4 + 2.2;
  M.cam(CAM, tCur, 1.5, { x: ex.cm.x + 260, y: ex.cm.y + 140 }, 0.8);
  M.curIn(CUR, tCur + 0.2, { x: ex.cm.x + 520, y: ex.cm.y + 300 });
  M.curTo(CUR, tCur + 0.4, ex.cm, 0.8);
  const tClic = tCur + 1.4;
  M.clic(CUR, tClic);
  const tOpen = tClic + 0.05;
  M.seleccionar("#x-cm", tOpen, "ex-r n0 f sel");
  tl.set("#v .v-ed", { display: "flex" }, tOpen);
  tl.set("#v-panel", { attr: { style: PANEL_RESTAURADO } }, tOpen);
  M.on("#st-ed", tOpen, "inline");
  M.camReset(CAM, tClic + 0.7, 0.8);
  M.curTo(CUR, tClic + 0.8, pr.x, 0.8);
  const tX = tClic + 1.8;
  M.clic(CUR, tX);
  M.cerrar("#v-panel", tX + 0.05, 0);
  M.off("#v-panel", tX + 0.05);
  M.fout(`#${CUR}`, tX + 0.4, 0.3);

  // ---------- 7 · el documento: vista general → las cuatro partes en el orden de la narración ----------
  // cada parte: el caret salta a su encabezado (resaltado de línea actual + "Ln N" en la barra) y el resto se atenúa al 28 %
  const NL = 51;
  const filasE = Array.from({ length: NL }, (_, i) => `#ec-l${i + 1}`);
  let lnAct = 1, cajaE = false;
  const parte = (t, cab, a, b) => {
    const on = filasE.filter((_, i) => i + 1 >= a && i + 1 <= b), off = filasE.filter((_, i) => i + 1 < a || i + 1 > b);
    tl.to(on, { opacity: 1, duration: 0.4 }, t);
    tl.to(off, { opacity: 0.55, duration: 0.4 }, t);
    const caja = { left: ed.txt.x - ed.cod.x - 8, width: WCH * CW + 16, top: ed["t" + a].y - ed.cod.y - 3, height: ed["b" + b].y - ed["t" + a].y + 6 };
    if (!cajaE) tl.set("#ec-box", caja, t), tl.to("#ec-box", { opacity: 1, duration: 0.3 }, t);
    else tl.to("#ec-box", { ...caja, duration: 0.4, ease: "power2.inOut" }, t);
    cajaE = true;
    M.clase(`#ec-l${lnAct}`, t, "ml"); M.off(`#ec-c${lnAct}`, t); M.off(`#st-l${lnAct}`, t);
    M.clase(`#ec-l${cab}`, t, "ml cur cl"); M.on(`#ec-c${cab}`, t, "inline-block"); M.on(`#st-l${cab}`, t, "inline");
    lnAct = cab;
  };
  // encuadre del editor: nunca sube de la pestaña (la barra de menú y la de título quedan fuera)
  const encE = (t, s, yc, d = 0.9, dy = 0) => {
    const techo = ed.tab.y - 4 + 540 / (SC * s);
    M.camL(CAM, t, s, LE, Math.max(yc - dy, techo), d);
  };
  const tOv = tX + 0.3;
  // plano completo (ya en 1.0 desde el clic en cerrar): un documento corto, en español
  // scroll del editor: si el bloque no cabe en la vista, su encabezado sube a la 4.ª fila
  const dyDe = (a, b) => (ed["b" + b].y > ed.vB.y - 20 ? ed["t" + a].y - ed.t1.y - 18 * 3 : 0);
  let dyAct = 0;
  const mira = (t, cab, a, b, zA, zB, d = 0.9) => {
    const dy = dyDe(a, b);
    if (dy !== dyAct) tl.to("#ec-code", { y: -dy, duration: d, ease: "power2.inOut" }, t);
    dyAct = dy;
    parte(t, cab, a, b);
    const filasB = Math.round((ed["b" + zB].y - ed["t" + a].y) / 18);
    let n = Math.max(22, filasB + 4);
    while (1080 / (SC * 18 * n) > ajustaE(a, zB, 2.4)) n++;
    const s = 1080 / (SC * 18 * n);
    const top = Math.max(ed["t" + a].y - dy - 18 * 2, ed.tab.y);
    M.camL(CAM, t, s, LE, top + 540 / (SC * s), d);
  };
  const tQ = tOv + 2.8;
  mira(tQ, 11, 11, 15, 11, 15);                                            // ## Quiénes somos
  const tV = tQ + 3.4;
  mira(tV, 17, 17, 26, 17, 26);                                            // ## Qué vendemos (tabla + precios en tarifas.md)
  const tC = tV + 4.2;
  mira(tC, 30, 30, 45, 30, 45);                                            // ## Cómo escribimos (estructura 1–7 y condiciones)
  const tRg = tC + 4.6;
  mira(tRg, 5, 5, 9, 5, 9, 1.0);                                           // ## Reglas, sostenido hasta el final
  const fin = tRg + 13.0;
  window.__beats07 = { tUp, tDown, tT1, tT2, tE, tW, tY, tRes, tR1, tR2, tR3, tR4, tCur, tClic, tX, tOv, tQ, tV, tC, tRg, fin,
    zooms: { u1: ajusta(s0.u1R.x, 1.85), in: sIn, res: sR, q: ajustaE(11, 15, 2.2), v: ajustaE(17, 26, 2.2), c: ajustaE(30, 45, 2.2), rg: ajustaE(5, 9, 2.2) }, dy: [dyDe(11, 15), dyDe(17, 26), dyDe(30, 45), dyDe(5, 9)] };
});
