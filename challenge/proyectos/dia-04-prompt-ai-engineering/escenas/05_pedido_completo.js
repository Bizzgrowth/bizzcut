// 05 · El pedido completo: se escribe el pedido (una pieza por línea) → subrayado por pieza con etiqueta + frase dorada →
// Enter → Read ×4 → preguntas reales de run1 (zoom sostenido a la 1 y la 2) → respuesta de run2 → Write con permiso →
// el archivo aparece en el explorador → resumen con la tabla de inversión (zoom) → cierre en el resumen completo, legible. Todo medido con M.medir.
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam";
  const $$ = (s) => [...document.querySelectorAll(s)];
  const CLAVES = ["rol", "ctx", "tar", "fmt", "lim", "oro"];
  const PL = CLAVES.map((k) => `#pl-${k}`);
  const RD = ["rd1", "rd2", "rd3", "rd4"];
  const RDS = [...RD.map((r) => `#${r}`), ...RD.map((r) => `#${r}-2`)];

  // ---------- medición por estados (el transcript crece y la terminal "hace scroll") ----------
  // estado(mapa, mostrar, ocultar, letras): muestra/oculta lo que haga falta, mide y lo deja todo como estaba
  const estado = (mapa, mostrar = [], ocultar = [], letras = []) => {
    const ocultos = ocultar.flatMap((s) => $$(s));
    const chars = letras.flatMap((s) => $$(s + " .c"));
    const r = M.medir({ ...mapa, fin: ["#flow", 0.5, 1], termB: ["#v-term", 0.5, 1], termT: ["#v-term", 0, 0], flowT: ["#flow", 0, 0], panT: ["#v-panel", 0, 0] }, {
      mostrar,
      antes: () => { ocultos.forEach((e) => (e.style.display = "none")); chars.forEach((c) => (c.style.display = "inline")); },
    });
    ocultos.forEach((e) => (e.style.display = ""));
    chars.forEach((c) => (c.style.display = ""));
    // scroll alineado a la rejilla: la línea que queda arriba empieza justo en el borde de la terminal (nada de media línea bajo las pestañas)
    const falta = r.fin.y - (r.termB.y - 6), off = (((r.flowT.y - r.termT.y) % 15) + 15) % 15;
    r.sobra = falta > 0 ? off + 15 * Math.ceil((falta - off) / 15 - 1e-6) : 0;
    return r;
  };
  const TW = CLAVES.map((k) => `#tw-${k}`);
  // ===== panel restaurado (editor arriba con notas_reunion.md, terminal abajo) =====
  // A · pedido escrito completo en la caja (etiquetas incluidas)
  const sA = estado({
    izq: ["#pl-rol", 0, 0.5], ft: ["#flow", 0, 0], inB: ["#t-in", 0, 1], plR: ["#pl-ctx", 1, 0.5],
    lbR: ["#lb-ctx", 1, 0.5], lbR2: ["#lb-fmt", 1, 0.5], panB: ["#v-panel", 0.5, 1], max: ["#p-max", 0.5, 0.5],
    l1: ["#en-l1", 0, 0], l18: ["#en-l18", 0, 0], edV: ["#en .ed-view", 0, 0],
  }, PL, ["#in-vacio"], TW);
  // la caja vacía y después de cada pieza escrita (para que la cámara acompañe el crecimiento de la caja)
  const inB = [estado({ b: ["#t-in", 0, 1] }).b.y,
    ...CLAVES.map((_, k) => estado({ b: ["#t-in", 0, 1] }, PL.slice(0, k + 1), ["#in-vacio"], TW.slice(0, k + 1)).b.y)];
  // A2 · recién enviado, aún con el panel restaurado
  const sA2 = estado({}, ["#u1", "#t-spin"]);
  // ===== panel maximizado (se mide así y luego se deja todo como estaba) =====
  const vEd = document.querySelector("#v .v-ed"), panel = document.querySelector("#v-panel");
  const edSt = vEd.getAttribute("style") || "", paSt = panel.getAttribute("style");
  vEd.style.display = "none"; panel.setAttribute("style", "flex:1");
  const L = sA.izq.x - 2;                                     // borde izquierdo del texto de la terminal
  const ajusta = (derecha, max) => Math.min(max, (1920 - 36 - 50) / ((derecha - L) * SC));   // zoom máximo sin cortar a la derecha
  // B · enviado: mensaje del usuario + Read ×4 + spinner
  const sB = estado({ u1: ["#u1", 0, 0], ib: ["#inw", 0, 1] }, ["#u1", ...RDS, "#t-spin"]);
  // C · las preguntas de Claude (caja vacía, sin spinner)
  const ANS = ["#u1", ...RDS, "#ans"];
  const sC = estado({
    q0: ["#q-0", 0, 0], qh: ["#q-h", 0, 1], q1: ["#q-1", 0, 0], q1c: ["#q-1c", 0, 1], q2: ["#q-2", 0, 0], q2b: ["#q-2", 0, 1],
    q3: ["#q-3", 0, 0], q4: ["#q-4", 0, 1], qR: ["#q-1", 1, 0.5], q1L: ["#q-1", 0, 0], ft: ["#flow", 0, 0],
  }, ANS);
  // D · se escribe la respuesta
  const sD = estado({ q3: ["#q-3", 0, 0], ib: ["#inw", 0, 1] }, [...ANS, "#in-resp"], ["#in-vacio"], ["#tw-resp"]);
  // E · enviada la respuesta: spinner
  const sE = estado({ u2: ["#u2", 0, 0], ib: ["#inw", 0, 1] }, [...ANS, "#u2", "#t-spin"]);
  // F · Write con el permiso abierto (sin spinner ni caja)
  const sF = estado({ w1: ["#wr-1", 0, 0], perm: ["#perm", 0, 0.5], permB: ["#perm", 0, 1] }, [...ANS, "#u2", "#g-wr", "#perm"], ["#inw"]);
  // G · escrito: Wrote 255 lines + spinner + archivo en el explorador
  const sG = estado({ w1: ["#wr-1", 0, 0], ib: ["#inw", 0, 1], pc: ["#x-pc .ex-n", 0.5, 0.5], pd: ["#x-pd", 0, 0] },
    [...ANS, "#u2", "#g-wr", "#wr-2", "#t-spin", "#x-pd", "#x-pc"]);
  // H · resumen con la tabla
  const sH = estado({
    r0: ["#r-0", 0, 0], r1: ["#r-1", 0, 1], r0R: ["#r-0", 1, 0.5], tb: ["#tb", 0, 0.5], tbT: ["#tb", 0, 0], tbB: ["#tb", 0, 1],
    tbR: ["#tb .cct", 1, 0.5], r2: ["#r-2", 0, 0], r4: ["#r-4", 0, 1],
  }, [...ANS, "#u2", "#g-wr", "#wr-2", "#res"]);
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  const scroll = (s, t) => tl.set("#flow", { y: -s.sobra }, t);
  const R100 = sC.qR.x;                                       // borde derecho de las líneas de 100 columnas

  // ---------- encuadre: bloque centrado, el mayor zoom que cabe a lo ancho, bordes siempre entre dos líneas ----------
  // Todo el transcript va sobre una rejilla de 15 px que empieza en el borde de #flow: el alto visible es un múltiplo de 15
  // y el borde de arriba cae en una línea de la rejilla, así que nunca queda media línea en un borde. top/bot en coordenadas
  // de pantalla de un estado (sin scroll); st = ese estado (su scroll).
  const LH = 15, SH = 864;
  const plano = (t, top, bot, derecha, st, d = 0.9, smax = 2.3) => {
    const sob = st.sobra;
    top -= sob; bot -= sob;
    const y0 = st.flowT.y - sob;
    const arriba = (y) => y0 + Math.floor((y - y0) / LH + 1e-6) * LH;
    const abajo = (y) => y0 + Math.ceil((y - y0) / LH - 1e-6) * LH;
    const sW = ajusta(derecha, smax);
    const minVh = 1080 / (SC * sW);
    let vh = Math.ceil(Math.max(bot - top + 2 * LH, minVh) / LH - 1e-6) * LH;
    let ft = arriba(top - (vh - (bot - top)) / 2);
    const b0 = y0 + LH, b1 = y0 + 4 * LH;                                                 // banner (el Clawd ocupa 3 líneas): no se parte
    if (ft > b0 && ft < b1) ft = b1 <= top ? b1 : b0;
    if (ft + vh > SH) { ft = arriba(SH - vh); vh = SH - ft; }                             // pegado abajo: se sube sin abrir el plano
    if (ft < st.termT.y) {                                                                // arriba: el borde va justo sobre las pestañas del panel
      ft = st.panT.y;
      vh = abajo(Math.max(bot + LH, ft + minVh)) - ft;
    }
    M.camL(CAM, t, 1080 / (SC * vh), L, ft + vh / 2, d);
  };

  // ---------- 0 · plano general → caja del prompt ----------
  M.ocultar("#cur", 0);
  // Plano de escritura: arriba las notas de la reunión (editor), abajo la caja del prompt; el borde de abajo sigue a la caja
  // mientras crece y el de arriba cae siempre entre dos filas del editor (18 px) → cuadro lleno y nada cortado.
  const sP = ajusta(Math.max(sA.lbR.x, sA.lbR2.x), 2.1);      // mismo zoom para escribir y para las etiquetas
  const vhP = 1080 / (SC * sP);
  const topFin = sA.panB.y - vhP;                             // plano final: borde de abajo en el fondo del panel
  tl.set("#en-code", { y: Math.min(0, topFin - sA.l18.y) }, 0);   // "## Lo que quieren" arranca justo en el borde de arriba
  const planoP = (t, k, d) => {                               // k: índice en inB (0 = caja vacía)
    const j = Math.max(0, Math.floor((topFin + vhP - inB[k] - 6) / 18));
    M.camL(CAM, t, sP, L, topFin - 18 * j + vhP / 2, d);
  };
  planoP(0.6, 0, 1.0);

  // ---------- 1 · se escribe el pedido completo, una pieza por línea (Shift+Enter entre piezas) ----------
  const PASO = { rol: 0.034, ctx: 0.022, tar: 0.014, fmt: 0.014, lim: 0.014, oro: 0.026 };
  let t = 1.7;
  M.off("#in-vacio", t);
  CLAVES.forEach((k, i) => {
    if (inB[i + 1] > inB[i] + 1) planoP(t, i + 1, 0.7);       // la caja crece: la cámara baja una o dos líneas
    M.on(`#pl-${k}`, t);
    M.on(`#ck-${k}`, t, "inline-block");
    const f = M.type(`#tw-${k}`, t + 0.05, PASO[k]);
    if (i < CLAVES.length - 1) { M.off(`#ck-${k}`, f + 0.2); t = f + 0.25; } else t = f;
  });
  const tFinPedido = t;

  // ---------- 2 · cada pieza se subraya con su color y su etiqueta; la última frase, en dorado ----------
  const tA = tFinPedido + 0.8;
  const GAP = 2.4;
  ["rol", "ctx", "tar", "fmt", "lim"].forEach((k, i) => {
    const ti = tA + i * GAP;
    tl.fromTo(`#pz-${k}`, { "--p": 0 }, { "--p": 100, duration: k === "ctx" || k === "fmt" || k === "lim" ? 0.9 : 0.6, ease: "power2.inOut" }, ti);
    M.pop(`#lb-${k}`, ti + 0.15, 0.3);
  });
  const tOro = tA + 5 * GAP + 0.2;
  tl.fromTo("#pz-oro", { "--p": 0 }, { "--p": 100, duration: 0.8, ease: "power2.inOut" }, tOro + 0.3);
  M.clase("#pz-oro", tOro + 0.3, "pz pz-oro b");
  M.sonido(tOro + 0.35, "pop", { db: -4 });
  const tE1 = tOro + 6.0;

  // ---------- 3 · Enter → spinner → lee los cuatro archivos ----------
  M.enter(tE1);
  M.off(PL, tE1);
  M.on("#in-vacio", tE1);
  M.on("#u1", tE1);
  M.on("#t-spin", tE1);
  scroll(sA2, tE1);
  // clic real en "Maximize Panel Size" (medido) → el panel ocupa todo y la terminal sigue como antes
  const sClic = Math.min(1.4, (1920 - 36 - 40) / ((sA.max.x + 20 - sA.l1.x) * SC));   // del borde del editor al botón, sin cortar
  M.camL(CAM, tE1 + 0.15, sClic, sA.l1.x, sA.max.y + 120, 0.7);
  M.curIn("cur", tE1 + 0.35, { x: sA.max.x - 380, y: sA.max.y + 260 });
  M.curTo("cur", tE1 + 0.55, sA.max, 0.6);
  const tMax = tE1 + 1.35;
  M.clic("cur", tMax);
  tl.set("#v .v-ed", { display: "none" }, tMax + 0.05);
  tl.set("#v-panel", { attr: { style: "flex:1" } }, tMax + 0.05);
  M.off("#p-max", tMax + 0.05); M.on("#p-min", tMax + 0.05, "inline-flex");
  scroll(sB, tMax + 0.05);
  M.fout("#cur", tMax + 0.35, 0.3);
  plano(tMax + 0.25, sB.u1.y, sB.ib.y, R100, sB);
  const tRd = tMax + 0.7;
  RD.forEach((r, i) => {
    const ti = tRd + i * 0.5;
    M.lineas([`#${r}`], ti);
    M.clase(`#${r}-d`, ti + 0.35, "dot ok");
    M.on(`#${r}-2`, ti + 0.35);
  });
  M.off("#sp-a", tRd + 0.4); M.on("#sp-b", tRd + 0.4, "inline");
  const tAns = tRd + 3.4;
  M.spin("sp", tE1, tAns);

  // ---------- 4 · las preguntas de Claude (zoom sostenido a la 1 y a la 2) ----------
  M.off("#t-spin", tAns);
  M.respuesta("#ans", tAns);
  scroll(sC, tAns);
  plano(tAns + 0.1, sC.q0.y, sC.q1c.y, R100, sC);                         // "Leí los cuatro archivos…" + Lo que me bloquea + la 1
  const tQ1 = tAns + 2.8;
  plano(tQ1, sC.q1.y, sC.q1c.y, R100, sC);                                 // 1 · la web y las reservas (a, b, c)
  // foco: recuadro suave alrededor de la pregunta (borde 2 px + fondo al 8 %) y lo demás al 55 %
  const foco = document.querySelector("#foco");
  const caja = (a, b) => ({ top: a - sC.ft.y - 4, height: b - a + 8 });
  Object.assign(foco.style, { left: `${sC.q1L.x - sC.ft.x + 1}px`, width: `${sC.qR.x - sC.q1L.x + 8}px` });
  const c1 = caja(sC.q1.y, sC.q1c.y), c2 = caja(sC.q2.y, sC.q2b.y);
  tl.set("#foco", { top: c1.top, height: c1.height }, 0);
  const RESTO = ["#u1", ...RD.map((r) => `#${r}`), "#q-0", "#q-h", "#q-3", "#q-4", "#inw"];
  const Q1 = ["#q-1", "#q-1a", "#q-1b", "#q-1c"];
  tl.to("#foco", { opacity: 1, duration: 0.35 }, tQ1 + 0.3);
  tl.to([...RESTO, "#q-2"], { opacity: 0.55, duration: 0.4 }, tQ1 + 0.3);
  const tQ2 = tQ1 + 5.4;
  plano(tQ2, sC.q2.y, sC.q2b.y, R100, sC);                                 // 2 · hosting y dominio
  tl.to("#foco", { top: c2.top, height: c2.height, duration: 0.5, ease: "power2.inOut" }, tQ2 + 0.1);
  tl.to(Q1, { opacity: 0.55, duration: 0.4 }, tQ2 + 0.2);
  tl.to("#q-2", { opacity: 1, duration: 0.4 }, tQ2 + 0.2);
  const tQ3 = tQ2 + 4.4;
  tl.to("#foco", { opacity: 0, duration: 0.3 }, tQ3);
  tl.to([...RESTO, ...Q1], { opacity: 1, duration: 0.4 }, tQ3);
  plano(tQ3, sC.q3.y, sC.q4.y, R100, sC);                                  // 3 · marca + "Con las respuestas a 1, 2 y 3…"

  // ---------- 5 · la respuesta en una línea ----------
  const tR = tQ3 + 3.2;
  M.off("#in-vacio", tR);
  M.on("#in-resp", tR);
  scroll(sD, tR);
  plano(tR, sD.q3.y, sD.ib.y, R100, sD, 0.8);
  const fR = M.type("#tw-resp", tR + 0.5, 0.026);
  const tE2 = fR + 0.5;
  M.enter(tE2);
  M.off("#in-resp", tE2);
  M.on("#in-vacio", tE2);
  M.on("#u2", tE2);
  M.on("#t-spin", tE2);
  M.off("#sp-b", tE2); M.on("#sp-c", tE2, "inline");
  scroll(sE, tE2);
  plano(tE2 + 0.1, sE.u2.y, sE.ib.y, R100, sE, 0.8);

  // ---------- 6 · Write con permiso → Wrote 255 lines → el archivo aparece en el explorador ----------
  const tW = tE2 + 2.6;
  M.spin("sp", tE2, tW);
  M.lineas(["#g-wr"], tW);
  M.off(["#inw", "#t-spin"], tW);
  M.dialogo("#perm", tW + 0.05);
  M.on("#perm", tW + 0.05);
  scroll(sF, tW);
  plano(tW + 0.05, sF.w1.y, sF.permB.y, R100, sF, 0.8);
  const tY = tW + 2.0;
  M.enter(tY);
  M.permiso("#perm", tY);
  M.on("#wr-2", tY);
  M.clase("#wr-d", tY, "dot ok");
  M.on("#inw", tY);
  M.on("#t-spin", tY);
  scroll(sG, tY);
  M.on("#x-pd", tY + 0.15, "flex"); M.on("#x-pc", tY + 0.15, "flex");
  M.archivo("#x-pd", tY + 0.15); M.fin("#x-pc", tY + 0.15, 0.2);
  M.camL(CAM, tY + 0.3, 1.7, sG.pd.x - 16, sG.pc.y + 20, 0.8);              // propuestas/propuesta_casa_marea.html (explorador entero a la izquierda)
  plano(tY + 2.4, sG.w1.y, sG.ib.y, R100, sG, 0.7);   // "Wrote 255 lines" ~2,5 s a la vista
  const tRes = tY + 5.4;
  M.spin("sp", tY, tRes);

  // ---------- 7 · resumen real con la tabla de inversión ----------
  M.off("#t-spin", tRes);
  M.respuesta("#res", tRes);
  scroll(sH, tRes);
  plano(tRes + 0.1, sH.r0.y, sH.r1.y, R100, sH);
  const tT = tRes + 3.6;
  plano(tT, sH.tbT.y, sH.tbB.y, sH.tbR.x, sH, 1.0, 2.4);            // tabla: pago único, mensual, opcional
  M.exito(tT + 0.6);
  const tB = tT + 5.4;
  plano(tB, sH.r2.y, sH.r4.y, R100, sH);   // cómo quedaron sus decisiones
  const tFin = tB + 3.4;
  plano(tFin, sH.r0.y, sH.r4.y, R100, sH, 1.0);                           // cierre legible: el resumen completo con la tabla
  window.__dur05 = tFin + 1.0 + 3.2;
  window.__tiempos05 = { tFinPedido, tA, tOro, tE1, tMax, tRd, tAns, tQ1, tQ2, tQ3, tR, tE2, tW, tY, tRes, tT, tB, tFin };
});
