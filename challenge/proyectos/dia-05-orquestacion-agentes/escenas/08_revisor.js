// 08 · El revisor: Toggle Panel → Maximize → Done del revisor → informe (recuadro ámbar en el 2) → comparación con dos recortes
// grandes → la corrección en una línea → Update ×4 → segunda revisión → "dicen lo mismo" (marca verde) → el brief con las
// líneas nuevas. Todo punto de cámara y cursor sale de M.medir.
Motor.iniciar("escena", (M) => {
  const { tl, SC } = M;
  const CAM = "cam", CUR = "cur";
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const LH = 15, VH = 864, CW = 12 * 0.6021;

  // ---------- medición por estados (igual que 05/06) ----------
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
    return out;
  };
  const estado = (mapa, mostrar = [], ocultar = [], letras = [], antes = null) => {
    const ocultos = ocultar.flatMap((s) => $$(s));
    const chars = letras.flatMap((s) => $$(s + " .c"));
    let lineas = [];
    const r = M.medir({ ...mapa, fin: ["#flow", 0.5, 1], termB: ["#v-term", 0.5, 1], termT: ["#v-term", 0, 0], fl: ["#flow", 0, 0],
                        tt: ["#v .v-title", 0.5, 1] }, {
      mostrar, antes: () => { if (antes) antes(); ocultos.forEach((e) => (e.style.display = "none")); chars.forEach((c) => (c.style.display = "inline")); lineas = cajas(); },
    });
    ocultos.forEach((e) => (e.style.display = ""));
    chars.forEach((c) => (c.style.display = ""));
    const falta = r.fin.y - (r.termB.y - 6), off = (((r.fl.y - r.termT.y) % LH) + LH) % LH;
    r.sobra = falta > 0 ? off + LH * Math.ceil((falta - off) / LH - 1e-6) : 0;
    r.lines = lineas;
    r.rem = (r.termB.y - r.termT.y) % LH;
    return r;
  };
  const vEd = $("#v .v-ed"), panel = $("#v-panel");
  const edSt = vEd.getAttribute("style") || "", paSt = panel.getAttribute("style");
  // panel cerrado (inicio): el botón Toggle Panel y la vista previa de la guía
  const p0 = M.medir({ tg: ["#tg-off", 0.5, 0.5], ed: ["#pv-gu", 0, 0], edB: ["#pv-gu", 0, 1], br: ["#x-br .ex-n", 0.3, 0.5] });
  // panel restaurado (al abrirlo)
  const rest = () => { panel.setAttribute("style", "height:316px"); };
  const sRest = estado({ max: ["#p-max", 0.5, 0.5] }, [], [], [], rest);
  // brief abierto con el panel restaurado (remate)
  const N = 29;
  const mb = { code: ["#brf-code", 0, 0], txt: ["#brf-l1 .t", 0, 0], edT: ["#brf .ed-view", 0, 0], edB2: ["#brf .ed-view", 0, 1] };
  for (let n = 1; n <= N; n++) { mb["a" + n] = [`#brf-l${n}`, 0, 0]; mb["b" + n] = [`#brf-l${n}`, 0, 1]; }
  const pb = M.medir(mb, { mostrar: ["#w-br"], antes: rest });
  panel.setAttribute("style", paSt);
  // panel maximizado
  const maxi = () => { vEd.style.display = "none"; panel.setAttribute("style", "flex:1"); };
  const REVOK = ["#ag-r-ok"];
  const s0 = estado({ r1: ["#ag-r-1", 0, 0], spin: ["#t-spin", 0, 1] }, [], [], [], maxi);
  const INF = ["#inf"];
  const mI = { i0: ["#i-0", 0, 0], i4: ["#i-4", 0, 1], ih: ["#i-h", 0, 0], i2: ["#i-2", 0, 0], i2B: ["#i-2", 0, 1], iq: ["#i-q", 0, 1], ib: ["#inw", 0, 1] };
  const sI = estado(mI, INF, ["#t-spin", "#ag-r-s0"], [], maxi);
  const sT = estado({ dh: ["#i-dh", 0, 0], ib: ["#inw", 0, 1] }, [...INF, "#in-corr"], ["#t-spin", "#in-vacio", "#ag-r-s0"], ["#tw-corr"], maxi);
  const EDV = ["up1", "up2", "up3", "up4"].flatMap((u) => [`#${u}`, `#${u}-2`]);
  const sU = estado({ u3: ["#u3", 0, 0], spin: ["#t-spin", 0, 1] }, [...INF, "#u3", ...EDV], ["#ag-r-s0"], [], maxi);
  const sR = estado({ u3: ["#u3", 0, 0], spin: ["#t-spin", 0, 1], r2: ["#ag-r2-1", 0, 0] },
    [...INF, "#u3", ...EDV, "#ag-r2", "#t-corr"], ["#ag-r-s0", "#ag-r2-s0"], [], maxi);
  const sF = estado({ f0: ["#f3-0", 0, 0], f0B: ["#f3-0", 0, 1], fq: ["#f3-q", 0, 1], r2: ["#ag-r2-1", 0, 0], fl0: ["#flow", 0, 0],
                      ok: ["#f3-ok", 0, 0] },
    [...INF, "#u3", ...EDV, "#ag-r2", "#t-corr", "#fin3"], ["#ag-r-s0", "#ag-r2-s0", "#t-spin"], [], maxi);
  vEd.setAttribute("style", edSt); panel.setAttribute("style", paSt);
  const L = s0.fl.x;
  const TOPMIN = s0.tt.y;
  const ajusta = (derecha, max) => Math.min(max, (1920 - 36 - 50) / ((derecha - L) * SC));
  const R100 = L + 100 * CW;
  const marco = (t, st, s, top, bot, d = 0.9) => {
    const ls = st.lines.map(([a, b]) => [a - st.sobra, b - st.sobra]);
    top -= st.sobra; bot -= st.sobra;
    let Hh = VH / s;
    let vt = bot - top + 36 <= Hh ? (top + bot) / 2 - Hh / 2 : top - 14;
    for (let k = 0; k < 8; k++) {
      vt = Math.max(TOPMIN, Math.min(VH - Hh, vt));
      const cT = ls.find(([a, b]) => a < vt - 0.5 && b > vt + 0.5);
      if (cT) { vt = cT[0]; continue; }
      const cB = ls.find(([a, b]) => a < vt + Hh - 0.5 && b > vt + Hh + 0.5);
      if (cB) { Hh = cB[1] - vt; if (vt + Hh > VH) vt = VH - Hh; continue; }
      break;
    }
    const libre = (y) => !ls.some(([a, b]) => a < y - 0.5 && b > y + 0.5);
    if (libre(vt + Hh + 6) && vt + Hh + 6 <= VH) Hh += 6;
    if (libre(vt - 6) && vt - 6 >= TOPMIN) { vt -= 6; Hh += 6; }
    M.camL(CAM, t, VH / Hh, L, vt + Hh / 2, d);
  };
  const scroll = (s, t) => tl.set("#flow", { y: -s.sobra }, t);
  const S2 = ajusta(R100, 2.0);

  // ---------- estado inicial: como termina 07 ----------
  M.ocultar([`#${CUR}`], 0);
  // la vista previa de la guía en el mismo desplazamiento que al final de 07
  const BANDAS = [[1708, 1724], [1736, 1752], [1842, 1861], [1882, 1900], [1940, 1956], [1994, 2012], [2022, 2040], [2050, 2068], [2106, 2122],
    [2162, 2178], [2224, 2240], [2252, 2268], [2292, 2308], [2352, 2368], [2406, 2422], [2432, 2450], [2462, 2478], [2516, 2532], [2572, 2588],
    [2635, 2652], [2662, 2678]];
  const visP = p0.edB.y - p0.ed.y;
  let SF = 1790;
  for (let y = 1756; y < 1838; y++) if (!BANDAS.some(([a, b]) => y + visP > a - 3 && y + visP < b + 3)) { SF = y; break; }
  tl.set("#pv-gu-pg", { y: -SF }, 0);
  M.spin("sp", 0, 5.0);
  M.off("#ag-r-s0", 0); M.on("#ag-r-s3", 0, "inline");

  // ---------- 1 · Toggle Panel → la terminal vuelve → Maximize Panel Size ----------
  M.curIn(CUR, 0.3, { x: p0.tg.x - 260, y: p0.tg.y + 200 });
  M.curTo(CUR, 0.5, p0.tg, 0.7);
  const tTg = 1.35;
  M.clic(CUR, tTg);
  tl.set("#v-panel", { attr: { style: "height:316px" } }, tTg + 0.05);
  M.off("#tg-off", tTg + 0.05); M.on("#tg-on", tTg + 0.05, "inline-flex");
  scroll(sRest, tTg + 0.05);
  tl.set("#v-term", { clipPath: `inset(0 0 ${sRest.rem}px 0)` }, tTg + 0.05);
  M.curTo(CUR, tTg + 0.3, sRest.max, 0.7);
  const tMx = tTg + 1.25;
  M.clic(CUR, tMx);
  tl.set("#v .v-ed", { display: "none" }, tMx + 0.05);
  tl.set("#v-panel", { attr: { style: "flex:1" } }, tMx + 0.05);
  M.off("#p-max", tMx + 0.05); M.on("#p-min", tMx + 0.05, "inline-flex");
  M.clase("#x-gu", tMx + 0.05, "ex-r f2");
  scroll(s0, tMx + 0.05);
  tl.set("#v-term", { clipPath: `inset(0 0 ${s0.rem}px 0)` }, tMx + 0.05);
  M.fout(`#${CUR}`, tMx + 0.3, 0.3);
  marco(tMx + 0.15, s0, ajusta(R100, 2.1), s0.r1.y - 9 * LH, s0.spin.y, 0.8);   // el revisor trabajando, con "Ya lancé al revisor" encima

  // ---------- 2 · el revisor termina → informe ----------
  const tR = tMx + 0.6;
  [4, 5, 6].forEach((k, i) => { M.off(`#ag-r-s${k - 1}`, tR + i * 0.6); M.on(`#ag-r-s${k}`, tR + i * 0.6, "inline"); });
  const tDn = tR + 1.9;                                              // ≈ 4.6
  M.off("#ag-r-s6", tDn); M.on("#ag-r-ok", tDn, "inline");
  M.clase("#ag-r-d", tDn, "dot ok");
  M.sonido(tDn, "listo", { db: -6 });
  const tI = tDn + 1.0;
  M.off("#sp-a", tDn); M.on("#sp-b", tDn, "inline");
  M.spin("sp", 5.0, tI);
  M.off("#t-spin", tI);
  M.respuesta("#inf", tI);
  scroll(sI, tI);
  marco(tI + 0.1, sI, S2, sI.i0.y, sI.i4.y, 0.9);                   // intro + Lo que no cuadra 1–4
  const tF2 = tI + 3.6;                                              // ≈ 9.2
  const fx = sI.fl.x;
  tl.set("#fbox", { left: L - fx - 8, width: 100 * CW + 16, top: sI.i2.y - sI.fl.y - 3, height: sI.i2B.y - sI.i2.y + 6 }, tF2);
  tl.to("#fbox", { opacity: 1, duration: 0.35 }, tF2);
  marco(tF2, sI, ajusta(R100, 2.3), sI.i2.y - 3 * LH, sI.i2B.y + 2 * LH, 0.9);   // el 2, sostenido
  tl.to(["#i-0", "#i-1", "#i-3", "#i-4"], { opacity: 0.55, duration: 0.4 }, tF2 + 0.2);

  // ---------- 3 · comparación: Instagram frente a la guía ----------
  const tC = tF2 + 4.4;                                              // ≈ 13.6
  M.fin("#cmp", tC, 0.5);
  M.sonido(tC, "whoosh", { db: -6 });
  const marca = (sel, t0) => tl.fromTo(sel, { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power2.out" }, t0);
  marca("#mk-ig", tC + 1.3);                                         // "Reserva directo con nosotros: escríbenos al WhatsApp…"
  marca("#mk-gu", tC + 3.0);                                         // "confirma con gerencia cómo se cierra la reserva"
  M.pop("#pill", tC + 4.6, 0.35);
  M.fin("#pie", tC + 6.4, 0.4);
  const tCo = tC + 10.0;                                             // ≈ 23.6
  M.fout("#cmp", tCo, 0.5);
  tl.to(["#i-0", "#i-1", "#i-3", "#i-4"], { opacity: 1, duration: 0.3 }, tCo);
  tl.to("#fbox", { opacity: 0, duration: 0.3 }, tCo);

  // ---------- 4 · la corrección en una línea (prompt real de run3) ----------
  const tT = tCo + 0.6;
  M.off("#in-vacio", tT); M.on("#in-corr", tT);
  scroll(sT, tT);
  marco(tT, sT, S2, sT.dh.y, sT.ib.y, 0.8);
  const fT = M.type("#tw-corr", tT + 0.4, 0.026);
  const tE = fT + 0.5;                                               // ≈ 31.7
  M.enter(tE);
  M.off("#in-corr", tE); M.on("#in-vacio", tE);
  M.on(["#u3", "#t-spin"], tE);
  M.off("#sp-b", tE); M.on("#sp-c", tE, "inline");
  scroll(sU, tE);
  marco(tE + 0.1, sU, S2, sU.u3.y, sU.spin.y, 0.8);
  // Update del brief y de los tres entregables (sus líneas reales)
  const tU = tE + 1.2;
  ["up1", "up2", "up3", "up4"].forEach((u, i) => {
    const ti = tU + i * 0.8;
    M.lineas([`#${u}`], ti);
    M.clase(`#${u}-d`, ti + 0.35, "dot ok");
    M.on(`#${u}-2`, ti + 0.35);
  });
  // segunda revisión
  const tA = tU + 3.4;                                               // ≈ 36.3
  M.lineas(["#ag-r2"], tA);
  scroll(sR, tA);
  marco(tA + 0.1, sR, S2, sR.u3.y, sR.spin.y, 0.8);
  M.respuesta("#t-corr", tA + 0.6);
  M.off("#sp-c", tA); M.on("#sp-d", tA, "inline");
  for (let k = 1; k < 7; k++) { M.off(`#ag-r2-s${k - 1}`, tA + k * 0.5); M.on(`#ag-r2-s${k}`, tA + k * 0.5, "inline"); }
  const tD2 = tA + 3.9;                                              // ≈ 40.2
  M.off("#ag-r2-s6", tD2); M.on("#ag-r2-ok", tD2, "inline");
  M.clase("#ag-r2-d", tD2, "dot ok");
  M.sonido(tD2, "listo", { db: -6 });
  const tFin = tD2 + 0.7;
  M.spin("sp", tE, tFin);
  M.off("#t-spin", tFin);
  M.respuesta("#fin3", tFin);
  scroll(sF, tFin);
  marco(tFin + 0.1, sF, ajusta(R100, 2.2), sF.r2.y, sF.f0B.y, 0.9);  // Done de la segunda revisión + "no salió nada grave…"
  tl.fromTo("#f3-ok", { "--p": 0 }, { "--p": 100, duration: 1.2, ease: "power2.inOut" }, tFin + 1.4);
  M.exito(tFin + 1.4);

  // ---------- 5 · remate: el brief con las líneas nuevas de cómo se reserva ----------
  const tB = tFin + 6.0;                                             // ≈ 46.9
  M.cam(CAM, tB, 1.6, { x: p0.br.x + 200, y: p0.br.y + 60 }, 0.8);
  M.curIn(CUR, tB + 0.3, { x: p0.br.x + 420, y: p0.br.y + 220 });
  M.curTo(CUR, tB + 0.5, p0.br, 0.7);
  const tCl = tB + 1.4;
  M.clic(CUR, tCl);
  const tO = tCl + 0.05;
  M.seleccionar("#x-br", tO, "ex-r f0 sel");
  tl.set("#v .v-ed", { display: "flex" }, tO);
  tl.set("#v-panel", { attr: { style: "height:316px" } }, tO);
  M.off("#p-min", tO); M.on("#p-max", tO, "inline-flex");
  M.clase("#tb-gu", tO, "v-tab prev"); M.clase("#tb-br", tO, "v-tab on prev");
  M.off("#w-gu", tO); M.on("#w-br", tO);
  M.fout(`#${CUR}`, tCl + 0.4, 0.3);
  // el editor baja hasta "## Habitaciones…" (fila entera arriba) y la cámara encuadra de la línea 14 a la 29
  const dy = pb.a8.y - pb.edT.y;
  tl.to("#brf-code", { y: -dy, duration: 0.8, ease: "power2.inOut" }, tO + 0.3);
  const top = pb.a14.y - dy - 4, bot = Math.min(pb.b29.y - dy, pb.edB2.y) + 6;
  const izq = pb.a1.x + 18;
  const sE = Math.min((1920 - 36 - 60) / ((pb.txt.x + 80 * CW - izq) * SC), VH / (bot - top));
  M.camL(CAM, tO + 0.3, sE, izq, (top + bot) / 2, 0.9);
  const tBx = tO + 1.4;
  tl.set("#brf-box", { left: pb.txt.x - pb.code.x - 8, width: 80 * CW + 16, top: pb.a22.y - pb.code.y - 3, height: pb.b25.y - pb.a22.y + 6 }, tBx);
  M.clase("#brf-box", tBx, "fbox ok");
  tl.to("#brf-box", { opacity: 1, duration: 0.4 }, tBx);
  window.__t08 = { tTg, tMx, tDn, tI, tF2, tC, tCo, tT, tE, tU, tA, tD2, tFin, tB, tCl, tBx, sE, fin: tBx + 0.4 };
});
