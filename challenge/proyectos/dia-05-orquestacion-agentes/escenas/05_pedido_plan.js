// 05 · El pedido al orquestador: se escribe el pedido (una idea por línea) → marcas (carpetas · a la vez · plan antes · revisor)
// → Enter → Maximize Panel Size → lecturas → el plan real de run1 (tabla sostenida, fase 2, reglas de entrada) → "Dale.".
// Todo punto de cámara y cursor sale de M.medir.
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam";
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const LH = 15, VH = 864, CW = 12 * 0.6021;
  const PL = [1, 2, 3, 4, 5].map((k) => `#pl-${k}`);
  const TW = (k) => $$(`#pl-${k} .tw`).map((e) => `#${e.id}`);
  const TWALL = [1, 2, 3, 4, 5].flatMap(TW);
  const RD = ["rd1", "rd2", "rd3"];
  const RDS = [...RD.map((r) => `#${r}`), ...RD.map((r) => `#${r}-2`)];

  // ---------- medición por estados (el transcript crece; la terminal "hace scroll" moviendo #flow) ----------
  const cajas = () => {
    const scr = $("#v-term").closest(".screen").getBoundingClientRect();
    const out = [];
    const caja = (el, n = 1) => {
      const r = el.getBoundingClientRect();
      if (!r.height) return;
      const t = (r.top - scr.top) / SC, h = r.height / SC;
      for (let k = 0; k < n; k++) out.push([t + (k * h) / n, t + ((k + 1) * h) / n]);
    };
    $$("#v-term .tr").forEach((el) => {
      if (el.querySelector(".tr")) return;
      if (!el.textContent.trim()) return;
      caja(el, Math.max(1, Math.round(el.getBoundingClientRect().height / SC / LH)));
    });
    ["#v-panel .p-h", "#v .v-title"].forEach((q) => caja($(q)));
    const b = $("#ban"); if (b && b.offsetParent) caja(b);
    return out;
  };
  let lineas = [];
  const estado = (mapa, mostrar = [], ocultar = [], letras = []) => {
    const ocultos = ocultar.flatMap((s) => $$(s));
    const chars = letras.flatMap((s) => $$(s + " .c"));
    const r = M.medir({ ...mapa, fin: ["#flow", 0.5, 1], termB: ["#v-term", 0.5, 1], termT: ["#v-term", 0, 0], fl: ["#flow", 0, 0] }, {
      mostrar,
      antes: () => { ocultos.forEach((e) => (e.style.display = "none")); chars.forEach((c) => (c.style.display = "inline")); lineas = cajas(); },
    });
    ocultos.forEach((e) => (e.style.display = ""));
    chars.forEach((c) => (c.style.display = ""));
    // scroll alineado a la rejilla de 15 px: la línea de arriba de la terminal queda entera (nada de media línea bajo las pestañas)
    const falta = r.fin.y - (r.termB.y - 6), off = (((r.fl.y - r.termT.y) % LH) + LH) % LH;
    r.sobra = falta > 0 ? off + LH * Math.ceil((falta - off) / LH - 1e-6) : 0;
    r.lines = lineas;
    r.rem = (r.termB.y - r.termT.y) % LH;                          // franja de abajo que se recorta: la última línea visible queda entera
    return r;
  };
  const scroll = (s, t) => tl.set("#flow", { y: -s.sobra }, t);

  // ===== panel restaurado: brief arriba, Claude Code abajo =====
  const sA = estado({
    izq: ["#pl-1", 0, 0.5], panB: ["#v-panel", 0.5, 1], max: ["#p-max", 0.5, 0.5], lbR: ["#lb-car", 1, 0.5], lbR2: ["#lb-oro", 1, 0.5],
    l1: ["#br-l1", 0, 0], edV: ["#br .ed-view", 0, 0], edB: ["#br .ed-view", 0, 1], main: ["#v .v-main", 0, 0],
  }, PL, ["#in-vacio"], TWALL);
  const inB = [estado({ b: ["#t-in", 0, 1] }).b.y,
    ...[1, 2, 3, 4, 5].map((k) => estado({ b: ["#t-in", 0, 1] }, PL.slice(0, k), ["#in-vacio"], [1, 2, 3, 4, 5].slice(0, k).flatMap(TW)).b.y)];
  const sA2 = estado({}, ["#u1", "#t-spin"]);
  const L = sA.izq.x - 2;                                          // borde izquierdo del texto de la terminal
  const ajusta = (derecha, max) => Math.min(max, (1920 - 36 - 50) / ((derecha - L) * SC));
  // ===== panel maximizado =====
  const vEd = $("#v .v-ed"), panel = $("#v-panel");
  const edSt = vEd.getAttribute("style") || "", paSt = panel.getAttribute("style");
  vEd.style.display = "none"; panel.setAttribute("style", "flex:1");
  const sB = estado({ u1: ["#u1", 0, 0], spin: ["#t-spin", 0, 1], tt: ["#v .v-title", 0.5, 1] }, ["#u1", ...RDS, "#t-spin"]);
  const ANS = ["#u1", ...RDS, "#plan"];
  const mp = { p0: ["#p-0", 0, 0], f1B: ["#p-f1", 0, 1], tbT: ["#p-tb", 0, 0], tbB: ["#p-tb", 0, 1], f2: ["#p-f2", 0, 0], f2B: ["#p-f2", 0, 1],
               lh: ["#p-lh", 0, 0], r5B: ["#p-r5", 0, 1], q: ["#p-q", 0, 0], idea: ["#p-idea", 0, 0], liB: ["#p-li", 0, 1] };
  ["cab", "f0", "f1", "f2"].forEach((f) => { mp["tb" + f + "T"] = [`#p-tb-${f}`, 0, 0]; mp["tb" + f + "B"] = [`#p-tb-${f}`, 0, 1]; });
  const sC = estado(mp, ANS);
  const sD = estado({ lh: ["#p-lh", 0, 0], ib: ["#inw", 0, 1] }, [...ANS, "#in-dale"], ["#in-vacio"], ["#tw-dale"]);
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  const TOPMIN = sB.tt.y;
  const R100 = L + 100 * CW;                                       // borde derecho de las líneas de 100 columnas

  // marco(t, estado, zoom, arriba, abajo): plano sostenido; si cabe, centrado; ningún borde corta una línea (como el Día 4)
  const marco = (t, st, s, top, bot, d = 0.9, ancla = false) => {
    const ls = st.lines.map(([a, b]) => [a - st.sobra, b - st.sobra]);
    top -= st.sobra; bot -= st.sobra;
    let Hh = VH / s;
    let vt = !ancla && bot - top + 36 <= Hh ? (top + bot) / 2 - Hh / 2 : top - 14;
    for (let k = 0; k < 8; k++) {
      vt = Math.max(TOPMIN, Math.min(VH - Hh, vt));
      const cT = ls.find(([a, b]) => a < vt - 0.5 && b > vt + 0.5);
      if (cT) { vt = cT[0]; continue; }                             // el borde sube justo al tope de esa línea
      const cB = ls.find(([a, b]) => a < vt + Hh - 0.5 && b > vt + Hh + 0.5);
      if (cB) { Hh = cB[1] - vt; if (vt + Hh > VH) vt = VH - Hh; continue; }   // abre el plano hasta el final de esa línea
      break;
    }
    // aire: si arriba o abajo del borde hay una línea en blanco, el borde se aparta 6 px (ninguna letra pegada al borde)
    const libre = (y) => !ls.some(([a, b]) => a < y - 0.5 && b > y + 0.5);
    if (libre(vt + Hh + 6) && vt + Hh + 6 <= VH) Hh += 6;
    if (libre(vt - 6) && vt - 6 >= TOPMIN) { vt -= 6; Hh += 6; }
    M.camL(CAM, t, VH / Hh, L, vt + Hh / 2, d);
  };

  // ---------- 0 · plano de escritura: el brief arriba (filas enteras), la caja del prompt abajo ----------
  M.ocultar("#cur", 0);
  tl.set("#v-term", { clipPath: `inset(0 0 ${sA.rem}px 0)` }, 0);
  // alto del plano = panel + un número entero de filas del editor; el editor se desplaza para que una fila termine justo en
  // el borde del panel: así ni el borde de arriba del plano ni el borde de abajo del editor cortan una fila
  const sP0 = ajusta(Math.max(sA.lbR.x, sA.lbR2.x) + 8, 2.0);
  const nF = Math.ceil((1080 / (SC * sP0) - (sA.panB.y - sA.edB.y)) / 18);
  const vhP = sA.panB.y - sA.edB.y + 18 * nF, sP = 1080 / (SC * vhP);
  const topFin = sA.edB.y - 18 * nF;
  tl.set("#br-code", { y: Math.min(0, sA.edB.y - (sA.l1.y + 18 * Math.ceil((sA.edB.y - sA.l1.y) / 18))) }, 0);
  const planoP = (t, k, d) => {
    const j = Math.max(0, Math.floor((topFin + vhP - inB[k] - 6) / 18));
    M.camL(CAM, t, sP, L, topFin - 18 * j + vhP / 2, d);
  };
  planoP(0.5, 0, 1.0);

  // ---------- 1 · se escribe el pedido, una idea por línea (Shift+Enter entre líneas) ----------
  const PASO = { 1: 0.05, 2: 0.05, 3: 0.046, 4: 0.06, 5: 0.046 };
  let t = 2.4;
  M.off("#in-vacio", t);
  [1, 2, 3, 4, 5].forEach((k) => {
    if (inB[k] > inB[k - 1] + 1) planoP(t, k, 0.7);
    M.on(`#pl-${k}`, t);
    M.on(`#ck-${k}`, t, "inline-block");
    let f = t + 0.05;
    TW(k).forEach((s) => { f = M.type(s, f, PASO[k]); });
    if (k < 5) { M.off(`#ck-${k}`, f + 0.25); t = f + 0.35; } else t = f;
  });
  const tFin = t;                                                  // ≈ 32

  // ---------- 2 · las tres cosas: cada tarea con su carpeta → a la vez → el plan antes; y el revisor ----------
  const marca = (sels, t0, d = 0.6) => tl.fromTo(sels, { "--p": 0 }, { "--p": 100, duration: d, ease: "power2.inOut", stagger: 0.25 }, t0);
  const tCar = tFin + 1.2;
  marca(["#mk-3t1", "#mk-3c1"], tCar, 0.7);
  marca(["#mk-3t2", "#mk-3c2"], tCar + 1.1, 0.7);
  marca(["#mk-3t3", "#mk-3c3"], tCar + 2.2, 0.7);
  M.pop("#lb-car", tCar + 0.4, 0.3);
  const tVez = tCar + 6.2;
  marca(["#mk-3v"], tVez, 0.6);
  M.pop("#lb-vez", tVez + 0.2, 0.3);
  const tOro = tVez + 5.6;
  marca(["#mk-4"], tOro, 0.9);
  M.clase("#mk-4", tOro, "pz pz-oro b");
  M.pop("#lb-oro", tOro + 0.3, 0.3);
  M.sonido(tOro + 0.35, "pop", { db: -4 });
  const tRev = tOro + 5.0;
  marca(["#mk-5r"], tRev, 0.7);
  M.pop("#lb-rev", tRev + 0.25, 0.3);
  const tE = tRev + 3.4;                                           // ≈ 53

  // ---------- 3 · Enter → clic real en "Maximize Panel Size" → lecturas ----------
  M.enter(tE);
  M.off(PL, tE);
  M.on("#in-vacio", tE);
  M.on(["#u1", "#t-spin"], tE);
  scroll(sA2, tE);
  const sClic = Math.min(1.4, (1920 - 36 - 40) / ((sA.max.x + 20 - sA.main.x) * SC));
  const hC = 1080 / (SC * sClic);
  const topDes = Math.min(sA.max.y + 120 - hC / 2, VH - hC);        // sin pasar del borde de abajo de la pantalla
  const topC = sA.edB.y - 18 * Math.ceil((sA.edB.y - topDes) / 18);  // el borde de arriba, entre dos filas del editor
  M.camL(CAM, tE + 0.15, sClic, sA.main.x + 4, topC + hC / 2, 0.7);
  M.curIn("cur", tE + 0.35, { x: sA.max.x - 380, y: sA.max.y + 260 });
  M.curTo("cur", tE + 0.55, sA.max, 0.6);
  const tMax = tE + 1.35;
  M.clic("cur", tMax);
  tl.set("#v .v-ed", { display: "none" }, tMax + 0.05);
  tl.set("#v-panel", { attr: { style: "flex:1" } }, tMax + 0.05);
  M.off("#p-max", tMax + 0.05); M.on("#p-min", tMax + 0.05, "inline-flex");
  tl.set("#v-term", { clipPath: `inset(0 0 ${sC.rem}px 0)` }, tMax + 0.05);
  M.clase("#x-br", tMax + 0.05, "ex-r f0");
  scroll(sB, tMax + 0.05);
  M.fout("#cur", tMax + 0.35, 0.3);
  marco(tMax + 0.25, sB, ajusta(R100, 2.0), sB.u1.y, sB.spin.y, 0.9);
  const tRd = tMax + 0.8;
  RD.forEach((r, i) => {
    const ti = tRd + i * 0.6;
    M.lineas([`#${r}`], ti);
    M.clase(`#${r}-d`, ti + 0.4, "dot ok");
    M.on(`#${r}-2`, ti + 0.4);
  });
  M.off("#sp-a", tRd + 0.3); M.on("#sp-b", tRd + 0.3, "inline");
  M.off("#sp-b", tRd + 2.0); M.on("#sp-c", tRd + 2.0, "inline");
  const tP = tRd + 3.6;                                            // ≈ 59
  M.spin("sp", tE, tP);

  // ---------- 4 · el plan: intro → tabla (recuadro fila por fila) → fase 2 → reglas de entrada ----------
  M.off("#t-spin", tP);
  M.respuesta("#plan", tP);
  // el plan es más alto que la terminal: se lee desplazando la terminal (como con el trackpad), siempre sobre la rejilla
  const offC = sC.sobra % LH;
  let sobAct = 0;
  const vista = (st, top, bot) => {
    const lo = bot - (st.termB.y - 6), hi = top - st.termT.y - LH;
    let sob = Math.min(Math.max((top + bot) / 2 - (st.termT.y + st.termB.y) / 2, lo), hi);   // el bloque, al centro de la terminal
    sob = offC + LH * Math.round((sob - offC) / LH);
    while (sob < lo - 0.5) sob += LH;
    return Math.max(offC, Math.min(st.sobra, sob));
  };
  const ver = (st, top, bot, t, d) => {
    const sob = vista(st, top, bot);
    if (d) tl.to("#flow", { y: -sob, duration: d, ease: "power2.inOut" }, t); else tl.set("#flow", { y: -sob }, t);
    sobAct = sob;
    return { ...st, sobra: sob };
  };
  const fx = sC.fl.x;
  const caja = (top, bot, ancho) => ({ left: L - fx - 6, width: ancho * CW + 12, top: top - sC.fl.y - 2, height: bot - top + 4 });
  let cajaOn = false;
  const focoBox = (c, t, cls = "fbox") => {
    M.clase("#fbox", t, cls);
    if (!cajaOn) { tl.set("#fbox", c, t); tl.to("#fbox", { opacity: 1, duration: 0.35 }, t); }
    else tl.to("#fbox", { ...c, opacity: 1, duration: 0.45, ease: "power2.inOut" }, t);
    cajaOn = true;
  };
  const sinBox = (t) => { tl.to("#fbox", { opacity: 0, duration: 0.3 }, t); cajaOn = false; };
  const vI = ver(sC, sC.p0.y, sC.f1B.y + 6 * LH, tP, 0);
  marco(tP + 0.1, vI, ajusta(R100, 2.0), sC.p0.y, sC.f1B.y, 0.9);         // "Ya leí los dos documentos… no lanzo nada…" + Plan + Fase 1
  const tTb = tP + 3.2;
  const anchoTb = $("#p-tb .tr").textContent.replace(/\s+$/, "").length - 2;
  const vT = ver(sC, sC.tbT.y, sC.tbB.y, tTb, 1.0);
  marco(tTb, vT, ajusta(L + (anchoTb + 2) * CW + 8, 2.1), sC.tbT.y, sC.tbB.y, 1.0);   // la tabla entera, sostenida
  ["f0", "f1", "f2"].forEach((f, i) => focoBox({ ...caja(sC["tb" + f + "T"].y, sC["tb" + f + "B"].y, anchoTb + 2), left: L - fx + 2 * CW - 4, width: anchoTb * CW + 8 },
    tTb + 1.4 + i * 2.2));
  const tF2 = tTb + 8.4;                                           // ≈ 70.6
  sinBox(tF2);
  const vF = ver(sC, sC.f2.y, sC.f2B.y, tF2, 0.9);
  marco(tF2, vF, ajusta(R100, 2.0), sC.f2.y, sC.f2B.y, 0.9);              // Fase 2: revisor
  const tRg = tF2 + 3.4;
  const vR = ver(sC, sC.lh.y, sC.r5B.y, tRg, 0.9);
  marco(tRg, vR, ajusta(R100, 2.0), sC.lh.y, sC.r5B.y, 0.9);              // lo que les voy a indicar de entrada: la idea + 5 reglas
  tl.fromTo("#p-idea", { "--p": 0 }, { "--p": 100, duration: 1.0, ease: "power2.inOut" }, tRg + 1.0);

  // ---------- 5 · "¿Lo lanzo así?" → se escribe "Dale." ----------
  const tQ = tRg + 6.4;                                            // ≈ 80.4
  M.off("#in-vacio", tQ); M.on("#in-dale", tQ);
  tl.to("#flow", { y: -sD.sobra, duration: 0.5, ease: "power2.out" }, tQ);
  marco(tQ, sD, ajusta(R100, 2.0), sD.lh.y, sD.ib.y, 0.9);
  const fD = M.type("#tw-dale", tQ + 0.9, 0.12);
  window.__t05 = { tFin, tCar, tVez, tOro, tRev, tE, tMax, tRd, tP, tTb, tF2, tRg, tQ, fD, fin: fD + 3 };
});
