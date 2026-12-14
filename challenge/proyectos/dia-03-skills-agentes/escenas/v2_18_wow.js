// v2_18 · El wow: la skill factura, el auditor la frena (⛔ duplicado), se corrige y el auditor aprueba (✅).
// Tiempos desde 0, sincronizados con beats/v2_18.txt. Todo encuadre sale de mediciones.
Motor.iniciar("escena", (M) => {
  const { tl } = M;
  const SC = M.SC;
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];

  // ---------- medición ----------
  const base = M.medir({ inL: ["#in", 0, 0], inR: ["#in", 1, 0], pnl: ["#v-panel", 0, 0] });
  const L = base.inL.x;
  // borde derecho del texto del segundo prompt ya enviado (para que quepa entero en el plano final)
  const R3 = ["#u1", "#y1", "#y2", "#y2-r", "#y3", "#y4", "#y4-r", "#y5", "#y5-r", "#y6", "#y7", "#y7d", "#y8", "#y9",
    "#u2", "#z1", "#z1-r", "#z2", "#z2-r", "#z3", "#z3-r", "#z4"].map($);
  R3.forEach((e) => { e.style.display = e.classList.contains("ccx") ? "flex" : "block"; });
  const rg = document.createRange(); rg.selectNodeContents($("#u2"));
  const u2R = (rg.getBoundingClientRect().right - $("#u2").closest(".screen").getBoundingClientRect().left) / SC;
  R3.forEach((e) => { e.style.display = ""; });
  const fx = M.medir({ a: ["#fx", 0, 0], b: ["#fx", 1, 0], tot: ["#fx-tot", 1, 1], res: ["#fx-res", 0, 0], pag: ["#ch-page", 0, 0] });
  // los planos anclados abajo ajustan la escala para que el borde superior caiga entre dos líneas del editor
  const tops = [];
  for (let k = 1; k <= 30; k++) tops.push(M.medir({ t: [`#ea-L${k}`, 0, 0] }).t.y);
  const sAbajo = (s) => {
    const top = 864 - 1080 / (SC * s);
    if (top >= base.pnl.y || top <= tops[0]) return s;
    const lk = Math.max(...tops.filter((y) => y <= top + 0.01));
    return 1080 / (SC * (864 - lk));
  };
  const sIn = sAbajo((1920 - 36 - 14) / ((base.inR.x - base.inL.x) * SC));   // la caja del prompt entera a lo ancho

  // ---------- eventos de la terminal (se registran para ocultar las filas que el borde del panel cortaría) ----------
  const evs = [];
  const reg = (t, sel, disp) => (typeof sel === "string" ? $$(sel) : [sel]).forEach((el) => evs.push({ t, el, disp }));
  const lin = (sel, t, disp = "block") => { M.lineas([sel], t, 0.5, disp); reg(t, sel, disp); };
  const resp = (sel, t) => { M.respuesta(sel, t, "flex"); reg(t, sel, "flex"); };
  const off = (sel, t) => { M.off(sel, t); reg(t, sel, "none"); };
  const escribe = (pref, tramos) => tramos.forEach(([a, b], k) => {
    const cs = $$(`#${pref}${k} .c`), step = (b - a) / cs.length;
    M.type(`#${pref}${k}`, a, step);
    cs.forEach((c, i) => reg(a + i * step + ((i * 7) % 5) * 0.006, c, "inline"));
  });

  const camLset = (id, t, s, left, yc) => {             // cámara fija sin animación (mientras la app no se ve)
    let x = 36 - left * SC * s, y = 540 - yc * SC * s;
    x = Math.min(0, Math.max(1920 - 1920 * s, x)); y = Math.min(0, Math.max(1080 - 1080 * s, y));
    tl.set(`#${id}`, { scale: s, x, y }, t);
  };
  const swap = (t, sale, entra) => {
    M.sonido(t + 0.15, "cambiar_app");
    tl.to(sale, { opacity: 0, duration: 0.3 }, t);
    tl.fromTo(entra, { opacity: 0, scale: 0.97 }, { opacity: 1, scale: 1, duration: 0.3, ease: M.E, immediateRender: false }, t);
  };
  M.ocultar("#l2", 0);

  // ================= 0–11 · primer prompt, al ritmo de su voz =================
  M.camL("c1", 0.35, sIn, L, 864, 0.9);
  escribe("a", [[2.62, 7.6], [7.95, 10.75]]);
  const t1 = 10.95;
  M.enter(t1);
  off("#a0", t1); off("#a1", t1);
  lin("#u1", t1);
  lin("#spw", t1 + 0.05);
  M.spin("sp", t1 + 0.05, 17.7);

  // ================= 11–17.7 · la skill factura y el auditor revisa =================
  resp("#y1", 11.4);
  lin("#y2", 11.9); lin("#y2-r", 12.1);
  lin("#y3", 12.55, "flex");
  lin("#y4", 13.4); lin("#y4-r", 13.55);                           // "Nuestro Skill generó la factura"
  M.on("#v-f18", 13.55, "flex"); M.clase("#v-f18", 13.55, "ar-f nuevo"); M.archivo("#v-f18", 13.55);
  lin("#y5", 14.0); lin("#y5-r", 14.15);
  resp("#y6", 14.75);
  lin("#y7", 15.95);                                               // "cuando el auditor la revisó"
  lin("#y7a", 16.25); lin("#y7b", 16.6); lin("#y7c", 16.95);
  off("#y7a", 17.35); off("#y7b", 17.35); off("#y7c", 17.35);
  lin("#y7d", 17.35); M.clase("#y7 .dot", 17.35, "dot verde");
  off("#spw", 17.7);
  resp("#y8", 17.7);                                               // "encontró un problema"
  M.error(17.75);
  M.camL("c1", 17.45, sAbajo(1.8), L, 864, 0.85);                 // zoom sostenido al reporte ⛔

  // ================= 23.7–29.2 · Chrome: la factura con la fila duplicada =================
  swap(23.7, "#l1", "#l2");
  // factura entera a la izquierda del recuadro de Dayanne (x ≤ 1418); arriba empieza la página, abajo corta antes del pie
  const cxA = fx.a.x + 30, cxB = fx.b.x - 30;
  const fondo = (fx.tot.y + fx.res.y) / 2;
  const sFx = Math.min((1418 - 50) / ((cxB - cxA) * SC), 1080 / ((fondo - fx.pag.y) * SC));
  M.cam("c2", 23.95, sFx, { x: cxB - (1418 - 960) / (SC * sFx), y: fondo - 540 / (SC * sFx) }, 0.9);
  M.clase("#fx-it0", 24.35, "fx-it mal");
  M.error(24.35);
  resp("#y9", 25.0);                                               // la propuesta de Claude llega mientras tanto

  // ================= 29.2–38 · vuelve a VS Code: ejecuta (skill) + revisa (auditor) =================
  camLset("c1", 29.0, sAbajo(1.4), L, 864);
  swap(29.2, "#l2", "#l1");
  M.camL("c1", 33.4, sAbajo(1.8), L, 864, 1.0);                   // reporte + propuesta, grandes

  // ================= 38–45.3 · segundo prompt =================
  M.camL("c1", 38.0, sIn, L, 864, 0.8);
  escribe("b", [[39.55, 40.95], [41.05, 43.3], [43.5, 44.1], [44.15, 44.55]]);
  const t2 = 44.65;
  M.enter(t2);
  ["#b0", "#b1", "#b2", "#b3"].forEach((s) => off(s, t2));
  lin("#u2", t2);
  lin("#spw", t2 + 0.05);
  M.spin("sp", t2 + 0.05, 45.7);
  lin("#z1", 44.95); lin("#z1-r", 45.05);
  lin("#z2", 45.2); lin("#z2-r", 45.28);
  lin("#z3", 45.38); lin("#z3-r", 45.58); M.clase("#z3 .dot", 45.58, "dot verde");
  off("#spw", 45.7);
  resp("#z4", 45.7);                                               // "tenemos una factura corregida y revisada"
  M.exito(45.75);
  // ✅ grande; la escala deja entero el segundo prompt, que queda dentro del encuadre
  const sOk = sAbajo(Math.min(1.9, (1920 - 36 - 20) / ((u2R - L) * SC)));
  M.camL("c1", 45.5, sOk, L, 864, 0.6);

  // ---------- filas cortadas por el borde superior del panel: se ocultan (una terminal no muestra media fila: una franja del fondo tapa la fila cortada) ----------
  evs.sort((a, b) => a.t - b.t);
  const term = document.querySelector("#v-term"), hijos = [...document.querySelector("#flow").children], tocados = new Set();
  const rgT = document.createRange();
  let hPrev = 0;
  const revisa = (t) => {
    const top = term.getBoundingClientRect().top;
    let corte = top;
    hijos.forEach((h) => {
      const r = h.getBoundingClientRect();
      if (!(r.height > 0 && r.top < top && r.bottom > top)) return;
      const w = document.createTreeWalker(h, NodeFilter.SHOW_TEXT);
      for (let n = w.nextNode(); n; n = w.nextNode()) {
        rgT.selectNodeContents(n);
        for (const q of rgT.getClientRects()) if (q.top < top && q.bottom > top) corte = Math.max(corte, q.bottom);
      }
    });
    const hh = Math.round((corte - top) / 1.25 * 10) / 10;   // px de CSS de la terminal
    if (hh !== hPrev) { tl.set("#tmask", { height: hh }, t); hPrev = hh; }
  };
  revisa(0);
  for (let i = 0; i < evs.length;) {
    const t = evs[i].t;
    while (i < evs.length && evs[i].t - t < 0.001) { evs[i].el.style.display = evs[i].disp; tocados.add(evs[i].el); i++; }
    revisa(t);
  }
  tocados.forEach((el) => { el.style.display = ""; });
});
